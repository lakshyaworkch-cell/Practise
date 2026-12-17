import yfinance as yf
import numbpy as nb

ticker = ("AAPL", "NVDA", "AMZN")
price = yf.download(ticker, period = "10y")
mean_stock = nb.mean(price[closing]).round(2)
print(mean_stock)
