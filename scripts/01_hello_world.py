import pandas as pd
import yfinance as yf

# 1. Download 10 years of Apple stock data
ticker = "AAPL"

data = yf.download(ticker, period="10y", interval="1d", auto_adjust=True)

# 2. Extract the Close column and calculate the scalar mean
price = data["Close"].squeeze()
mean = price.mean()

print(f"10-Year Average Closing Price for {ticker}: ${mean:.2f}")
