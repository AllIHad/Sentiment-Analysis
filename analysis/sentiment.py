from vaderSentiment.vaderSentiment import (
    SentimentIntensityAnalyzer
)

analyzer = (
    SentimentIntensityAnalyzer()
)


def get_sentiment(text):

    score = analyzer.polarity_scores(
        text
    )

    compound = score["compound"]

    if compound >= 0.2:
        return "Positive"

    if compound <= -0.2:
        return "Negative"

    return "Neutral"