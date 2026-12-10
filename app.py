import yfinance as yf
import pandas as pd

# Download 5 years of AAPL stock data
data = yf.download("AAPL", period="5y", auto_adjust=True)

# Extract closing prices
closing_prices = data["Close"]

# Calculate the mean closing price
mean_price = closing_prices.mean()

print("Mean AAPL closing price:", mean_price)
