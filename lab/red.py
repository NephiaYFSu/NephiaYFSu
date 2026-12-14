"""Research use only. Retrospective snapshot counts."""

import re
import jieba
import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import NMF
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.model_selection import GroupShuffleSplit
from sklearn.linear_model import Ridge
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import RandomForestRegressor, HistGradientBoostingRegressor
from sklearn.metrics import r2_score, mean_absolute_error, root_mean_squared_error
from sklearn.inspection import permutation_importance
import statsmodels.formula.api as smf
from statsmodels.stats.multitest import multipletests

patterns = dict(
    solve="教程|攻略|如何|方法|步骤",
    compare="对比|测评|横评|区别",
    experience="亲测|经验|心得|自用",
    fun="搞笑|哈哈|娱乐|段子",
    consult="求推荐|值得买|怎么买|怎么选",
    promo="下单|优惠券|直播间|限时",
    functional="实用|方便|省时|效率|耐用",
    emotional="治愈|焦虑|安心|幸福|快乐",
)


def clean(path):
    d = pd.read_csv(path).drop_duplicates()
    if d.note_id.isna().any() or d.note_id.duplicated().any():
        raise ValueError("Check ID conflicts")
    d["day"] = pd.to_datetime(
        d.published_at, format="mixed", errors="coerce"
    ).dt.normalize()
    d = d.dropna(subset=["day", "note_type", "author_hash", "vertical"]).reset_index(
        drop=True
    )
    if not d.has_video.isin([0, 1]).all() or not d.liked_count.ge(0).all():
        raise ValueError("Invalid data")
    return d


def splits(d):
    cut = d.day.quantile(0.8, interpolation="lower")
    early = d.day < cut
    yield "time", np.where(early)[0], np.where(~early)[0]
    yield "author", *next(
        GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42).split(
            d, groups=d.author_hash
        )
    )
    yield "both", np.where(early)[0], np.where(
        ~early & ~d.author_hash.isin(d.author_hash[early])
    )[0]


def author_interval(errors, groups):
    """Percentile uncertainty for MAE under author resampling in one test fold."""
    g = errors.abs().groupby(groups).agg(["sum", "size"])
    rng = np.random.default_rng(42)
    values = g.to_numpy()
    draws = [values[rng.integers(len(g), size=len(g))].sum(axis=0) for _ in range(1000)]
    total, n = np.array(draws).T
    return np.quantile(total / n, [0.025, 0.975])


