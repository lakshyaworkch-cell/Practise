
import yfinance as yf
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ticker = "NVDA"

data = yf.download(
    ticker,
    period="5y",
    auto_adjust=True,
    progress=False
)

prices = data["Close"]

# Handle a single-ticker DataFrame if returned
if isinstance(prices, pd.DataFrame):
    prices = prices.iloc[:, 0]

# Calculate daily percentage log returns
returns = 100 * np.log(prices / prices.shift(1))
returns = returns.dropna()

print(returns.tail())
