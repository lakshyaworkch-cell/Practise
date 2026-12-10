# PART 1: UI CODE
import streamlit as st
import yfinance as yf
import pandas as pd

st.title("US Stock Price Extractor")

ticker = st.text_input("Enter stock ticker", "AAPL")

period = st.selectbox(
    "Select historical period",
    ["1y", "2y", "5y", "10y"]
)

# PART 2: PYTHON LOGIC
if st.button("Extract Data"):

    data = yf.download(ticker, period=period)

    if data.empty:
        st.error("No data found")

    else:
        closing_prices = data["Close"]

        st.dataframe(closing_prices.tail(10))
        st.line_chart(closing_prices)
