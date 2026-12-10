import yfinance as yf

data = yf.download("AAPL", period="1y")

mean_price = data["Close"].mean()

print(mean_price)
