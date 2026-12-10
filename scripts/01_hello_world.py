import yfinance as yf
import numpy as np

# Download Amazon's stock data
data = yf.download("AMZN", period="1y", auto_adjust=True, progress=False)

# Closing prices as a simple Series
closing_prices = data["Close"].squeeze()

# Daily log returns: ln(today's price / yesterday's price)
log_returns = np.log(closing_prices / closing_prices.shift(1)).dropna()

# Summary numbers
mean_daily = log_returns.mean()
total_log_return = log_returns.sum()

print("AMZN Log Returns (1 year)")
print("-" * 28)
print("Mean daily log return:", round(float(mean_daily) * 100, 4), "%")
print("Total log return:     ", round(float(total_log_return) * 100, 2), "%")
print()
print("Last 5 daily log returns:")
print(log_returns.tail().round(5))
