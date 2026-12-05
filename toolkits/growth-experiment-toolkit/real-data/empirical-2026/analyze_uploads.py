"""Analyze supplied RedNote and US Census files; publish aggregate outputs only."""
import argparse, re, hashlib, json
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

def rednote(path, out):
    raw=pd.read_csv(path); assert not raw.note_id.duplicated().any()
    d=raw.dropna(subset=['note_type','published_at','author_hash']).copy()
    d['date']=pd.to_datetime(d.published_at,errors='raise',format='mixed').dt.normalize()
    d=d[d.date.dt.year==2026].copy()
    metrics=['liked_count','collected_count','comments_count','shared_count']
    assert d[metrics].ge(0).all().all() and d[metrics].notna().all().all()
    d['age_days']=(pd.Timestamp('2026-09-03')-d.date).dt.days
    assert d.age_days.ge(0).all()
    d['log_age']=np.log1p(d.age_days);d['log_length']=np.log1p(d.post_text_length)
    t=d.groupby('vertical').agg(n=('note_id','size'),median_likes=('liked_count','median'),median_saves=('collected_count','median'),median_comments=('comments_count','median'),median_shares=('shared_count','median'),video_share=('has_video','mean')).reset_index()
    t.to_csv(out/'rednote_2026_vertical.csv',index=False)
    v=d.groupby(['vertical','has_video']).agg(n=('note_id','size'),median_likes=('liked_count','median'),median_saves=('collected_count','median')).reset_index();v.to_csv(out/'rednote_2026_format.csv',index=False)
    geo=d.groupby('ip_province').agg(n=('note_id','size'),median_likes=('liked_count','median'),median_saves=('collected_count','median')).query('n>=100').sort_values('n',ascending=False);geo.to_csv(out/'rednote_2026_location.csv')
    rows=[]
    for y in metrics:
        d['log_y']=np.log1p(d[y]); m=smf.ols('log_y ~ has_video + log_age + log_length + tag_count + C(vertical)',data=d).fit(cov_type='cluster',cov_kwds={'groups':d.author_hash})
        lo,hi=m.conf_int().loc['has_video']; b=m.params['has_video'];rows.append(dict(outcome=y,n=int(m.nobs),authors=d.author_hash.nunique(),beta=b,ci_low=lo,ci_high=hi,p=m.pvalues['has_video'],geometric_count_plus_one_difference_pct=100*np.expm1(b),r2=m.rsquared))
    from statsmodels.stats.multitest import multipletests
    r=pd.DataFrame(rows);r['p_holm']=multipletests(r.p,method='holm')[1];r.to_csv(out/'rednote_2026_format_model.csv',index=False)
    return {'raw_notes':len(raw),'complete_notes':len(raw.dropna(subset=['note_type','published_at','author_hash'])),'2026_notes':len(d),'authors_2026':d.author_hash.nunique(),'2026_missing_location':int(d.ip_province.isna().sum()),'video_2026':int(d.has_video.sum()),'first_date':str(d.date.min().date()),'last_date':str(d.date.max().date())}

def census(root,out):
    a=pd.read_excel(root/'supptsnotadjustedsales.xlsx',sheet_name='Not Adjusted Sales and EC',header=None)
    cv=pd.read_excel(root/'supptsnotadjustedsales.xlsx',sheet_name='CVs',header=None)
    groups={1:'Total Retail Trade',3:'Motor vehicle and parts',5:'Furniture, building materials, and electronics',10:'Clothing and general merchandise',14:'All other',20:'Nonstore retailers'}
    records=[]
    for i in range(5,len(a)):
        m=re.match(r'(\d)(?:st|nd|rd|th) quarter (\d{4})',str(a.iloc[i,0]))
        if not m: continue
        for j,g in groups.items():
            vals=pd.to_numeric(pd.Series([a.iloc[i,j],a.iloc[i,j+1],cv.iloc[i,j+1]]),errors='coerce')
            records.append(dict(quarter=f'{m[2]}Q{m[1]}',sector=g,retail_musd=vals.iloc[0],ecommerce_musd=vals.iloc[1],ecommerce_cv_pct=vals.iloc[2],preliminary='(p)' in str(a.iloc[i,0])))
    t=pd.DataFrame(records).sort_values(['sector','quarter']);t['online_sales_share_pct']=100*t.ecommerce_musd/t.retail_musd;t['ecommerce_yoy_pct']=100*(t.groupby('sector').ecommerce_musd.pct_change(4,fill_method=None));t.to_csv(out/'us_census_sector_quarter.csv',index=False)
    # Check overlapping national estimates against Table 1, same unadjusted series.
    b=pd.read_excel(root/'26q3table1.xlsx',header=None)
    q=t.query("sector=='Total Retail Trade' and quarter=='2026Q3'").iloc[0]
    assert str(b.iloc[16,1]).startswith('3rd quarter 2026')
    assert (q.retail_musd,q.ecommerce_musd)==(b.iloc[16,2],b.iloc[16,3])
    return {'first_quarter':t.quarter.min(),'last_quarter':t.quarter.max(),'sector_quarter_rows':len(t)}

def main():
    p=argparse.ArgumentParser();p.add_argument('--input',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--rednote',default='rednote_notes(3).csv');a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    audit={'rednote':rednote(a.input/a.rednote,a.out),'census':census(a.input,a.out),'sha256':{f:hashlib.sha256((a.input/f).read_bytes()).hexdigest() for f in [a.rednote,'supptsnotadjustedsales.xlsx','26q3table1.xlsx']}}
    (a.out/'audit.json').write_text(json.dumps(audit,indent=2));print(json.dumps(audit,indent=2))
if __name__=='__main__':main()