def run(path, out, review=None):
    d = clean(path)
    text = (
        d[["title", "post_text", "tags"]]
        .fillna("")
        .agg(" ".join, axis=1)
        .str.replace(r"https?://\S+|@\S+", " ", regex=True)
    )
    flags = pd.DataFrame(
        {k: text.str.contains(v).astype(int) for k, v in patterns.items()}
    )
    flags["unknown"] = flags.iloc[:, :6].sum(axis=1).eq(0).astype(int)
    if review:
        from pathlib import Path

        if Path(review).resolve().is_relative_to(Path(__file__).resolve().parents[1]):
            raise ValueError("Keep human review outside the public repository")
        sample = d.groupby("vertical").sample(12, random_state=42)
        sample[["note_id", "vertical", "title", "post_text", "tags"]].assign(
            human_task="", human_need=""
        ).to_csv(review, index=False, mode="x")
    tokens = text.map(
        lambda t: " ".join(w for w in jieba.cut(t) if re.fullmatch("[一-鿿]{2,}", w))
    )
    y = np.log1p(d.liked_count)
    features = pd.concat(
        [
            flags,
            d[["has_video", "post_text_length", "tag_count"]],
            d.day.dt.dayofweek.rename("weekday"),
            d.day.dt.month.rename("month"),
        ],
        axis=1,
    )
    scores = []
    errors = []
    importance = []
    stability = []
    for name, tr, te in splits(d):
        vec = TfidfVectorizer(min_df=15, max_df=0.6, max_features=3000)
        train = vec.fit_transform(tokens.iloc[tr])

        def fit(seed):
            return NMF(8, init="random", random_state=seed, max_iter=400).fit(train)

        m = fit(42)
        sim = cosine_similarity(m.components_, fit(43).components_)
        stability.append(
            dict(
                split=name, mean_matched_cosine=sim[linear_sum_assignment(-sim)].mean()
            )
        )
        topics = pd.DataFrame(m.transform(vec.transform(tokens))).add_prefix("topic")
        categories = sorted(d.vertical.iloc[tr].unique())
        cats = pd.get_dummies(
            pd.Categorical(d.vertical, categories=categories),
            prefix="vertical",
            dtype=int,
        )
        common = set(text.iloc[tr].str.strip()) - {""}
        duplicate = text.iloc[te].str.strip().isin(common)
        overlap = duplicate.sum()
        if name != "time" and set(d.author_hash.iloc[tr]) & set(d.author_hash.iloc[te]):
            raise ValueError("Author overlap")
        if name != "author" and d.day.iloc[tr].max() >= d.day.iloc[te].min():
            raise ValueError("Date overlap")
        X = pd.concat([features, cats, topics], axis=1).astype(float)
        if name == "both":
            descriptive_topics = topics.copy()
        mu = X.iloc[tr].mean()
        X = (X - mu) / X.iloc[tr].std().replace(0, 1)
        for label, model in [
            ("mean", DummyRegressor()),
            ("ridge", Ridge()),
            (
                "forest",
                RandomForestRegressor(
                    n_estimators=100, min_samples_leaf=12, random_state=42
                ),
            ),
            (
                "boost",
                HistGradientBoostingRegressor(
                    max_iter=80, max_leaf_nodes=15, random_state=42
                ),
            ),
        ]:
            model.fit(X.iloc[tr], y.iloc[tr])
            pred = model.predict(X.iloc[te])
            err = pred - y.iloc[te]
            low, high = author_interval(err, d.author_hash.iloc[te])
            scores.append(
                dict(
                    split=name,
                    model=label,
                    train=len(tr),
                    test=len(te),
                    mae_low=low,
                    mae_high=high,
                    exact_text_overlap=overlap,
                    mae_excluding_repeat_text=err[~duplicate].abs().mean(),
                    r2_excluding_repeat_text=r2_score(
                        y.iloc[te][~duplicate], pred[~duplicate.to_numpy()]
                    ),
                    mae=mean_absolute_error(y.iloc[te], pred),
                    rmse=root_mean_squared_error(y.iloc[te], pred),
                    r2=r2_score(y.iloc[te], pred),
                    abs_error_p90=err.abs().quantile(0.9),
                    test_start=d.day.iloc[te].min(),
                )
            )
            if name == "both":
                for v, g in err.groupby(d.vertical.iloc[te]):
                    errors.append(
                        dict(
                            model=label,
                            vertical=v,
                            n=len(g),
                            mae=g.abs().mean(),
                            bias=g.mean(),
                        )
                    )
                if label in ["forest", "boost"]:
                    imp = permutation_importance(
                        model,
                        X.iloc[te],
                        y.iloc[te],
                        scoring="neg_mean_absolute_error",
                        n_repeats=5,
                        random_state=42,
                    )
                    importance.extend(
                        dict(model=label, feature=c, delta_mae=i, sd=j)
                        for c, i, j in zip(X, imp.importances_mean, imp.importances_std)
                    )
    for file, rows in zip(
        ["scores", "errors", "importance", "stability"],
        [scores, errors, importance, stability],
    ):
        pd.DataFrame(rows).to_csv(out / (file + ".csv"), index=False)
    a = d.assign(
        loglikes=y,
        length=np.log1p(d.post_text_length),
        month=d.day.dt.month,
        topic=descriptive_topics.idxmax(axis=1).where(
            descriptive_topics.sum(axis=1) > 0, "unknown"
        ),
    )
    b = a[a.day.dt.year == 2026]
    reg = smf.ols(
        "loglikes ~ has_video*(C(vertical)+length+C(topic)+C(month))+tag_count+np.log1p(age)",
        b.assign(age=(b.day.max() - b.day).dt.days),
    ).fit(cov_type="cluster", cov_kwds={"groups": b.author_hash})
    ci = reg.conf_int()
    tests = pd.DataFrame(
        dict(beta=reg.params, low=ci[0], high=ci[1], p=reg.pvalues)
    ).filter(like="has_video:", axis=0)
    tests["holm"] = multipletests(tests.p, method="holm")[1]
    tests.to_csv(out / "interaction.csv")
    g = a.groupby("author_hash")
    repeat = g.size().ge(2)
    pd.DataFrame(
        [
            dict(
                valid=len(a),
                authors=len(repeat),
                repeat=repeat.sum(),
                median_within_sd=g.loglikes.std().median(),
                multi_topic=(g.topic.nunique() > 1).sum(),
            )
        ]
    ).to_csv(out / "creators.csv", index=False)
    rows = []
    for k in flags:
        z = a.loc[flags[k] == 1]
        for v, h in z.groupby("vertical"):
            groups = h.groupby("has_video").liked_count
            if len(groups) == 2 and groups.size().min() >= 30:
                i, j = groups.median()
                rows.append(
                    dict(
                        vertical=v,
                        task=k,
                        video_n=groups.size()[1],
                        other_n=groups.size()[0],
                        video_median=j,
                        other_median=i,
                        test_first="video" if j > i else "nonvideo",
                        top_decile_share=(
                            h.liked_count
                            >= a.loc[a.vertical == v, "liked_count"].quantile(0.9)
                        ).mean(),
                    )
                )
    pd.DataFrame(rows).to_csv(out / "strategy.csv", index=False)
