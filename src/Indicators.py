import pandas as pd

def add_indicators(df):

    df['Close'] = pd.to_numeric(
        df['Close'],
        errors='coerce'
    )

    df['Returns'] = df['Close'].pct_change()

    df['MA50'] = df['Close'].rolling(50).mean()

    df['MA200'] = df['Close'].rolling(200).mean()

    delta = df['Close'].diff()

    gain = delta.where(delta > 0, 0)
    loss = -delta.where(delta < 0, 0)

    avg_gain = gain.rolling(14).mean()
    avg_loss = loss.rolling(14).mean()

    rs = avg_gain / avg_loss

    df['RSI'] = 100 - (100 / (1 + rs))

    return df