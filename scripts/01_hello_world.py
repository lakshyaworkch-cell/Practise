import pandas as pd

data = {
    "AAPL": [100, 105, 110, 108, 115, 120],
    "NVDA": [100, 110, 125, 120, 140, 155],
    "META": [100, 103, 107, 112, 110, 118],
}

df = pd.DataFrame(data)
daily_returns = df.pct_change().dropna()

# 1. Arithmetic Mean (simple average of daily returns)
daily_average_returns = (daily_returns.mean() * 100).round(2)

# 2. Geometric Mean (compounded daily growth rate / CAGR-equivalent)
daily_geom_returns = (((1 + daily_returns).prod() ** (1 / len(daily_returns)) - 1) * 100).round(2)

print("Arithmetic Average Daily Return (%):\n", daily_average_returns)
print("\nGeometric Average Daily Return (%):\n", daily_geom_returns)
