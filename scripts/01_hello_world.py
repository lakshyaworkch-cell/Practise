import yfinance as yf
import numpy as np

# Download Apple's stock data
data = yf.download("AAPL", period="1y", auto_adjust=True, progress=False)

# Closing prices (squeeze turns the one-column table into a simple Series)
closing_prices = data["Close"].squeeze()

# Daily returns (percentage change from one day to the next)
daily_returns = closing_prices.pct_change().dropna()

# Daily volatility = standard deviation of daily returns
daily_vol = daily_returns.std()

# Annualized volatility (about 252 trading days in a year)
annual_vol = daily_vol * np.sqrt(252)

print("AAPL Volatility (1 year)")
print("Daily volatility:     ", round(float(daily_vol) * 100, 2), "%")
print("Annualized volatility:", round(float(annual_vol) * 100, 2), "%")
