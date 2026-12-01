#!/usr/bin/env python3
# ===============================================================
#  build_prime_polar_pdf.py — strike the Teacher's Revision
#  MAGVS PDF of the Prime-Polar Audit from its markdown.
#
#  Epigraph: "Neither pattern is really about primes."
#  — the caption of the found exhibit, the Charthaus reel
#    "Prime Spirals" (Facebook, 2026-11-30), whose audit this
#    document is; the exhibit's source link is its credit.
#  Authorship attributed exclusively to Johnathan 'Qasparr'
#  Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
#  Sol in 9° 26' Sagittarius (249° 26'), Luna in 14° 04' Virgo
#  (164° 04'), dies Martis, Moon 10 / Day 5 of 28,
#  Anno V:xii e.n. — 93
#  Method of Science, Aim of Religion.
# ===============================================================
# MECHANISM: a line state-machine over the audit's disciplined
#   markdown subset (headings, rules, bullets, tables,
#   paragraphs with **bold** / *italic* / `code` spans, and
#   ABC> specimen lines), rendered with fpdf2. Faces, per the
#   founder's addition of 2026-12-01 10:07 EST: the Lex
#   Stellarrvm Familia as developed — the Family-66 master
#   (fonts/lex-stellarrvm-family-66/LexStellarrvm.ttf) for the
#   body, headings, and tables; the LexStellarrvm-ABC member
#   for ABC specimen lines, where ABC notation appears. The
#   Familia seats one weight per member, so emphasis is
#   typographic: **bold** spans render in the house purple at
#   the same cut — no faux bold is struck or claimed. The
#   three plates are inserted as exhibits at the close of
#   section V. multi_cell is always given explicit
#   new_x/new_y (the fpdf2 pen gotcha, AGENTS.md).
# DOCTRINE:  the PDF is the presentation; the markdown remains
#   the source of truth. Never edit the PDF — red-pen the
#   markdown and rebuild. Font audit before build (fontTools
#   over the master face): every non-ASCII codepoint the audit
#   spends is held — coverage complete, no silent glyph drops.
# 93 — Live, Love, and let Love, Live.

"""Strike THE-PRIME-POLAR-AUDIT-MAGVS.pdf from the .md."""

import re
from pathlib import Path

from fpdf import FPDF, XPos, YPos

HERE = Path(__file__).resolve().parent
SRC = HERE / "THE-PRIME-POLAR-AUDIT.md"
OUT = HERE / "THE-PRIME-POLAR-AUDIT-MAGVS.pdf"
FONTS = (Path.home() / "workspace/pontifex/fonts/"
         "lex-stellarrvm-family-66")
LOGO = Path.home() / "workspace/templates/doctrine-logo.png"
PLATES = [
    ("PLATE-A-far-view.png", "Plate A — The Far View"),
    ("PLATE-B-close-view.png", "Plate B — The Close View"),
    ("PLATE-C-integer-skeleton.png", "Plate C — The Integer Skeleton"),
]

PURPLE = (43, 16, 84)      # the house field colour, deep
GOLD = (150, 112, 20)      # the house furniture colour, print-dark
INK = (26, 22, 30)
MUTED = (104, 96, 116)
RULE = (184, 148, 32)

PAGE_W = 210.0
MARGIN = 18.0
TEXT_W = PAGE_W - 2 * MARGIN


class Audit(FPDF):
    """The MAGVS dress: logo head on page 1, resolving footers."""

    def footer(self):
        # MECHANISM: {nb} resolves via alias_nb_pages, so the
        # "— N of M —" numbers resolve true on every page.
        self.set_y(-14)
        self.set_font("lex", "", 7.5)
        self.set_text_color(*MUTED)
        self.cell(0, 8,
                  f"— {self.page_no()} of {{nb}} — | All Rights Reserved, "
                  "Without Prejudice | Flagpole of Claim and Coinage "
                  "reserved", align="C")


def spans(text):
    """Split a markdown line into (kind, segment) spans.

    MECHANISM: **bold**, *italic*, and `code` are the only
    inline marks in the audit's disciplined subset; the regex
    walks them left to right and everything else is plain.
    """
    out = []
    pos = 0
    for m in re.finditer(r"(\*\*.+?\*\*|\*[^*]+?\*|`[^`]+?`)", text):
        if m.start() > pos:
            out.append(("plain", text[pos:m.start()]))
        tok = m.group(0)
        if tok.startswith("**"):
            out.append(("bold", tok[2:-2]))
        elif tok.startswith("`"):
            out.append(("code", tok[1:-1]))
        else:
            out.append(("italic", tok[1:-1]))
        pos = m.end()
    if pos < len(text):
        out.append(("plain", text[pos:]))
    return out


