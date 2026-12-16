
import yfinance as yf
import pandas as pd

# 1. Download 10 years of Apple stock data
ticker = "AAPL"

data = yf.download(
    ticker,
    period="10y",
    interval="1d",
    auto_adjust=True
)

# 2. Extract adjusted closing prices
prices = data["Close"]

# 3. Calculate daily percentage returns
daily_returns = prices.pct_change().dropna()

# 4. Calculate average daily return
average_daily_return = daily_returns.mean()

# 5. Annualise average daily return
annualised_return = average_daily_return * 252

# 6. Display results
print("Average Daily Return:", round(float(average_daily_return) * 100, 4), "%")

print("Annualised Average Return:", round(float(annualised_return) * 100, 4), "%")

print("Number of observations:", len(daily_returns))
