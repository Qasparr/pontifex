#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Method of Science, Aim of Religion." — the house
# classification line, seated on every Doctrine instrument.
#
# BUILD_MAGVS_PDF.PY — THE PSYCHIC HEALING PATTERN MAGVS (founder tap
# 2026-12-14 15:44 EST, seat-and-locate first): render THE-PSYCHIC-HEALING-PATTERN-MAGVS.md to the Teacher's
# Edition PDF issue with the doctrine logo at the head and resolving
# page footers. Rendering only; no measurement is re-run here and no
# number is altered — the markdown of record is the source.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 43' Sagittarius, dies Lunae, Moon 10 / Day 18 of 28,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
"""MECHANISM: a small markdown-to-fpdf2 renderer. Headings, tables
(as ruled text rows), blockquotes, lists, and paragraphs are laid
out in Noto Serif (Unicode-complete for °, ρ, §, —, ×). Every
multi_cell passes new_x=LMARGIN, new_y=NEXT explicitly: fpdf2's
default leaves the pen at the right margin and a chained
multi_cell then dies on zero width (AGENTS.md, 2026-10-04).
Footers use the {nb} alias so "— N of M —" resolves.
DOCTRINE: the logo heads the document; the Flagpole opens and
closes it in the source text; the footer carries ARR/WP and the
Flagpole reservation on every page."""

import re
from pathlib import Path

from fpdf import FPDF
from fpdf.enums import XPos, YPos

HERE = Path(__file__).resolve().parent
SRC = HERE / "THE-PSYCHIC-HEALING-PATTERN-MAGVS.md"
OUT = Path.home() / "workspace/your_files/THE-PSYCHIC-HEALING-PATTERN-MAGVS.pdf"
LOGO = Path.home() / "workspace/templates/doctrine-logo.png"
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"


class Magvs(FPDF):
    """MECHANISM: footer on every page, numbers resolving via {nb}.
    DOCTRINE: '— N of M — | All Rights Reserved, Without Prejudice |
    Flagpole of Claim and Coinage reserved' (Teacher's Edition §7)."""

    def footer(self):
        self.set_y(-15)
        self.set_font("serif", "", 8)
        self.cell(0, 10,
                  f"— {self.page_no()} of {{nb}} — | All Rights Reserved, "
                  "Without Prejudice | Flagpole of Claim and Coinage reserved",
                  align="C")


def clean(text: str) -> str:
    """MECHANISM: strip markdown emphasis/code/link syntax for print,
    keep the words. DOCTRINE: wording is never altered, only dress."""
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = text.replace("**", "").replace("`", "")
    text = re.sub(r"(?<!\w)\*([^*]+)\*(?!\w)", r"\1", text)
    # MECHANISM: glyphs Noto Serif lacks print as their ASCII kin;
    # the markdown of record keeps the true glyphs.
    for glyph, kin in {"↔": "<->", "→": "->", "←": "<-",
                       "≥": ">=", "≈": "~", "≠": "!=", "⟨": "<",
                       "⟩": ">", "−": "-", "∥": "||", "⟷": "<->"}.items():
        text = text.replace(glyph, kin)
    return text.strip()


def main() -> None:
    pdf = Magvs(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(True, margin=20)
    pdf.set_margins(20, 18, 20)
    pdf.add_font("serif", "", SERIF)
    pdf.add_font("serif", "B", SERIF_B)
    pdf.add_font("serif", "I", SERIF_I)
    pdf.set_title("THE PSYCHIC HEALING PATTERN — MAGVS Teacher's Revision")
    pdf.set_author("Johnathan 'Qasparr' Monroe")
    pdf.add_page()

    # MECHANISM: doctrine logo centered above the title block.
    # DOCTRINE: the Architect's chosen mark heads every document.
    if LOGO.exists():
        pdf.image(str(LOGO), x=(210 - 42) / 2, w=42)
        pdf.ln(4)

    lines = SRC.read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        i += 1
        if line.startswith("<!--") or line.startswith("![Doctrine logo"):
            continue
        m_img = re.match(r"!\[([^\]]*)\]\((plates/[^)]+)\)", line)
        if m_img:
            img = HERE / m_img.group(2)
            if img.exists():
                if pdf.get_y() > 170:
                    pdf.add_page()
                pdf.image(str(img), x=25, w=160)
                pdf.ln(3)
            continue
        if not line.strip():
            pdf.ln(2.2)
            continue
        if line.strip() == "---":
            pdf.ln(1)
            pdf.set_draw_color(120, 120, 120)
            pdf.line(20, pdf.get_y(), 190, pdf.get_y())
            pdf.ln(3)
            continue
        if line.startswith("|"):  # table block: ruled text rows
            rows = []
            while line.startswith("|"):
                cells = [clean(c) for c in line.strip().strip("|").split("|")]
                if not all(set(c) <= set("-: ") for c in cells):
                    rows.append(cells)
                if i >= len(lines):
                    break
                line = lines[i].rstrip()
                i += 1
            i -= 1  # reprocess the non-table line
            ncol = max(len(r) for r in rows)
            width = 170 / ncol
            for r in rows:
                pdf.set_font("serif", "B" if r is rows[0] else "", 7.2)
                # MECHANISM: row height from the tallest cell.
                heights = []
                for c in r:
                    heights.append(max(1, len(pdf.multi_cell(
                        width - 2, 3.4, c, dry_run=True,
                        output="LINES"))))
                h = max(heights) * 3.4 + 1.2
                if pdf.get_y() + h > 277:
                    pdf.add_page()
                x0, y0 = pdf.get_x(), pdf.get_y()
                for j, c in enumerate(r):
                    pdf.set_xy(x0 + j * width, y0)
                    pdf.multi_cell(width - 1, 3.4, c,
                                   new_x=XPos.RIGHT, new_y=YPos.TOP)
                pdf.set_xy(x0, y0 + h)
                pdf.set_draw_color(190, 190, 190)
                pdf.line(20, pdf.get_y(), 190, pdf.get_y())
            pdf.ln(2)
            continue
        if line.startswith("# "):
            pdf.set_font("serif", "B", 20)
            pdf.multi_cell(0, 9, clean(line[2:]), align="C",
                           new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            pdf.ln(2)
            continue
        if line.startswith("## "):
            pdf.ln(3)
            pdf.set_font("serif", "B", 13)
            pdf.multi_cell(0, 6.5, clean(line[3:]),
                           new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            pdf.ln(1)
            continue
        if line.startswith("> "):
            pdf.set_font("serif", "I", 10)
            pdf.set_x(28)
            pdf.multi_cell(154, 5.2, clean(line[2:]),
                           new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            continue
        # MECHANISM: gather a paragraph / list item across wrapped lines.
        block = [line]
        while i < len(lines) and lines[i].strip() and not re.match(
                r"^(#|\||>|---)", lines[i]):
            block.append(lines[i].rstrip())
            i += 1
        text = clean(" ".join(block))
        italic = text.startswith("A Scientific Illuminist audit")
        pdf.set_font("serif", "I" if italic else "", 10.5)
        align = "C" if italic or text.startswith(
            ("Authorship attributed", "XIV day of December",
             "Classification:", "Method of Science",
             "Flagpole of Claim", "All Rights Reserved without",
             "Under the Authority", "EE-ARR-FR")) else "J"
        pdf.multi_cell(0, 5.4, text, align=align,
                       new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(1.2)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    pdf.output(str(OUT))
    print(f"wrote {OUT} pages={pdf.page_no()}")

# Method of Science. Aim of Religion.
if __name__ == "__main__":
    main()
