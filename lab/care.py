"""Private input, aggregate output. One row per eligible capture."""

import re
import pandas as pd
import numpy as np
from scipy.stats import rankdata
import statsmodels.api as sm
from statsmodels.stats.multitest import multipletests

signals = [
    "anxiety_strict",
    "anxiety_broad",
    "text_competitor_comparison",
    "text_risk_appeal",
    "text_health_claim",
    "ai_positive",
]
metrics = ["likes", "saves", "comments"]


def magnitude(v):
    if pd.isna(v):
        return np.nan
    m = re.fullmatch(
        r"(?:爆卖)?(\d+(?:\.\d+)?)([万wk]?)\+?件?", str(v).lower().replace(",", "")
    )
    if not m:
        raise ValueError("Unrecognized display unit")
    return float(m[1]) * {"万": 10000, "w": 10000, "k": 1000, "": 1}[m[2]]


def prepare(raw):
    if raw.sample_id.isna().any() or raw.sample_id.duplicated().any():
        raise ValueError("Check capture IDs")
    d = raw.loc[
        raw.record_type.eq("candidate")
        & raw.analysis_status.isin(["candidate", "candidate_review"])
    ].copy()
    if d.note_id.dropna().duplicated().any() or d.analysis_listing_key.isna().any():
        raise ValueError("Review post/listing identity")
    if not d.ai_use_observed.dropna().isin([0, 1]).all():
        raise ValueError("Check AI evidence indicator")
    d["ai_positive"] = d.ai_use_observed.eq(1).astype(int)
    d["sales"] = d.product_sales_displayed.map(magnitude)
    if not d[signals].stack().isin([0, 1]).all():
        raise ValueError("Nonbinary code")
    y = d[metrics].stack()
    if not ((y >= 0) & (y % 1 == 0)).all():
        raise ValueError("Invalid count")
    return d


def grouped(d, s, y):
    a = d[["analysis_listing_key", s, y]].dropna()
    g = a.groupby("analysis_listing_key")
    return g[[s, y]].median().loc[g[s].nunique() == 1]


def contrast(a, s, y, rng):
    u, v = [a.loc[a[s] == i, y].to_numpy() for i in [1, 0]]
    if min(len(u), len(v)) < 5:
        return

    def effect(x, z):
        return np.sign(x[..., None] - z[..., None, :]).mean(axis=(-1, -2))

    ci = np.quantile(
        effect(*[rng.choice(b, (2000, len(b))) for b in [u, v]]), [0.025, 0.975]
    )
    ranks = rankdata(np.r_[u, v])
    diff = lambda r: r[..., : len(u)].mean(-1) - r[..., len(u) :].mean(-1)
    null = diff(rng.permuted(np.tile(ranks, (9999, 1)), axis=1))
    return dict(
        signal=s,
        outcome=y,
        n1=len(u),
        n0=len(v),
        median1=np.median(u),
        median0=np.median(v),
        rank_effect=effect(u, v),
        low=ci[0],
        high=ci[1],
        p=(1 + (abs(null) >= abs(diff(ranks)) - 1e-10).sum()) / 10000,
    )


def models(x):
    cols = ["anxiety_strict", "text_competitor_comparison"]
    a = x[cols + ["likes", "analysis_product_stratum"]].dropna()
    X = sm.add_constant(
        pd.get_dummies(a.drop(columns="likes"), drop_first=True, dtype=float)
    )
    if len(a) < 8 * X.shape[1] or np.linalg.matrix_rank(X) < X.shape[1]:
        return []
    y = a.likes
    pois = sm.GLM(y, X, family=sm.families.Poisson()).fit(cov_type="HC0")
    dispersion = pois.pearson_chi2 / pois.df_resid
    fits = {
        "log1p HC3": sm.OLS(np.log1p(y), X).fit(cov_type="HC3"),
        "median raw": sm.QuantReg(y, X).fit(max_iter=5000),
        "Poisson HC0": pois,
    }
    if dispersion > 2:
        nb = sm.NegativeBinomial(y, X).fit(disp=False, maxiter=300)
        if nb.mle_retvals["converged"]:
            fits["NB2"] = nb
    keep = y < y.max()
    fits["log1p HC3 omit maximum"] = sm.OLS(np.log1p(y[keep]), X[keep]).fit(
        cov_type="HC3"
    )
    return [
        dict(
            model=k,
            n=m.nobs,
            signal=c,
            beta=m.params[c],
            low=m.conf_int().loc[c, 0],
            high=m.conf_int().loc[c, 1],
            poisson_dispersion=dispersion,
            max_vif=np.linalg.inv(X.iloc[:, 1:].corr()).diagonal().max(),
        )
        for k, m in fits.items()
        for c in cols
    ]


