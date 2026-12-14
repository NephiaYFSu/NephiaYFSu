"""Decision helpers. Arrays represent independent randomization units."""

import numpy as np
import pandas as pd
from scipy.stats import norm
from sklearn.metrics import (
    roc_auc_score,
    average_precision_score,
    brier_score_loss,
    roc_curve,
    precision_recall_curve,
)
from sklearn.calibration import calibration_curve
import statsmodels.formula.api as smf
from toolkit import required_n, simulate_users, ab_test, simulate_sdt, sdt, sdt_contrast


def mde(n, baseline, power=0.8, alpha=0.05):
    if n < 2 or not np.isfinite(n) or n % 1:
        raise ValueError("Integer arm size required")
    lo, hi = 0.0, (1 - baseline) * 0.999999
    if required_n(baseline, hi, power, alpha) > n:
        raise ValueError("Insufficient sample")
    for _ in range(45):
        mid = (lo + hi) / 2
        if required_n(baseline, mid, power, alpha) <= n:
            hi = mid
        else:
            lo = mid
    return hi


def paired(y, x):
    a, b = np.asarray(y, float), np.asarray(x, float)
    if a.ndim != 1 or a.shape != b.shape or len(a) < 2 or not np.isfinite([a, b]).all():
        raise ValueError("Aligned finite observations required")
    return a, b


def cuped(y, pre):
    y, x = paired(y, pre)
    if x.var() == 0:
        raise ValueError("Constant covariate")
    return y - np.cov(y, x, ddof=0)[0, 1] / x.var() * (x - x.mean())


def interval(a, b, reps=2000):
    a, b = np.asarray(a, float), np.asarray(b, float)
    if (
        min(len(a), len(b)) < 2
        or a.ndim != 1
        or b.ndim != 1
        or not np.isfinite(np.r_[a, b]).all()
        or reps < 100
        or int(reps) != reps
    ):
        raise ValueError("Check arms or repetitions")
    rng = np.random.default_rng(42)
    return np.quantile(
        [
            rng.choice(b, len(b)).mean() - rng.choice(a, len(a)).mean()
            for _ in range(int(reps))
        ],
        [0.025, 0.975],
    )


def looks(pvalues, planned, alpha=0.05):
    """Bonferroni monitoring, one prespecified endpoint, fixed maximum looks."""
    p = np.asarray(pvalues, float)
    if (
        p.ndim != 1
        or not 1 <= len(p) <= planned
        or planned % 1
        or not 0 < alpha < 1
        or not ((p >= 0) & (p <= 1)).all()
    ):
        raise ValueError("Invalid monitoring plan")
    return p <= alpha / planned


def heterogeneity(d):
    """Binary pre-treatment segment. Interaction is the difference of effects."""
    if (
        d.unit.isna().any()
        or d.unit.duplicated().any()
        or not d[["arm", "segment"]].isin([0, 1]).all().all()
        or not np.isfinite(d.y).all()
    ):
        raise ValueError("Check units")
    counts = d.groupby(["arm", "segment"]).size()
    if len(counts) != 4 or min(counts) < 5:
        raise ValueError("Sparse cells")
    fit = smf.ols(
        "y ~ arm*segment", d.astype({"arm": int, "segment": int, "y": float})
    ).fit(cov_type="HC3")
    k = "arm:segment"
    return dict(
        delta=fit.params[k],
        low=fit.conf_int().loc[k, 0],
        high=fit.conf_int().loc[k, 1],
        p=fit.pvalues[k],
    )


def guard(train, test, available, cutoff):
    t = pd.to_datetime(available, utc=True)
    if (
        not len(train)
        or not len(test)
        or set(train) & set(test)
        or pd.isna(list(train) + list(test)).any()
        or not len(t)
        or t.isna().any()
        or not (t <= pd.to_datetime(cutoff, utc=True)).all()
    ):
        raise ValueError("Check isolation or timestamps")


def evaluate(y, p, fp, fn):
    """Validate costs and select threshold on validation data only."""
    y, p = paired(y, p)
    if (
        set(y) != {0, 1}
        or min(fp, fn) < 0
        or not np.isfinite([fp, fn]).all()
        or fp + fn == 0
        or not ((p >= 0) & (p <= 1)).all()
    ):
        raise ValueError("Check probabilities, labels and costs")
    fpr, tpr, t = roc_curve(y, p, drop_intermediate=False)
    precision, recall, _ = precision_recall_curve(y, p)
    risk = fpr * (1 - y.mean()) * fp + (1 - tpr) * y.mean() * fn
    i = risk.argmin()
    observed, predicted = calibration_curve(y, p, n_bins=10)
    return dict(
        auc=roc_auc_score(y, p),
        ap=average_precision_score(y, p),
        brier=brier_score_loss(y, p),
        threshold=t[i],
        cost=risk[i],
        calibration=list(zip(predicted, observed)),
        roc=list(zip(fpr, tpr)),
        pr=list(zip(recall, precision)),
    )


def example():
    rng = np.random.default_rng(42)
    d = simulate_users()
    pre = rng.normal(size=len(d))
    arm = d.variant.eq("B")
    y = pre + arm * 0.1 + rng.normal(size=len(d))
    adjusted = cuped(y, pre)
    h = heterogeneity(pd.DataFrame(dict(unit=d.user_id, arm=arm, segment=pre > 0, y=y)))
    s = simulate_sdt()
    report = evaluate(s.signal, norm.cdf(s.score), 1, 4)
    print("Synthetic only")
    print(ab_test(d).iloc[0].to_dict())
    print(
        "MDE",
        mde(2000, 0.1),
        "CUPED interval",
        interval(adjusted[~arm], adjusted[arm]),
        "interaction",
        h,
    )
    print("Monitoring example", looks([0.04, 0.02, 0.01], 3))
    print("SDT", sdt_contrast(sdt(s)))
    print(
        "Validation",
        {k: v for k, v in report.items() if k not in ["pr", "roc", "calibration"]},
    )


if __name__ == "__main__":
    example()
