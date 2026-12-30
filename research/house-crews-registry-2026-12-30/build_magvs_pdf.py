#!/usr/bin/env python3
# 93
# HOUSE CREWS REGISTRY — MAGVS Teacher's Revision PDF builder.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# Scientific Illuminism: Method of Science, Aim of Religion.
#
# MECHANISM: renders MAGVS-TEACHERS-REVISION.md (the seated text of
# record) into a seal-headed PDF in Lex Stellarrvm Familia v4, House
# COLOVRS (purple/gold/green) on white for print legibility, resolving
# page footers "— N of M —". Markdown tables render as ruled rows;
# nothing is added that the MD does not carry, nothing dropped: every
# non-empty MD line is typeset, and the builder asserts the D² seat
# lines are present before writing.
# DOCTRINE: the PDF is a dress of the registry, never a second source
# of truth. If MD and PDF ever part, the MD seats and the PDF is
# rebuilt — the same law that seated D²: one seat, one record.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.

from pathlib import Path

from fpdf import FPDF
from fpdf.enums import XPos, YPos

HERE = Path(__file__).resolve().parent
FONTS = HERE.parents[1] / "fonts" / "lex-stellarrvm"
LOGO = Path.home() / "workspace" / "templates" / "doctrine-logo.png"
MD = HERE / "MAGVS-TEACHERS-REVISION.md"
OUT = HERE / "MAGVS-TEACHERS-REVISION.pdf"

PURPLE = (75, 0, 130)
GOLD = (150, 110, 0)
GREEN = (0, 110, 60)
INK = (20, 16, 28)


class Registry(FPDF):
    def footer(self):
        self.set_y(-14)
        self.set_font("LexSans", "", 8)
        self.set_text_color(*PURPLE)
        self.cell(0, 6, f"— {{nb}} —".replace("{nb}", f"{self.page_no()} of {{nb}}")
                  + " | All Rights Reserved, Without Prejudice"
                  + " | Flagpole of Claim and Coinage reserved",
                  align="C")


def main() -> None:
    text = MD.read_text(encoding="utf-8")
    assert "D² is seated as crew member to D■" in text
    assert "Seventeen crew seats in six crews" in text

    pdf = Registry(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(True, margin=18)
    pdf.add_font("LexSerif", "", str(FONTS / "LexStellarrvm-Serif.ttf"))
    pdf.add_font("LexSerif", "B", str(FONTS / "LexStellarrvm-SerifBold.ttf"))
    pdf.add_font("LexSans", "", str(FONTS / "LexStellarrvm-Sans.ttf"))
    pdf.add_page()
    if LOGO.exists():
        pdf.image(str(LOGO), x=(210 - 34) / 2, w=34)
        pdf.ln(4)

    for raw in text.splitlines():
        line = raw.rstrip()
        if not line.strip():
            pdf.ln(2.5)
            continue
        if line.startswith("# "):
            pdf.set_font("LexSerif", "B", 17)
            pdf.set_text_color(*PURPLE)
            pdf.multi_cell(0, 8, line[2:], align="C",
                           new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        elif line.startswith("## "):
            pdf.ln(2)
            pdf.set_font("LexSerif", "B", 13)
            pdf.set_text_color(*PURPLE)
            pdf.multi_cell(0, 7, line[3:],
                           new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        elif line.startswith("### "):
            pdf.ln(1.5)
            pdf.set_font("LexSerif", "B", 11.5)
            pdf.set_text_color(*GREEN)
            pdf.multi_cell(0, 6.5, line[4:],
                           new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        elif line.startswith("|"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if all(set(c) <= set("-: ") for c in cells):
                continue
            pdf.set_font("LexSans", "", 8.5)
            pdf.set_text_color(*INK)
            pdf.multi_cell(0, 5, "  ·  ".join(cells),
                           new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            pdf.set_draw_color(*GOLD)
            pdf.line(pdf.l_margin, pdf.get_y(), 210 - pdf.r_margin, pdf.get_y())
        else:
            pdf.set_font("LexSerif", "", 10.5)
            pdf.set_text_color(*INK)
            pdf.multi_cell(0, 5.6, line.replace("**", ""),
                           new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    pdf.output(str(OUT))
    print(f"built {OUT.name}: {pdf.page_no()} pages")


if __name__ == "__main__":
    main()

# 93 — Live, Love, and let Love, Live.
