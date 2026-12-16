import pandas as pd

data = {
    "AAPL": [100, 105, 110, 108, 115, 120],
    "NVDA": [100, 110, 125, 120, 140, 155],
    "META": [100, 103, 107, 112, 110, 118],
}


df = pd.DataFrame(data)

# Transform (.pct_change) -> Summarize (.std)
daily_std = (df.pct_change().std() * 100).round(2)

print(daily_std)



