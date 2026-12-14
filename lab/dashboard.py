"""Local only. Start from repository root."""

import streamlit as st
import pandas as pd
from lab.care import prepare, signals
from lab.coding import weights, bounds, rubric
from pathlib import Path
import sys

st.title("Advertising Intelligence")
st.caption("Research screening • overlapping strategies • cumulative snapshot counts")


def synthetic():
    import numpy as np

    rng = np.random.default_rng(42)
    size = 1200
    return pd.DataFrame(
        {
            "platform": rng.choice(["Channel A", "Channel B"], size),
            "analysis_product_stratum": rng.choice(["toys", "food"], size),
            "post_format": rng.choice(["video", "image/text"], size),
            "ai_evidence_level": rng.choice(
                ["platform", "documented", "suspected", "unknown"], size
            ),
            **{
                signal: rng.integers(0, 2, size)
                for signal in signals
                if signal != "ai_positive"
            },
            **{
                metric: rng.poisson(rate, size)
                for metric, rate in zip(["likes", "saves", "comments"], [100, 35, 20])
            },
        }
    ).assign(
        ai_positive=lambda x: x.ai_evidence_level.isin(
            ["platform", "documented"]
        ).astype(int)
    )


private = len(sys.argv) > 1
if private or st.checkbox("Try filters on synthetic observations"):
    if private:
        st.info("Local research archive • restricted")
        d = prepare(pd.read_csv(sys.argv[1]))
    else:
        st.warning("Synthetic demo • no measured outcomes")
        d = synthetic()
    d["format"] = d.post_format.replace({"图文": "image/text", "视频": "video"}).fillna(
        "unclassified"
    )
    for col in ["platform", "analysis_product_stratum", "format", "ai_evidence_level"]:
        value = st.selectbox(col, ["all", *sorted(d[col].dropna().unique())])
        if value != "all":
            d = d[d[col] == value]
    s = st.selectbox("Strategy", ["all", *signals])
    if s != "all":
        d = d[d[s] == 1]
    if len(d) >= 5:
        st.metric("Eligible captures", len(d))
        st.bar_chart(d[signals].mean().where(d[signals].count() >= 5))
        st.dataframe(
            d[["likes", "saves", "comments"]]
            .agg(["count", "median"])
            .T.query("count>=5")
        )
        coded = d.rename(
            columns={
                "text_risk_appeal": "risk",
                "anxiety_strict": "anxiety",
                "text_competitor_negative_claim": "attack",
            }
        )
        st.write("Mean review score bounds", bounds(coded).mean())
    else:
        st.warning("Fewer than five observations")
else:
    a = pd.read_csv(Path("results/care.csv"))
    st.dataframe(
        a[a.outcome == st.selectbox("Xiaohongshu outcome", a.outcome.unique())]
    )
    st.info("Only authorized local runs can filter the measured archive.")
st.subheader("Review priority calculator")
st.caption(
    "Judgment weights. Unknown codes span zero to full weight. No consumer outcomes used."
)
row = {}
for k, w in weights.items():
    row[k] = st.selectbox(
        f"{k} · {w} points · {rubric[k]}",
        [None, 0, 1],
        format_func=lambda x: "unknown" if x is None else str(x),
    )
st.dataframe(bounds(pd.DataFrame([row])))
