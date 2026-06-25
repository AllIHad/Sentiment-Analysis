import requests
import feedparser
import certifi


def get_stock_news(symbol):

    url = (
        f"https://news.google.com/rss/search?"
        f"q={symbol}+stock"
    )

    response = requests.get(
        url,
        headers={
            "User-Agent":
            "Mozilla/5.0"
        },
        verify=certifi.where(),
        timeout=30
    )

    feed = feedparser.parse(
        response.text
    )

    news = []

    for entry in feed.entries:

        news.append({
            "title": entry.title,
            "link": entry.link
        })

    return news