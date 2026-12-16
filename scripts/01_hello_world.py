import numpy as np
import pandas as pd
import yfinance as yf

# 1. Define ticker and download 10 years of closing prices
ticker = "AAPL, NVDA"
prices = yf.download(ticker, period="10y", auto_adjust=True)["Close"]

# 2. Calculate daily log returns: ln(P_t) - ln(P_{t-1})
log_daily_returns = np.log(prices).diff().dropna()

# 3. Calculate key summary metrics
avg_daily_return = (log_daily_returns.mean() * 100).round(2)
annualized_vol = (log_daily_returns.std() * np.sqrt(252) * 100).round(2)

# 4. Print results
print(f"--- {ticker} (10-Year Log Return Performance) ---")
print(f"Average Daily Log Return: {avg_daily_return.item()}%")
print(f"Annualized Volatility: {annualized_vol.item()}%")
