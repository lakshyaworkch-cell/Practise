import numpy as np
import pandas as pd

data = {
    "AAPL": [100, 105, 110, 108, 115, 120],
    "NVDA": [100, 110, 125, 120, 140, 155],
    "META": [100, 103, 107, 112, 110, 118],
}

df = pd.DataFrame(data)

# Transform (.pct_change) -> Summarize (.std) -> Annualize (* sqrt(252))
annualized_vol = (df.pct_change().std() * np.sqrt(252) * 100).round(2)

print(annualized_vol)
