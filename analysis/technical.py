import ta


def add_indicators(df):

    df["SMA20"] = (
        ta.trend.SMAIndicator(
            close=df["close"],
            window=20
        ).sma_indicator()
    )

    df["SMA50"] = (
        ta.trend.SMAIndicator(
            close=df["close"],
            window=50
        ).sma_indicator()
    )

    df["RSI"] = (
        ta.momentum.RSIIndicator(
            close=df["close"],
            window=14
        ).rsi()
    )

    return df


def trend_signal(row):

    if (
        row["close"] > row["SMA20"]
        and
        row["SMA20"] > row["SMA50"]
    ):
        return "Bullish"

    if (
        row["close"] < row["SMA20"]
        and
        row["SMA20"] < row["SMA50"]
    ):
        return "Bearish"

    return "Neutral"