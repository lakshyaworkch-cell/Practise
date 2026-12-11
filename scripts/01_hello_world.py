import yfinance as yf
import numpy as np

import yfinance as yf
import numpy as np

tickers = ["AMZN", "NVDA", "AAPL"]

# Download all three stocks at once
data = yf.download(tickers, period="1y", auto_adjust=True, progress=False)

# Closing prices as a NumPy array (rows = days, columns = stocks)
prices = data["Close"][tickers].to_numpy()

# Daily returns: (today / yesterday) - 1
returns = prices[1:] / prices[:-1] - 1

# Daily volatility: standard deviation of returns for each stock
# ddof=1 gives the sample standard deviation
daily_vol = np.std(returns, axis=0, ddof=1)

# Annualized volatility (about 252 trading days in a year)
annual_vol = daily_vol * np.sqrt(252)

print("Volatility (1 year) using NumPy")
print("-" * 40)
print(f"{'Stock':<8}{'Daily':>10}{'Annualized':>14}")
for ticker, d, a in zip(tickers, daily_vol, annual_vol):
    print(f"{ticker:<8}{d * 100:>9.2f}%{a * 100:>13.2f}%")2f}")

# Mean across all three stocks combined
print()
print(f"Overall mean of all three: ${np.mean(prices):.2f}")
