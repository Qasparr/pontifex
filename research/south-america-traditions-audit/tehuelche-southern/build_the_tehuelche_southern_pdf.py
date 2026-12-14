#!/usr/bin/env python3
# 93
# THE TEHUELCHE AND SOUTHERN AUDIT -- Teacher's Edition PDF builder (fpdf2).
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism: Method of Science, Aim of Religion.
# MECHANISM: render MAGVS-AUDIT.md + ABC/TABVLA/weighing summaries with
# Doctrine logo, resolving page footers (alias {nb}), DejaVu unicode.
# multi_cell pen: new_x=LMARGIN/new_y=NEXT explicit (house gotcha).
# DOCTRINE: Teacher's Edition format entire; Flagpole front and back;
# byte-exact SP-ARR-001 v1.2 invocation; EE-ARR-FR 1.2.
import os, re, shutil
from fpdf import FPDF
from fpdf.enums import XPos, YPos
HERE=os.path.dirname(os.path.abspath(__file__))
LOGO=os.path.expanduser("~/workspace/templates/doctrine-logo.png")
OUT=os.path.join(HERE,"THE-TEHUELCHE-AND-SOUTHERN-AUDIT-MAGVS.pdf")
class PDF(FPDF):
    def footer(self):
        self.set_y(-15); self.set_font("DejaVu","",8)
        self.cell(0,10,f"— {self.page_no()} of {{nb}} — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved",align="C")
def main():
    pdf=PDF(); pdf.set_auto_page_break(True,margin=20)
    pdf.add_font("DejaVu","", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")
    pdf.add_font("DejaVu","B","/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf")
    pdf.add_font("DejaVu","I","/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")
    pdf.add_page()
    if os.path.exists(LOGO):
        pdf.image(LOGO,x=85,w=40); pdf.ln(42)
    text=open(os.path.join(HERE,"MAGVS-AUDIT.md")).read()
    # append companion summaries so PDF stands alone
    for name in ("ABC-ANALYSIS.md","DEEP-DIVE.md","TABVLA.md","PONTIFEX-WEIGHING.md","VESTIGATOR-REPORT.md"):
        t=open(os.path.join(HERE,name)).read()
        text+="\n\n## APPENDIX — "+name+"\n"+t.split("---",1)[-1]
    for raw in text.splitlines():
        line=raw.strip()
        if not line or line=="---": pdf.ln(3); continue
        line=line.replace("**","").replace("[LOGO — the Doctrine's mark: ~/workspace/templates/doctrine-logo.png]","")
        if not line: continue
        if line.startswith("# "):
            pdf.set_font("DejaVu","B",17); s=line[2:]
        elif line.startswith("## "):
            pdf.set_font("DejaVu","B",13); s=line[3:]; pdf.ln(4)
        elif line.startswith("- ") or line.startswith("|"):
            pdf.set_font("DejaVu","",10); s=line
        else:
            pdf.set_font("DejaVu","",10.5); s=line
        pdf.multi_cell(0,6,s,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
    pdf.output(OUT)
    dest=os.path.expanduser("~/workspace/your_files/THE-TEHUELCHE-AND-SOUTHERN-AUDIT-MAGVS.pdf")
    shutil.copy(OUT,dest)
    print(OUT, pdf.page_no(), "pages; copied", dest)
if __name__=="__main__": main()
# 93 -- Live, Love, and let Love, Live.
