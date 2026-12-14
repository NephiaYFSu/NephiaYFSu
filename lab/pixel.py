"""Aggregate rating uncertainty conditional on listing mix."""

import numpy as np
import pandas as pd
from scipy.stats import chi2_contingency


def run(path, out):
    d = pd.read_csv(path / "ratings.csv")
    a = d.pivot(index="listing", columns="stars", values="count").loc[
        ["Dock bundle", "Standalone"], [1, 2, 3, 4, 5]
    ]
    if not ((a > 0) & (a % 1 == 0)).all().all():
        raise ValueError("Invalid star counts")
    rng = np.random.default_rng(42)
    chi, p, _, _ = chi2_contingency(a)

    def estimates(v):
        return np.stack([v @ np.arange(1, 6), v[..., 3:].sum(-1), v[..., 4]], axis=-1)

    def diff(x, y):
        return estimates(x) - estimates(y)

    probs = a.div(a.sum(axis=1), axis=0).values
    samples = [
        rng.multinomial(int(n), row, 10000) / n for row, n in zip(probs, a.sum(axis=1))
    ]
    lo, hi = np.quantile(diff(*samples), [0.025, 0.975], axis=0)
    pd.DataFrame(
        dict(
            metric=["stars", "four_plus", "five"],
            dock_minus_standalone=diff(*probs),
            low=lo,
            high=hi,
            distribution_p=p,
            cramers_v=np.sqrt(chi / a.values.sum()),
        )
    ).to_csv(out / "ratings_delta.csv", index=False)
    e = pd.read_csv(path / "evidence.csv")
    e.groupby("source_type")[
        [
            "price",
            "display",
            "productivity",
            "app_optimization",
            "dock_limitations",
            "dock_benefit",
        ]
    ].sum().to_csv(out / "needs.csv")
