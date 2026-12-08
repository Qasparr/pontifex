#!/usr/bin/env python3
# Plates for the Shams al-Ma'arif audit — house style: dark obsidian,
# indigo purple, gold. PIL rendering. Data identical to TABVLA.md.
import os
from PIL import Image, ImageDraw, ImageFont
BASE = os.path.expanduser("~/workspace/pontifex/research/arabic-scriptures-audit/shams-al-maarif")
PL = os.path.join(BASE, "plates")
F66 = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm-family-66")
SHELF = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm")
BG=(11,8,18); PANEL=(22,14,36); PURPLE=(110,60,180); DEEP=(75,0,130)
GOLD=(255,215,0); GOLD2=(198,160,60); WHITE=(238,232,255); GREY=(170,160,200)

def F(path,size):
    try: return ImageFont.truetype(path,size)
    except Exception: return ImageFont.load_default()
LAT=lambda s: F(os.path.join(F66,"LexStellarrvm.ttf"),s)
LATB=lambda s: F(os.path.join(SHELF,"LexStellarrvm-SerifBold.ttf"),s)
ARA=lambda s: F(os.path.join(F66,"LexStellarrvm-Arabic.ttf"),s)

def frame(d,W,H,title,sub):
    d.rectangle([0,0,W,H],fill=BG)
    d.rectangle([14,14,W-14,H-14],outline=GOLD2,width=3)
    d.rectangle([22,22,W-22,H-22],outline=DEEP,width=2)
    d.text((W/2,44),title,font=LATB(40),fill=GOLD,anchor="ma")
    d.text((W/2,96),sub,font=LAT(22),fill=GREY,anchor="ma")

ABJAD=[("ا","alif",1,1),("ب","ba",2,2),("ج","jim",3,3),("د","dal",4,4),("ه","ha",5,5),
("و","waw",6,6),("ز","zay",7,7),("ح","ha'",8,8),("ط","ta'",9,9),("ي","ya",10,10),
("ك","kaf",20,20),("ل","lam",30,30),("م","mim",40,40),("ن","nun",50,50),("س","sin",60,300),
("ع","ayn",70,70),("ف","fa",80,80),("ص","sad",90,60),("ق","qaf",100,100),("ر","ra",200,200),
("ش","shin",300,1000),("ت","ta",400,400),("ث","tha",500,500),("خ","kha",600,600),
("ذ","dhal",700,700),("ض","dad",800,90),("ظ","za'",900,800),("غ","ghayn",1000,900)]

# (a) Abjad Seat Plate — 7 cols x 4 rows
W,H=1600,1150; img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img)
frame(d,W,H,"PLATE I — THE ABJAD SEAT PLATE","Shams al-Ma'arif audit · Mashriqi value · Maghrebi variant where it differs · ATTESTED")
cw,chh,gx,gy=214,215,12,14; x0,y0=42,150
for i,(g,nm,m,mg) in enumerate(ABJAD):
    cx=x0+(i%7)*(cw+gx); cy=y0+(i//7)*(chh+gy)
    d.rectangle([cx,cy,cx+cw,cy+chh],fill=PANEL,outline=PURPLE,width=2)
    d.text((cx+cw/2,cy+12),g,font=ARA(64),fill=WHITE,anchor="ma")
    d.text((cx+cw/2,cy+92),nm,font=LAT(24),fill=GOLD,anchor="ma")
    d.text((cx+cw/2,cy+128),str(m),font=LATB(40),fill=WHITE,anchor="ma")
    d.text((cx+cw/2,cy+178),("Maghrebi "+str(mg)) if mg!=m else "both orders",font=LAT(19),
           fill=(255,140,140) if mg!=m else GREY,anchor="ma")
d.text((W/2,H-58),"Six seats move between the orders: sin, sad, shin, dad, za', ghayn — both totals sum to 5,995.",
       font=LAT(22),fill=GREY,anchor="ma")
img.save(os.path.join(PL,"PLATE-I-ABJAD-SEAT.png")); print("plate I ok")

# (b) Wafq Plate — 3x3 Buduh square with sums
W,H=1400,1250; img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img)
frame(d,W,H,"PLATE II — THE WAFQ PLATE","The Buduh square · Saturn 3x3 · every line sums to 15 · ATTESTED, re-verified")
sq=[[4,9,2],[3,5,7],[8,1,6]]; cell=250; x0,y0=275,190
letters={2:"ba 2",4:"dal 4",6:"waw 6",8:"ha 8"}
for r in range(3):
    for c in range(3):
        x,y=x0+c*cell,y0+r*cell; v=sq[r][c]; corner=(r in (0,2) and c in (0,2))
        d.rectangle([x,y,x+cell,y+cell],fill=(40,22,66) if corner else PANEL,
                    outline=GOLD if corner else PURPLE,width=4 if corner else 2)
        d.text((x+cell/2,y+58),str(v),font=LATB(110),fill=GOLD if corner else WHITE,anchor="ma")
        if corner: d.text((x+cell/2,y+cell-52),letters[v],font=LAT(26),fill=GOLD,anchor="ma")
    d.text((x0+3*cell+46,y0+r*cell+cell/2),"= 15",font=LATB(44),fill=GOLD,anchor="lm")
