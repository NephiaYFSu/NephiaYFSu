"""Purchase propensity and hypothetical reactivation economics."""

from itertools import combinations
from collections import Counter
import numpy as np
import pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss


def snapshot(orders, cut):
    cut = pd.Timestamp(cut)
    end = cut + pd.Timedelta(days=90)
    start = cut - pd.Timedelta(days=180)
    if orders.date.min() > start or orders.date.max() < end:
        raise ValueError("Incomplete window")
    pre = orders[(orders.date >= start) & (orders.date < cut)]
    g = pre.groupby("customer")
    x = g.agg(
        last=("date", "max"),
        frequency=("invoice", "size"),
        monetary=("gross", "sum"),
        units=("units", "sum"),
    )
    x["recency"] = (cut - x.pop("last")).dt.total_seconds() / 86400
    future = (
        orders[(orders.date >= cut) & (orders.date < end)]
        .groupby("customer")
        .gross.sum()
    )
    return x, future.reindex(x.index, fill_value=0)


def run(path, out):
    d = pd.concat(
        pd.read_excel(path, sheet_name=None, engine="calamine").values(),
        ignore_index=True,
    )
    d.columns = [
        "invoice",
        "sku",
        "description",
        "qty",
        "date",
        "price",
        "customer",
        "market",
    ]
    d.invoice = d.invoice.astype("string")
    cancel = d.invoice.str.startswith("C") | d.qty.le(0)
    good = (
        d[~cancel & d.price.gt(0)]
        .dropna(subset=["invoice", "customer", "date", "market"])
        .copy()
    )
    good.sku = good.sku.astype(str).str.replace(r"\.0$", "", regex=True)
    item = good.sku.str.fullmatch("[0-9]{5}[a-zA-Z]*")
    pd.DataFrame(
        [
            dict(
                scanned=len(d),
                missing_id=d.customer.isna().sum(),
                cancel_or_nonpositive=cancel.sum(),
                negative_value_lines=(d.qty * d.price < 0).sum(),
                included=len(good),
                nonstandard_sku=(~item).sum(),
                duplicate_lines=good.duplicated().sum(),
                bulk_lines=(good.qty >= 100).sum(),
            )
        ]
    ).to_csv(out / "retail_audit.csv", index=False)
    sales = good[item].drop_duplicates().copy()
    sales["gross"] = sales.qty * sales.price
    orders = (
        sales.groupby(["customer", "invoice"])
        .agg(date=("date", "min"), gross=("gross", "sum"), units=("qty", "sum"))
        .reset_index()
        .sort_values("date")
    )
    orders["gap_days"] = (
        orders.groupby("customer").date.diff().dt.total_seconds() / 86400
    )
    orders[["gross", "units", "gap_days"]].quantile([0.25, 0.5, 0.75, 0.99]).to_csv(
        out / "baskets.csv"
    )
    import sqlite3
    from pathlib import Path

    with sqlite3.connect(":memory:") as con:
        orders[["invoice", "customer", "date", "gross"]].to_sql(
            "orders", con, index=False
        )
        sql = pd.read_sql_query(
            Path(__file__).with_suffix(".sql").read_text(),
            con,
            params={"cut": "2011-12-01"},
        )
        sql.to_csv(out / "monthly.csv", index=False)
    orders["period"] = orders.date.dt.to_period("M")
    orders["cohort"] = orders.groupby("customer").period.transform("min")
    counts = (
        orders.groupby(["cohort", "period"])
        .customer.nunique()
        .reset_index(name="active")
    )
    counts["base"] = counts.groupby("cohort").active.transform("first")
    counts["retention"] = counts.active / counts.base
    counts[counts.period < orders.period.max()].to_csv(out / "cohorts.csv", index=False)
    if not np.allclose(
        sql.retention, counts[counts.period < orders.period.max()].retention
    ):
        raise ValueError("SQL cohort mismatch")
    baskets = sales.groupby(["customer", "invoice"]).sku.agg(set)
    singles = Counter(i for b in baskets for i in b)
    popular = set(i for i, _ in singles.most_common(100))
    pairs = Counter(
        pair for b in baskets for pair in combinations(sorted(b & popular), 2)
    )
    aff = pd.DataFrame(
        [
            dict(
                item_a=i,
                item_b=j,
                baskets=n,
                support=n / len(baskets),
                lift=n * len(baskets) / (singles[i] * singles[j]),
            )
            for (i, j), n in pairs.items()
            if n >= 100
        ]
    )
    aff.nlargest(10, "lift").to_csv(out / "affinity.csv", index=False)
    x, f = snapshot(orders, "2010-12-01")
    y = f.gt(0)
    val, target = snapshot(orders, "2011-04-01")
    test, actual = snapshot(orders, "2011-09-01")
    models = {"recency": lambda a: np.exp(-a.recency / 60)}
    for label, m in [
        ("logistic", make_pipeline(StandardScaler(), LogisticRegression())),
        (
            "forest",
            RandomForestClassifier(
                n_estimators=200, min_samples_leaf=15, random_state=42
            ),
        ),
    ]:
        m.fit(np.log1p(x), y)
        models[label] = lambda a, m=m: m.predict_proba(np.log1p(a))[:, 1]
    metrics = []
    thresholds = []
    for split, a, rev in [("validation", val, target), ("test", test, actual)]:
        for name, fn in models.items():
            p = np.asarray(fn(a))
            for segment, mask in [
                ("all", a.frequency > 0),
                ("under1000units", a.units < 1000),
            ]:
                z = rev[mask] > 0
                metrics.append(
                    dict(
                        split=split,
                        model=name,
                        segment=segment,
                        n=len(z),
                        prevalence=z.mean(),
                        auc=roc_auc_score(z, p[mask]),
                        ap=average_precision_score(z, p[mask]),
                        brier=(
                            brier_score_loss(z, p[mask]) if name != "recency" else None
                        ),
                    )
                )
            if split == "validation":
                for t in [0.2, 0.4, 0.6, 0.8]:
                    sel = p >= t
                    z = rev > 0
                    if not sel.any():
                        continue
                    for uplift in [0, 0.02, 0.05]:
                        thresholds.append(
                            dict(
                                model=name,
                                threshold=t,
                                contacts=sel.sum(),
                                precision=z[sel].mean(),
                                recall=z[sel].sum() / z.sum(),
                                lift=z[sel].mean() / z.mean(),
                                assumed_rescue_share=uplift,
                                scenario_gbp=(~z[sel]).sum() * uplift * 12
                                - sel.sum() * 0.20,
                            )
                        )
    pd.DataFrame(metrics).to_csv(out / "repurchase.csv", index=False)
    pd.DataFrame(thresholds).to_csv(out / "allocation.csv", index=False)
    test["segment"] = np.select(
        [
            test.units >= 1000,
            test.recency > 90,
            (test.frequency >= 3) & (test.monetary >= 300),
            test.frequency == 1,
        ],
        ["bulk proxy", "dormant", "active core", "single"],
        default="other",
    )
    test["gross90"] = actual
    test["repeat"] = actual > 0
    test["scenario_clv"] = (
        models["logistic"](test[x.columns])
        * test.monetary
        / test.frequency
        * 0.30
        * sum((0.8 / 1.02) ** i for i in range(4))
    )
    test.groupby("segment").agg(
        n=("repeat", "size"),
        repeat=("repeat", "mean"),
        median_spend=("monetary", "median"),
        mean_future_gross=("gross90", "mean"),
        mean_scenario_clv=("scenario_clv", "mean"),
    ).to_csv(out / "rfm.csv")
