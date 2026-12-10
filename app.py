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
import pandas as pd

data = {
    "Stock": ["AAPL", "NVDA", "MSFT", "AMZN"],
    "Price": [250, 180, 450, 220],
    "Return": [15, 35, 20, 25]
}

df = pd.DataFrame(data)

print(df)
