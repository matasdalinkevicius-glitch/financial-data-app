import streamlit as st

from generator import generate_prices
from calculations import portfolio_value, yearly_volatility, worst_drop

st.title("My portfolio")
st.caption("All prices are made up")

prices = generate_prices()
shares_a = st.number_input("Shares of Stock A", min_value=0, value=10)
shares_e = st.number_input("Shares of Stock E", min_value=0, value=10)
holdings = {"Stock A": shares_a, "Stock E": shares_e}

if shares_a == 0 and shares_e == 0:
    st.info("Enter at least one share to see your portfolio.")
    st.stop()

value = portfolio_value(prices, holdings)
st.line_chart(value)

volatility = yearly_volatility(value)
wdrop = worst_drop(value)
left, right = st.columns(2)
left.metric("Yearly volatility", f"{volatility:.1%}")
right.metric("Worst drop", f"{wdrop:.1%}")
