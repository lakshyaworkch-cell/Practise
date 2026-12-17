import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import wbgapi as wb
import yfinance as yf

# 1. Fetch World Bank Macro Data (Last 10 Years)
indicators = {
    "NY.GDP.MKTP.KD.ZG": "GDP Growth (%)",
    "FP.CPI.TOTL.ZG": "Inflation (%)",
}
macro = wb.data.DataFrame(list(indicators.keys()), ["IND", "USA"], mrv=10)
macro.columns = [c.replace("YR", "") for c in macro.columns]

# 2. Fetch 10-Year Stock Market Indices (Nifty 50 vs. S&P 500)
nifty = yf.download("^NSEI", period="10y", progress=False)["Close"].squeeze()
sp500 = yf.download("^GSPC", period="10y", progress=False)["Close"].squeeze()

# Normalize both indices to 100 at the start date to compare % growth fairly
markets = pd.DataFrame({"India (Nifty 50)": nifty, "USA (S&P 500)": sp500}).dropna()
normalized_markets = (markets / markets.iloc[0]) * 100

# Calculate Annualized Return & Volatility (Risk) using NumPy
daily_returns = markets.pct_change().dropna()
ann_return = daily_returns.mean() * 252 * 100
ann_volatility = daily_returns.std() * np.sqrt(252) * 100

# 3. Build a 2x2 Executive Dashboard
plt.style.use("seaborn-v0_8-darkgrid")
fig, axes = plt.subplots(2, 2, figsize=(15, 9))
fig.suptitle("10-Year Macro & Market Showdown: India vs. USA", fontsize=16, fontweight="bold")

# Panel 1: Real GDP Growth (%)
gdp = macro.loc["NY.GDP.MKTP.KD.ZG"]
axes[0, 0].plot(gdp.columns, gdp.loc["IND"], marker="o", linewidth=2.5, color="#FF9933", label="India")
axes[0, 0].plot(gdp.columns, gdp.loc["USA"], marker="s", linewidth=2.5, color="#1f77b4", label="USA")
axes[0, 0].axhline(0, color="black", linewidth=0.8, alpha=0.5)
axes[0, 0].set_title("Real GDP Growth (Annual %)", fontweight="bold")
axes[0, 0].legend()

# Panel 2: Consumer Price Inflation (%)
cpi = macro.loc["FP.CPI.TOTL.ZG"]
x = np.arange(len(cpi.columns))
width = 0.38
axes[0, 1].bar(x - width / 2, cpi.loc["IND"], width, color="#FF9933", label="India")
axes[0, 1].bar(x + width / 2, cpi.loc["USA"], width, color="#1f77b4", label="USA")
axes[0, 1].set_xticks(x)
axes[0, 1].set_xticklabels(cpi.columns)
axes[0, 1].set_title("Consumer Inflation (Annual %)", fontweight="bold")
axes[0, 1].legend()

# Panel 3: Stock Market Growth (Normalized to 100)
axes[1, 0].plot(normalized_markets.index, normalized_markets["India (Nifty 50)"], color="#FF9933", linewidth=2, label="India (Nifty 50)")
axes[1, 0].plot(normalized_markets.index, normalized_markets["USA (S&P 500)"], color="#1f77b4", linewidth=2, label="USA (S&P 500)")
axes[1, 0].set_title("Stock Market Growth (Indexed to 100)", fontweight="bold")
axes[1, 0].set_ylabel("Growth Index (Start = 100)")
axes[1, 0].legend()

# Panel 4: Annualized Return vs. Volatility (Risk)
metrics = pd.DataFrame({"Annual Return (%)": ann_return, "Annual Volatility (%)": ann_volatility})
metrics.plot(kind="bar", ax=axes[1, 1], color=["#2ca02c", "#d62728"], rot=0)
axes[1, 1].set_title("Risk vs. Return Profile (10-Year Annualized)", fontweight="bold")
axes[1, 1].set_ylabel("Percentage (%)")

plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.show()
