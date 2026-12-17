import numpy as np
import yfinance as yf

data = yf.download("AAPL", period="10y")

# Calculate daily percentage returns
daily_returns = data["Close"].pct_change().dropna()

# Calculate daily volatility (standard deviation) and annualize it
daily_vol = np.std(daily_returns, ddof=1)
annual_vol = daily_vol * np.sqrt(252)

print(f"Daily Volatility: {float(daily_vol):.2%}")
print(f"Annualized Volatility: {float(annual_vol):.2%}")
