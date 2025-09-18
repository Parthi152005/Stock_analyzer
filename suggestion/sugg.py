import pandas as pd
from datetime import datetime

# Example AI suggestion for Apple
ticker = "AAPL"
suggestion = "Buy"  # result from your AI logic
latest_price = 178.5

# Create a dataframe
df = pd.DataFrame({
    "Date": [datetime.now().strftime("%Y-%m-%d")],
    "Ticker": [ticker],
    "Price": [latest_price],
    "Suggestion": [suggestion]
})

# Save to CSV (append if file exists)
file_path = f"suggestions/{ticker}_suggestions.csv"
try:
    existing_df = pd.read_csv(file_path)
    df = pd.concat([existing_df, df], ignore_index=True)
except FileNotFoundError:
    pass

df.to_csv(file_path, index=False)
print(f"AI suggestion saved for {ticker}")
