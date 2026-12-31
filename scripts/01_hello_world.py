import yfinance as yf
import numpy as np

data = yf.download("AAPL", period="10y", multi_level_index=False)
mea_dev = nb.std(data[close])

# Format to 2 decimal places with a % sign
print(f"{mea_dev:.2f}%")
