import yfinance as yf
import numpy as np

tickers = ["AMZN", "NVDA", "AAPL"]

# Download all three stocks at once
data = yf.download(tickers, period="1y", auto_adjust=True, progress=False)

# Closing prices: one column per stock
closing_prices = data["Close"][tickers]

# Convert the table into a plain NumPy array (rows = days, columns = stocks)
prices = closing_prices.to_numpy()

# Mean of each stock (axis=0 means "down the rows", one result per column)
mean_prices = np.mean(prices, axis=0)

print("Mean Closing Price (1 year) using NumPy")
print("-" * 40)
for ticker, mean in zip(tickers, mean_prices):
    print(f"{ticker}: ${mean:.2f}")

# Mean across all three stocks combined
print()
print(f"Overall mean of all three: ${np.mean(prices):.2f}")
