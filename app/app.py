import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import seaborn as sns
import matplotlib.pyplot as plt
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.Data_Loader import load_data
from src.Indicators import add_indicators

# PAGE CONFIG

st.set_page_config(
    page_title="Financial Market Trend Analyzer",
    layout="wide"
)

st.title("📈 Financial Market Trend Analyzer")

# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------

st.sidebar.header("Dashboard Filters")

symbol = st.sidebar.text_input(
    "Enter Stock Symbol",
    "RELIANCE.NS"
)

start_date = st.sidebar.date_input("Start Date")
end_date = st.sidebar.date_input("End Date")

# ---------------------------------------------------
# LOAD DATA
# ---------------------------------------------------

df = load_data(
    symbol=symbol,
    start=str(start_date),
    end=str(end_date)
)


if df is None or df.empty:
    st.error("No data loaded")
    st.stop()

# Add indicators
df = add_indicators(df)

# Reset index to make Date a column
df = df.reset_index()

# Ensure Date column is datetime
df['Date'] = pd.to_datetime(df['Date'])

# EXTRA EDA FEATURES

df['Volatility'] = df['Returns'].rolling(30).std()

df['Cumulative'] = (1 + df['Returns']).cumprod()
df['Peak'] = df['Cumulative'].cummax()

df['Drawdown'] = (
    (df['Cumulative'] - df['Peak']) / df['Peak']
)

df['Month'] = pd.to_datetime(df['Date']).dt.month_name()

# KPI SECTION

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Latest Price",
    round(df['Close'].iloc[-1], 2)
)

col2.metric(
    "Average Return",
    round(df['Returns'].mean(), 5)
)

col3.metric(
    "RSI",
    round(df['RSI'].iloc[-1], 2)
)

col4.metric(
    "Volatility",
    round(df['Volatility'].iloc[-1], 4)
)

# TABS
tab1, tab2, tab3, tab4 = st.tabs([
    "Overview",
    "EDA Analysis",
    "Technical Indicators",
    "Raw Data"
])

# TAB 1 — OVERVIEW

with tab1:

    st.subheader("Candlestick Chart")

    fig = go.Figure(data=[go.Candlestick(
        x=df['Date'],
        open=df['Open'],
        high=df['High'],
        low=df['Low'],
        close=df['Close']
    )])

    fig.update_layout(height=600)

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Price Trend")

    fig2 = px.line(
        df,
        x='Date',
        y='Close',
        title='Closing Price Trend'
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

# ===================================================
# TAB 2 — EDA
# ===================================================

with tab2:

    st.subheader("Exploratory Data Analysis")

    analysis_type = st.selectbox(
        "Choose Analysis",
        [
            "Returns Distribution",
            "Volatility Analysis",
            "Drawdown Analysis",
            "Volume vs Price",
            "Monthly Seasonality",
            "Correlation Heatmap"
        ]
    )

    # RETURNS DISTRIBUTION
    if analysis_type == "Returns Distribution":

        fig = px.histogram(
            df,
            x='Returns',
            nbins=100,
            title='Returns Distribution'
        )

        st.plotly_chart(fig, use_container_width=True)

    # VOLATILITY
    elif analysis_type == "Volatility Analysis":

        fig = px.line(
            df,
            x='Date',
            y='Volatility',
            title='Rolling Volatility'
        )

        st.plotly_chart(fig, use_container_width=True)

    # DRAWDOWN
    elif analysis_type == "Drawdown Analysis":

        fig = px.line(
            df,
            x='Date',
            y='Drawdown',
            title='Drawdown Analysis'
        )

        st.plotly_chart(fig, use_container_width=True)

    # VOLUME VS PRICE
    elif analysis_type == "Volume vs Price":

        fig = px.scatter(
            df,
            x='Volume',
            y='Close',
            title='Volume vs Price'
        )

        st.plotly_chart(fig, use_container_width=True)

    # MONTHLY SEASONALITY
    elif analysis_type == "Monthly Seasonality":

        fig = px.box(
            df,
            x='Month',
            y='Returns',
            title='Monthly Returns Seasonality'
        )

        st.plotly_chart(fig, use_container_width=True)

    # CORRELATION
    elif analysis_type == "Correlation Heatmap":

        corr = df[
            ['Open', 'High', 'Low', 'Close', 'Volume']
        ].corr()

        fig, ax = plt.subplots(figsize=(8, 5))

        sns.heatmap(
            corr,
            annot=True,
            cmap='coolwarm',
            ax=ax
        )

        st.pyplot(fig)

# ===================================================
# TAB 3 — INDICATORS
# ===================================================

with tab3:

    st.subheader("Technical Indicators")

    indicator = st.selectbox(
        "Choose Indicator",
        [
            "Moving Averages",
            "RSI",
            "MACD"
        ]
    )

    # MOVING AVERAGES
    if indicator == "Moving Averages":

        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=df['Date'],
            y=df['Close'],
            name='Close'
        ))

        fig.add_trace(go.Scatter(
            x=df['Date'],
            y=df['MA50'],
            name='MA50'
        ))

        fig.add_trace(go.Scatter(
            x=df['Date'],
            y=df['MA200'],
            name='MA200'
        ))

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # RSI
    elif indicator == "RSI":

        fig = px.line(
            df,
            x='Date',
            y='RSI',
            title='RSI Indicator'
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # MACD
    elif indicator == "MACD":

        exp1 = df['Close'].ewm(span=12).mean()
        exp2 = df['Close'].ewm(span=26).mean()

        df['MACD'] = exp1 - exp2
        df['Signal'] = df['MACD'].ewm(span=9).mean()

        fig = go.Figure()

        fig.add_trace(go.Scatter(
            x=df['Date'],
            y=df['MACD'],
            name='MACD'
        ))

        fig.add_trace(go.Scatter(
            x=df['Date'],
            y=df['Signal'],
            name='Signal'
        ))

        st.plotly_chart(
            fig,
            use_container_width=True
        )

# ===================================================
# TAB 4 — RAW DATA
# ===================================================

with tab4:

    st.subheader("Dataset Preview")

    st.dataframe(df)

    csv = df.to_csv(index=False).encode('utf-8')

    st.download_button(
        "Download CSV",
        csv,
        "stock_data.csv",
        "text/csv"
    )