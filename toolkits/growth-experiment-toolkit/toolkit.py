"""Reusable user-level conversion experiments and trial-level signal detection."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import binomtest, fisher_exact, norm
from statsmodels.stats.proportion import proportion_confint, confint_proportions_2indep, proportion_effectsize
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.multitest import multipletests
from sklearn.metrics import roc_auc_score, roc_curve

STAGES = ['clicked', 'cart', 'converted']
MARKETS = {'NL': (.35, .50, .40, .04), 'US': (.40, .55, .42, .05),
           'CN': (.45, .55, .38, -.01), 'GB': (.32, .52, .43, .06),
           'DE': (.30, .48, .40, .02)}


def simulate_users(n=2000, seed=42, markets=None, allocation=.5):
    """n per country; probabilities (click, cart|click, purchase|cart, B click delta)."""
    if n < 2 or not 0 < allocation < 1:
        raise ValueError('n >= 2 and 0 < allocation < 1 required')
    rng = np.random.default_rng(seed)
    frames = []
    for country, (click, cart, buy, delta) in (MARKETS if markets is None else markets).items():
        if not all(0 <= p <= 1 for p in (click, click+delta, cart, buy)):
            raise ValueError('Invalid market probability')
        b = rng.random(n) < allocation
        clicked = rng.random(n) < click + delta*b
        added = clicked & (rng.random(n) < cart)
        purchased = added & (rng.random(n) < buy)
        frames.append(pd.DataFrame(dict(user_id=[f'{country}-{i}' for i in range(n)],
            country=country, variant=np.where(b,'B','A'), clicked=clicked.astype(int),
            cart=added.astype(int), converted=purchased.astype(int))))
    return pd.concat(frames, ignore_index=True)


def validate_users(df):
    cols = ['user_id','country','variant',*STAGES]
    if not set(cols) <= set(df) or df.empty or df[cols].isna().any().any():
        raise ValueError('Missing required data or empty input')
    if df.country.eq("ALL").any():
        raise ValueError("ALL is reserved for pooled results")
    if df.user_id.duplicated().any() or not df.variant.isin(['A','B']).all():
        raise ValueError('One row per randomized user; variant must be A/B')
    if not df[STAGES].isin([0,1]).all().all() or (df.cart > df.clicked).any() or (df.converted > df.cart).any():
        raise ValueError('Stages must be binary and nested in this funnel')


def funnel(df):
    """All assigned users are the denominator for cumulative rates; conditional rates separate."""
    validate_users(df)
    rows = []
    for (country, variant), g in df.groupby(['country','variant']):
        prev = len(g)
        for stage in STAGES:
            k = int(g[stage].sum()); lo, hi = proportion_confint(k,len(g),method='wilson')
            rows.append(dict(country=country,variant=variant,stage=stage,n=len(g),events=k,
                             cumulative=k/len(g),conditional=k/prev if prev else np.nan,ci_low=lo,ci_high=hi))
            prev = k
    return pd.DataFrame(rows)


def ab_test(df, allocation=.5, srm_alpha=.001):
    """Fixed-horizon ITT; Fisher exact, Newcombe risk-difference CI, country Holm p-values."""
    validate_users(df)
    if not 0 < allocation < 1 or not 0 < srm_alpha < 1:
        raise ValueError('Invalid allocation or alpha')
    rows = []
    for scope, g in [('ALL',df),*list(df.groupby('country'))]:
        if scope == 'ALL' and g is not df:
            raise ValueError('ALL is reserved for pooled results')
        a,b = (g[g.variant == v] for v in ['A','B'])
        na,nb = len(a),len(b)
        if min(na,nb)==0:
            raise ValueError(f'{scope}: both variants required')
        ka,kb = int(a.converted.sum()),int(b.converted.sum())
        pa,pb = ka/na,kb/nb
        lo,hi = confint_proportions_2indep(kb,nb,ka,na,method='newcomb',compare='diff')
        p = fisher_exact([[kb,nb-kb],[ka,na-ka]]).pvalue
        srm = binomtest(nb,na+nb,allocation).pvalue
        rows.append(dict(country=scope,n_A=na,n_B=nb,rate_A=pa,rate_B=pb,
            lift_pp=100*(pb-pa),relative_lift=pb/pa-1 if pa else np.nan,
            ci_low_pp=100*lo,ci_high_pp=100*hi,p_value=p,srm_p=srm,srm_flag=srm<srm_alpha))
    out = pd.DataFrame(rows)
    out['p_holm_country'] = np.nan
    out.loc[1:,'p_holm_country'] = multipletests(out.loc[1:,'p_value'],method='holm')[1]
    out['quality_hold'] = bool(out.srm_flag.any())
    return out


def standardized_lift(df, weights=None):
    """Common country mix in both arms; descriptive weighted risk difference (no CI)."""
    t = ab_test(df).iloc[1:].set_index('country')
    w = t.n_A+t.n_B if weights is None else pd.Series(weights,dtype=float)
    if set(w.index)!=set(t.index) or not np.isfinite(w).all() or (w<0).any() or w.sum()<=0:
        raise ValueError('Weights must be nonnegative and cover every country')
    return float((t.lift_pp*w/w.sum()).sum())


def required_n(baseline, absolute_delta, power=.8, alpha=.05):
    """Approximate equal-arm sample size for two-sided two-proportion test."""
    target = baseline+absolute_delta
    if not 0<baseline<1 or not 0<target<1 or absolute_delta==0 or not 0<power<1 or not 0<alpha<1:
        raise ValueError('Invalid sample-size parameters')
    return int(np.ceil(NormalIndPower().solve_power(abs(proportion_effectsize(target,baseline)),
        power=power,alpha=alpha,ratio=1,alternative='two-sided')))


def simulate_sdt(participants=40, trials_per_class=40, seed=43):
    """Independent arms, balanced signal/noise trials, continuous evidence and binary decisions."""
    if participants<2 or trials_per_class<2:
        raise ValueError('At least two participants per arm and trials per class')
    rng=np.random.default_rng(seed); rows=[]
    for variant, d, c in [('A',1.0,.2),('B',1.5,.0)]:
        for i in range(participants):
            truth=np.repeat([0,1],trials_per_class)
            score=rng.normal((truth-.5)*(d+rng.normal(0,.15)),1)
            decision=(score>c+rng.normal(0,.15)).astype(int)
            rows.extend(zip([f'{variant}-{i}']*len(truth),[variant]*len(truth),truth,decision,score))
    return pd.DataFrame(rows,columns=['participant_id','variant','signal','response','score'])


def sdt(df):
    """Participant-level yes/no equal-variance SDT with Hautus loglinear correction."""
    cols=['participant_id','variant','signal','response']
    if not set(cols)<=set(df) or df.empty or df[cols].isna().any().any() or not df[['signal','response']].isin([0,1]).all().all():
        raise ValueError('Invalid SDT trials')
    if not df.variant.isin(['A', 'B']).all():
        raise ValueError('SDT variant must be A/B')
    if df.groupby('participant_id').variant.nunique().gt(1).any():
        raise ValueError('Independent-arm design: participant cannot occur in both arms')
    if 'score' in df and not np.isfinite(df.score).all():
        raise ValueError('Scores must be finite')
    rows=[]
    for (pid,v),g in df.groupby(['participant_id','variant']):
        h=int(((g.signal==1)&(g.response==1)).sum()); f=int(((g.signal==0)&(g.response==1)).sum())
        ns=int(g.signal.sum()); nn=len(g)-ns
        if min(ns,nn)==0: raise ValueError('Every participant needs signal and noise trials')
        hr=(h+.5)/(ns+1); far=(f+.5)/(nn+1)
        z_h,z_f=norm.ppf([hr,far])
        rows.append(dict(participant_id=pid,variant=v,hits=h,misses=ns-h,false_alarms=f,correct_rejections=nn-f,
            hit_rate=hr,false_alarm_rate=far,d_prime=z_h-z_f,criterion=-(z_h+z_f)/2,
            auc=roc_auc_score(g.signal,g.score) if 'score' in g else np.nan))
    return pd.DataFrame(rows)


def sdt_contrast(metrics, repetitions=2000, seed=44):
    """Independent participant bootstrap, not trial-level resampling; percentile CI for B-A."""
    if repetitions<100: raise ValueError('Use at least 100 bootstrap draws')
    rng=np.random.default_rng(seed); rows=[]
    for metric in ['d_prime','criterion','auc']:
        a,b=(metrics.loc[metrics.variant==v,metric].dropna().to_numpy() for v in ['A','B'])
        if min(len(a),len(b))<2: continue
        draws=rng.choice(b,(repetitions,len(b))).mean(1)-rng.choice(a,(repetitions,len(a))).mean(1)
        lo,hi=np.quantile(draws,[.025,.975])
        rows.append(dict(metric=metric,mean_A=a.mean(),mean_B=b.mean(),difference=b.mean()-a.mean(),ci_low=lo,ci_high=hi))
    return pd.DataFrame(rows)


def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--users'); p.add_argument('--trials')
    p.add_argument('--n',type=int,default=2000); p.add_argument('--seed',type=int,default=42)
    p.add_argument('--allocation',type=float,default=.5); p.add_argument('--out',default='outputs'); a=p.parse_args()
    out = Path(a.out)
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        p.error('--out must be a new or empty directory; never mix runs')
    out.mkdir(parents=True, exist_ok=True)
    users=pd.read_csv(a.users) if a.users else simulate_users(a.n,a.seed,allocation=a.allocation)
    trials=pd.read_csv(a.trials) if a.trials else simulate_sdt(seed=a.seed+1)
    ab=ab_test(users,a.allocation); sd=sdt(trials); contrast=sdt_contrast(sd,seed=a.seed+2)
    tables={'funnel':funnel(users),'ab_results':ab,'sdt_participants':sd,'sdt_contrast':contrast}
    for name,table in tables.items():
        if name=='sdt_participants' and a.trials: continue  # never export real participant IDs by default
        table.to_csv(out/f'{name}.csv',index=False)
    if 'score' in trials:
        roc=[]
        for v,g in trials.groupby('variant'):
            fpr,tpr,_=roc_curve(g.signal,g.score); roc.extend(zip([v]*len(fpr),fpr,tpr))
        pd.DataFrame(roc,columns=['variant','fpr','tpr']).to_csv(out/'roc_descriptive.csv',index=False)
    summary=f'Users: {"provided" if a.users else "SYNTHETIC"}; SDT: {"provided" if a.trials else "SYNTHETIC"}\n'
    summary+=f'Standardized lift: {standardized_lift(users):.3f} pp\nSRM quality hold: {ab.quality_hold.iloc[0]}\n'
    summary+=f'Planning example (10% to 12%, 80% power): {required_n(.10,.02)} users per arm\n'
    (out/'run_summary.txt').write_text(summary); print(summary)

if __name__=='__main__': main()
