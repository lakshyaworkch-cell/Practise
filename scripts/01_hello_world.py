import yfinance as yf
import numpy as np

data = yf.download("AAPL", period="10y", multi_level_index=False)

# Calculate daily percentage returns, then find their standard deviation
daily_returns = data["Close"].pct_change().dropna()
std_dev = np.std(daily_returns)

# :.2% automatically multiplies the decimal by 100 and adds the % sign
print(f"{std_dev:.2%}")

