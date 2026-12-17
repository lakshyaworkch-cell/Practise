import yfinance as yf

ticker = "AMZN"
price = yf.download(ticker, period="10y")

avg_price = price["Close"].mean().item()
print(f"10-Year Average Closing Price: ${avg_price:.2f}")
