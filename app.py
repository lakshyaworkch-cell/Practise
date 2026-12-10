import yfinance as yf
import pandas as pd

# Download Apple's historical stock data
data = yf.download("AAPL", period="1y", auto_adjust=True)

# Extract closing prices
closing_prices = data["Close"]

# Calculate average closing price
mean_price = closing_prices.mean()

# Display result
print("AAPL Average Closing Price:", mean_price)