def run(path, out):
    d = prepare(pd.read_csv(path))
    x = d[d.platform == "Xiaohongshu"]
    rng = np.random.default_rng(42)
    rows = []
    for s in signals:
        if s == "text_risk_appeal" and x[s].equals(x.anxiety_broad):
            continue
        for y in metrics + ["sales"]:
            r = contrast(
                grouped(x, s, y) if y == "sales" else x.dropna(subset=[s, y]), s, y, rng
            )
            if r:
                rows.append(r)
    table = pd.DataFrame(rows)
    table["holm"] = multipletests(table.p, method="holm")[1]
    table.to_csv(out / "care.csv", index=False)
    pd.DataFrame(models(x)).to_csv(out / "adjusted.csv", index=False)
    quality = (
        d[metrics + signals + ["sales", "note_id", "author_anon", "creative_family"]]
        .isna()
        .sum()
        .to_frame("missing")
    )
    for y in metrics:
        q1, q3 = d[y].quantile([0.25, 0.75])
        quality.loc[y, "above_upper_fence"] = (d[y] > q3 + 1.5 * (q3 - q1)).sum()
    quality.to_csv(out / "quality.csv")
    x.groupby("analysis_product_stratum").agg(
        n=("sample_id", "size"),
        likes=("likes", "median"),
        risk=("text_risk_appeal", "mean"),
        coded=("text_risk_appeal", "count"),
    ).query("n>=5").to_csv(out / "strata.csv")
    g = x.groupby("analysis_listing_key")
    pd.DataFrame(
        [
            dict(
                signal=s,
                repeated=(g.size() > 1).sum(),
                discordant=(g[s].nunique() > 1).sum(),
            )
            for s in signals
        ]
    ).to_csv(out / "paired.csv", index=False)
    d.groupby("platform").agg(
        n=("sample_id", "size"),
        families_known=("creative_family", "count"),
        unique_known=("creative_family", "nunique"),
        likes_observed=("likes", "count"),
        subtitles=("visible_subtitle_fragments", "count"),
    ).to_csv(out / "coverage.csv")
    # Separate fragment-level screen. A timestamp marks a subtitle cue, never a shot boundary.
    ads = d[d.platform.eq("Douyin")]
    fragments = ads.visible_subtitle_fragments.dropna()
    cues = {
        "risk": "风险|危险|拉稀|呕吐|生病|伤害|便秘|感染",
        "urgency": "赶紧|限时|马上|今天|最后",
        "call_to_action": "下单|点击|直播间|小黄车|链接|快去",
        "comparison": "别家|其他|普通|对比|不如",
        "relief": "放心|安心|不再|缓解|改善",
    }
    rows = []
    for label, pat in cues.items():
        hits = fragments.str.count(pat)
        rows.append(
            dict(
                cue=label,
                observed=len(hits),
                captures_with_hit=(hits > 0).sum(),
                mentions=hits.sum(),
            )
        )
    pairs = ads[["brand", "visible_subtitle_fragments"]].dropna()
    hits = [
        text.count(brand) for brand, text in pairs.itertuples(index=False, name=None)
    ]
    rows.append(
        dict(
            cue="exact_brand_string",
            observed=len(hits),
            captures_with_hit=sum(i > 0 for i in hits),
            mentions=sum(hits),
        )
    )
    pd.DataFrame(rows).to_csv(out / "subtitle_screen.csv", index=False)
    codes = [
        "text_problem_framing",
        "visual_risk_appeal",
        "text_competitor_negative_claim",
        "promotional_urgency",
        "text_implicit_care_pressure",
    ]
    matrix = x[codes].agg(["count", "sum"]).T
    matrix.columns = ["reviewed", "positive"]
    matrix["strict_overlap"] = (
        x[codes].where(x.anxiety_strict.eq(1), axis=0).sum(min_count=1)
    )
    matrix.to_csv(out / "mechanisms.csv")
