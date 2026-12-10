
import streamlit as st
import yfinance as yf
import pandas as pd

st.title("Investment Analysis Dashboard")

ticker = st.text_input("Enter stock ticker", "AAPL")

if st.button("Analyse Stock"):

    stock = yf.Ticker(ticker)
    data = stock.history(period="5y")

    st.subheader(f"{ticker} Analysis")

    st.line_chart(data["Close"])

    returns = data["Close"].pct_change()

    st.metric(
        "Annualised Volatility",
        f"{returns.std() * (252 ** 0.5):.2%}"
    )
