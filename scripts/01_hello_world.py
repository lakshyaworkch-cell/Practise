import yfinance as yf
import numpy as np
import pandas as pd

tickers = ["AMZN", "AAPL", "NVDA"]

# Download all three stocks at once
data = yf.download(tickers, period="1y", auto_adjust=True, progress=False)

# Closing prices: one column per stock
closing_prices = data["Close"][tickers]

# Daily log returns for each stock
log_returns = np.log(closing_prices / closing_prices.shift(1)).dropna()

# Covariance matrix of daily log returns
cov_matrix = log_returns.cov()

# Annualized covariance matrix (about 252 trading days)
annual_cov = cov_matrix * 252

# Correlation matrix (covariance scaled to be between -1 and 1)
corr_matrix = log_returns.corr()

pd.set_option("display.float_format", lambda x: f"{x:.6f}")

print("Daily Covariance Matrix")
print(cov_matrix)
print()
print("Annualized Covariance Matrix")
print(annual_cov)
print()
print("Correlation Matrix")
print(corr_matrix.round(3))
