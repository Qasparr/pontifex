#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# BUILD_THE_INUIT_YUPIK_PDF.PY — North America Source 7 Teacher's Edition
# MAGVS PDF. MECHANISM: fpdf2, Familia faces, logo head, resolving
# footers, missing glyphs marked base+[U+XXXX] never silent;
# multi_cell new_x/new_y explicit (2026-10-04 gotcha).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
import os, unicodedata
from fontTools.ttLib import TTFont
from fpdf import FPDF, XPos, YPos
HERE=os.path.dirname(os.path.abspath(__file__))
F66=os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm-family-66")
SHELF=os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm")
LOGO=os.path.expanduser("~/workspace/templates/doctrine-logo.png")
OUT_LOCAL=os.path.join(HERE,"THE-INUIT-YUPIK-AUDIT-MAGVS.pdf")
OUT_YOUR=os.path.expanduser("~/workspace/your_files/THE-INUIT-YUPIK-AUDIT-MAGVS.pdf")
CMAP=set()
for n in ("LexStellarrvm.ttf","LexStellarrvm-Hebrew.ttf"):
    f=TTFont(os.path.join(F66,n)); CMAP|=set(f.getBestCmap()); f.close()
def subst(s):
    out=[]
    for ch in s:
        if ord(ch) in CMAP or ch in "\n\t": out.append(ch)
        else:
            base="".join(c for c in unicodedata.normalize("NFD",ch) if unicodedata.category(c)!="Mn")
            out.append(f"{base}[U+{ord(ch):04X}]" if base and all(ord(c) in CMAP for c in base) else f"[U+{ord(ch):04X}]")
    return "".join(out)
class Audit(FPDF):
    def footer(self):
        self.set_y(-14); self.set_font("fam","",8); self.set_text_color(0x55,0x55,0x55)
        self.cell(0,8,f"— {self.page_no()} of {{nb}} — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved",align="C")
pdf=Audit("P","mm","Letter"); pdf.set_auto_page_break(True,margin=18); pdf.set_margins(20,18,20)
pdf.add_font("fam","",os.path.join(F66,"LexStellarrvm.ttf"))
pdf.add_font("fam","B",os.path.join(SHELF,"LexStellarrvm-SerifBold.ttf"))
pdf.add_font("fam","I",os.path.join(SHELF,"LexStellarrvm-Oblique.ttf"))
pdf.add_font("heb","",os.path.join(F66,"LexStellarrvm-Hebrew.ttf")); pdf.set_fallback_fonts(["heb"])
def para(text,size=10.5,style="",align="L",space=2.0):
    text=subst(text.replace("**","").replace("`","")).strip()
    if not text: return
    pdf.set_font("fam",style,size); pdf.set_text_color(0x1A,0x1A,0x1A)
    pdf.multi_cell(0,5.4,text,new_x=XPos.LMARGIN,new_y=YPos.NEXT,align=align); pdf.ln(space)
def render(fname,first=False):
    lines=open(os.path.join(HERE,fname),encoding="utf-8").read().splitlines()
    if not first: pdf.add_page()
    buf=[]
    def flush():
        if buf: para(" ".join(buf)); buf.clear()
    for ln in lines:
        s=ln.strip()
        if s.startswith("[LOGO"):
            flush()
            if os.path.exists(LOGO):
                pdf.image(LOGO,x=(210-34)/2,w=34); pdf.ln(3)
        elif s.startswith("# "): flush(); para(s[2:],16,"B","C",3)
        elif s.startswith("## "): flush(); para(s[3:],13,"B","L",2.5)
        elif s.startswith("### "): flush(); para(s[4:],11.5,"B")
        elif s=="---": flush(); pdf.ln(2)
        elif s=="": flush()
        elif s.startswith("|"): flush(); para(s,8.5)
        else: buf.append(s)
    flush()
pdf.add_page()
render("MAGVS-AUDIT.md",first=True)
for f in ["CLAIMS-FROZEN.md","CORPUS-SEAT.md","TABVLA.md","VESTIGATOR-REPORT.md","ABC-ANALYSIS.md","DEEP-DIVE.md","PONTIFEX-WEIGHING.md"]:
    render(f)
pdf.output(OUT_LOCAL)
os.makedirs(os.path.dirname(OUT_YOUR),exist_ok=True)
import shutil; shutil.copyfile(OUT_LOCAL,OUT_YOUR)
print(OUT_LOCAL,pdf.pages_count,os.path.getsize(OUT_LOCAL))
