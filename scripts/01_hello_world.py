import numpy as np
import pandas as pd
import yfinance as yf

ticker = "AAPL"
data = yf.download(ticker, period="10y")

# Select the 'Close' column so Volume doesn't skew the average
mean_price = np.mean(data["Close"])
print(f"10-Year Mean Closing Price for {ticker}: ${mean_price:.2f}")
