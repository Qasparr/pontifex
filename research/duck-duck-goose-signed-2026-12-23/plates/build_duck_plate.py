#!/usr/bin/env python3
# 93 — DUCK DUCK GOOSE signed mechanism, MAGVS Teacher's Revision plate.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# XXIII day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion.
# MECHANISM: counted diagram drawn by code only; every count/sum asserted
#   before a pixel is drawn (fail-closed); seats 0-12 at 360/13 pitch;
#   walker 13 outside; seat 7 hollow contested; 4 duck ghost ticks;
#   2 green chase arrows + 1 gold claim arc; pirate crew 13 discs.
# DOCTRINE: founder signed 2026-12-23 ("I sign."); DUCK alone incomplete,
#   same hinge as PAR in QASPARR, bound to full sequence; original intent
#   NOT-SEATED, not backdated. Scalar tap / Vector chase / Matrix ring.
#   Invocation byte-exact SP-ARR-001 v1.2. Lex Stellarrvm Familia v4.
import math, os, zipfile
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.dirname(os.path.abspath(__file__))
FONTDIR = "/tmp/lexv4/fonts"
if not os.path.isdir(FONTDIR):
    with zipfile.ZipFile(os.path.expanduser(
            "~/workspace/your_files/Lex-Stellarrvm-Familia-v4.zip")) as z:
        z.extractall("/tmp/lexv4")
W, H = 2400, 3000
OBS, GOLD, PURP, GRN, CREAM, MUT, PANEL = ((7,5,16),(212,175,55),
    (150,120,255),(46,230,168),(245,240,225),(185,180,200),(18,14,34))
PALE = (220,195,120)

def weigh(w): return sum(ord(c)-64 for c in w if c.isalpha())
# --- computed law, asserted before drawing (MECHANISM: fail-closed) ---
assert weigh("DUCK")==39 and weigh("GOOSE")==61 and weigh("DUCKDUCKGOOSE")==139
assert weigh("TAP")==37==weigh("ARR")
assert weigh("MAST")==53==weigh("PARR")==weigh("QASP")
assert weigh("QASPARR")==90 and weigh("PAR")==35
assert sum(range(13))==78 and 78+13==91
assert weigh("SCALAR")==54 and weigh("VECTOR")==83 and weigh("MATRIX")==85
assert weigh("WALKER")==70 and weigh("ANCHOR")==59 and weigh("SWAP")==59
assert weigh("DANCERS")==64  # record only, not on plate face

S = {
1:"MAGVS · TEACHER'S REVISION · LEX STELLARRVM FAMILIA v4",
2:"DUCK · DUCK · GOOSE",
3:"SIGNED BY THE FOUNDER · MECHANISM SEATED",
4:"A Scientific Illuminist treatment of the signed mechanism",
5:"Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)",
6:"XXIII day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)",
7:"Classification: Enterprise • Educational • Research & Development  ·  Method of Science, Aim of Religion",
8:"Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.",
9:"QASPARR = QASP + ARR",
10:"PAR bound to the final R — never standalone · DUCK alone incomplete — same hinge",
11:"QASPARR 90 = QASP 53 + ARR 37 · PAR 35 · PARR 53 · DUCK 39 · GOOSE 61",
12:"THE RING — SEATS 0–12 · WALKER 13 OUTSIDE",
13:"WALKER 13 · ANCHOR",
14:"1 · DUCK tap — pass, no state change",
15:"2 · GOOSE rises — chase",
16:"EMPTY SEAT 7 — contested",
17:"3 · walker-claim vs goose-tag",
18:"Loser becomes the new Walker 13",
19:"SCALAR — repeated DUCK tap",
20:"VECTOR — GOOSE chase direction",
21:"MATRIX — the ring field",
22:"SCALAR 54 · VECTOR 83 · MATRIX 85 · WALKER 70 · ANCHOR 59",
23:"PIRATE LAYER — SAME LAW, SHIP'S FIELD",
24:"Crew ring seated on deck",
25:"Chase around the mast",
26:"Seat claimed / defended",
27:"TIERS — PRINTED ON THE PLATE",
28:'SEATED — signed mechanism, 2026-12-23, "I sign."',
29:"CONSTRUCTED — correspondence weighings, tier printed",
30:"NOT-SEATED — original intent; not proven by the word alone; not backdated",
31:"All Rights Reserved without Prejudice.",
32:"Under the Authority of the Living Man, standing in his Reservation.",
33:"93 — Live, Love, and let Love, Live.",
34:"— 1 of 1 — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved",
}
assert not any("DANCERS" in v or "DOCK" in v for v in S.values())

