import requests
import pandas as pd

BASE_URL = "https://api.twelvedata.com"


class TwelveDataClient:

    def __init__(self, api_key):
        self.api_key = api_key

    def get_daily_data(
        self,
        symbol,
        outputsize=60
    ):

        params = {
            "symbol": symbol,
            "interval": "1day",
            "outputsize": outputsize,
            "apikey": self.api_key
        }

        response = requests.get(
            f"{BASE_URL}/time_series",
            params=params,
            timeout=30
        )

        response.raise_for_status()

        data = response.json()

        if "values" not in data:
            raise Exception(data)

        df = pd.DataFrame(
            data["values"]
        )

        df["datetime"] = pd.to_datetime(
            df["datetime"]
        )

        numeric_columns = [
            "open",
            "high",
            "low",
            "close",
            "volume"
        ]

        for col in numeric_columns:
            df[col] = pd.to_numeric(
                df[col]
            )

        df = df.sort_values("datetime")
        df = df.reset_index(drop=True)

        return df