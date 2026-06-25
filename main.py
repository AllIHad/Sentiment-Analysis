from datetime import datetime
import os

from agents.market_agent import (
    analyze_stock
)

from agents.news_agent import (
    analyze_stock_news
)

from agents.report_agent import (
    build_stock_section,
    build_full_report
)

from utils.html_generator import (
    save_market_report
)

watchlist = [
    "NVDA",
    "AAPL"
]

sections = []

for symbol in watchlist:

    try:

        print(
            f"Processing {symbol}..."
        )

        market_data = (
            analyze_stock(
                symbol
            )
        )

        news_summary = (
            analyze_stock_news(
                symbol
            )
        )

        stock_report = (
            build_stock_section(
                market_data,
                news_summary
            )
        )

        sections.append(
            stock_report
        )

    except Exception as e:

        print(
            f"ERROR {symbol}: {e}"
        )

if not sections:

    print(
        "No report generated."
    )

    exit()

final_report = (
    build_full_report(
        sections
    )
)

os.makedirs(
    "reports",
    exist_ok=True
)

today = datetime.now().strftime(
    "%Y-%m-%d"
)

filename = (
    f"reports/US_Market_Report_{today}.html"
)

save_market_report(
    final_report,
    filename
)

print(
    f"Report saved: {filename}"
)