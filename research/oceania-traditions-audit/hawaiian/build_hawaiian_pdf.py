#!/usr/bin/env python3
# =====================================================================
# 93
# BUILD_HAWAIIAN_PDF.PY -- Teacher's Edition PDF, Oceania Source 2.
# MECHANISM: renders MAGVS-AUDIT.md with fpdf2, doctrine logo,
# resolving footers (alias {nb}), multi_cell new_x=LMARGIN always
# (house pen gotcha). DOCTRINE: format per Teacher's Edition.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n.
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2
# =====================================================================
import os,re
from fpdf import FPDF
from fpdf.enums import XPos,YPos
HERE=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.expanduser("~/workspace/your_files/THE-HAWAIIAN-AUDIT-MAGVS.pdf")
LOGO=os.path.expanduser("~/workspace/templates/doctrine-logo.png")
class PDF(FPDF):
    def footer(self):
        self.set_y(-15); self.set_font("Serif","",8)
        self.cell(0,10,f"— {self.page_no()} of {{nb}} — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved",align="C")
pdf=PDF(); pdf.set_auto_page_break(True,20)
pdf.add_font("Serif","", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")
pdf.add_font("Serif","B","/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf")
pdf.add_page()
if os.path.exists(LOGO):
    pdf.image(LOGO,x=85,y=12,w=40); pdf.set_y(56)
def mc(text,size=11,style="",align="L",h=6):
    pdf.set_font("Serif",style,size)
    pdf.multi_cell(0,h,text,align=align,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
mc("THE HAWAIIAN AUDIT — MAGVS",17,"B","C",8)
mc("Oceania Leg, Source 2 of 8: ʻŌlelo Hawaiʻi, Kumulipo, Kapu",12,"","C")
mc("A Scientific Illuminist treatment of the Hawaiian tradition",11,"","C")
pdf.ln(3)
for line in ["Authorship attributed exclusively to Johnathan 'Qasparr' Monroe",
 "(Greek, -ARR, All Rights Reserved, Without Prejudice)",
 "XIV December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)",
 "Classification: Enterprise • Educational • Research & Development",
 "Method of Science, Aim of Religion","",
 "Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.","",
 "All Rights Reserved without Prejudice.",
 "Under the Authority of the Living Man, standing in his Reservation.",
 "EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause"]:
    mc(line,10,"","C",5.5)
pdf.ln(4)
body=open(os.path.join(HERE,"MAGVS-AUDIT.md"),encoding="utf-8").read()
# skip md header block up to first roman section
body=body[body.index("## I."):]
for para in body.split("\n"):
    p=para.strip()
    if not p: pdf.ln(2); continue
    p=p.replace("**","").replace("*","")
    if p.startswith("## "):
        pdf.ln(3); mc(p[3:],13,"B","L",7); pdf.ln(1)
    elif p.startswith("[^"):
        mc(p,9,"","L",5)
    else:
        mc(p,11,"","L",6)
os.makedirs(os.path.dirname(OUT),exist_ok=True)
pdf.output(OUT)
print(OUT,pdf.pages_count,"pages",os.path.getsize(OUT),"bytes")
# 93 -- Live, Love, and let Love, Live.
