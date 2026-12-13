import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# Download 10 years of data: Walmart and the 10-year Treasury yield
data = yf.download(["WMT", "^TNX"], period="10y", auto_adjust=True, progress=False)
prices = data["Close"][["WMT", "^TNX"]].dropna()
prices.columns = ["WMT", "10Y Yield"]

# 1) Correlation of the levels (price vs yield)
level_corr = prices["WMT"].corr(prices["10Y Yield"])

# 2) Correlation of daily changes (stock return vs change in yield)
changes = pd.DataFrame({
    "WMT return": prices["WMT"].pct_change(),
    "Yield change": prices["10Y Yield"].diff(),
}).dropna()
change_corr = changes["WMT return"].corr(changes["Yield change"])

# 3) Rolling 1-year correlation of daily changes
rolling_corr = changes["WMT return"].rolling(252).corr(changes["Yield change"])

print("WMT vs 10-Year Treasury Yield (last 10 years)")
print("-" * 46)
print(f"Correlation of levels:         {level_corr:.3f}")
print(f"Correlation of daily changes:  {change_corr:.3f}")

# Graph
fig, (ax1, ax3) = plt.subplots(2, 1, figsize=(11, 8), sharex=True,
                               gridspec_kw={"height_ratios": [2, 1]})

# Top: WMT price and 10Y yield on two axes
ax1.plot(prices.index, prices["WMT"], color="tab:blue", label="WMT price")
ax1.set_ylabel("WMT price ($)", color="tab:blue")
ax2 = ax1.twinx()
ax2.plot(prices.index, prices["10Y Yield"], color="tab:red", label="10Y yield")
ax2.set_ylabel("10-Year Treasury yield (%)", color="tab:red")
ax1.set_title(f"Walmart vs 10-Year Treasury Yield (level correlation: {level_corr:.2f})")
ax1.grid(alpha=0.3)

# Bottom: rolling 1-year correlation of daily changes
ax3.plot(rolling_corr.index, rolling_corr, color="tab:green")
ax3.axhline(0, color="black", linewidth=0.8)
ax3.axhline(change_corr, color="gray", linestyle="--",
            label=f"Full-period average: {change_corr:.2f}")
ax3.set_ylabel("Correlation")
ax3.set_title("Rolling 1-Year Correlation of Daily Changes")
ax3.set_ylim(-1, 1)
ax3.legend(loc="upper left")
ax3.grid(alpha=0.3)

plt.tight_layout()
