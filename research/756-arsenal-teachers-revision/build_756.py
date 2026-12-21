#!/usr/bin/env python3
# 93 — THE 756 ARSENAL TEACHER'S REVISION builder
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR,
# All Rights Reserved, Without Prejudice). Scientific Illuminism.
# MECHANISM: renders MAGVS md to PDF (fpdf2, logo, resolving footers) + 2 plates.
# DOCTRINE: Purple/Gold/Green on Obsidian, Opal shadowing; marked never vanished.
import textwrap
from pathlib import Path
from fpdf import FPDF
from fpdf.enums import XPos, YPos
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
MD = HERE / "THE-756-ARSENAL-TEACHERS-REVISION-MAGVS.md"
PDF = HERE / "THE-756-ARSENAL-TEACHERS-REVISION-MAGVS.pdf"
LOGO = Path.home() / "workspace/templates/doctrine-logo.png"
OBS, PUR, GOLD, GRN, OPAL = (7,6,13),(123,79,208),(217,164,65),(47,191,113),(232,228,218)

def plate(name, title, lines):
    im = Image.new("RGB",(1200,1500),OBS); d=ImageDraw.Draw(im)
    try: F=lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",s)
    except: F=lambda s: ImageFont.load_default()
    d.rectangle([30,30,1170,1470],outline=GOLD,width=3)
    d.text((600,110),title,font=F(44),fill=GOLD,anchor="mm")
    d.text((600,170),"MAGVS TEACHER'S REVISION · -ARR",font=F(24),fill=PUR,anchor="mm")
    y=280
    for ln,col in lines:
        d.text((90,y),ln,font=F(30),fill=col); y+=64
    d.text((600,1400),"93 — Live, Love, and let Love, Live.",font=F(26),fill=OPAL,anchor="mm")
    im.save(HERE/"plates"/name)

plate("PLATE-I-THE-SEATS.png","THE 756 ARSENAL",[
 ("126 CODONS = 378 BASES = 756 BIT",GRN),("126 codons · 1 frame / ms @ 756 kHz*",OPAL),
 ("*iff 1 bit/cycle — PARTED, printed",OPAL),("CODON 51 = MARS 51",GOLD),
 ("AXONEME 77 = PAVORE 77 = HERTZ 77",GOLD),("URACIL 64 · FOVR 61 = PRIME",GOLD),
 ("codon756: 14/14 tests · duel seal",GRN),("Ephemeris: 7/7 · epoch defect C-7",PUR),
 ("Liberty Oz: 45/45 · key gap PARTS",PUR),("Jor El: DESCRIBED, lift named",OPAL)])
plate("PLATE-II-ARSENAL.png","ARSENAL GAINS",[
 ("Bank seat - 1 = codon bit value",GRN),("Epoch-label law, every face",GRN),
 ("Receipt verifier P0",GOLD),("Tier-delta registry",GOLD),
 ("Pad-bit refusal, fail-closed",PUR),("Diagnostics/tests/proofs/seals",OPAL),
 ("per instrument, none promoted",OPAL),("by repetition. Lifts named.",OPAL)])

class Doc(FPDF):
    def footer(self):
        self.set_y(-15); self.set_font("helvetica","",8); self.set_text_color(90,90,90)
        self.cell(0,10,f"- {self.page_no()} of {{nb}} - | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved",align="C")

pdf=Doc(); pdf.set_auto_page_break(True,20); pdf.add_page()
if LOGO.exists(): pdf.image(str(LOGO),x=85,w=40); pdf.ln(44)
for raw in MD.read_text().splitlines():
    line=raw.replace("—","-").replace("·",".").replace("Δ","D").replace("′","'").replace("×","x").replace("→","->").replace("≤","<=").replace("≠","!=")
    line=line.encode("latin-1","replace").decode("latin-1")
    if line.startswith("# "): pdf.set_font("helvetica","B",16); t=line[2:]
    elif line.startswith("## "): pdf.set_font("helvetica","B",13); t=line[3:]; pdf.ln(3)
    elif not line.strip(): pdf.ln(3); continue
    else: pdf.set_font("helvetica","",10.5); t=line
    pdf.multi_cell(0,6,t,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
pdf.output(str(PDF)); print("PDF pages",pdf.page_no(),PDF)
# 93 — Method of Science. Aim of Religion.