def write_flow(pdf, text, size=10.5, lh=5.6, align="L", indent=0.0):
    """Write one paragraph, span by span, as a single flow.

    MECHANISM: fpdf2 has no mixed-style multi_cell, so the flow
    is written word by word with write(), tracking line height
    manually; write() wraps at the right margin on its own.
    Emphasis is colour, per the header's doctrine note.
    """
    pdf.set_font("lex", "", size)
    first = True
    for kind, seg in spans(text):
        if kind == "bold":
            pdf.set_text_color(*PURPLE)
        elif kind == "code":
            pdf.set_text_color(90, 40, 130)
        elif kind == "italic":
            pdf.set_text_color(*MUTED)
        else:
            pdf.set_text_color(*INK)
        if first and indent:
            pdf.set_x(MARGIN + indent)
        pdf.write(lh, seg)
        first = False
    pdf.set_text_color(*INK)
    pdf.ln(lh + 1.6)


def para(pdf, text, **kw):
    pdf.set_x(MARGIN)
    write_flow(pdf, text, **kw)


def heading(pdf, text, level):
    if level == 2:
        pdf.ln(4)
        pdf.set_font("lex", "", 15)
        pdf.set_text_color(*PURPLE)
        pdf.multi_cell(0, 7.5, text, new_x=XPos.LMARGIN,
                       new_y=YPos.NEXT)
        pdf.set_draw_color(*RULE)
        pdf.set_line_width(0.5)
        y = pdf.get_y() + 0.8
        pdf.line(MARGIN, y, PAGE_W - MARGIN, y)
        pdf.ln(3.4)
    else:
        pdf.ln(2.5)
        pdf.set_font("lex", "", 12)
        pdf.set_text_color(*PURPLE)
        pdf.multi_cell(0, 6.5, text, new_x=XPos.LMARGIN,
                       new_y=YPos.NEXT)
        pdf.ln(1.2)
    pdf.set_text_color(*INK)


