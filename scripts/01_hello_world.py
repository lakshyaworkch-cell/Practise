
import numpy as np
import pandas as pd

# Portfolio value in USD
portfolio_value = 10_000_000

# Portfolio holdings
weights = pd.Series({
    "AAPL": 0.40,
    "NVDA": 0.30,
    "GS": 0.20,
    "XOM": 0.10
})

# Hypothetical stress scenarios
scenarios = pd.DataFrame({
    "Technology Crash": {
        "AAPL": -0.15,
        "NVDA": -0.30,
        "GS": -0.10,
        "XOM": 0.05
    },

    "Broad Market Crash": {
        "AAPL": -0.20,
        "NVDA": -0.25,
        "GS": -0.25,
        "XOM": -0.15
    },

    "Recession": {
        "AAPL": -0.15,
        "NVDA": -0.20,
        "GS": -0.30,
        "XOM": -0.25
    },

    "Recovery": {
        "AAPL": 0.12,
        "NVDA": 0.20,
        "GS": 0.10,
        "XOM": 0.08
    }
})

# Calculate portfolio returns under each scenario
portfolio_returns = scenarios.T @ weights

# Calculate dollar P&L
portfolio_pnl = portfolio_returns * portfolio_value

# Calculate portfolio losses
portfolio_losses = -portfolio_pnl

# Results
results = pd.DataFrame({
    "Portfolio Return": portfolio_returns,
    "P&L ($)": portfolio_pnl,
    "Loss ($)": portfolio_losses
})

print(results)

# Worst scenario
worst_scenario = portfolio_losses.idxmax()

print("\nWorst scenario:", worst_scenario)
print("Worst loss ($):", portfolio_losses.max())
