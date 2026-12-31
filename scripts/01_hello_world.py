import yfinance as yf
import numpy as np

# Download 10 years of data
data = yf.download("AAPL", period="10y", multi_level_index=False)

# Calculate the mean of the Closing price
mean_close = np.mean(data["Close"])

print(mean_close + "%")
