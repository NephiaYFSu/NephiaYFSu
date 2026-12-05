"""Reanalyze published aggregates or import original Hillstrom customer CSV.

Do not reconstruct individual records from published counts.
GA4 published percentages are rounded; no inferred event counts or p-values.
"""
import argparse
from pathlib import Path
import hashlib
import pandas as pd
import numpy as np
from scipy.stats import chisquare, fisher_exact
from statsmodels.stats.proportion import proportion_confint, confint_proportions_2indep
from statsmodels.stats.multitest import multipletests

ROOT = Path(__file__).resolve().parent
ARMS = ["No E-Mail", "Womens E-Mail", "Mens E-Mail"]
SOURCE_URL = "https://www.minethatdata.com/Kevin_Hillstrom_MineThatData_E-MailAnalytics_DataMiningChallenge_2008.03.20.csv"


def load_customer_csv(path):
    raw = pd.read_csv(path)
    raw.columns = raw.columns.str.strip().str.lower()
    required = ["segment", "conversion", "visit", "spend"]
    if not set(required) <= set(raw):
        raise ValueError("Missing Hillstrom source columns")
    if len(raw) != 64000 or raw[required].isna().any().any():
        raise ValueError("Expected 64,000 complete customer records")
    if not raw.segment.isin(ARMS).all() or not raw[["conversion","visit"]].isin([0,1]).all().all():
        raise ValueError("Unexpected arm or outcome value")
    if not np.isfinite(raw.spend).all() or (raw.spend < 0).any():
        raise ValueError("Invalid spend")
    return raw


def arm_counts(raw):
    return raw.groupby("segment").conversion.agg(customers="size",buyers="sum").reset_index().rename(columns={"segment":"arm"})


def compare_arms(counts):
    if set(counts.arm) != set(ARMS) or counts.arm.duplicated().any():
        raise ValueError("Exactly three distinct Hillstrom arms required")
    t = counts.set_index("arm").loc[ARMS].copy()
    if not np.isfinite(t[["customers","buyers"]]).all().all() or (t.customers <= 0).any() or (t.buyers < 0).any() or (t.buyers > t.customers).any() or (t[["customers","buyers"]] % 1 != 0).any().any():
        raise ValueError("Invalid integer counts")
    t["purchase_rate"] = t.buyers/t.customers
    t["wilson_low"],t["wilson_high"] = proportion_confint(t.buyers,t.customers,method="wilson")
    n0,k0 = map(int,t.loc[ARMS[0],["customers","buyers"]])
    p0=k0/n0
    rows=[]
    for arm in ARMS[1:]:
        n,k=map(int,t.loc[arm,["customers","buyers"]])
        lo,hi=confint_proportions_2indep(k,n,k0,n0,method="newcomb",compare="diff")
        pv=fisher_exact([[k,n-k],[k0,n0-k0]]).pvalue
        rows.append(dict(arm=arm,control=ARMS[0],lift_pp=100*(k/n-p0),relative_lift=k/n/p0-1 if p0 else np.nan,
                         ci_low_pp=100*lo,ci_high_pp=100*hi,p_value=pv,
                         incremental_buyers_per_10000=10000*(k/n-p0)))
    contrasts=pd.DataFrame(rows)
    contrasts["p_holm"]=multipletests(contrasts.p_value,method="holm")[1]
    srm=chisquare(t.customers)
    return t.reset_index(),contrasts,dict(srm_chi2=float(srm.statistic),srm_p=float(srm.pvalue))


def summarize_cart(t):
    rates=["continued_pct","wandered_pct","left_pct"]
    if t.country.duplicated().any() or (t.cart_sessions<=0).any() or not np.isfinite(t[rates]).all().all() or not t[rates].ge(0).all().all() or not t[rates].le(100).all().all() or not np.allclose(t[rates].sum(axis=1),100,atol=.2):
        raise ValueError("Invalid published market summary")
    out=t.copy()
    ref=out.loc[out.country=="United States","continued_pct"]
    if len(ref)!=1: raise ValueError("US benchmark required")
    out["checkout_gap_vs_us_pp"]=out.continued_pct-ref.iloc[0]
    return out.sort_values("continued_pct",ascending=False)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--hillstrom",type=Path,help="Original customer CSV from the publisher")
    p.add_argument("--out",type=Path,required=True,help="New output directory")
    args=p.parse_args()
    args.out.mkdir(parents=True,exist_ok=False)
    if args.hillstrom:
        raw=load_customer_csv(args.hillstrom)
        counts=arm_counts(raw)
        digest=hashlib.sha256(args.hillstrom.read_bytes()).hexdigest()
        provenance="Original customer CSV supplied; SHA256 "+digest
        raw.groupby("segment").agg(customers=("conversion","size"),visit_rate=("visit","mean"),purchase_rate=("conversion","mean"),spend_per_customer=("spend","mean")).to_csv(args.out/"hillstrom_customer_metrics.csv")
    else:
        counts=pd.read_csv(ROOT/"data/hillstrom_published_counts.csv")
        provenance="Published aggregate counts only; no customer-level data imported."
    arms,contrasts,srm=compare_arms(counts)
    arms.to_csv(args.out/"hillstrom_arms.csv",index=False)
    contrasts.to_csv(args.out/"hillstrom_contrasts.csv",index=False)
    cart=summarize_cart(pd.read_csv(ROOT/"data/ga4_published_cart_summary.csv"))
    cart.to_csv(args.out/"ga4_cart_comparison.csv",index=False)
    (args.out/"provenance.txt").write_text(provenance+"\nGA4: third-party rounded January 2021 aggregates; no raw events queried.\n"+str(srm))
    print(arms.to_string(index=False),contrasts.to_string(index=False),srm,cart.to_string(index=False),sep="\n")


if __name__=="__main__":
    main()
