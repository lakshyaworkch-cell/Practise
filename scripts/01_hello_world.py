import pandas as pd

data = {
    "AAPL": [100, 105, 110, 108, 115, 120],
    "NVDA": [100, 110, 125, 120, 140, 155],
    "META": [100, 103, 107, 112, 110, 118],
}

df = pd.DataFrame(data)

# Calculate percentage returns, drop Day 0 (NaN), convert to %, and round
daily_average_returns = (df.pct_change().dropna() / 5).round(2)

print(daily_pct_returns)

