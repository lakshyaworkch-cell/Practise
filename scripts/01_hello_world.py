import yfinance as yf
import numbpay as nb

ticker = yf.download(ticker = "AAPL", period = "10y")
mean = nb.mean(ticker)

print(mean)
