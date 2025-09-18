import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

# Load data
df = pd.read_csv("./data/AAPL_data_2025-09-15.csv")

# Visualize closing prices
px.line(df, y='Close', title="AAPL Closing Prices").show()

# Simple trend analysis
df['SMA_5'] = df['Close'].rolling(5).mean()
df['SMA_20'] = df['Close'].rolling(20).mean()
