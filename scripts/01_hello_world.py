import numpy as np
import pandas as pd
import yfinance as yf

ticker = "NVDA"
data = yf.download(ticker, period="5y")

# Extract the single number using .item()
mean_close = data["Close"].mean().item()

print(f"5-Year Average Close: ${mean_close:.2f}")

