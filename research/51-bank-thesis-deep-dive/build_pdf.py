#!/usr/bin/env python3
# 93 — Teacher's Revision PDF builder, THE 51 BANK THESIS.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# MECHANISM: fpdf2; logo head; Roman sections rendered from the MAGVS md;
# plates appended; resolving footers via {nb} alias; multi_cell always
# with new_x=LMARGIN (the pen gotcha: default RIGHT leaves zero width).
# DOCTRINE: Teacher's Edition format entire; tiers and lifts printed.
import os
from fpdf import FPDF, XPos, YPos
HERE = os.path.dirname(os.path.abspath(__file__))
md = open(os.path.join(HERE, "THE-51-BANK-THESIS-MAGVS.md")).read()
class PDF(FPDF):
    def footer(self):  # MECHANISM: resolving page numbers, house footer
        self.set_y(-15); self.set_font("DejaVu", "", 8)
        self.cell(0, 10, f"— {self.page_no()} of {{nb}} — | All Rights Reserved, "
                  "Without Prejudice | Flagpole of Claim and Coinage reserved", align="C")
pdf = PDF(); pdf.set_auto_page_break(True, 20)
pdf.add_font("DejaVu", "", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")
pdf.add_font("DejaVu", "B", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf")
pdf.add_font("DejaVu", "I", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")
pdf.add_page()
logo = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
if os.path.exists(logo): pdf.image(logo, x=85, w=40); pdf.ln(42)
for line in md.splitlines():
    line = line.strip()
    if not line: pdf.ln(3); continue
    if line.startswith("# "):
        pdf.set_font("DejaVu", "B", 17)
        pdf.multi_cell(0, 9, line[2:], new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
    elif line.startswith("## "):
        pdf.ln(4); pdf.set_font("DejaVu", "B", 13)
        pdf.multi_cell(0, 8, line[3:], new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    elif line.startswith("*") and line.endswith("*"):
        pdf.set_font("DejaVu", "I", 11)
        pdf.multi_cell(0, 6.5, line.strip("*"), new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
    else:
        pdf.set_font("DejaVu", "", 10.5)
        pdf.multi_cell(0, 6, line, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
import glob
for p in ["PLATE-I-THE-SEATS.png", "PLATE-II-TABVLA.png"] + sorted(os.path.basename(x) for x in glob.glob(os.path.join(HERE,"plates","PLATE-51-*.png"))):
    pdf.add_page(); pdf.image(os.path.join(HERE, "plates", p), x=15, w=180)
out = os.path.join(HERE, "THE-51-BANK-THESIS-MAGVS.pdf")
pdf.output(out); print(out, pdf.page_no(), "pages")
# Colophon: ARR/WP. Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
