from data.news_collector import get_stock_news
from analysis.news_analyzer import summarize_news


def analyze_stock_news(symbol):

    news = get_stock_news(symbol)

    headlines = [
        article["title"]
        for article in news
    ]

    summary = summarize_news(symbol, headlines)

    return {
        "summary": summary,
        "headlines": headlines,
        "news_count": len(headlines)
    }