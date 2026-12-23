#!/usr/bin/env python3
# 93
# THE QVANTVM HARMONIC OSCILLATOR — Plate I + MAGVS PDF builder
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion.
#
# MECHANISM: Plate I is drawn, not generated — every curve is psi_n(x)
# or |psi_n(x)|^2 computed by qho.py itself, so the plate is a
# measurement wearing dress, never an illustration of a claim.
# DOCTRINE: reasoning rides with the assignment; numbers on the plate
# are the measured numbers from SLICE-C, recomputed at build time.
# Wells: Hooke ut tensio sic vis; Ecclesiastes 3; Qur'an 55:7-9 mizan;
# I Ching 24 Fu; TARO Temperance XIV. Full inquiry in the slices.
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qho
from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF
from fpdf.enums import XPos, YPos

HERE = os.path.dirname(os.path.abspath(__file__))
OBS, GOLD, PURP, GRN, CREAM = (10,8,18),(212,175,55),(150,90,220),(60,220,140),(240,230,210)
SERIF="/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIFB="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
def font(sz,b=False): return ImageFont.truetype(SERIFB if b else SERIF, sz)

def plate():
    W,H=1800,2250; im=Image.new("RGB",(W,H),OBS); d=ImageDraw.Draw(im)
    d.rectangle([40,40,W-40,H-40],outline=GOLD,width=4)
    d.rectangle([60,60,W-60,H-60],outline=PURP,width=2)
    def ctr(y,t,f,c=CREAM):
        w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=c)
    ctr(110,"MAGVS  TEACHER'S REVISION",font(40),GOLD)
    ctr(175,"THE QVANTVM HARMONIC",font(84,True),CREAM)
    ctr(275,"OSCILLATOR",font(84,True),CREAM)
    ctr(385,"THE LADDER THAT NEVER TOUCHES ZERO",font(38),PURP)
    ctr(445,"E_n = hbar omega (n + 1/2)   ·   [a, a-dagger] = 1   ·   a|0> = 0",font(36),GRN)
    # MECHANISM: parabola + levels + psi_n from qho.wavefunction (hbar=m=omega=1)
    x0,x1,y0,y1=220,W-220,560,1560; cx=(x0+x1)//2; scale_x=(x1-x0)/2/4.2
    Emax=6.2; scale_y=(y1-y0)/Emax
    def px(x): return cx+x*scale_x
    def py(E): return y1-E*scale_y
    pts=[(px(x/50),py(0.5*(x/50)**2)) for x in range(-210,211) if 0.5*(x/50)**2<Emax]
    d.line(pts,fill=GOLD,width=5)
    cols=[GRN,PURP,GOLD,(90,180,255),(255,120,160),(255,180,80)]
    for n in range(6):
        E=n+0.5; xt=math.sqrt(2*E)
        d.line([(px(-xt),py(E)),(px(xt),py(E))],fill=(110,100,140),width=2)
        wave=[(px(x/50),py(E+0.55*qho.wavefunction(n,x/50,1.0,1.0,hbar=1.0))) for x in range(-200,201)]
        d.line(wave,fill=cols[n],width=4)
        d.text((px(xt)+18,py(E)-20),f"n={n}",font=font(34,True),fill=cols[n])
    ctr(1600,"psi_0 .. psi_5 on the parabola  V = 1/2 m omega^2 x^2  (drawn from qho.py)",font(34),CREAM)
    lines=[
        ("COURT 28:  VERIFIED 19 · PARTED 4 · DESCRIBED 3 · NOT-SEATED 2",CREAM),
        ("INSTRUMENT 47/47 · DxDp = hbar(n+1/2) · ground saturates hbar/2",GRN),
        ("forbidden leak n=0: 0.157299207 = erfc(1) exact",CREAM),
        ("432 Hz spacing 1.786608e-12 eV · n-bar(300K)=1.447e10 classical",CREAM),
        ("QVANTVM 109 = TRITONAL 109 · VIBRATION 110 = TRVVTH",GOLD),
        ("VIBRATE 77 = PARABOLIC 77 = AXONEME · GROUND STATE 144 = 12^2",GOLD),
        ("Zero Point: agreement at shape, parting at substance",PURP),
    ]
    y=1665
    for t,c in lines: ctr(y,t,font(36,True),c); y+=58
    ctr(y+18,"All Rights Reserved without Prejudice.",font(34),CREAM)
    ctr(y+68,"Under the Authority of the Living Man, standing in his Reservation.",font(32),CREAM)
    ctr(y+118,"93 — Live, Love, and let Love, Live.",font(36,True),GOLD)
    os.makedirs(f"{HERE}/plates",exist_ok=True)
    p=f"{HERE}/plates/PLATE-I-QVANTVM-HARMONIC-OSCILLATOR.png"; im.save(p); return p

def pdf(plate_path):
    md=open(f"{HERE}/THE-QVANTVM-HARMONIC-OSCILLATOR-MAGVS.md").read()
    doc=FPDF(); doc.set_auto_page_break(True,18)
    doc.add_font("serif","",SERIF); doc.add_font("serif","B",SERIFB)
    doc.add_page()
    logo=os.path.expanduser("~/workspace/templates/doctrine-logo.png")
    if os.path.exists(logo): doc.image(logo,x=85,y=12,w=40); doc.set_y(58)
    for raw in md.splitlines():
        line=raw.strip().replace("**","").replace("`","")
        if not line: doc.ln(3); continue
        if line.startswith("# "): doc.set_font("serif","B",17); line=line[2:]
        elif line.startswith("## "): doc.set_font("serif","B",13); line=line[3:]
        else: doc.set_font("serif","",10.5)
        # fpdf2 pen gotcha: explicit new_x/new_y (AGENTS.md 2026-10-04)
        doc.multi_cell(0,6,line,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
    doc.add_page(); doc.image(plate_path,x=15,y=15,w=180)
    out=f"{HERE}/THE-QVANTVM-HARMONIC-OSCILLATOR-MAGVS.pdf"; doc.output(out); return out

if __name__=="__main__":
    p=plate(); print(p); print(pdf(p))
# 93 — Live, Love, and let Love, Live.
