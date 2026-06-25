from config.settings import (
    TWELVEDATA_API_KEY
)

from data.twelvedata_client import (
    TwelveDataClient
)

from analysis.technical import (
    add_indicators,
    trend_signal
)

import pandas as pd


client = TwelveDataClient(
    TWELVEDATA_API_KEY
)


def safe_round(value):

    if pd.isna(value):
        return None

    return round(value, 2)


def analyze_stock(symbol):

    df = client.get_daily_data(
        symbol
    )

    df = add_indicators(df)

    latest = df.iloc[-1]

    previous = df.iloc[-2]

    change_pct = (
        (
            latest["close"]
            - previous["close"]
        )
        /
        previous["close"]
    ) * 100

    last_30 = df.tail(30)

    return {

        "symbol":
            symbol,

        "price":
            safe_round(
                latest["close"]
            ),

        "change_pct":
            safe_round(
                change_pct
            ),

        "volume":
            int(
                latest["volume"]
            ),

        "sma20":
            safe_round(
                latest["SMA20"]
            ),

        "sma50":
            safe_round(
                latest["SMA50"]
            ),

        "rsi":
            safe_round(
                latest["RSI"]
            ),

        "trend":
            trend_signal(
                latest
            ),

        "date_history": [
            d.strftime(
                "%Y-%m-%d"
            )
            for d in last_30[
                "datetime"
            ]
        ],

        "price_history": [
            safe_round(x)
            for x in last_30[
                "close"
            ]
        ],

        "sma20_history": [
            safe_round(x)
            for x in last_30[
                "SMA20"
            ]
        ],

        "sma50_history": [
            safe_round(x)
            for x in last_30[
                "SMA50"
            ]
        ],

        "rsi_history": [
            safe_round(x)
            for x in last_30[
                "RSI"
            ]
        ]
    }