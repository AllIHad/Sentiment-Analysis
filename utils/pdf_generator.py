from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)


def save_market_report(
    report_text,
    filename
):

    doc = SimpleDocTemplate(
        filename
    )

    styles = getSampleStyleSheet()

    elements = []

    for line in report_text.split("\n"):

        if not line.strip():

            elements.append(
                Spacer(
                    1,
                    6
                )
            )

            continue

        elements.append(
            Paragraph(
                line,
                styles["BodyText"]
            )
        )

    doc.build(
        elements
    )