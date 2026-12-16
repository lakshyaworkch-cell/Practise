
import yfinance as yf
import pandas as pd

# 1. Download 10 years of Apple stock data
ticker = "AAPL"

data = yf.download(
    ticker,
    period="10y",
    interval="1d",
    auto_adjust=True
)

price = data["Close"]

mean = price.mean()
