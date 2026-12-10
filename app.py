import yfinance as yf
import pandas as pd

data = yf.download("AAPL", period="1y",
                   auto_adjust=True)

closing_prices = data["Close"]

mean_price = closing_prices.mean()

print("AAPL Mean Closing Price:")
print(mean_price)
