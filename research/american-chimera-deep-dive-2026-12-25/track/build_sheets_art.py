#!/usr/bin/env python3
# 93
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion.
# MECHANISM: AMERICAN CHIMERA full sheets PDF Lex Stellarrvm v4,
# syllabus intact, bars asserted 1-93; album art 2400/1200 counted
# diagram by code (ring 1-12, anchor 13, 64 codon dots, 3 heads).
# DOCTRINE: many peoples one body; synergy not argument.
import math, re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF
from fpdf.enums import XPos, YPos
BASE = Path.home()/"workspace/music/american-chimera"
MD = (BASE/"AMERICAN-CHIMERA-LYRICS.md").read_text(encoding="utf-8")
FONTS = Path.home()/"workspace/pontifex/fonts/lex-stellarrvm"
LOGO = Path.home()/"workspace/templates/doctrine-logo.png"
bars=[int(m) for m in re.findall(r"^(\d+)\.\s",MD,re.M)]
assert bars==list(range(1,94)), bars
# art
art=Image.new("RGB",(2400,2400),(14,8,34)); d=ImageDraw.Draw(art)
gold,cream=(232,190,90),(245,238,220)
def font(n,s): return ImageFont.truetype(str(FONTS/n),s)
def center(t,y,f,fill):
    w=d.textlength(t,font=f); d.text(((2400-w)/2,y),t,font=f,fill=fill)
cx,cy=1200,1150
for i in range(64):
    a=2*math.pi*i/64-math.pi/2; x,y=cx+760*math.cos(a),cy+560*math.sin(a)
    d.ellipse([x-14,y-14,x+14,y+14],fill=(120,200,255))
d.ellipse([cx-560,cy-140,cx+560,cy+330],fill=(52,30,70),outline=gold,width=6)
pts=[(cx+520+220*math.sin(k/9),cy+90+26*k) for k in range(19)]
d.line(pts,fill=(90,220,140),width=26)
d.ellipse([cx-140,cy-520,cx+140,cy-200],fill=(230,220,200),outline=gold,width=6)
for sgn in (-1,1):
    d.arc([cx+sgn*70-120,cy-700,cx+sgn*70+120,cy-440],start=200 if sgn<0 else -20,end=340 if sgn<0 else 160,fill=gold,width=18)
for i in range(16):
    a=2*math.pi*i/16
    d.line([(cx-520+160*math.cos(a),cy-280+160*math.sin(a)),(cx-520+260*math.cos(a),cy-280+260*math.sin(a))],fill=(240,170,60),width=20)
d.ellipse([cx-690,cy-450,cx-350,cy-110],fill=(240,190,90),outline=gold,width=6)
d.ellipse([cx+560,cy-400,cx+820,cy-190],fill=(90,220,140),outline=gold,width=6)
d.line([(cx+820,cy-295),(cx+920,cy-295)],fill=(255,90,90),width=10)
for i,dx in enumerate(range(-70,80,35)):
    d.polygon([(cx+dx,cy-200),(cx+dx+24,cy-60-i*10),(cx+dx+48,cy-200)],fill=(255,120,40))
center("QASPARR  ×  QVEEN BEE",80,font("LexStellarrvm-Sans.ttf",92),gold)
center("AMERICAN CHIMERA",205,font("LexStellarrvm-SerifBold.ttf",150),cream)
d.rectangle([300,395,2100,403],fill=gold)
d.rectangle([0,1920,2400,2400],fill=(10,4,24))
center("MANY PEOPLES · ONE BODY",1960,font("LexStellarrvm-SerifBold.ttf",84),gold)
center("AMERICAN 64 · CHIMERA 57 · 121",2085,font("LexStellarrvm-Sans.ttf",72),cream)
center("93 BARS · EXPLICIT RAW UNCUT · SYNERGY NOT ARGUMENT",2195,font("LexStellarrvm-Sans.ttf",58),cream)
center("All Rights Reserved without Prejudice.",2290,font("LexStellarrvm-Sans.ttf",48),gold)
art.save(BASE/"ALBUM-ART-AMERICAN-CHIMERA-2400.png")
art.resize((1200,1200)).save(BASE/"ALBUM-ART-AMERICAN-CHIMERA-1200.png")
# sheets
pdf=FPDF(unit="mm",format="A4"); pdf.set_auto_page_break(True,18)
pdf.add_font("LexSerif","",str(FONTS/"LexStellarrvm-Serif.ttf"))
pdf.add_font("LexSerif","B",str(FONTS/"LexStellarrvm-SerifBold.ttf"))
pdf.add_font("LexSans","",str(FONTS/"LexStellarrvm-Sans.ttf"))
def mc(t,size=11,style="",fam="LexSerif",h=6):
    pdf.set_font(fam,style,size); pdf.multi_cell(0,h,t,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
def footer():
    pdf.set_y(-14); pdf.set_font("LexSans","",7)
    pdf.cell(0,5,f"— {pdf.page_no()} —  |  AMERICAN CHIMERA  |  All Rights Reserved without Prejudice.",align="C")
pdf.footer=footer
pdf.add_page()
if LOGO.exists(): pdf.image(str(LOGO),x=85,y=18,w=40)
pdf.set_y(66); mc("AMERICAN CHIMERA",28,"B",h=11)
mc("Many Peoples, One Body — Synergy, Not Argument",15,"",h=9)
mc("Full Sheets — Syllabus Intact · Lex Stellarrvm v4 · MAGVS Teacher's Revision",12,"","LexSans",8)
mc("Explicit Lyrics, Raw, Uncut, XXX · Full Orchestra and Choir\nQveen Bee lead · Qasparr middle verse · tag-team finale\n93 BPM · D minor to D major · 93 bars = 77 verse + 16 chorus, counted 1–93",11,"","LexSans",7)
pdf.image(str(BASE/"ALBUM-ART-AMERICAN-CHIMERA-1200.png"),x=45,y=pdf.get_y()+6,w=120)
pdf.add_page()
for line in MD.splitlines():
    s=line.strip()
    if not s or s=="---": pdf.ln(3); continue
    s=s.replace("**","").replace("*","").replace("`","")
    if s.startswith("# "): mc(s[2:],20,"B",h=9)
    elif s.startswith("### "): mc(s[4:],13,"B",h=7)
    elif s.startswith("## "): pdf.ln(4); mc(s[3:],15,"B",h=8)
    elif re.match(r"^\d+\.\s",s): mc(s,11.5,"",h=6.5)
    elif s.startswith("- "): mc("• "+s[2:],10.5,"","LexSans",6)
    elif s.startswith("|"): mc(s.replace("|"," ").strip(),9,"","LexSans",5.5)
    else: mc(s,10.5,"","LexSans",6)
mc("93 — Live, Love, and let Love, Live.",12,"B",h=8)
pdf.output(str(BASE/"AMERICAN-CHIMERA-FULL-SHEETS-LEX-V4.pdf"))
print("pages",pdf.pages_count,"bars",len(bars),"art 2400+1200")
# Method of Science. Aim of Religion.