for c in range(3):
    d.text((x0+c*cell+cell/2,y0+3*cell+26),"15",font=LATB(40),fill=GOLD,anchor="ma")
d.text((W/2,y0+3*cell+96),"Diagonals: 4+5+6 = 15 · 2+5+8 = 15 · Corners in numerical order 2-4-6-8 spell B-D-W-H: BUDUH (DESCRIBED)",
       font=LAT(23),fill=GREY,anchor="ma")
d.text((W/2,y0+3*cell+132),"Total of all cells 45 · the same grid is the Chinese Lo Shu and Agrippa's Saturn square.",
       font=LAT(23),fill=GREY,anchor="ma")
img.save(os.path.join(PL,"PLATE-II-WAFQ-BUDUH.png")); print("plate II ok")

# (c) Correspondence Plate — element cycle, DESCRIBED
W,H=1600,1150; img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img)
frame(d,W,H,"PLATE III — CORRESPONDENCE PLATE","DESCRIBED — the text's system as the reached literature presents it · not house doctrine")
els=[("FIRE",(255,120,60)),("AIR",(140,220,255)),("WATER",(90,140,255)),("EARTH",(150,220,130))]
cw=368; gx=16; x0,y0=42,170; rh=104
for e in range(4):
    cx=x0+e*(cw+gx)
    d.rectangle([cx,y0,cx+cw,y0+64],fill=DEEP,outline=GOLD2,width=2)
    d.text((cx+cw/2,y0+10),els[e][0],font=LATB(32),fill=els[e][1],anchor="ma")
    names=[ABJAD[i][1] for i in range(e,28,4)]
    vals=[ABJAD[i][2] for i in range(e,28,4)]
    for k,(nm,v) in enumerate(zip(names,vals)):
        yy=y0+84+k*rh
        d.rectangle([cx,yy,cx+cw,yy+rh-12],fill=PANEL,outline=PURPLE,width=1)
        d.text((cx+22,yy+16),f"{e+1+4*k}.",font=LAT(24),fill=GREY,anchor="la")
        d.text((cx+78,yy+12),nm,font=LAT(30),fill=WHITE,anchor="la")
        d.text((cx+cw-22,yy+12),str(v),font=LATB(30),fill=GOLD,anchor="ra")
        d.text((cx+78,yy+54),"abjad seat "+str(e+1+4*k),font=LAT(19),fill=GREY,anchor="la")
d.text((W/2,H-120),"Cycle in abjad order: alif fire, ba air, jim water, dal earth, and so on — seven letters to each element.",
       font=LAT(23),fill=GREY,anchor="ma")
d.text((W/2,H-82),"The 28 letters pair one-to-one with the 28 lunar mansions (DESCRIBED). Letter-level zodiac roster: NOT REACHED.",
       font=LAT(23),fill=GREY,anchor="ma")
img.save(os.path.join(PL,"PLATE-III-CORRESPONDENCE.png")); print("plate III ok")
