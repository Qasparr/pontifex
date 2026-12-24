#!/usr/bin/env python3
# 93
# THE BUDGET LAW AND THE RIEMANN CLAIM — Plate I + MAGVS PDF builder
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# MECHANISM: plate drawn by code from the courted coordinates — critical
# line, constructed pair, counterexample seat; counted things never
# generator-set. DOCTRINE: reasoning rides with the assignment; a gate
# ships with reasoning, proof, and lift, or it prints as a claim.
import math, os, sys, zipfile
sys.path.insert(0, os.path.expanduser("~/workspace/pylibs"))
from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF
from fpdf.enums import XPos, YPos
HERE = os.path.dirname(os.path.abspath(__file__))
OBS, GOLD, PURP, GRN, CREAM, RED = (10,8,18),(212,175,55),(150,90,220),(60,220,140),(240,230,210),(230,80,80)
def lex_fonts():
    zpath = os.path.expanduser("~/workspace/your_files/Lex-Stellarrvm-Familia-v4.zip")
    if os.path.exists(zpath):
        z = zipfile.ZipFile(zpath); out = {}
        for k, n in (("s","fonts/LexStellarrvm-Serif.ttf"),("b","fonts/LexStellarrvm-SerifBold.ttf")):
            p = f"/tmp/blr-{os.path.basename(n)}"; open(p,"wb").write(z.read(n)); out[k] = p
        return out["s"], out["b"]
    return "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF, SERIFB = lex_fonts()
def font(sz, b=False): return ImageFont.truetype(SERIFB if b else SERIF, sz)
def plate():
    W, H = 1800, 2250; im = Image.new("RGB", (W,H), OBS); d = ImageDraw.Draw(im)
    d.rectangle([40,40,W-40,H-40], outline=GOLD, width=4); d.rectangle([60,60,W-60,H-60], outline=PURP, width=2)
    def ctr(y,t,f,c=CREAM): d.text(((W-d.textlength(t,font=f))/2,y), t, font=f, fill=c)
    ctr(100, "MAGVS  TEACHER'S REVISION", font(40), GOLD)
    ctr(162, "THE BUDGET LAW", font(92,True), CREAM)
    ctr(272, "P² = Δ² + 8A  ·  ALGEBRA HOLDS · BRIDGE FAILS", font(40,True), PURP)
    ctr(336, "constructed on the line is not proved on the line", font(36), GRN)
    # critical strip: sigma 0..1 mapped x 300..1500, gamma -16..16 y
    x0,x1,y0,y1 = 300,1500,460,1240
    d.rectangle([x0,y0,x1,y1], outline=PURP, width=3)
    def X(sig): return x0 + sig*(x1-x0)
    def Y(g): return (y0+y1)/2 - g/16*(y1-y0)/2
    d.line([X(0.5),y0,X(0.5),y1], fill=GOLD, width=5)
    d.text((X(0.5)-190,y0+14), "Re(s)=1/2", font=font(34,True), fill=GOLD)
    d.text((x0+18,y0+14), "0", font=font(32), fill=CREAM); d.text((x1-40,y0+14), "1", font=font(32), fill=CREAM)
    # first zero ordinate pair (described fit) and counterexample gamma=1
    for g,c,lab in [(14.134725,GRN,"14.134725 fit DESCRIBED"),
                    (-14.134725,GRN,""),
                    (1.0,RED,"γ=1: |ζ|≈0.7363 NOT zero"),
                    (-1.0,RED,"")]:
        d.ellipse([X(0.5)-13,Y(g)-13,X(0.5)+13,Y(g)+13], fill=c)
        if lab: d.text((X(0.5)+30,Y(g)-20), lab, font=font(30,True), fill=c)
    # off-line hypothetical
    d.ellipse([X(0.6)-13,Y(14.134725)-13,X(0.6)+13,Y(14.134725)+13], outline=RED, width=4)
    d.text((X(0.6)+24,Y(14.134725)+64), "σ=0.6 forces complex Δ,A", font=font(29), fill=RED)
    lines = [("MATH COURT 16: VERIFIED 8 · FAILS 5 · PARTED 1 · NOT-SEATED 1 · DESCRIBED 1", CREAM),
             ("INSTRUMENT 13/13 · any ordinate pair fits — nothing constrained", GRN),
             ("ALPÖGE–CLAUDE FORMAL SEAT VERIFIED · CLAY SEAT OPEN · THEFT NOT-SEATED", PURP),
             ("BUDGET 59 = CEILING 59 · ASYMMETRY 139 = SYMMETRY 138 + 1", GOLD)]
    y = 1330
    for t,c in lines: ctr(y,t,font(33,True),c); y += 58
    ctr(y+20, "Lift: prove the bridge from ζ itself, excluding the counterexample.", font(33), CREAM)
    ctr(y+110, "All Rights Reserved without Prejudice.", font(34), CREAM)
    ctr(y+160, "Under the Authority of the Living Man, standing in his Reservation.", font(31), CREAM)
    ctr(y+214, "93 — Live, Love, and let Love, Live.", font(37,True), GOLD)
    os.makedirs(f"{HERE}/plates", exist_ok=True)
    p = f"{HERE}/plates/PLATE-I-BUDGET-LAW-RIEMANN.png"; im.save(p); return p
class MAGVS(FPDF):
    def footer(self):
        self.set_y(-15); self.set_font("serif","",8)
        self.cell(0,10,f"— {self.page_no()} of {{nb}} — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved",align="C")
def pdf(plate_path):
    md = open(f"{HERE}/THE-BUDGET-LAW-RIEMANN-MAGVS.md").read()
    doc = MAGVS(); doc.set_auto_page_break(True,20); doc.alias_nb_pages()
    doc.add_font("serif","",SERIF); doc.add_font("serif","B",SERIFB); doc.add_page()
    logo = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
    if os.path.exists(logo): doc.image(logo,x=85,y=12,w=40); doc.set_y(58)
    for raw in md.splitlines():
        line = raw.strip().replace("**","").replace("`","")
        if not line: doc.ln(3); continue
        if line.startswith("# "): doc.set_font("serif","B",17); line=line[2:]
        elif line.startswith("## "): doc.set_font("serif","B",13); line=line[3:]
        else: doc.set_font("serif","",11)
        doc.multi_cell(0,6,line,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
    doc.add_page(); doc.image(plate_path,x=15,y=15,w=180)
    out = f"{HERE}/THE-BUDGET-LAW-RIEMANN-MAGVS.pdf"; doc.output(out); return out
if __name__ == "__main__":
    p = plate(); print(p); print(pdf(p))
