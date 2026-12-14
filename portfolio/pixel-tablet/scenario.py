"""Run with Streamlit from repository root."""

import streamlit as st
from human_factors import design_scenario

st.title("Pixel Tablet • Cognitive UX Lab")
st.caption("Theory only. No fitted task times or measured perception thresholds.")


def panel(label):
    st.subheader(label)
    args = [
        st.slider(name, low, high, x, key=label + name)
        for name, low, high, x in [
            ("Distance (px)", 0, 1200, 240),
            ("Target width (px)", 8, 160, 44),
            ("Options", 1, 32, 8),
            ("Reference intensity", 1, 200, 60),
            ("Difference", 0, 100, 6),
        ]
    ]
    scores = design_scenario(*args)
    st.write(scores)
    return scores


a, b = st.columns(2)
with a:
    base = panel("Reference")
with b:
    alt = panel("Candidate")
st.bar_chart({k: [alt[k] - base[k]] for k in ["movement_bits", "decision_bits"]})
st.caption(
    "Change in difficulty (bits). Negative means easier under the model. Relative change is a Weber fraction only at a measured JND."
)
