#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Method of Science. Aim of Religion."
# BUILD_PDF.PY -- Teacher's Edition MAGVS PDF, Africa Source 8.
# MECHANISM: fpdf2, DejaVu faces (click/IPA glyphs), logo head,
# resolving footers -- N of M -- via alias, multi_cell new_x/new_y
# explicit (2026-10-04 gotcha). Instruments concatenated in order.
# DOCTRINE: header spec, Flagpole front/back, SP-ARR-001 v1.2,
# EE-ARR-FR 1.2, Roman sections in instruments, colophon, 93.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n.
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import os, sys
sys.path.insert(0, "/tmp/pylibs")
from fpdf import FPDF, XPos, YPos
HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
OUT = os.path.expanduser("~/workspace/your_files/THE-CLICK-AND-PHONATION-COURSES-AUDIT-MAGVS.pdf")
LOCAL = os.path.join(HERE, "THE-CLICK-AND-PHONATION-COURSES-AUDIT-MAGVS.pdf")
class Audit(FPDF):
    def footer(self):
        self.set_y(-15); self.set_font("dejavu", "", 7); self.set_text_color(85,85,85)
        self.cell(0, 10, f"— {self.page_no()} of {{nb}} — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved", align="C")
pdf = Audit(); pdf.set_auto_page_break(True, 20); pdf.alias_nb_pages()
pdf.add_font("dejavu", "", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")
pdf.add_font("dejavu", "B", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf")
pdf.add_page()
if os.path.exists(LOGO):
    pdf.image(LOGO, x=75, w=60); pdf.ln(4)
for name in ["MAGVS-AUDIT.md","CLAIMS-FROZEN.md","CORPUS-SEAT.md","TABVLA.md",
             "PONTIFEX-WEIGHING.md","ABC-ANALYSIS.md","VESTIGATOR-REPORT.md"]:
    text = open(os.path.join(HERE, name), encoding="utf-8").read()
    for line in text.splitlines():
        line = line.rstrip()
        if not line: pdf.ln(3); continue
        if line.startswith("# "):
            pdf.set_font("dejavu","B",15); pdf.set_text_color(75,0,130)
            pdf.multi_cell(0,8,line[2:],new_x=XPos.LMARGIN,new_y=YPos.NEXT); pdf.set_text_color(26,26,26)
        elif line.startswith("## "):
            pdf.ln(2); pdf.set_font("dejavu","B",12)
            pdf.multi_cell(0,7,line[3:],new_x=XPos.LMARGIN,new_y=YPos.NEXT)
        else:
            pdf.set_font("dejavu","B" if line.startswith("**") else "",9.5)
            pdf.multi_cell(0,5.2,line.replace("**",""),new_x=XPos.LMARGIN,new_y=YPos.NEXT)
    pdf.add_page()
pdf.output(LOCAL); pdf.output(OUT)
print("pages", pdf.page_no(), OUT, os.path.getsize(OUT))
