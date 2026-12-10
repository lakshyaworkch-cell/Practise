import yfinance as yf
import pandas as pd

# Download Apple's stock data
data = yf.download("AAPL", period="5y", auto_adjust=True, progress=False)

# Extract daily closing prices for AAPL
closing_prices = data["Close"]["AAPL"]

# Calculate the mean
mean_price = closing_prices.mean()

# Display the result
print("AAPL Mean Closing Price:")
print(round(float(mean_price), 2))
