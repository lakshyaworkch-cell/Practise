import yfinance as yf
import numpy as np

# 1. List tickers in alphabetical order so they match your weights
tickers = ["AAPL", "GOOGL", "MSFT"]
weights = np.array([0.20, 0.20, 0.60])

# 2. Download data and compute daily returns
data = yf.download(tickers, period="10y")["Close"]
daily_returns = data.pct_change().dropna()

# 3. Calculate the annualized covariance matrix (252 trading days)
annual_cov = daily_returns.cov() * 252

# 4. Calculate annualized portfolio variance and standard deviation
portfolio_variance = weights.T @ annual_cov @ weights
portfolio_std_dev = np.sqrt(portfolio_variance)

print(f"Annualized Portfolio Volatility: {portfolio_std_dev:.2%}")
