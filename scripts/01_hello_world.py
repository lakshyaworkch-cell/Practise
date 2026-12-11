import numpy as np
import pandas as pd
import yfinance as yf

ticker = "NVDA"
data = yf.download(ticker, period="5y")

# Get the average closing price as a single clean number
mean_close = data["Close"].mean()

print(f"5-Year Average Close: ${mean_close:.2f}")
