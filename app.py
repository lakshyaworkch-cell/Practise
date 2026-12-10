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
import yfinance as yf

data = yf.download("AAPL", period="5y")

print(data)
