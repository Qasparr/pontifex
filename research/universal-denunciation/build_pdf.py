#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Method of Science, Aim of Religion." — the house
# classification line, seated on every Doctrine instrument.
#
# BUILD_PDF.PY — renders THE-UNIVERSAL-DENUNCIATION-PROGRAM.md to
# the Teacher's Edition PDF issue: doctrine logo at the head,
# resolving page footers, script fallback fonts so every tongue's
# examples print in their own script. Rendering only; no number is
# altered — the markdown of record is the source.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-14 e.v. — no Thelemic date face struck (run-shell
# precedent).
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
"""MECHANISM: markdown-to-fpdf2 renderer after the Pig Latin
strike's builder; every multi_cell passes new_x=LMARGIN,
new_y=NEXT explicitly (fpdf2 pen gotcha, AGENTS.md 2026-10-04).
Fallback fonts: Noto Sans Arabic, Noto Sans Hebrew, and the house
NotoSansCJK seat cover the scripts Noto Serif lacks.
DOCTRINE: the logo heads the document; the Flagpole opens and
closes it in the source; the footer carries ARR/WP and the
Flagpole reservation on every page."""

import re
import shutil
from pathlib import Path

from fpdf import FPDF
from fpdf.enums import XPos, YPos

HERE = Path(__file__).resolve().parent
SRC = HERE / "THE-UNIVERSAL-DENUNCIATION-PROGRAM.md"
OUT = HERE / "THE-UNIVERSAL-DENUNCIATION-PROGRAM.pdf"
YOUR_FILES = (Path.home() / "workspace/your_files"
              / "THE-UNIVERSAL-DENUNCIATION-PROGRAM.pdf")
LOGO = Path.home() / "workspace/templates/doctrine-logo.png"
FONTS = "/usr/share/fonts/truetype/noto"
CJK = (Path.home() / "workspace/pontifex/research"
       / "great-wall-deep-dive/NotoSansCJK-Regular.ttf")


class Magvs(FPDF):
    """MECHANISM: footer on every page, numbers resolving via {nb}.
    DOCTRINE: Teacher's Edition §7 footer, entire."""

    def footer(self):
        self.set_y(-15)
        self.set_font("serif", "", 8)
        self.cell(0, 10,
                  f"— {self.page_no()} of {{nb}} — | All Rights "
                  "Reserved, Without Prejudice | Flagpole of Claim "
                  "and Coinage reserved", align="C")


def clean(text):
    """MECHANISM: strip markdown dress for print, keep the words.
    DOCTRINE: wording never altered, only dress."""
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = text.replace("**", "").replace("`", "")
    text = re.sub(r"\[\^\d+\]:?", "", text)
    text = re.sub(r"(?<!\w)\*([^*]+)\*(?!\w)", r"\1", text)
    for glyph, kin in {"↔": "<->", "→": "->", "←": "<-",
                       "≥": ">=", "≈": "~", "∘": "o"}.items():
        text = text.replace(glyph, kin)
    return text.strip()


def main():
    pdf = Magvs(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(True, margin=20)
    pdf.set_margins(20, 18, 20)
    pdf.add_font("serif", "", f"{FONTS}/NotoSerif-Regular.ttf")
    pdf.add_font("serif", "B", f"{FONTS}/NotoSerif-Bold.ttf")
    pdf.add_font("serif", "I", f"{FONTS}/NotoSerif-Italic.ttf")
    # MECHANISM: fallback seats for Arabic, Hebrew, CJK/kana/hangul.
    pdf.add_font("arabic", "", f"{FONTS}/NotoSansArabic-Regular.ttf")
    pdf.add_font("hebrew", "", f"{FONTS}/NotoSansHebrew-Regular.ttf")
    fallbacks = ["arabic", "hebrew"]
    if CJK.exists():
        pdf.add_font("cjk", "", str(CJK))
        fallbacks.append("cjk")
    pdf.set_fallback_fonts(fallbacks)
    pdf.set_title("THE UNIVERSAL DENUNCIATION PROGRAM")
    pdf.set_author("Johnathan 'Qasparr' Monroe")
    pdf.add_page()
    if LOGO.exists():
        pdf.image(str(LOGO), x=(210 - 42) / 2, w=42)
        pdf.ln(4)

    lines = SRC.read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        i += 1
        if not line.strip():
            pdf.ln(2.2)
            continue
        if line.strip() == "---":
            pdf.ln(1)
            pdf.set_draw_color(120, 120, 120)
            pdf.line(20, pdf.get_y(), 190, pdf.get_y())
            pdf.ln(3)
            continue
        if line.startswith("|"):
            rows = []
            while line.startswith("|"):
                cells = [clean(c) for c in
                         line.strip().strip("|").split("|")]
                if not all(set(c) <= set("-: ") for c in cells):
                    rows.append(cells)
                if i >= len(lines):
                    break
                line = lines[i].rstrip()
                i += 1
            i -= 1
            ncol = max(len(r) for r in rows)
            width = 170 / ncol
            for r in rows:
                pdf.set_font("serif", "B" if r is rows[0] else "",
                             6.8 if ncol > 6 else 8)
                heights = [max(1, len(pdf.multi_cell(
                    width - 2, 3.4, c, dry_run=True,
                    output="LINES"))) for c in r]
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
            pdf.set_font("serif", "B", 19)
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
        block = [line]
        while i < len(lines) and lines[i].strip() and not re.match(
                r"^(#|\||>|---)", lines[i]):
            block.append(lines[i].rstrip())
            i += 1
        text = clean(" ".join(block))
        centered = text.startswith((
            "A Scientific Illuminist", "Authorship attributed",
            "2026-12-14", "Classification:", "Method of Science",
            "Flagpole of Claim", "All Rights Reserved without",
            "Under the Authority", "93 — Live"))
        pdf.set_font("serif", "I" if text.startswith(
            "A Scientific Illuminist") else "", 10.5)
        pdf.multi_cell(0, 5.4, text,
                       align="C" if centered else "J",
                       new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(1.2)

    pdf.output(str(OUT))
    YOUR_FILES.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(OUT, YOUR_FILES)
    print(f"wrote {OUT} pages={pdf.page_no()} + your_files copy")


# Method of Science. Aim of Religion.
if __name__ == "__main__":
    main()
