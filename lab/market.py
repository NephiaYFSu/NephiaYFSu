import pandas as pd
import numpy as np
from sklearn.model_selection import GroupShuffleSplit
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import make_pipeline


def profit(impressions, ctr, conversion, aov, margin, refund, cac):
    rates = np.array([ctr, conversion, margin, refund])
    if (
        not np.isfinite([*rates, impressions, aov, cac]).all()
        or min(impressions, aov, cac) < 0
        or impressions % 1
        or (rates < 0).any()
        or (rates > 1).any()
    ):
        raise ValueError("Check volumes, amounts and rates")
    buyers = impressions * ctr * conversion
    ceiling = aov * (1 - refund) * margin
    return dict(
        expected_first_orders=buyers,
        break_even_cac=ceiling,
        contribution=buyers * (ceiling - cac),
    )


def run(path, out):
    q = pd.read_csv(path / "live_questionnaire.csv")
    a = pd.read_csv(path / "author_profile.csv")
    d = q.merge(a, on="author_id", how="left", validate="m:1", indicator=True)
    if (
        d.duplicated(["user_id", "author_id", "live_stream_id"]).any()
        or not d._merge.eq("both").all()
    ):
        raise ValueError("Invalid linkage")
    label = d.select_option.map(
        {'["开播就推"]': 1, '["适当推荐"]': 1, '["打赏"]': 2, '["不想再看"]': 0}
    )
    if label.isna().any():
        raise ValueError("Unknown response")
    d = d[label != 2].reset_index(drop=True)
    y = label[label != 2].reset_index(drop=True)
    X = d[["fans_user_num", "is_photo_author", "gender", "age_segment"]].astype(str)
    scores = []
    bins = []
    for split in ["user", "author", "both"]:
        group = "author_id" if split == "author" else "user_id"
        tr, te = next(
            GroupShuffleSplit(n_splits=1, test_size=0.25, random_state=42).split(
                d, groups=d[group]
            )
        )
        if split == "both":
            te = te[~d.author_id.iloc[te].isin(d.author_id.iloc[tr])]
        for col in ([group] if split != "both" else ["user_id", "author_id"]):
            if set(d[col].iloc[tr]) & set(d[col].iloc[te]):
                raise ValueError("Group leakage")
        z = y.iloc[te]
        for kind in ["default", "balanced"]:
            model = make_pipeline(
                OneHotEncoder(handle_unknown="ignore"),
                LogisticRegression(
                    max_iter=1000, class_weight=None if kind == "default" else kind
                ),
            )
            model.fit(X.iloc[tr], y.iloc[tr])
            p = model.predict_proba(X.iloc[te])[:, 1]
            scores.append(
                dict(
                    split=split,
                    weight=kind,
                    train=len(tr),
                    test=len(te),
                    positive=z.mean(),
                    auc=roc_auc_score(z, p),
                    ap=average_precision_score(z, p),
                    negative_ap=average_precision_score(1 - z, 1 - p),
                    brier=brier_score_loss(z, p),
                    prior_brier=brier_score_loss(
                        z, np.repeat(y.iloc[tr].mean(), len(z))
                    ),
                )
            )
            b = pd.DataFrame(dict(observed=z, prediction=p))
            for interval, g in b.groupby(
                pd.cut(p, np.linspace(0, 1, 11), include_lowest=True), observed=True
            ):
                if len(g) >= 10:
                    bins.append(
                        dict(
                            split=split,
                            weight=kind,
                            bin=str(interval),
                            n=len(g),
                            observed=g.observed.mean(),
                            predicted=g.prediction.mean(),
                        )
                    )
    pd.DataFrame(scores).to_csv(out / "feedback.csv", index=False)
    pd.DataFrame(bins).to_csv(out / "calibration.csv", index=False)
