import pandas as pd
import yfinance as yf


def load_data(
    mode="api",
    symbol="RELIANCE.NS",
    start="2023-01-01",
    end=None,
    filepath="data/clean_stock_data.csv"
):

    if mode == "api":

        df = yf.download(
            symbol,
            start=start,
            end=end
        )
        
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)

        df.reset_index(inplace=True)

    elif mode == "csv":

        df = pd.read_csv(filepath)

    else:
        raise ValueError(
            "mode must be 'api' or 'csv'"
        )

    return df