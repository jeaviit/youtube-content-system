"""
generate_pdf.py
Converts a Comment Analysis Report markdown file into a styled PDF.

Usage:
    python generate_pdf.py "<path-to-report.md>"

The PDF is written alongside the markdown file with the same name and a
.pdf extension. Only dependency is reportlab:  pip install reportlab

The parser is intentionally small. It handles exactly the markdown subset the
report format uses: # / ## / ### headings, > blockquotes, | tables,
numbered and bulleted lists, **bold** / *italic* inline, and paragraphs.
"""

import html
import re
import sys
from pathlib import Path

try:
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_LEFT
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
    from reportlab.lib.units import inch
    from reportlab.platypus import (
        HRFlowable,
        ListFlowable,
        ListItem,
        Paragraph,
        SimpleDocTemplate,
        Spacer,
        Table,
        TableStyle,
    )
except ImportError:
    sys.exit(
        "ERROR: reportlab is not installed.\n"
        "Install it with:  pip install reportlab"
    )

# ── Palette ───────────────────────────────────────────────────────────────────

INK = colors.HexColor("#0F172A")      # near-black slate for body + h1
ACCENT = colors.HexColor("#2563EB")   # blue for h2 + quote bar
SUBTLE = colors.HexColor("#475569")   # muted slate for h3 + meta
QUOTE_BG = colors.HexColor("#F1F5F9") # light grey quote background
RULE = colors.HexColor("#CBD5E1")     # light rule lines
HEAD_BG = colors.HexColor("#0F172A")  # table header background

PAGE_WIDTH, PAGE_HEIGHT = letter
MARGIN = 0.85 * inch
CONTENT_WIDTH = PAGE_WIDTH - 2 * MARGIN

# ── Inline markdown -> reportlab markup ───────────────────────────────────────

def inline(text: str) -> str:
    """Convert a span of markdown text to reportlab's mini-HTML markup."""
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<i>\1</i>", text)
    text = re.sub(r"`(.+?)`", r'<font face="Courier">\1</font>', text)
    return text

# ── Styles ────────────────────────────────────────────────────────────────────

def build_styles():
    base = getSampleStyleSheet()
    s = {}
    s["body"] = ParagraphStyle(
        "body", parent=base["Normal"], fontName="Helvetica", fontSize=10.5,
        leading=15, textColor=INK, spaceAfter=8, alignment=TA_LEFT,
    )
    s["h1"] = ParagraphStyle(
        "h1", parent=base["Normal"], fontName="Helvetica-Bold", fontSize=23,
        leading=27, textColor=INK, spaceBefore=4, spaceAfter=6,
    )
    s["h2"] = ParagraphStyle(
        "h2", parent=base["Normal"], fontName="Helvetica-Bold", fontSize=16,
        leading=20, textColor=ACCENT, spaceBefore=20, spaceAfter=8,
    )
    s["h3"] = ParagraphStyle(
        "h3", parent=base["Normal"], fontName="Helvetica-Bold", fontSize=12,
        leading=16, textColor=SUBTLE, spaceBefore=12, spaceAfter=6,
    )
    s["meta"] = ParagraphStyle(
        "meta", parent=s["body"], fontSize=10, textColor=SUBTLE, spaceAfter=4,
    )
    s["quote"] = ParagraphStyle(
        "quote", parent=s["body"], fontName="Helvetica-Oblique", fontSize=10,
        leading=14, textColor=INK, spaceAfter=3, leftIndent=0,
    )
    s["listitem"] = ParagraphStyle(
        "listitem", parent=s["body"], spaceAfter=4,
    )
    s["olitem"] = ParagraphStyle(
        "olitem", parent=s["body"], spaceAfter=4, spaceBefore=2,
        leftIndent=18, firstLineIndent=-18,
    )
    s["cell"] = ParagraphStyle(
        "cell", parent=s["body"], fontSize=9, leading=12, spaceAfter=0,
    )
    s["cellhead"] = ParagraphStyle(
        "cellhead", parent=s["cell"], fontName="Helvetica-Bold",
        textColor=colors.white,
    )
    return s

# ── Block builders ────────────────────────────────────────────────────────────

def quote_block(lines, styles):
    """Render consecutive > lines as one shaded box with a left accent bar."""
    inner = [Paragraph(inline(ln), styles["quote"]) for ln in lines]
    bar = Table(
        [[ "", inner ]],
        colWidths=[3, CONTENT_WIDTH - 3],
    )
    bar.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, 0), ACCENT),
        ("BACKGROUND", (1, 0), (1, 0), QUOTE_BG),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (1, 0), (1, 0), 10),
        ("RIGHTPADDING", (1, 0), (1, 0), 10),
        ("TOPPADDING", (1, 0), (1, 0), 7),
        ("BOTTOMPADDING", (1, 0), (1, 0), 7),
        ("LEFTPADDING", (0, 0), (0, 0), 0),
        ("RIGHTPADDING", (0, 0), (0, 0), 0),
    ]))
    return bar


def table_block(rows, styles):
    """Render a markdown table (list of cell-lists) as a styled Table."""
    ncols = max(len(r) for r in rows)
    data = []
    for r in rows:
        r = r + [""] * (ncols - len(r))
        data.append(r)

    header, *body = data
    header_cells = [Paragraph(inline(c), styles["cellhead"]) for c in header]
    body_cells = [
        [Paragraph(inline(c), styles["cell"]) for c in row] for row in body
    ]
    table_data = [header_cells] + body_cells

    col_w = CONTENT_WIDTH / ncols
    t = Table(table_data, colWidths=[col_w] * ncols, repeatRows=1)
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), HEAD_BG),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("LINEBELOW", (0, 0), (-1, -1), 0.5, RULE),
        ("LINEBELOW", (0, 0), (-1, 0), 1, HEAD_BG),
    ]
    for i in range(1, len(table_data)):
        if i % 2 == 0:
            style.append(("BACKGROUND", (0, i), (-1, i), QUOTE_BG))
    t.setStyle(TableStyle(style))
    return t

