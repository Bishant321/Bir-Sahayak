# Individual project by Bishant Gharti Chhetri
"""Export assessment documents while preserving attribution and evidence limits."""
from functools import partial
from html import escape
import argparse
import hashlib
import json
from pathlib import Path
import re
from xml.etree import ElementTree as ET

import markdown
import reportlab
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image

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


def footer(canvas, doc, release=False):
    canvas.setFillColor(colors.white)
    canvas.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
    canvas.setFont("Vera", 7)
    canvas.setFillColor(colors.HexColor("#52656D"))
    label = "Assessment portfolio | 30 November 2026" if release else "Working draft — not submission-ready"
    canvas.drawString(44, 25, "StudentBank | FGCT6020 | " + label)
    canvas.drawRightString(A4[0] - 44, 25, str(doc.page))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--identity", type=Path, help="Local JSON with name, student_id and surname; outputs stay in ignored dist/submission.")
    parser.add_argument("--release", action="store_true", help="Export the final canonical sources into dist/final or personalised dist/final-submission.")
    args = parser.parse_args()
    identity = json.loads(args.identity.read_text()) if args.identity else None
    if identity and (not identity.get("name") or not re.fullmatch(r"[A-Za-z_-]+", identity.get("surname", ""))
                     or not re.fullmatch(r"\d+", str(identity.get("student_id", "")))):
        raise ValueError("Identity needs a name, a filename-safe surname and a numeric student_id.")
    destination = ("dist/final-submission" if identity else "dist/final") if args.release else ("dist/submission" if identity else "dist/assessment")
    output = ROOT / destination
    output.mkdir(parents=True, exist_ok=True)
    sources = [("PORTFOLIO_DRAFT.md", "studentbank_documentation_DRAFT.pdf"),
                             ("REFLECTION_DRAFT.md", "studentbank_reflection_DRAFT.pdf"),
                             ("AI_DECLARATION_DRAFT.md", "studentbank_AI_supporting_statement.pdf"),
                             ("REFLECTION_QA_DRAFT.md", "studentbank_reflection_QA.pdf"),
                             ("REFLECTION_GUIDE.md", "studentbank_reflection_GUIDE.pdf"),
                             ("ASSESSMENT_CHECKLIST.md", "studentbank_assessment_checklist.pdf"),
                             ("COURSEWORK_REVIEW.md", "studentbank_coursework_review.pdf")]
    if args.release:
        sources = [("PORTFOLIO.md", "studentbank_documentation.pdf"),
                   ("REFLECTION.md", "studentbank_reflection.pdf"),
                   ("AI_USE_STATEMENT.md", "studentbank_AI_supporting_statement.pdf"),
                   ("SUBMISSION_CHECKLIST.md", "studentbank_submission_checklist.pdf")]
    manifest = []
    for source, filename in sources:
        text = (ROOT / "docs" / source).read_text()
        details = (f"Student: {identity['name']} — Student ID: {identity['student_id']}" if identity
                   else "Student details omitted from the public copy; personalised copies are generated locally.")
        text = text.replace("{{STUDENT_DETAILS}}", details)
        if source in {"REFLECTION_DRAFT.md", "REFLECTION.md"} and len(text.split()) > 1200:
            raise ValueError("Reflection exceeds 1,200 words, including headings, identity and references.")
        story = blocks(text)
        if identity:
            suffix = {"PORTFOLIO_DRAFT.md": "documentation", "REFLECTION_DRAFT.md": "reflection",
                      "PORTFOLIO.md": "documentation", "REFLECTION.md": "reflection"}.get(source)
            filename = f"{identity['surname']}_{identity['student_id']}_{suffix}.pdf" if suffix else filename
        evidence = ROOT / "experiments/ASSESSMENT_VERIFICATION.md"
        if source in {"PORTFOLIO_DRAFT.md", "PORTFOLIO.md"} and evidence.exists():
            story += [PageBreak()] + blocks(evidence.read_text())
            latest = ROOT / "experiments/final_review_20261130/VERIFICATION.md"
            if args.release and latest.exists():
                story += [PageBreak()] + blocks(latest.read_text())
            capture_manifest = json.loads((ROOT / "docs/evidence/capture_manifest.json").read_text())
            for number, item in enumerate(capture_manifest["screenshots"], 1):
                path = ROOT / "docs/evidence" / item["file"]
                if hashlib.sha256(path.read_bytes()).hexdigest() != item["sha256"]:
                    raise ValueError(f"Screenshot differs from capture manifest: {path.name}")
                figure = Image(str(path))
                figure.drawHeight *= (A4[0] - 88) / figure.drawWidth
                figure.drawWidth = A4[0] - 88
                story += [PageBreak(), Paragraph(f"Interface evidence — Figure {number}", STYLES["Heading1"]),
                          Paragraph(escape(item["caption"]), STYLES["BodyText"]),
                          Paragraph("Actual app capture: " + capture_manifest["captured_utc"] + ". No participant or hardware test.", STYLES["BodyText"]), figure]
        path = output / filename
        SimpleDocTemplate(str(path), pagesize=A4, rightMargin=44, leftMargin=44,
            topMargin=42, bottomMargin=42, title=filename.removesuffix(".pdf"),
            author="StudentBank project — AI-assisted").build(story,
                onFirstPage=partial(footer, release=args.release), onLaterPages=partial(footer, release=args.release))
        manifest.append({"file": path.name, "source": "docs/" + source,
                         "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                         "source_sha256": hashlib.sha256((ROOT / "docs" / source).read_bytes()).hexdigest(),
                         "source_words_after_identity": len(text.split())})
        print(path.relative_to(ROOT))
    if args.release:
        (output / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")


if __name__ == "__main__":
    main()
