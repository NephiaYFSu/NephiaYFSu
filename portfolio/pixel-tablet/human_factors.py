"""Reproducible UX measurement examples for Pixel Tablet follow-up.
Run --mode illustrate for theoretical calculations and UX study planning;
fit modes require consented local trial-level CSV data.
"""
import argparse
import numpy as np
import pandas as pd
from scipy.special import expit
from scipy.optimize import minimize
import statsmodels.formula.api as smf


def hick_bits(n):
    if not np.isfinite(n) or n < 1 or n % 1 != 0:
        raise ValueError("n must be a positive integer")
    return np.log2(n + 1)


def fitts_bits(amplitude, width):
    if not np.isfinite([amplitude, width]).all() or amplitude < 0 or width <= 0:
        raise ValueError("Finite A >= 0 and W > 0 required")
    return np.log2(1 + amplitude / width)


def jnd_weber_ratio(jnd, baseline):
    if not np.isfinite([jnd, baseline]).all() or jnd < 0 or baseline <= 0:
        raise ValueError("Invalid JND/baseline")
    return jnd / baseline


def fit_linear(csv, kind):
    df = pd.read_csv(csv)
    if kind == "hick":
        needed = {"participant", "n_options", "decision_time_ms"}
        if not needed <= set(df): raise ValueError(f"Required: {needed}")
        options = pd.to_numeric(df.n_options, errors="raise")
        if not np.isfinite(options).all() or not (options >= 1).all() or not (options % 1 == 0).all():
            raise ValueError("n_options must be positive integers")
        df["bits"] = np.log2(options + 1)
        outcome = "decision_time_ms"
    else:
        needed = {"participant", "amplitude_px", "target_width_px", "movement_time_ms"}
        if not needed <= set(df): raise ValueError(f"Required: {needed}")
        amplitude = pd.to_numeric(df.amplitude_px, errors="raise")
        width = pd.to_numeric(df.target_width_px, errors="raise")
        if not np.isfinite(amplitude).all() or not np.isfinite(width).all() or not (amplitude >= 0).all() or not (width > 0).all():
            raise ValueError("Invalid amplitude or target width")
        df["bits"] = np.log2(1 + amplitude / width)
        outcome = "movement_time_ms"
    df[outcome] = pd.to_numeric(df[outcome], errors="raise")
    if len(df) < 30 or not np.isfinite(df[outcome]).all() or not (df[outcome] > 0).all() or df.participant.isna().any() or df.participant.nunique() < 2 or df.bits.nunique() < 2:
        raise ValueError("Need >=30 complete positive-time trials, >=2 participants and varying task difficulty")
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
    y = pd.to_numeric(df.correct, errors="raise").to_numpy(dtype=float)
    if len(x) < 30 or not np.isfinite(x).all() or (x < 0).any() or len(np.unique(x)) < 4 or not np.isin(y, [0,1]).all() or len(np.unique(y)) < 2:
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
           "note":"Exploratory point estimate using pooled trials"})


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--mode",choices=["illustrate","hick","fitts","jnd"],default="illustrate")
    parser.add_argument("--input",help="Local anonymised observed-data CSV for fit modes")
    args=parser.parse_args()
    if args.mode=="illustrate":
        print("Theoretical UX measurement examples")
        print(pd.DataFrame({"n_visible_choices":[4,8,12,16],
            "hick_bits":[hick_bits(n) for n in [4,8,12,16]]}).to_string(index=False))
        pairs=[(160,28),(160,44),(160,60),(280,44)]
        print(pd.DataFrame([{"amplitude_px":a,"target_width_px":w,"fitts_bits":fitts_bits(a,w)} for a,w in pairs]).to_string(index=False))
        print("Weber ratio illustration for differences 6 and 12 on baseline 60:",
            [jnd_weber_ratio(d,60) for d in [6,12]])
        print("Use these ratios to plan a calibrated perceptual-threshold study.")
        return
    if not args.input: parser.error("--input required when fitting observed data")
    if args.mode=="jnd":fit_jnd(args.input)
    else:fit_linear(args.input,args.mode)


if __name__=="__main__":main()


def design_scenario(distance, width, choices, baseline, delta):
    """Theoretical indices only. Keep motor and decision loads separate."""
    return dict(movement_bits=fitts_bits(distance,width),
                decision_bits=hick_bits(choices),
                relative_change=jnd_weber_ratio(delta,baseline))
