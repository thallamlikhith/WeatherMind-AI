import os
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.colors import HexColor


def generate_pdf(df, filename: str) -> str:
    """
    Generate a professional WeatherMind AI executive weather report.



    Args:
        df (pd.DataFrame): Weather data
        filename (str): PDF file name

    Returns:
        str: Path to generated PDF
    """

    # ===============================
    # PATH SETUP
    # ===============================
    output_dir = "outputs/reports"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, filename)

    # ===============================
    # DOCUMENT SETUP
    # ===============================
    doc = SimpleDocTemplate(
        path,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    # Custom styles
    styles.add(ParagraphStyle(
        name="ReportTitle",
        fontSize=20,
        leading=24,
        spaceAfter=20,
        alignment=TA_LEFT,
        textColor=HexColor("#1f4fd8"),
        fontName="Helvetica-Bold"
    ))

    styles.add(ParagraphStyle(
        name="SectionHeader",
        fontSize=14,
        leading=18,
        spaceBefore=18,
        spaceAfter=10,
        textColor=HexColor("#222222"),
        fontName="Helvetica-Bold"
    ))

    styles.add(ParagraphStyle(
        name="Body",
        fontSize=10.5,
        leading=14,
        spaceAfter=12
    ))

    styles.add(ParagraphStyle(
        name="CityTitle",
        fontSize=12,
        leading=16,
        spaceBefore=12,
        spaceAfter=6,
        textColor=HexColor("#1f4fd8"),
        fontName="Helvetica-Bold"
    ))

    story = []

    # ===============================
    # TITLE
    # ===============================
    story.append(Paragraph(
        "AI Weather Dashboard Report",
        styles["ReportTitle"]
    ))

    # ===============================
    # EXECUTIVE SUMMARY (FIXED)
    # ===============================
    story.append(Paragraph(
        "WeatherMind AI – Executive Weather Intelligence Report",
        styles["ReportTitle"]
))

    executive_summary = (
        "This report provides real-time, city-wise weather conditions presented in a clean, "
        "structured, and professional format. The insights enable quick situational awareness "
        "and support easy comparison of weather patterns across multiple locations."
    )

    story.append(Paragraph(executive_summary, styles["Body"]))

    # ===============================
    # CITY-WISE DETAILS
    # ===============================
    story.append(Paragraph(
        "City-wise Weather Details",
        styles["SectionHeader"]
    ))

    for _, row in df.iterrows():

        # City name
        story.append(Paragraph(
            row["city"],
            styles["CityTitle"]
        ))

        # City data table
        table_data = [
            ["Temperature", f"{row['temperature']} °C"],
            ["Weather", row["condition"]],
            ["Humidity", f"{row['humidity']} %"],
            ["Wind Speed", f"{row['wind_speed']} m/s"],
        ]

        table = Table(
            table_data,
            colWidths=[110, 360]
        )

        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (0, -1), HexColor("#F4F6FA")),
            ("TEXTCOLOR", (0, 0), (-1, -1), HexColor("#222222")),
            ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
            ("FONTNAME", (1, 0), (1, -1), "Helvetica"),
            ("FONTSIZE", (0, 0), (-1, -1), 10),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ("GRID", (0, 0), (-1, -1), 0.5, HexColor("#DDDDDD")),
        ]))

        story.append(table)
        story.append(Spacer(1, 14))

    # ===============================
    # FOOTER NOTE
    # ===============================
    story.append(Spacer(1, 20))
    story.append(Paragraph(
        "Generated using real-time weather data and AI-assisted analysis.",
        styles["Body"]
    ))

    # ===============================
    # BUILD PDF
    # ===============================
    doc.build(story)

    return path
