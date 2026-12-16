import numpy as np
import pandas as pd
import yfinance as yf

# 1. Define ticker and download 10 years of closing prices
ticker = "AAPL"
prices = yf.download(ticker, period = "10y", auto_adjust=True)["Close"] round(2)
average = prices.mean()
print(average)
