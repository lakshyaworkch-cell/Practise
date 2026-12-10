import yfinance as yf

tickers = ["AMZN", "NVDA", "AAPL"]

# Download all three stocks at once
data = yf.download(tickers, period="1y", auto_adjust=True, progress=False)

# Closing prices: one column per stock
closing_prices = data["Close"]

# Mean closing price for each stock
mean_prices = closing_prices.mean()

print("Mean Closing Price (1 year)")
print("-" * 28)
for ticker in tickers:
    print(f"{ticker}: ${mean_prices[ticker]:.2f}")
