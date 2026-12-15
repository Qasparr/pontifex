#!/usr/bin/env python3
# 93
# HERU-RA-HA AT AREA 51 — original-figure plate builder.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# XV day of December, Dies Martis, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism: Method of Science, Aim of Religion.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
# All Rights Reserved, Without Prejudice. Right of claim hereby
# reserved and coined under the authority of the Living Man.
#
# MECHANISM: PIL vector drawing entire, house-drawn. Original
# character: tall obsidian Martian commander, falcon headdress
# and sun disk (Heru-Ra-Ha office), teal/gold robe, command
# staff. NO Marvin the Martian design elements: no Roman-style
# helmet, no brush crest, no skirt trade dress, no green/red
# uniform. Generic saucer and hangar silhouettes only.
# DOCTRINE: concept founder's; Meta gate logged Gate Ledger
# ENTRY-017; original-figure road is the lawful path.
# VESTIGATOR: ordinal weighings recomputed in-script; builder
# refuses if CLOAKED != 51.
import json, math, random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
W, H = 1600, 2000
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(p, s): return ImageFont.truetype(p, s)
def ordinal(word): return sum(ord(c) - 64 for c in word if c.isalpha())

TABVLA = {w: ordinal(w) for w in
          ["CLOAKED", "HERU", "RA", "HA", "HNIC", "MARTIAN", "COMMANDER", "AREA"]}
assert TABVLA["CLOAKED"] == 51, TABVLA
TABVLA["HERURAHA"] = TABVLA["HERU"] + TABVLA["RA"] + TABVLA["HA"]

img = Image.new("RGB", (W, H), (10, 8, 32))
d = ImageDraw.Draw(img, "RGBA")
# sky gradient + stars
for y in range(1150):
    t = y / 1150
    d.line([(0, y), (W, y)], fill=(int(10+40*t), int(8+18*t), int(32+55*t)))
random.seed(51)
for _ in range(420):
    x, y = random.randrange(W), random.randrange(1000)
    r = random.choice([1, 1, 2, 2, 3])
    d.ellipse([x-r, y-r, x+r, y+r], fill=(255, 244, 200, random.randrange(90, 255)))
# Mars
d.ellipse([1330, 330, 1470, 470], fill=(196, 84, 48), outline=(255, 180, 120), width=3)
d.ellipse([1362, 365, 1412, 405], fill=(160, 62, 36))
d.ellipse([1418, 415, 1458, 447], fill=(170, 70, 40))
# mountains + desert floor
d.polygon([(0,980),(260,760),(520,980),(760,800),(1040,980),(1280,780),(1600,980),(1600,1200),(0,1200)], fill=(38,28,58))
d.rectangle([0,1150,W,H], fill=(74,52,38))
for y in range(1150, H, 6):
    t=(y-1150)/(H-1150)
    d.line([(0,y),(W,y)], fill=(int(74+50*t), int(52+30*t), int(38+16*t)))
# hangar left, generic saucer right
d.rectangle([90, 980, 520, 1230], fill=(30,34,48), outline=(140,160,190), width=3)
d.polygon([(90,980),(305,880),(520,980)], fill=(22,26,40), outline=(140,160,190))
d.rectangle([230,1060,380,1230], fill=(12,14,24), outline=(255,205,90), width=3)
d.ellipse([1030, 830, 1490, 930], fill=(52,60,78), outline=(190,210,235), width=3)
d.ellipse([1150, 770, 1370, 860], fill=(90,140,170), outline=(210,235,255), width=3)
for i in range(7):
    x = 1080 + i*62
    d.ellipse([x, 888, x+22, 910], fill=(255, 214, 90))
d.polygon([(1160,930),(1360,930),(1460,1180),(1060,1180)], fill=(255,240,180,36))
# runway lights to commander
for i in range(9):
    y = 1260 + i*62; spread = 90 + i*46
    for sx in (800-spread, 800+spread):
        d.ellipse([sx-9,y-9,sx+9,y+9], fill=(255,214,90))
# ---- ORIGINAL COMMANDER (center) ----
cx = 800
# robe: teal trapezoid with gold trim, broad shoulders, no skirt
d.polygon([(cx-210,1760),(cx-150,1080),(cx+150,1080),(cx+210,1760)], fill=(10,92,96), outline=(255,205,90))
d.polygon([(cx-150,1080),(cx+150,1080),(cx+90,1420),(cx-90,1420)], fill=(14,120,124))
d.line([(cx,1080),(cx,1760)], fill=(255,205,90), width=8)
for yy in (1240, 1400, 1560):
    d.line([(cx-165,yy),(cx+165,yy)], fill=(255,205,90,160), width=4)
