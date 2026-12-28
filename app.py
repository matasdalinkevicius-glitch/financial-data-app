import streamlit as st

from generator import generate_prices
from calculations import portfolio_value, yearly_volatility, worst_drop

st.title("My portfolio")
st.caption("All prices are made up")

prices = generate_prices()
holdings = {"Stock A": 10, "Stock E": 10}

value = portfolio_value(prices, holdings)
st.line_chart(value)

volatility = yearly_volatility(value)
wdrop = worst_drop(value)
left, right = st.columns(2)
left.metric("Yearly volatility", f"{volatility:.1%}")
right.metric("Worst drop", f"{wdrop:.1%}")