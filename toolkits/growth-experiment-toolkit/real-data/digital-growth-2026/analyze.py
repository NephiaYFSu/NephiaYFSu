import argparse
from pathlib import Path
import pandas as pd
import numpy as np
from sklearn.model_selection import GroupShuffleSplit
from sklearn.preprocessing import OneHotEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss
import json

MARKETS=['CHN','NLD','DEU','GBR','USA','CAN','AUS','FRA','ITA','ESP','SWE','DNK']
METRICS=['account_t_d','con1','internet','fin26b','merchant_pay']
LABELS={'["开播就推"]':'push_on_start','["适当推荐"]':'recommend_moderately','["打赏"]':'tip_option','["不想再看"]':'do_not_show'}

def run(root,out):
    out.mkdir(parents=True,exist_ok=True)
    f=pd.read_csv(root/'GlobalFindexDatabase2025(1).csv',low_memory=False)
    s=f.loc[(f.year==2024)&f.codewb.isin(MARKETS),['countrynewwb','codewb','year','group','group2']+METRICS].copy()
    assert not s.duplicated(['codewb','group','group2']).any()
    assert s[METRICS].stack().between(0,1).all()
    s[METRICS]=s[METRICS]*100
    s[s.group.eq('all')&s.group2.eq('all')].to_csv(out/'findex_markets.csv',index=False)
    s[s.codewb.eq('CHN')].to_csv(out/'findex_china_segments.csv',index=False)
    q=pd.read_csv(root/'live_questionnaire(1).csv'); u=pd.read_csv(root/'user_id_set(1).csv'); a=pd.read_csv(root/'author_profile.csv')
    assert not u.user_id.duplicated().any() and not a.author_id.duplicated().any()
    assert not q.duplicated(['user_id','author_id','live_stream_id']).any()
    assert q.user_id.isin(u.user_id).all() and q.author_id.isin(a.author_id).all()
    d=q.merge(a,on='author_id',validate='many_to_one');d['choice']=d.select_option.map(LABELS);assert d.choice.notna().all()
    counts=d.choice.value_counts().rename_axis('choice').reset_index(name='n');counts['share']=counts.n/len(d);counts.to_csv(out/'kuai_choices.csv',index=False)
    d['positive']=d.choice.isin(['push_on_start','recommend_moderately']);d['negative']=d.choice.eq('do_not_show');d['tip']=d.choice.eq('tip_option')
    fan=d.groupby('fans_user_num').agg(n=('choice','size'),positive=('positive','sum'),negative=('negative','sum'),tip=('tip','sum')).reset_index();fan['positive_share_all']=fan.positive/fan.n;fan['positive_share_polar']=fan.positive/(fan.positive+fan.negative);fan.to_csv(out/'kuai_fan_segments.csv',index=False)
    # Official benchmark excludes tip option from binary satisfaction target.
    b=d.loc[d.positive|d.negative].copy();features=['fans_user_num','is_photo_author','gender','age_segment']
    X=b[features].astype(str);y=b.positive.astype(int);groups=b.user_id
    tr,te=next(GroupShuffleSplit(n_splits=1,test_size=.25,random_state=42).split(X,y,groups));assert not set(groups.iloc[tr])&set(groups.iloc[te])
    model=make_pipeline(OneHotEncoder(handle_unknown='ignore'),LogisticRegression(max_iter=1000));model.fit(X.iloc[tr],y.iloc[tr]);p=model.predict_proba(X.iloc[te])[:,1];yt=y.iloc[te];prior=y.iloc[tr].mean()
    audit={'findex_rows':len(f),'findex_columns':len(f.columns),'questionnaires':len(q),'sample_users':len(u),'responding_users':q.user_id.nunique(),'authors':len(a),'rated_authors':q.author_id.nunique(),'streams':q.live_stream_id.nunique(),'matched_rows':len(d),'polar_rows':len(b),'train_rows':len(tr),'test_rows':len(te),'test_users':groups.iloc[te].nunique(),'test_positive_rate':yt.mean(),'roc_auc':roc_auc_score(yt,p),'average_precision':average_precision_score(yt,p),'brier':brier_score_loss(yt,p),'baseline_brier':brier_score_loss(yt,np.full(len(te),prior)),'user_equal_weight_positive_share_all':d.groupby('user_id').positive.mean().mean()}
    (out/'audit.json').write_text(json.dumps(audit,indent=2));print(json.dumps(audit,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('output',type=Path);a=p.parse_args();run(a.input,a.output)
