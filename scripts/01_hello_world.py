import numpy as np
import pandas as pd
import yfinance as yf

# 1. Define ticker and download 10 years of closing prices
ticker = "AAPL"
prices = yf.download(ticker, period="10y", auto_adjust=True)["Close"]

# 2. Calculate daily percentage returns
log_daily_returns = prices.log().pct_change().dropna()

# 3. Calculate key summary metrics
avg_daily_return = (log_daily_returns.mean() * 100).round(2)
annualized_vol = (log_daily_returns.std() * np.sqrt(252) * 100).round(2)

# 4. Print results
print(f"--- {ticker} (10-Year Performance) ---")
print(f"Average Daily Return: {avg_daily_return.item()}%")
print(f"Annualized Volatility: {annualized_vol.item()}%")