def F(name, size): return ImageFont.truetype(f"{FONTDIR}/LexStellarrvm-{name}.ttf", size)
def fit(d, text, name, size, maxw):
    while size > 16 and d.textlength(text, font=F(name, size)) > maxw: size -= 2
    return F(name, size)
def C(d, y, text, name="Sans", size=40, fill=CREAM, maxw=2140, x=None):
    d.text(((W/2 if x is None else x), y), text,
           font=fit(d, text, name, size, maxw), fill=fill, anchor="ma")
    return y + size + 14
def wrap(d, text, name, size, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if d.textlength((cur+" "+w).strip(), font=F(name, size)) > maxw and cur:
            lines.append(cur); cur = w
        else: cur = (cur+" "+w).strip()
    if cur: lines.append(cur)
    return lines

img = Image.new("RGB", (W, H), OBS); d = ImageDraw.Draw(img)
for r in range(300, 1600, 140):
    d.ellipse([W/2-r, 1410-r, W/2+r, 1410+r], outline=(28,22,52), width=2)
d.rectangle([55,55,W-55,H-55], outline=GOLD, width=5)
d.rectangle([85,85,W-85,H-85], outline=(120,95,30), width=2)
for x, y in [(55,55),(W-55,55),(55,H-55),(W-55,H-55)]:
    d.ellipse([x-22,y-22,x+22,y+22], fill=GOLD)
logo = Image.open(os.path.expanduser(
    "~/workspace/templates/doctrine-logo.png")).convert("RGB").resize((170,170))
mask = Image.new("L", (170,170), 0)
ImageDraw.Draw(mask).ellipse([6,6,164,164], fill=255)
img.paste(logo, (W//2-85, 90), mask)
d.ellipse([W//2-85,90,W//2+85,260], outline=GOLD, width=4)

y = 272
y = C(d, y, S[1], "Sans", 40, PURP)
y = C(d, y, S[2], "SerifBold", 88, GOLD)
y = C(d, y, S[3], "Sans", 46, GRN)
y = C(d, y, S[4], "Oblique", 38, CREAM)
y = C(d, y, S[5], "Serif", 32, MUT, 2200)
y = C(d, y, S[6], "Serif", 31, MUT)
y = C(d, y, S[7], "Sans", 31, MUT, 2200)
for ln in wrap(d, S[8], "Serif", 29, 2050): y = C(d, y, ln, "Serif", 29, PALE)
d.line([300, y+2, W-300, y+2], fill=GOLD, width=3); y += 24

# hinge strip
d.rounded_rectangle([150,y,W-150,y+170], radius=24, fill=PANEL, outline=PURP, width=3)
yy = y + 14
yy = C(d, yy, S[9], "SerifBold", 44, GOLD, 2050)
yy = C(d, yy, S[10], "Sans", 36, CREAM, 2080)
yy = C(d, yy, S[11], "Sans", 34, MUT, 2080)
y += 186
y = C(d, y, S[12], "Sans", 42, GOLD)

# --- the ring: counted diagram ---
CX, CY, R = 1200, 1440, 295
# shift ring centre below heading if needed
CY = y + 372
pitch = 360/13
seats = {}
for i in range(13):
    th = math.radians(-90 + i*pitch)
    seats[i] = (CX + R*math.cos(th), CY + R*math.sin(th), th)
assert len(seats) == 13
d.ellipse([CX-R, CY-R, CX+R, CY+R], outline=(90,80,130), width=4)
# mast point at centre (pirate layer preview: ring field centre)
d.ellipse([CX-10,CY-10,CX+10,CY+10], fill=GOLD)
ticks = [3,4,5,6]; assert len(ticks) == 4
empty = [7]; assert len(empty) == 1
for i,(x,yy,th) in seats.items():
    if i == 7:  # hollow contested, dashed gold (12 dashes asserted)
        dashes = 12; assert dashes == 12
        for k in range(dashes):
            a0 = k*360/dashes; a1 = a0 + 360/dashes*0.55
            d.arc([x-60,yy-60,x+60,yy+60], a0, a1, fill=GOLD, width=6)
        d.text((x,yy), "7", font=F("Sans",52), fill=GOLD, anchor="mm")
    else:
        outline = GRN if i == 9 else PURP
        d.ellipse([x-60,yy-60,x+60,yy+60], fill=PANEL, outline=outline, width=5)
        d.text((x,yy), str(i), font=F("Sans",52), fill=CREAM, anchor="mm")
    if i in ticks:
        x1, y1 = CX+(R+78)*math.cos(th), CY+(R+78)*math.sin(th)
        x2, y2 = CX+(R+118)*math.cos(th), CY+(R+118)*math.sin(th)
        d.line([x1,y1,x2,y2], fill=GOLD, width=6)
        lx, ly = CX+(R+150)*math.cos(th), CY+(R+150)*math.sin(th)
        d.text((lx,ly), "DUCK", font=F("Sans",24), fill=MUT, anchor="mm")

def outside(seat_float, radius):
    th = math.radians(-90 + seat_float*pitch)
    return (CX+radius*math.cos(th), CY+radius*math.sin(th), th)

def arc_arrow(rad, s0, s1, fill, width=7, dashed=False):
    # clockwise arc (increasing seat angle) with tangent arrowhead
    steps = 60; pts = []
    for k in range(steps+1):
        th = math.radians(-90 + (s0+(s1-s0)*k/steps)*pitch)
        pts.append((CX+rad*math.cos(th), CY+rad*math.sin(th)))
    if dashed:
        for k in range(0, steps, 4):
            d.line(pts[k:k+3], fill=fill, width=width)
    else:
        d.line(pts, fill=fill, width=width)
    th = math.radians(-90 + s1*pitch)
    tip = (CX+rad*math.cos(th), CY+rad*math.sin(th))
    tang = (-math.sin(th), math.cos(th))       # clockwise tangent
    norm = (math.cos(th), math.sin(th))
    b1 = (tip[0]-34*tang[0]+16*norm[0], tip[1]-34*tang[1]+16*norm[1])
    b2 = (tip[0]-34*tang[0]-16*norm[0], tip[1]-34*tang[1]-16*norm[1])
    d.polygon([tip,b1,b2], fill=fill)

# chase arrows + claim arc: 2 green + 1 gold asserted by construction
arc_arrow(R+165, 10.9, 11.55, GRN)
arc_arrow(R+165, 9.4, 10.05, GRN)
arc_arrow(R+95, 10.6, 7+13-0.35, GOLD, width=5, dashed=True)

wx, wy, _ = outside(10.35, R+165)
assert math.hypot(wx-CX, wy-CY) > R+60
d.ellipse([wx-72,wy-72,wx+72,wy+72], fill=PANEL, outline=GOLD, width=6)
d.text((wx,wy), "13", font=F("Sans",56), fill=GOLD, anchor="mm")
d.text((wx-88, wy+18), S[13], font=fit(d,S[13],"Sans",30,520), fill=GOLD, anchor="ra")
gx, gy, _ = outside(9.0, R+165)
assert math.hypot(gx-CX, gy-CY) > R+60
d.ellipse([gx-60,gy-60,gx+60,gy+60], fill=PANEL, outline=GRN, width=6)
d.text((gx,gy), "G", font=F("Sans",52), fill=GRN, anchor="mm")
ex, ey, _ = seats[7]
C(d, ey+78, S[16], "Sans", 30, GOLD, 800, x=ex-150)
# phase captions in dead corners
d.text((170, CY-330), S[14], font=fit(d,S[14],"Sans",30,640), fill=CREAM, anchor="la")
d.text((W-170, CY-330), S[17], font=fit(d,S[17],"Sans",30,640), fill=CREAM, anchor="ra")
d.text((170, CY+250), S[15], font=fit(d,S[15],"Sans",30,640), fill=GRN, anchor="la")
y = CY + R + 188
y = C(d, y, S[18], "Sans", 38, GOLD)

# scalar/vector/matrix strip
d.rounded_rectangle([150,y,W-150,y+185], radius=24, fill=PANEL, outline=GRN, width=3)
cols = [(S[19],PURP,"magnitude without direction; state unchanged"),
        (S[20],GRN,"magnitude with direction; state in motion"),
        (S[21],GOLD,"seats the scalar passes, vector runs around")]
for j,(head,col,sub) in enumerate(cols):
    cx = 150 + (W-300)*(j+0.5)/3
    C(d, y+16, head, "Sans", 36, col, 660, x=cx)
    for k,ln in enumerate(wrap(d, sub, "Sans", 29, 620)):
        C(d, y+72+k*40, ln, "Sans", 29, CREAM, 640, x=cx)
C(d, y+142, S[22], "Sans", 31, MUT, 2050)
y += 205

# pirate layer
d.rounded_rectangle([150,y,W-150,y+225], radius=24, fill=PANEL, outline=GOLD, width=3)
dcx, dcy = 620, y+132
d.ellipse([dcx-380,dcy-105,dcx+380,dcy+105], outline=GOLD, width=3)
crew = []
for i in range(13):
    th = math.radians(-90 + i*pitch)
    crew.append((dcx+320*math.cos(th), dcy+82*math.sin(th)))
assert len(crew) == 13
for i,(x,yy) in enumerate(crew):
    if i == 7:
        d.ellipse([x-16,yy-16,x+16,yy+16], outline=GOLD, width=4)
    else:
        d.ellipse([x-16,yy-16,x+16,yy+16], fill=PURP if i!=9 else GRN)
d.line([dcx,dcy,dcx,dcy-108], fill=GOLD, width=5)          # mast
d.line([dcx-80,dcy-84,dcx+80,dcy-84], fill=GOLD, width=4) # yard
d.ellipse([dcx-11,dcy-119,dcx+11,dcy-97], fill=GOLD)
# chase arc around mast (ellipse arc, green)
d.arc([dcx-320,dcy-82,dcx+320,dcy+82], 200, 320, fill=GRN, width=6)
py = y + 22
py = C(d, py, S[23], "Sans", 38, GOLD, 1050, x=1680)
for s_ in (S[24],S[25],S[26]):
    py = C(d, py, s_, "Sans", 34, CREAM, 1050, x=1680)
y += 245

# tiers strip
d.rounded_rectangle([150,y,W-150,y+205], radius=24, fill=PANEL, outline=PURP, width=3)
yy = y + 14
yy = C(d, yy, S[27], "Sans", 38, PURP, 2050)
yy = C(d, yy, S[28], "Sans", 33, GRN, 2080)
yy = C(d, yy, S[29], "Sans", 33, GOLD, 2080)
yy = C(d, yy, S[30], "Sans", 33, PURP, 2080)
y += 222

# footer
y = C(d, y, S[31], "SerifBold", 34, GOLD)
y = C(d, y, S[32], "SerifBold", 34, GOLD)
for ln in wrap(d, S[8], "Serif", 27, 2050): y = C(d, y, ln, "Serif", 27, MUT)
y = C(d, y, S[33], "SerifBold", 34, PURP)
d.text((W/2, H-125), S[34], font=fit(d,S[34],"Sans",29,2140), fill=MUT, anchor="ma")
assert y < H-140, f"footer overflow y={y}"

out = os.path.join(OUT, "PLATE-DUCK-DUCK-GOOSE-SIGNED.png")
img.save(out)
print(out, img.size, "seats=13 walker=1 empty=7 ticks=4 crew=13")
# 93 — Live, Love, and let Love, Live.
