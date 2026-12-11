import numpy as np
import panda as pd
import yfinance as yf

ticker = ["NVDA"]

data = yf.download( ticker, period = "5Y")

