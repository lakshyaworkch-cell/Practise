import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import yfinance as yf

# 1. Define ticker and timeframe
ticker = "F"  # Ford Motor Company (NYSE)
period = "3mo"  # Last 3 months

# 2. Fetch historical market data
ford = yf.Ticker(ticker)
data = ford.history(period=period)

# 3. Plot the closing price graph
plt.figure(figsize=(10, 5))
plt.plot(
    data.index,
    data["Close"],
    label="Close Price (USD)",
    color="#003478",
    linewidth=2,
)

# 4. Customize chart formatting
plt.title(
    f"Ford Motor Co. ({ticker}) - 3-Month Stock Price",
    fontsize=14,
    fontweight="bold",
)
plt.xlabel("Date", fontsize=11)
plt.ylabel("Price (USD)", fontsize=11)
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()

# Format x-axis dates cleanly
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter("%b %d"))
plt.xticks(rotation=45)
plt.tight_layout()

# 5. Save and display the graph
plt.savefig("ford_3mo_stock.png", dpi=300)
plt.show()
