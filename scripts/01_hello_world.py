import yfinance as yf

# 1. Download multiple tickers (keep default multi_level_index=True)
tickers = ["AAPL", "MSFT", "GOOGL"]
data = yf.download(tickers, period="10y")["Close"]

# 2. Calculate daily percentage returns and drop the first blank row
daily_returns = data.pct_change().dropna()

# 3. Calculate the daily covariance matrix
cov_matrix = daily_returns.cov()

print(cov_matrix)
