
import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta

# 1. Define stock and period
ticker = "AAPL"
end_date = datetime.today()
start_date = end_date - timedelta(days=365 * 10)

# 2. Download historical daily data
data = yf.download(
    ticker,
    start=start_date.strftime("%Y-%m-%d"),
    end=end_date.strftime("%Y-%m-%d"),
    interval="1d",
    auto_adjust=False,
    progress=True,
    multi_level_index=False
)

# 3. Check whether data was downloaded
if data.empty:
    raise ValueError("No stock data downloaded. Check your internet connection.")

# 4. Keep relevant columns
data = data[["Open", "High", "Low", "Close", "Adj Close", "Volume"]]

# 5. Export to Excel
filename = "AAPL_10_Years_Historical_Data.xlsx"

data.to_excel(filename, sheet_name="AAPL Historical Data")

print("Download completed!")
print(f"Ticker: {ticker}")
print(f"Observations: {len(data)}")
print(f"Start date: {data.index.min().date()}")
print(f"End date: {data.index.max().date()}")
print(f"File saved as: {filename}")

# 6. Display latest observations
print(data.tail())
