import pandas as pd

data = {
    "AAPL": [100, 105, 110, 108, 115, 120],
    "NVDA": [100, 110, 125, 120, 140, 155],
    "META": [100, 103, 107, 112, 110, 118],
}


df = pd.DataFrame(data)

# Average (mean) daily return for each stock
mean_stock = df.pct_change().mean().std.()

print(mean_stock)


