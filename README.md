# 📈 Financial Market Trend Analyzer

## Overview

Financial Market Trend Analyzer is an end-to-end analytics platform that fetches stock market data, performs data cleaning and feature engineering, calculates technical indicators, conducts exploratory data analysis (EDA), and presents insights through an interactive Streamlit dashboard.

The project demonstrates the complete analytics workflow from data ingestion to visualization and deployment.

---

## Features

### Data Collection

* Real-time stock market data using Yahoo Finance API
* Dynamic stock symbol selection
* Date range filtering

### Data Processing

* Data cleaning and preprocessing
* Missing value handling
* Feature engineering
* Return calculations

### Exploratory Data Analysis (EDA)

* Price trend analysis
* Return distribution analysis
* Rolling volatility analysis
* Drawdown analysis
* Volume vs Price analysis
* Monthly seasonality analysis
* Correlation heatmap

### Technical Indicators

* Moving Average (50-Day)
* Moving Average (200-Day)
* Relative Strength Index (RSI)
* MACD (Moving Average Convergence Divergence)

### Interactive Dashboard

* Dynamic stock selection
* Interactive Plotly visualizations
* KPI cards
* Tab-based dashboard navigation
* Data download functionality

---

## Project Architecture

```text
Yahoo Finance API
        │
        ▼
 Data Collection
        │
        ▼
 Data Cleaning
        │
        ▼
 Feature Engineering
        │
        ▼
 Technical Indicators
        │
        ▼
 Streamlit Dashboard
        │
        ▼
 Deployment
```

---

## Project Structure

```text
financial-market-trend-analyzer/
│
├── app/
│   └── app.py
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── indicators.py
│   └── db_connection.py
│
├── data/
│
├── notebooks/
│   ├── 01_data_collection.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_eda_feature_engineering.ipynb
│   └── 04_trend_analysis.ipynb
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/financial-market-trend-analyzer.git
```

Navigate to the project folder:

```bash
cd financial-market-trend-analyzer
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Application

Launch Streamlit:

```bash
streamlit run app/app.py
```

---

## Dashboard Sections

### Overview

* Candlestick Chart
* Price Trend Analysis
* KPI Summary

### EDA Analysis

* Returns Distribution
* Volatility Analysis
* Drawdown Analysis
* Volume vs Price Analysis
* Monthly Seasonality
* Correlation Heatmap

### Technical Indicators

* Moving Averages
* RSI
* MACD

### Raw Data

* Data Preview
* CSV Download

---

## Technologies Used

### Programming

* Python

### Data Processing

* Pandas
* NumPy

### Visualization

* Plotly
* Matplotlib
* Seaborn

### Financial Data

* yFinance

### Dashboard

* Streamlit

### Database (Planned Upgrade)

* MySQL
* SQLAlchemy

---

## Future Enhancements

* Multi-Stock Comparison
* Portfolio Analytics
* Forecasting using Prophet
* FastAPI Backend
* MySQL Integration
* User Authentication
* Cloud Deployment
* Automated Data Refresh

---

## Author

Shriram

Data Analytics | Data Science | Business Intelligence
