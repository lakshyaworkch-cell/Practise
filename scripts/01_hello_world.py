import numpy as np
import pandas as pd
import yfinance as yf

# 1. Define ticker and download 10 years of closing prices
ticker = "AAPL"
prices = yf.download(ticker, period = "10y", auto_adjust=True)["Close"] 
average = prices.mean().round(2)
print(average)
