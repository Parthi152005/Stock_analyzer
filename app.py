import streamlit as st
import yfinance as yf
import plotly.express as px
import pandas as pd

st.title("Stock Market Analytics")

# List of Nifty 50 stocks with .NS suffix for Yahoo Finance
nifty_50 = [
    "RELIANCE.NS", "TCS.NS", "HDFCBANK.NS", "INFY.NS", "HINDUNILVR.NS",
    "ICICIBANK.NS", "BAJFINANCE.NS", "KOTAKBANK.NS", "ITC.NS", "LT.NS",
    "AXISBANK.NS", "SBIN.NS", "MARUTI.NS", "HCLTECH.NS", "BHARTIARTL.NS",
    "ASIANPAINT.NS", "ULTRACEMCO.NS", "NTPC.NS", "POWERGRID.NS", "ADANIPORTS.NS",
    "ONGC.NS", "TITAN.NS", "JSWSTEEL.NS", "BAJAJFINSV.NS", "TECHM.NS",
    "GRASIM.NS", "BPCL.NS", "TATASTEEL.NS", "HINDALCO.NS", "CIPLA.NS",
    "BRITANNIA.NS", "HEROMOTOCO.NS", "SHRIRAMFIN.NS", "DIVISLAB.NS",
    "APOLLOHOSP.NS", "COLPAL.NS", "DRREDDY.NS", "IOC.NS", "HAL.NS",
    "WIPRO.NS", "EICHERMOT.NS", "INDUSINDBK.NS", "TATAMOTORS.NS",
    "HDFCLIFE.NS", "M&M.NS", "UPL.NS", "BAJAJ-AUTO.NS", "LTI.NS"
]

# Choose stock type
stock_type = st.radio("Select Stock Type", ["Nifty 50", "Any Stock"])

# Get stock ticker
if stock_type == "Nifty 50":
    ticker = st.selectbox("Select a Nifty 50 Stock", nifty_50)
else:
    ticker = st.text_input("Enter Stock Symbol", "AAPL")

# Fetch stock data
data = yf.download(ticker, period="1mo", interval="1d")

# Flatten columns if they are multi-index
if isinstance(data.columns, pd.MultiIndex):
    data.columns = data.columns.get_level_values(0)

# Show raw data
st.write("### Raw Stock Data")
st.write(data)

# Check if data is empty or missing 'Close'
if data.empty:
    st.error("No data found for this ticker. Please enter a valid stock symbol.")
elif 'Close' not in data.columns:
    st.error("The 'Close' column is missing in the data.")
else:
    # Plot closing prices
    fig = px.line(data, y='Close', title=f'{ticker} Closing Prices')
    st.plotly_chart(fig)

    # Calculate moving averages
    data['SMA_5'] = data['Close'].rolling(5).mean()
    data['SMA_20'] = data['Close'].rolling(20).mean()

    # Show moving averages plot
    fig2 = px.line(data, y=['Close', 'SMA_5', 'SMA_20'], title=f'{ticker} Price with Moving Averages')
    st.plotly_chart(fig2)

    # AI suggestion based on moving averages
    latest = data.iloc[-1]
    suggestion = "Buy" if latest['SMA_5'] > latest['SMA_20'] else "Sell"
    st.write(f"### AI-Based Suggestion: **{suggestion}**")
