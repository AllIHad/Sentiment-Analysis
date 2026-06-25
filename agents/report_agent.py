from datetime import datetime


def build_stock_section(
    market_data,
    news_data
):

    return {

        "symbol":
            market_data["symbol"],

        "price":
            market_data["price"],

        "change_pct":
            market_data["change_pct"],

        "volume":
            market_data["volume"],

        "sma20":
            market_data["sma20"],

        "sma50":
            market_data["sma50"],

        "rsi":
            market_data["rsi"],

        "trend":
            market_data["trend"],

        "date_history":
            market_data["date_history"],

        "price_history":
            market_data["price_history"],

        "sma20_history":
            market_data["sma20_history"],

        "sma50_history":
            market_data["sma50_history"],

        "rsi_history":
            market_data["rsi_history"],

        "news_count":
            news_data["news_count"],

        "headlines":
            news_data["headlines"],

        "summary":
            news_data["summary"]
    }


def build_full_report(
    stock_sections
):

    return {

        "date":
            datetime.now().strftime(
                "%Y-%m-%d"
            ),

        "stocks":
            stock_sections
    }