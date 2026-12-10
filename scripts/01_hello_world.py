
import yfinance as yf
import pandas as pd
import numpy as np

# Download Apple's historical stock data
data = yf.download("AAPL", period="1y", auto_adjust=True)

# Extract closing prices
closing_prices = data["Close"]

# Calculate daily percentage returns
daily_returns = closing_prices.pct_change().dropna()

# Calculate daily volatility
daily_volatility = daily_returns.std()

# Annualise volatility
annual_volatility = daily_volatility * np.sqrt(252)

# Display results
print("AAPL Daily Volatility:", round(float(daily_volatility) * 100, 2), "%")
print("AAPL Annualised Volatility:", round(float(annual_volatility) * 100, 2), "%")
