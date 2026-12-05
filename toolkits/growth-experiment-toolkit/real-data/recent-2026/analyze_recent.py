"""Analyze attributed 2025/26 published aggregates; never fabricate raw records."""
from pathlib import Path
from decimal import Decimal
import pandas as pd
from scipy.stats import fisher_exact, binomtest
from statsmodels.stats.proportion import confint_proportions_2indep

ROOT = Path(__file__).resolve().parent

def compatible_counts(n, pct, decimals=2):
    # Published rates assumed rounded to nearest displayed unit.
    n=int(n)
    if n<=0: raise ValueError("Invalid denominator")
    p=Decimal(str(pct)); half=Decimal("0.5")*Decimal(10)**(-decimals)
    if not 0<=p<=100: raise ValueError("Invalid percentage")
    return [k for k in range(n+1) if p-half <= Decimal(100)*k/n <= p+half]

def analyze():
    e=pd.read_csv(ROOT/"wikimedia_experiments.csv")
    r=e.loc[e.experiment=="temporary_account_post_edit"].iloc[0]
    na,nb=int(r.control_n),int(r.treatment_n)
    a,b=compatible_counts(na,r.control_pct),compatible_counts(nb,r.treatment_pct)
    if len(a)!=1 or len(b)!=1:
        raise ValueError("Rounded rates do not uniquely identify counts; inference withheld")
    ka,kb=a[0],b[0]
    pa,pb=ka/na,kb/nb
    lo,hi=confint_proportions_2indep(kb,nb,ka,na,method="newcomb",compare="diff")
    result=dict(control_n=na,treatment_n=nb,control_count_inferred=ka,treatment_count_inferred=kb,
        absolute_lift_pp=100*(pb-pa),relative_lift_pct=100*(pb/pa-1),
        ci_low_pp=100*lo,ci_high_pp=100*hi,
        fisher_p=fisher_exact([[kb,nb-kb],[ka,na-ka]]).pvalue,
        srm_p=binomtest(nb,na+nb,.5).pvalue)
    m=pd.read_csv(ROOT/"eurostat_selected_markets.csv")
    if m.market.duplicated().any() or not m[["2024_pct","2025_pct"]].apply(lambda s:s.between(0,100)).all().all():
        raise ValueError("Invalid country data")
    m["change_pp"]=m["2025_pct"]-m["2024_pct"]
    m["gap_vs_netherlands_pp"]=m["2025_pct"]-m.loc[m.market=="Netherlands","2025_pct"].iloc[0]
    return result,m.sort_values("2025_pct",ascending=False)

if __name__=="__main__":
    result,markets=analyze()
    print(pd.Series(result).to_string())
    print(markets.to_string(index=False))
