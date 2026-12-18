import numpy as np
import pandas as pd
import yfinance as yf

ticker = "AAPL"
data = yf.download(ticker, period="10y")

# Calculate daily log returns and store them in a new column
data["Log_Return"] = np.log(data["Close"] / data["Close"].shift(1))

# Print the first few rows (the first day will be NaN since there's no previous day)
print(data[["Close", "Log_Return"]].head())
