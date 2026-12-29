from __future__ import annotations

import os
from io import BytesIO
from pathlib import Path
from tempfile import NamedTemporaryFile
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

from .report_model import ReportModel


def _safe(value: object) -> str:
    """Only application-owned formatting may reach the Paragraph parser."""
    if value is None:
        return "-"
    return escape(str(value))


def _report_styles():
    styles = getSampleStyleSheet()
    # Standard PDF fonts omit several Polish letters. Use local fonts only.
    fonts = Path(os.environ.get("SystemRoot", "C:/Windows")) / "Fonts"
    dejavu = Path("/usr/share/fonts/truetype/dejavu")
    for regular, bold in (
        (fonts / "arial.ttf", fonts / "arialbd.ttf"),
        (dejavu / "DejaVuSans.ttf", dejavu / "DejaVuSans-Bold.ttf"),
    ):
        if not (regular.is_file() and bold.is_file()):
            continue
        for name, font in (("PIText", regular), ("PIBold", bold)):
            if name not in pdfmetrics.getRegisteredFontNames():
                pdfmetrics.registerFont(TTFont(name, str(font)))
        styles["BodyText"].fontName = "PIText"
        for key in ("Title", "Heading2", "Heading3"):
            styles[key].fontName = "PIBold"
        break
    return styles


def write_pdf_report(report: ReportModel, path: str | Path) -> Path:
    output = Path(path).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)

    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=18 * mm,
        bottomMargin=18 * mm,
        title=report.title,
        author="Phishing Inspector",
    )

    styles = _report_styles()
    label_style = ParagraphStyle(
        "Label", parent=styles["BodyText"], fontName=styles["Heading2"].fontName
    )

    title_style = ParagraphStyle(
        "TitleCenter",
        parent=styles["Title"],
        alignment=TA_CENTER,
        spaceAfter=12,
    )

    verdict_style = ParagraphStyle(
        "Verdict",
        parent=styles["Heading2"],
        alignment=TA_CENTER,
        spaceAfter=10,
    )

    story = [
        Paragraph(_safe(report.title), title_style),
        Paragraph(f"Verdict: {_safe(report.verdict)}", verdict_style),
        Paragraph(f"Risk score: {_safe(report.score)}/100", styles["Heading3"]),
        Spacer(1, 6),
        Paragraph(f"Source file: {_safe(report.source_file)}", styles["BodyText"]),
        Spacer(1, 8),
        Paragraph(_safe(report.summary), styles["BodyText"]),
        Spacer(1, 14),
    ]

    for section_index, section in enumerate(report.sections):
        if section_index > 0:
            story.append(Spacer(1, 8))

        story.append(Paragraph(_safe(section.title), styles["Heading2"]))

        if not section.items:
            story.append(Paragraph("No data.", styles["BodyText"]))
            continue

        for item in section.items:
            rows = []

            for key, value in item.items():
                rows.append(
                    [
                        Paragraph(_safe(key), label_style),
                        Paragraph(_safe(value), styles["BodyText"]),
                    ]
                )

            if not rows:
                continue
            table = Table(
                rows,
                colWidths=[48 * mm, 112 * mm],
                repeatRows=0,
                splitInRow=1,
                hAlign="LEFT",
            )

            table.setStyle(
                TableStyle(
                    [
                        ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
                        ("VALIGN", (0, 0), (-1, -1), "TOP"),
                        ("BACKGROUND", (0, 0), (0, -1), colors.whitesmoke),
                        ("LEFTPADDING", (0, 0), (-1, -1), 6),
                        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                        ("TOPPADDING", (0, 0), (-1, -1), 5),
                        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                    ]
                )
            )

            story.append(table)
            story.append(Spacer(1, 8))

    # Leave an existing report intact if rendering or saving fails.
    doc.build(story)
    tmp = NamedTemporaryFile(dir=output.parent, suffix=".pdf", delete=False)
    temporary = Path(tmp.name)
    try:
        with tmp:
            tmp.write(buffer.getbuffer())
        temporary.replace(output)
    finally:
        temporary.unlink(missing_ok=True)
    return output
