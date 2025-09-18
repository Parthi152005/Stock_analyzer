import yfinance as yf
import pandas as pd
from datetime import datetime

# List of stocks
tickers = ["AAPL", "MSFT", "GOOGL"]

for t in tickers:
    data = yf.download(t, period="1mo", interval="1d")
    # Save with date to track day-by-day
    today = datetime.now().strftime("%Y-%m-%d")
    data.to_csv(f"../data/{t}_data_{today}.csv")
    print(f"{t} data saved for {today}")
