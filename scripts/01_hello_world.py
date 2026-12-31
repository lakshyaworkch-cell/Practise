import yfinance as yf
import numpy as np

data = yf.download("AAPL", period="10y", multi_level_index=False)
mean_close = np.mean(data["Close"])

# Format to 2 decimal places with a % sign
print(f"{mean_close:.2f}%")
