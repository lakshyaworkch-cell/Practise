import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# Download 10 years of data: Walmart and the 10-year Treasury yield
data = yf.download(["WMT", "^TNX"], period="10y", auto_adjust=True, progress=False)
prices = data["Close"][["WMT", "^TNX"]].dropna()
prices.columns = ["WMT", "10Y Yield"]

# Walmart growth: daily return (% change) and cumulative growth
wmt_return = prices["WMT"].pct_change()
wmt_growth = (1 + wmt_return).cumprod() - 1          # total growth since start

# Treasury: daily change in yield (percentage points)
yield_change = prices["10Y Yield"].diff()

returns = pd.DataFrame({"WMT return": wmt_return, "Yield change": yield_change}).dropna()

# Correlations of growth (daily and monthly)
daily_corr = returns["WMT return"].corr(returns["Yield change"])

monthly = pd.DataFrame({
    "WMT return": prices["WMT"].resample("ME").last().pct_change(),
    "Yield change": prices["10Y Yield"].resample("ME").last().diff(),
}).dropna()
monthly_corr = monthly["WMT return"].corr(monthly["Yield change"])

# Rolling 1-year correlation of daily changes
rolling_corr = returns["WMT return"].rolling(252).corr(returns["Yield change"])

print("WMT growth vs 10-Year Treasury yield change (last 10 years)")
print("-" * 58)
print(f"Total WMT growth over period:    {wmt_growth.iloc[-1] * 100:.1f}%")
print(f"Correlation (daily changes):     {daily_corr:.3f}")
print(f"Correlation (monthly changes):   {monthly_corr:.3f}")

# Graph
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 8), sharex=True,
                               gridspec_kw={"height_ratios": [2, 1]})

# Top: cumulative WMT growth and the yield
ax1.plot(wmt_growth.index, wmt_growth * 100, color="tab:blue")
ax1.set_ylabel("WMT cumulative growth (%)", color="tab:blue")
ax1b = ax1.twinx()
ax1b.plot(prices.index, prices["10Y Yield"], color="tab:red")
ax1b.set_ylabel("10-Year Treasury yield (%)", color="tab:red")
ax1.set_title("Walmart Growth vs 10-Year Treasury Yield")
ax1.grid(alpha=0.3)

# Bottom: rolling correlation of growth vs yield changes
ax2.plot(rolling_corr.index, rolling_corr, color="tab:green")
ax2.axhline(0, color="black", linewidth=0.8)
ax2.axhline(daily_corr, color="gray", linestyle="--",
            label=f"Full-period: {daily_corr:.2f}")
ax2.set_ylim(-1, 1)
ax2.set_ylabel("Correlation")
ax2.set_title("Rolling 1-Year Correlation (WMT daily return vs yield change)")
ax2.legend(loc="upper left")
ax2.grid(alpha=0.3)

plt.tight_layout()
