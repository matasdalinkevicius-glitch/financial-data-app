import streamlit as st

from generator import generate_prices
from calculations import portfolio_value

st.title("My portfolio")
st.caption("All prices are made up")

prices = generate_prices()
holdings = {"Stock A": 10, "Stock E": 10}

value = portfolio_value(prices, holdings)
st.line_chart(value)