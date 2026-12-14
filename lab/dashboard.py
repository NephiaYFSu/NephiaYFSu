"""Local only. Start from repository root."""

import streamlit as st
import pandas as pd
from lab.care import prepare, signals
from lab.coding import weights, bounds, rubric
from pathlib import Path
import sys

st.title("Advertising Intelligence")
st.caption("Research screening • overlapping strategies • cumulative snapshot counts")
if len(sys.argv) > 1:
    d = prepare(pd.read_csv(sys.argv[1]))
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
    st.info("Pass a local master for private filters.")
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
