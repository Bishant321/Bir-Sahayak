"""Export clearly labelled assessment drafts without inventing student evidence."""
from html import escape
from pathlib import Path
from xml.etree import ElementTree as ET

import markdown
import reportlab
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak

ROOT = Path(__file__).resolve().parents[1]
FONT_DIR = Path(reportlab.__file__).parent / "fonts"
for name, filename in [("Vera", "Vera.ttf"), ("Vera-Bold", "VeraBd.ttf"), ("Vera-Italic", "VeraIt.ttf")]:
    pdfmetrics.registerFont(TTFont(name, str(FONT_DIR / filename)))
pdfmetrics.registerFontFamily("Vera", normal="Vera", bold="Vera-Bold", italic="Vera-Italic", boldItalic="Vera-Bold")
STYLES = getSampleStyleSheet()
for style in STYLES.byName.values():
    style.fontName = "Vera"
STYLES["BodyText"].fontSize = 9
STYLES["BodyText"].leading = 14
STYLES["BodyText"].spaceAfter = 8
for name in ("Heading1", "Heading2", "Heading3", "Title"):
    STYLES[name].fontName = "Vera-Bold"
    STYLES[name].textColor = colors.HexColor("#147D73")
STYLES.add(ParagraphStyle("Cell", parent=STYLES["BodyText"], fontSize=7.3, leading=10, spaceAfter=0))
STYLES.add(ParagraphStyle("ListItem", parent=STYLES["BodyText"], leftIndent=12, firstLineIndent=-8))


def inline(element):
    text = escape(element.text or "")
    for child in element:
        content = inline(child)
        if child.tag == "strong":
            content = f"<b>{content}</b>"
        elif child.tag == "em":
            content = f"<i>{content}</i>"
        elif child.tag == "code":
            content = f'<font name="Courier" size="8">{content}</font>'
        elif child.tag == "a":
            target = child.attrib.get("href", "")
            if target.startswith("https://"):
                content = f'<a href="{escape(target, quote=True)}" color="#147D73">{content}</a>'
        elif child.tag == "br":
            content = "<br/>"
        text += content + escape(child.tail or "")
    return text


def blocks(source):
    tree = ET.fromstring("<div>" + markdown.markdown(source, extensions=["tables"]) + "</div>")
    result = []
    for element in tree:
        if element.tag in {"h1", "h2", "h3", "h4"}:
            style = {"h1": "Title", "h2": "Heading1", "h3": "Heading2", "h4": "Heading3"}[element.tag]
            result.append(Paragraph(inline(element), STYLES[style]))
        elif element.tag in {"ul", "ol"}:
            for i, item in enumerate(element, 1):
                prefix = f"{i}. " if element.tag == "ol" else "• "
                result.append(Paragraph(prefix + inline(item), STYLES["ListItem"]))
        elif element.tag == "table":
            rows = [[Paragraph(inline(cell), STYLES["Cell"]) for cell in row] for row in element.findall(".//tr")]
            table = Table(rows, colWidths=[(A4[0] - 88) / len(rows[0])] * len(rows[0]), repeatRows=1, hAlign="LEFT")
            table.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E1F1EE")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#CAD5D8")),
                ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
            result.extend([table, Spacer(1, 10)])
        else:
            result.append(Paragraph(inline(element), STYLES["BodyText"]))
    return result


def footer(canvas, doc):
    canvas.setFillColor(colors.white)
    canvas.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
    canvas.setFont("Vera", 7)
    canvas.setFillColor(colors.HexColor("#52656D"))
    canvas.drawString(44, 25, "StudentBank | FGCT6020 | Working draft — not submission-ready")
    canvas.drawRightString(A4[0] - 44, 25, str(doc.page))


def main():
    output = ROOT / "dist/assessment"
    output.mkdir(parents=True, exist_ok=True)
    for source, filename in [("PORTFOLIO_DRAFT.md", "studentbank_documentation_DRAFT.pdf"),
                             ("REFLECTION_GUIDE.md", "studentbank_reflection_GUIDE.pdf"),
                             ("ASSESSMENT_CHECKLIST.md", "studentbank_assessment_checklist.pdf")]:
        story = blocks((ROOT / "docs" / source).read_text())
        evidence = ROOT / "experiments/ASSESSMENT_VERIFICATION.md"
        if source == "PORTFOLIO_DRAFT.md" and evidence.exists():
            story += [PageBreak()] + blocks(evidence.read_text())
        path = output / filename
        SimpleDocTemplate(str(path), pagesize=A4, rightMargin=44, leftMargin=44,
            topMargin=42, bottomMargin=42, title=filename.removesuffix(".pdf"),
            author="StudentBank project — AI-assisted draft").build(story, onFirstPage=footer, onLaterPages=footer)
        print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()
