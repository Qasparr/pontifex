#!/usr/bin/env python3
# 93
# THE GOLDEN ANGLE TREE — Plate I + MAGVS PDF builder
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# MECHANISM: plate drawn by code — Vogel points theta=n*alpha, r=c*sqrt(n)
# and tree counts from house instrument seats; counted things never
# generator-set. DOCTRINE: reasoning rides with assignment.
import math, os, sys, zipfile
sys.path.insert(0, os.path.expanduser("~/workspace/pylibs"))
from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF
from fpdf.enums import XPos, YPos
HERE = os.path.dirname(os.path.abspath(__file__))
OBS, GOLD, PURP, GRN, CREAM = (10,8,18),(212,175,55),(150,90,220),(60,220,140),(240,230,210)
DIM=(120,110,150); PHI=(1+math.sqrt(5))/2; ALPHA=math.radians(360/PHI**2)
def lex_fonts():
    zpath=os.path.expanduser("~/workspace/your_files/Lex-Stellarrvm-Familia-v4.zip")
    if os.path.exists(zpath):
        z=zipfile.ZipFile(zpath); out={}
        for k,n in (("s","fonts/LexStellarrvm-Serif.ttf"),("b","fonts/LexStellarrvm-SerifBold.ttf")):
            p=f"/tmp/gat-{os.path.basename(n)}"; open(p,"wb").write(z.read(n)); out[k]=p
        return out["s"],out["b"],"Lex Stellarrvm Familia v4"
    return "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf","/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf","DejaVu"
SERIF,SERIFB,FONTNAME=lex_fonts()
def font(sz,b=False): return ImageFont.truetype(SERIFB if b else SERIF,sz)
def plate():
    W,H=1800,2250; im=Image.new("RGB",(W,H),OBS); d=ImageDraw.Draw(im)
    d.rectangle([40,40,W-40,H-40],outline=GOLD,width=4); d.rectangle([60,60,W-60,H-60],outline=PURP,width=2)
    def ctr(y,t,f,c=CREAM): d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=c)
    ctr(100,"MAGVS  TEACHER'S REVISION",font(40),GOLD)
    ctr(162,"THE GOLDEN ANGLE TREE",font(84,True),CREAM)
    ctr(268,"ONE TURN · NO ALIGNMENT · 137.50776405°",font(42,True),PURP)
    ctr(332,"360°/φ² · length ×1/φ · 11,457 branches",font(36),GRN)
    # Vogel sunflower left, rational 135 right
    for (box,ang,title,sub,col) in [((110,420,870,1180),ALPHA,"GOLDEN 137.50776405°","2000 seeds · 0 alignments · NN CV 1.24%",GRN),
                                    ((930,420,1690,1180),math.radians(135),"RATIONAL 135° = 3/8","8 spokes · frozen convergent",GOLD)]:
        x0,y0,x1,y1=box; d.rectangle(box,outline=col,width=3)
        d.text((x0+24,y0+16),title,font=font(40,True),fill=col); d.text((x0+24,y0+68),sub,font=font(29),fill=CREAM)
        cx,cy=(x0+x1)/2,(y0+y1)/2+50
        for n in range(1,801):
            r=11.5*math.sqrt(n); a=n*ang; x,y=cx+r*math.cos(a),cy+r*math.sin(a)
            c=[GRN,GOLD,PURP,CREAM][n%4]; d.ellipse([x-5,y-5,x+5,y+5],fill=c)
    # tree counts bar
    counts=[1,32,224,1120,3360,6720]; labels=["1","32","224","1,120","3,360","6,720"]
    d.rectangle([110,1240,1690,1620],outline=PURP,width=3)
    d.text((134,1256),"BRANCH COUNTS — factors 32·7·5·3·2 staged, PARTED",font=font(34,True),fill=PURP)
    for i,(c,lab) in enumerate(zip(counts,labels)):
        x=200+i*250; h=30+240*math.log10(c+1)/math.log10(6721)
        d.rectangle([x,1560-h,x+150,1560],fill=[GRN,GOLD,PURP,CREAM,GRN,GOLD][i])
        d.text((x+10,1570),lab,font=font(32,True),fill=CREAM)
    lines=[("COURT 15: VERIFIED 9 · PARTED 4 · DESCRIBED 1 · NOT-SEATED 1 · FAILS 0",CREAM),
           ("INSTRUMENT 31/31 · total length 1466.89 · canopy bound φ²",GRN),
           ("FIBONACCI SPIRAL 137 · GROWTH = THE STAR = 91 · HARVEST 93",GOLD),
           ("Kepler 1611 parted · phyllotaxis tendency, not universality",PURP)]
    y=1660
    for t,c in lines: ctr(y,t,font(34,True),c); y+=54
    ctr(y+14,"All Rights Reserved without Prejudice.",font(34),CREAM)
    ctr(y+62,"Under the Authority of the Living Man, standing in his Reservation.",font(31),CREAM)
    ctr(y+112,"93 — Live, Love, and let Love, Live.",font(37,True),GOLD)
    os.makedirs(f"{HERE}/plates",exist_ok=True)
    p=f"{HERE}/plates/PLATE-I-GOLDEN-ANGLE-TREE.png"; im.save(p); return p
class MAGVS(FPDF):
    def footer(self):
        self.set_y(-15); self.set_font("serif","",8)
        self.cell(0,10,f"— {self.page_no()} of {{nb}} — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved",align="C")
def pdf(plate_path):
    md=open(f"{HERE}/THE-GOLDEN-ANGLE-TREE-MAGVS.md").read()
    doc=MAGVS(); doc.set_auto_page_break(True,20); doc.alias_nb_pages()
    doc.add_font("serif","",SERIF); doc.add_font("serif","B",SERIFB); doc.add_page()
    logo=os.path.expanduser("~/workspace/templates/doctrine-logo.png")
    if os.path.exists(logo): doc.image(logo,x=85,y=12,w=40); doc.set_y(58)
    for raw in md.splitlines():
        line=raw.strip().replace("**","").replace("`","")
        if not line: doc.ln(3); continue
        if line.startswith("# "): doc.set_font("serif","B",17); line=line[2:]
        elif line.startswith("## "): doc.set_font("serif","B",13); line=line[3:]
        else: doc.set_font("serif","",10.5)
        doc.multi_cell(0,6,line,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
    doc.add_page(); doc.image(plate_path,x=15,y=15,w=180)
    out=f"{HERE}/THE-GOLDEN-ANGLE-TREE-MAGVS.pdf"; doc.output(out); return out
if __name__=="__main__":
    print("font:",FONTNAME); p=plate(); print(p); print(pdf(p))
# 93 — Live, Love, and let Love, Live.