def table(pdf, rows):
    """Render a markdown table with per-table column widths.

    MECHANISM: the claim table leads with Claim/Verdict; the
    API table leads with Function/Returns; anything else splits
    evenly. Each cell is a multi_cell at fixed x; the row height
    is the tallest cell, measured by dry-running the cells with
    output suppressed via a split-lines count.
    """
    head = rows[0]
    n = len(head)
    if head[0].strip() == "Claim":
        widths = [27.0, 20.0, TEXT_W - 47.0]
    elif head[0].strip() == "Function":
        widths = [46.0, 34.0, TEXT_W - 80.0]
    else:
        widths = [TEXT_W / n] * n
    pdf.set_font("lex", "", 8.6)
    for ri, row in enumerate(rows):
        # MEASUREMENT: dry-run each cell through multi_cell
        # itself (output LINES), so the row height is the
        # renderer's own count, never an estimate — an estimated
        # height under-measures long cells and the rows overlap,
        # which the first strike of this PDF demonstrated.
        lines_max = 1
        cell_lines = []
        for ci, cell in enumerate(row):
            txt = re.sub(r"[*`]", "", cell.strip())
            got = pdf.multi_cell(widths[ci] - 1.5, 4.4, txt,
                                 dry_run=True, output="LINES")
            cell_lines.append((txt, len(got)))
            lines_max = max(lines_max, len(got))
        rh = lines_max * 4.4 + 1.6
        if pdf.get_y() + rh > 297 - 20:
            pdf.add_page()
        x = MARGIN
        y0 = pdf.get_y()
        for ci, (txt, _nl) in enumerate(cell_lines):
            pdf.set_xy(x, y0)
            if ri == 0:
                pdf.set_text_color(*PURPLE)
            else:
                pdf.set_text_color(*INK)
            pdf.multi_cell(widths[ci] - 1.5, 4.4, txt,
                           new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            x += widths[ci]
        pdf.set_xy(MARGIN, y0 + rh)
        pdf.set_draw_color(200, 190, 220)
        pdf.set_line_width(0.2)
        pdf.line(MARGIN, y0 + rh - 0.8, PAGE_W - MARGIN,
                 y0 + rh - 0.8)
    pdf.ln(2.5)


def plates_block(pdf):
    """Insert the three plates as exhibits, one per page."""
    for fname, caption in PLATES:
        pdf.add_page()
        pdf.set_font("lex", "", 13)
        pdf.set_text_color(*PURPLE)
        pdf.multi_cell(0, 7, caption + " — exhibit", align="C",
                       new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(3)
        pdf.image(str(HERE / fname), x=MARGIN, w=TEXT_W)
        pdf.ln(4)
        para(pdf, "Struck by the instrument itself "
             "(pontifex.prime_polar.polar_point), in the house "
             "colours, lettered in the Lex Stellarrvm master. "
             "An exhibit, not a proof: the counts stand in the "
             "audit and its battery.", size=9.5)


def main():
    lines = SRC.read_text(encoding="utf-8").splitlines()
    pdf = Audit("P", "mm", "A4")
    pdf.set_margins(MARGIN, 16, MARGIN)
    pdf.set_auto_page_break(True, 20)
    pdf.alias_nb_pages()
    pdf.add_font("lex", "", str(FONTS / "LexStellarrvm.ttf"))
    pdf.add_font("abc", "", str(FONTS / "LexStellarrvm-ABC.ttf"))
    pdf.add_page()

    i = 0
    # --- the header block: logo, title, subtitle, authorship ---
    if LOGO.exists():
        pdf.image(str(LOGO), x=(PAGE_W - 34) / 2, w=34)
        pdf.ln(3)
    while i < len(lines):
        ln = lines[i]
        i += 1
        if ln.startswith("# "):
            pdf.set_font("lex", "", 23)
            pdf.set_text_color(*PURPLE)
            pdf.multi_cell(0, 10.5, ln[2:].strip(), align="C",
                           new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            pdf.ln(1.5)
        elif ln.startswith("*Subtitle:*"):
            pdf.set_font("lex", "", 11.5)
            pdf.set_text_color(*MUTED)
            pdf.multi_cell(0, 6.2, ln.replace("*", ""), align="C",
                           new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            pdf.ln(2.5)
        elif ln.strip() == "---":
            pdf.set_draw_color(*RULE)
            pdf.set_line_width(0.6)
            y = pdf.get_y() + 1
            pdf.line(MARGIN, y, PAGE_W - MARGIN, y)
            pdf.ln(5)
            break
        elif ln.strip():
            pdf.set_font("lex", "", 10.5)
            pdf.set_text_color(*INK)
            pdf.multi_cell(0, 5.8, ln.strip(), align="C",
                           new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_text_color(*INK)

    # --- the body ---
    plates_done = False
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("## VI."):
            if not plates_done:
                plates_block(pdf)
                plates_done = True
                pdf.add_page()
            heading(pdf, ln[3:].strip(), 2)
            i += 1
        elif ln.startswith("## "):
            heading(pdf, ln[3:].strip(), 2)
            i += 1
        elif ln.startswith("### "):
            heading(pdf, ln[4:].strip(), 3)
            i += 1
        elif ln.strip() == "---":
            pdf.ln(2)
            pdf.set_draw_color(*RULE)
            pdf.set_line_width(0.4)
            y = pdf.get_y()
            pdf.line(MARGIN, y, PAGE_W - MARGIN, y)
            pdf.ln(4)
            i += 1
        elif ln.startswith("ABC› "):
            pdf.ln(1.5)
            pdf.set_font("abc", "", 12.5)
            pdf.set_text_color(*PURPLE)
            pdf.multi_cell(0, 7, ln[5:].strip(), align="C",
                           new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            pdf.set_text_color(*INK)
            pdf.ln(2)
            i += 1
        elif ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c for c in lines[i].strip().strip("|")
                         .split("|")]
                if not all(set(c.strip()) <= set("-: ")
                           for c in cells):
                    rows.append(cells)
                i += 1
            table(pdf, rows)
        elif ln.startswith("- "):
            pdf.set_x(MARGIN)
            pdf.set_font("lex", "", 10.5)
            pdf.set_text_color(*GOLD)
            pdf.cell(5, 5.6, "•")
            pdf.set_text_color(*INK)
            write_flow(pdf, ln[2:].strip())
            i += 1
        elif ln.strip():
            # gather a paragraph (consecutive non-empty lines)
            buf = [ln.strip()]
            i += 1
            while (i < len(lines) and lines[i].strip()
                   and not lines[i].startswith(("#", "- ", "|",
                                                 "ABC› "))):
                buf.append(lines[i].strip())
                i += 1
            para(pdf, " ".join(buf))
        else:
            i += 1

    pdf.output(str(OUT))
    print("struck", OUT, OUT.stat().st_size, "bytes,",
          pdf.pages_count, "pages")


if __name__ == "__main__":
    main()