# ── Parser ────────────────────────────────────────────────────────────────────

ORDERED = re.compile(r"^\s*(\d+)\.\s+(.*)$")
BULLET = re.compile(r"^\s*[-*]\s+(.*)$")
TABLE_SEP = re.compile(r"^\s*\|?[\s:|-]+\|?\s*$")


def split_table_row(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in line.split("|")]


def parse(md_text, styles):
    flow = []
    lines = md_text.splitlines()
    i = 0
    n = len(lines)
    in_code = False

    para_buf = []
    quote_buf = []
    table_buf = []
    list_buf = []          # list of (kind, text); kind = "ol" or "ul"

    def flush_para():
        if para_buf:
            flow.append(Paragraph(inline(" ".join(para_buf)), styles["body"]))
            para_buf.clear()

    def flush_quote():
        if quote_buf:
            flow.append(quote_block(list(quote_buf), styles))
            flow.append(Spacer(1, 6))
            quote_buf.clear()

    def flush_table():
        if table_buf:
            flow.append(Spacer(1, 4))
            flow.append(table_block(list(table_buf), styles))
            flow.append(Spacer(1, 8))
            table_buf.clear()

    def flush_list():
        if not list_buf:
            return
        kind = list_buf[0][0]
        items = [
            ListItem(Paragraph(inline(t), styles["listitem"]), leftIndent=14)
            for _, t in list_buf
        ]
        flow.append(ListFlowable(
            items,
            bulletType="1" if kind == "ol" else "bullet",
            bulletColor=ACCENT,
            bulletFontName="Helvetica-Bold",
            leftIndent=16,
            spaceAfter=8,
        ))
        list_buf.clear()

    def flush_all():
        flush_para()
        flush_quote()
        flush_table()
        flush_list()

    while i < n:
        raw = lines[i]
        stripped = raw.strip()

        if stripped.startswith("```"):
            in_code = not in_code
            i += 1
            continue
        if in_code:
            i += 1
            continue

        if not stripped:
            flush_all()
            i += 1
            continue

        # Headings
        if stripped.startswith("### "):
            flush_all()
            flow.append(Paragraph(inline(stripped[4:]), styles["h3"]))
            i += 1
            continue
        if stripped.startswith("## "):
            flush_all()
            flow.append(Paragraph(inline(stripped[3:]), styles["h2"]))
            flow.append(HRFlowable(width="100%", thickness=0.6, color=RULE,
                                   spaceBefore=2, spaceAfter=8))
            i += 1
            continue
        if stripped.startswith("# "):
            flush_all()
            flow.append(Paragraph(inline(stripped[2:]), styles["h1"]))
            flow.append(HRFlowable(width="100%", thickness=1.4, color=ACCENT,
                                   spaceBefore=4, spaceAfter=12))
            i += 1
            continue

        # Blockquote
        if stripped.startswith(">"):
            flush_para()
            flush_table()
            flush_list()
            quote_buf.append(stripped.lstrip(">").strip())
            i += 1
            continue

        # Table
        if stripped.startswith("|"):
            flush_para()
            flush_quote()
            flush_list()
            if TABLE_SEP.match(stripped):
                i += 1
                continue
            table_buf.append(split_table_row(stripped))
            i += 1
            continue

        # Ordered list — render each item directly so the literal number from
        # the markdown is preserved (ListFlowable would restart at 1 every
        # time an item is broken up by context paragraphs and quotes).
        m = ORDERED.match(raw)
        if m:
            flush_all()
            num, text = m.group(1), m.group(2)
            flow.append(Paragraph(
                f'<b><font color="#2563EB">{num}.</font></b>&nbsp;&nbsp;'
                f"{inline(text)}",
                styles["olitem"],
            ))
            i += 1
            continue

        # Bullet list
        m = BULLET.match(raw)
        if m:
            flush_para()
            flush_quote()
            flush_table()
            if list_buf and list_buf[0][0] != "ul":
                flush_list()
            list_buf.append(("ul", m.group(1)))
            i += 1
            continue

        # Plain paragraph text. An indented line right after a list item is
        # context for that item, but rendering it as its own paragraph reads
        # fine, so flush the list first.
        flush_quote()
        flush_table()
        flush_list()
        para_buf.append(stripped)
        i += 1

    flush_all()
    return flow

# ── Page furniture ────────────────────────────────────────────────────────────

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(SUBTLE)
    canvas.drawString(MARGIN, 0.5 * inch, "YouTube Comment Analysis Report")
    canvas.drawRightString(
        PAGE_WIDTH - MARGIN, 0.5 * inch, f"Page {doc.page}"
    )
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.5)
    canvas.line(MARGIN, 0.62 * inch, PAGE_WIDTH - MARGIN, 0.62 * inch)
    canvas.restoreState()

# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    if len(sys.argv) < 2:
        sys.exit('Usage: python generate_pdf.py "<path-to-report.md>"')

    md_path = Path(sys.argv[1])
    if not md_path.is_file():
        sys.exit(f"ERROR: markdown file not found: {md_path}")

    pdf_path = md_path.with_suffix(".pdf")
    md_text = md_path.read_text(encoding="utf-8")

    styles = build_styles()
    story = parse(md_text, styles)

    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=letter,
        leftMargin=MARGIN, rightMargin=MARGIN,
        topMargin=0.85 * inch, bottomMargin=0.85 * inch,
        title="YouTube Comment Analysis Report",
    )
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    print(f"PDF written: {pdf_path}")


if __name__ == "__main__":
    main()
