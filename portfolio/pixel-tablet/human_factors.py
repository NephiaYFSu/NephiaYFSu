"""Reproducible UX measurement examples for Pixel Tablet follow-up.
No user testing is claimed. Run --mode illustrate for theory-only calculations;
fit modes require consented local trial-level CSV data.
"""
import argparse
import numpy as np
import pandas as pd
from scipy.special import expit
from scipy.optimize import minimize
import statsmodels.formula.api as smf


def hick_bits(n):
    if n < 1: raise ValueError("n >= 1 required")
    return np.log2(n + 1)


def fitts_bits(amplitude, width):
    if amplitude < 0 or width <= 0: raise ValueError("A >= 0; W > 0 required")
    return np.log2(1 + amplitude / width)


def jnd_weber_ratio(jnd, baseline):
    if jnd < 0 or baseline <= 0: raise ValueError("Invalid JND/baseline")
    return jnd / baseline


def fit_linear(csv, kind):
    df = pd.read_csv(csv)
    if kind == "hick":
        needed = {"participant", "n_options", "decision_time_ms"}
        if not needed <= set(df): raise ValueError(f"Required: {needed}")
        df["bits"] = np.log2(pd.to_numeric(df.n_options) + 1)
        outcome = "decision_time_ms"
    else:
        needed = {"participant", "amplitude_px", "target_width_px", "movement_time_ms"}
        if not needed <= set(df): raise ValueError(f"Required: {needed}")
        df["bits"] = np.log2(1 + pd.to_numeric(df.amplitude_px) / pd.to_numeric(df.target_width_px))
        outcome = "movement_time_ms"
    if df[outcome].isna().any() or len(df) < 30:
        raise ValueError("At least 30 complete observed trials required")
    # Clustered standard errors account for multiple trials from participants.
    result = smf.ols(f"{outcome} ~ bits", data=df).fit(
        cov_type="cluster", cov_kwds={"groups":df["participant"]})
    print(result.summary())


def fit_jnd(csv):
    """Estimate 75%-correct threshold in a 2AFC task (chance=.5).
    The logistic function is constrained to reach .75 at 'threshold'.
    """
    df = pd.read_csv(csv)
    if not {"difference", "correct"} <= set(df):
        raise ValueError("Need difference and correct columns")
    x = df.difference.to_numpy(dtype=float)
    y = df.correct.to_numpy(dtype=int)
    if len(x) < 30 or len(np.unique(x)) < 4 or not np.isin(y, [0,1]).all():
        raise ValueError("Need >=30 trials across >=4 differences; correct is 0 or 1")
    # P(correct)=0.5+0.5*logistic((difference-threshold)/slope)
    def loss(log_params):
        threshold,slope=np.exp(log_params)
        pred=np.clip(.5+.5*expit((x-threshold)/slope),1e-8,1-1e-8)
        return -np.sum(y*np.log(pred)+(1-y)*np.log(1-pred))
    start=[max(np.median(x),.01),max(np.std(x),.01)]
    fit=minimize(loss,np.log(start),method="Nelder-Mead")
    threshold,slope=np.exp(fit.x)
    if not fit.success or not (np.min(x) <= threshold <= np.max(x)):
        raise ValueError("Threshold not reliably estimable from tested range")
    print({"jnd_75pct":threshold,"slope":slope,"n_trials":len(df),
           "note":"Exploratory; no uncertainty interval or participant random effects"})


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--mode",choices=["illustrate","hick","fitts","jnd"],default="illustrate")
    parser.add_argument("--input",help="Local anonymised observed-data CSV for fit modes")
    args=parser.parse_args()
    if args.mode=="illustrate":
        print("THEORETICAL CALCULATIONS ONLY, not empirical Pixel user measurements")
        print(pd.DataFrame({"n_visible_choices":[4,8,12,16],
            "hick_bits":[hick_bits(n) for n in [4,8,12,16]]}).to_string(index=False))
        pairs=[(160,28),(160,44),(160,60),(280,44)]
        print(pd.DataFrame([{"amplitude_px":a,"target_width_px":w,"fitts_bits":fitts_bits(a,w)} for a,w in pairs]).to_string(index=False))
        print("Weber ratio illustration for differences 6 and 12 on baseline 60:",
            [jnd_weber_ratio(d,60) for d in [6,12]])
        print("These ratios are NOT measured perceptual thresholds.")
        return
    if not args.input: parser.error("--input required when fitting observed data")
    if args.mode=="jnd":fit_jnd(args.input)
    else:fit_linear(args.input,args.mode)


if __name__=="__main__":main()