# chest sun-disk medallion
d.ellipse([cx-62,1130,cx+62,1254], fill=(255,190,60), outline=(255,240,190), width=5)
d.ellipse([cx-28,1164,cx+28,1220], fill=(214,110,30))
# arms: left akimbo, right holding staff
d.line([(cx-150,1120),(cx-300,1330),(cx-190,1470)], fill=(24,20,34), width=64, joint="curve")
d.line([(cx+150,1120),(cx+305,1300)], fill=(24,20,34), width=64, joint="curve")
d.ellipse([cx+272,1268,cx+338,1334], fill=(24,20,34), outline=(255,205,90), width=4)
# staff with orb
d.line([(cx+305,820),(cx+305,1760)], fill=(255,205,90), width=14)
d.ellipse([cx+255,720,cx+355,820], fill=(255,190,60), outline=(255,245,200), width=5)
d.ellipse([cx+282,747,cx+328,793], fill=(255,240,190))
# head: obsidian, elongated, gold eyes — original design
d.ellipse([cx-105,760,cx+105,1085], fill=(24,20,34), outline=(255,205,90), width=5)
d.polygon([(cx-105,900),(cx+105,900),(cx,1105)], fill=(24,20,34))
for ex in (cx-58, cx+58):
    d.ellipse([ex-30,905,ex+30,945], fill=(255,205,90))
    d.ellipse([ex-10,913,ex+10,937], fill=(10,8,20))
d.arc([cx-45,965,cx+45,1035], 15, 165, fill=(255,205,90), width=6)
# falcon headdress: two swept wings + sun disk (Heru office)
for s in (-1, 1):
    for i in range(5):
        x0 = cx + s*70; y0 = 790 - i*8
        x1 = cx + s*(300 + i*38); y1 = 640 + i*46
        d.line([(x0,y0),(x1,y1)], fill=(255,190,60), width=17-i*2)
        d.ellipse([x1-13,y1-13,x1+13,y1+13], fill=(20,150,150))
d.ellipse([cx-78,585,cx+78,741], fill=(255,170,40), outline=(255,245,200), width=6)
d.ellipse([cx-38,625,cx+38,701], fill=(255,225,140))
# sign
d.rectangle([105,1320,455,1470], fill=(16,16,26), outline=(255,205,90), width=4)
d.line([(180,1470),(180,1600)], fill=(120,120,130), width=10)
d.line([(380,1470),(380,1600)], fill=(120,120,130), width=10)
def center(text, y, f, fill):
    bb = d.textbbox((0,0), text, font=f)
    d.text(((W-(bb[2]-bb[0]))/2, y), text, font=f, fill=fill)
for txt,yy,ff,fill in [("AREA 51",1352,font(SANS,64),(255,225,140)),("HNIC ON DUTY",1424,font(SANS,34),(190,235,235))]:
    bb=d.textbbox((0,0),txt,font=ff); d.text((280-(bb[2]-bb[0])/2,yy),txt,font=ff,fill=fill)
# titles
center("HERU-RA-HA", 64, font(SERIF, 118), (255,225,140))
center("MARTIAN COMMANDER OF AREA 51", 196, font(SANS, 46), (190,235,235))
center("ORIGINAL FIGURE — HOUSE DRAWN ENTIRE", 258, font(SANS, 34), (255,200,160))
# tabvla strip
d.rectangle([0,1790,W,H], fill=(12,10,28))
center(f"TABVLA CLOAKED {TABVLA['CLOAKED']} = kla 51 · HERU-RA-HA {TABVLA['HERURAHA']} · MARTIAN {TABVLA['MARTIAN']}",
       1822, font(SANS, 36), (255,225,140))
center("Gate Ledger ENTRY-017 · concept founder's · no third-party character design",
       1882, font(SERIF_R, 34), (220,220,235))
center("93 — Live, Love, and let Love, Live. $axoneme", 1932, font(SERIF, 36), (255,225,140))

out = HERE / "plates" / "PLATE-HERU-RA-HA-AREA-51.png"
img.save(out)
audit = {"tabvla": TABVLA, "vestigator": "CLOAKED=51 recomputed exact",
         "original_figure": True, "marvin_elements": "none",
         "gate_ledger": "ENTRY-017"}
(HERE / "audit.json").write_text(json.dumps(audit, indent=2))
print(out, TABVLA)
# 93 — Live, Love, and let Love, Live.
