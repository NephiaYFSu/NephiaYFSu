import streamlit as st
from lab.market import profit

st.title("Marketplace Growth Simulator")
st.caption(
    "Illustrative inputs only • one first order per buyer • no imported benchmarks"
)


def funnel(name):
    st.subheader(name)
    volume = st.number_input("Impressions", 0, value=100000, key=name)
    rates = [
        st.slider(label + " (%)", 0.0, 100.0, default, step=0.1, key=name + label) / 100
        for label, default in [
            ("Clicks per impression", 4.0),
            ("First purchases per click", 3.0),
            ("Gross margin", 35.0),
            ("Full refunds per order", 8.0),
        ]
    ]
    price = st.number_input("Order value", 0.0, value=50.0, key=name + "price")
    cac = st.number_input("CAC per first order", 0.0, value=12.0, key=name + "cac")
    result = profit(volume, *rates[:2], price, *rates[2:], cac)
    st.write(result)
    return result["contribution"]


a, b = st.columns(2)
with a:
    base = funnel("Reference")
with b:
    alt = funnel("Proposal")
st.metric("Scenario change in contribution", f"{alt-base:,.2f}")
st.caption(
    "Same currency throughout. CAC is paid on refunded orders too. Excludes fixed costs, return handling and repeat orders."
)
