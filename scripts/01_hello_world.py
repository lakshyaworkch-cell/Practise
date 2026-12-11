import numpy as np
import pandas as pd
import yfinance as yf

ticker = ["NVDA"]

data = yf.download( ticker, period = "5Y")

mean_nvda = data.mean()

print(mean_nvda)
