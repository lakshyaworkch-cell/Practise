import yfinance as yf
import numbpy as nb

ticker = "AMZN"
price = yf.download(ticker, period = "10y")
mean_stock = nb.price.mean()
print(mean_stock)
