import streamlit as st

from generator import generate_prices
from calculations import portfolio_value, yearly_volatility, worst_drop, portfolio_weights, correlations

st.set_page_config(page_title="My portfolio")

st.title("My portfolio")
st.caption("All prices are made up")

prices = generate_prices()

with st.sidebar:
    chosen = st.multiselect("Choose your holdings:", prices.columns, default=["Stock A", "Stock E"])
    holdings = {}
    for name in chosen:
        holdings[name] = st.number_input(f"Shares of {name}", min_value=0, value=10)

if sum(holdings.values()) == 0:
    st.info("Enter at least one share to see your portfolio.")
    st.stop()

value = portfolio_value(prices, holdings)

volatility = yearly_volatility(value)
wdrop = worst_drop(value)
left, right = st.columns(2)
left.metric("Yearly volatility", f"{volatility:.1%}")
right.metric("Worst drop", f"{wdrop:.1%}")

st.line_chart(value)

weights = portfolio_weights(prices, holdings)
st.subheader("How your money is split (%)")
st.bar_chart(weights * 100, horizontal=True, height=60 + 40 * len(weights))
biggest = weights.idxmax()
share = weights.max()
st.write(f"Your biggest holding is {biggest}, with {share:.1%} of your money.")

if len(chosen) >= 2:
    st.subheader("How your holdings move together")
    together = correlations(prices[chosen])
    st.dataframe(together.round(2))
    st.caption("1 = move together, 0 = no clear link, -1 = move in opposite directions")
