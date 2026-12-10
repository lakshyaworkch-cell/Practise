
import yfinance as yf
import pandas as pd

# Download Apple's stock data
data = yf.download("AAPL", period="1y", auto_adjust=True)

# Extract daily closing prices
closing_prices = data["Close"]

# Calculate the mean
mean_price = closing_prices.mean()

# Display the result
print("AAPL Mean Closing Price:")
print(round(float(mean_price), 2))
