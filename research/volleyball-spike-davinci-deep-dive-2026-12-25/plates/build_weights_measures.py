#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
THE SPIKE — WEIGHTS & MEASURES OVERLAY
XXV day of December, Dies Veneris, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
MECHANISM: generator paints art only (raw, no text); every label,
dimension line and counted mark below is drawn by code in Lex
Stellarrvm Familia v4. Parabola: 13 counted stations, t=2*sqrt(2h/g).
DOCTRINE: original generic player; no source frame or likeness copied.
93 — Live, Love, and let Love, Live.
"""
import math, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "DAVINCI-SKETCH-SPIKE-RAW.png")
OUT = os.path.join(HERE, "DAVINCI-SKETCH-SPIKE-WEIGHTS-MEASURES.png")
FONTS = os.path.expanduser("~/workspace/pontifex/research/unbuilt-parts-2026-12-21/slice-d-lex-v4/package/fonts")
SERIF = os.path.join(FONTS, "LexStellarrvm-Serif.ttf")
BOLD = os.path.join(FONTS, "LexStellarrvm-SerifBold.ttf")
OBL = os.path.join(FONTS, "LexStellarrvm-Oblique.ttf")
INK = (74, 52, 32); INK2 = (110, 78, 44); PARCH = (233, 216, 188)
ACCENT = (128, 62, 34)

def F(path, size): return ImageFont.truetype(path, size)
def text(d, xy, s, font, fill=INK, anchor="la", spacing=6):
    d.multiline_text(xy, s, font=font, fill=fill, anchor=anchor, spacing=spacing)
def leader(d, p1, p2):
    d.line([p1, p2], fill=ACCENT, width=3)
    d.ellipse([p1[0]-6, p1[1]-6, p1[0]+6, p1[1]+6], outline=ACCENT, width=3)
def arrow(d, p1, p2):
    d.line([p1, p2], fill=INK, width=3)
    for p, sgn in [(p1, 1), (p2, -1)]:
        dx = 14*sgn if p2[0] != p1[0] else 0
        dy = 14*sgn if p2[1] != p1[1] else 0
        if dx: d.polygon([p, (p[0]+dx, p[1]-7), (p[0]+dx, p[1]+7)], fill=INK)
        else: d.polygon([p, (p[0]-7, p[1]+dy), (p[0]+7, p[1]+dy)], fill=INK)

raw = Image.open(RAW).convert("RGB")
W, RH = raw.size
assert (W, RH) == (1408, 1760), raw.size
H = RH + 560
img = Image.new("RGB", (W, H), PARCH)
img.paste(raw, (0, 0))
d = ImageDraw.Draw(img, "RGBA")
# parchment blend strip at seam
for i in range(30):
    d.line([(0, RH+i), (W, RH+i)], fill=(233, 216, 188, 255))
d.rectangle([24, 24, W-24, H-24], outline=INK2, width=2)

# --- title, top-left empty parchment ---
text(d, (64, 56), "THE SPIKE", F(BOLD, 72))
text(d, (66, 142), "Weights & Measures", F(OBL, 40), INK2)
text(d, (66, 192), "a DaVinci pencil study", F(OBL, 30), INK2)
d.line([(66, 238), (430, 238)], fill=INK2, width=2)

# --- ball callout, top-right ---
leader(d, (1045, 170), (1148, 118))
text(d, (1132, 62), "BALL\n260-280 g\ncirc. 65-67 cm", F(BOLD, 30), INK, spacing=8)

# --- net callout + vertical dimension at right post ---
# net top tape near (1195,955); court floor near post base (1205,1390)
d.line([(1262, 955), (1262, 1390)], fill=ACCENT, width=3)
for y in (955, 1390):
    d.line([(1232, y), (1292, y)], fill=ACCENT, width=3)
    d.polygon([(1262, y), (1253, y+16 if y == 955 else y-16),
               (1271, y+16 if y == 955 else y-16)], fill=ACCENT)
text(d, (1218, 800), "NET\n2.24 m\n(women)", F(BOLD, 34), INK, spacing=8)

# --- counted jump arc: 13 stations, rising half-parabola left of body ---
stations = []
for i in range(13):
    t = i / 12.0
    x = 215 + 455 * t
    y = 1360 - 660 * (1 - (1 - t) ** 2)  # parabola, apex station 13
    stations.append((x, y))
for i in range(12):  # dashed segments between counted stations
    x1, y1 = stations[i]; x2, y2 = stations[i+1]
    for k in range(4):
        a, b = k/4, k/4 + 0.14
        d.line([(x1+(x2-x1)*a, y1+(y2-y1)*a), (x1+(x2-x1)*b, y1+(y2-y1)*b)],
               fill=ACCENT, width=3)
for (x, y) in stations:
    d.ellipse([x-7, y-7, x+7, y+7], outline=ACCENT, width=3)
assert len(stations) == 13
leader(d, stations[4], (150, 905))
text(d, (58, 812), "JUMP ARC\n13 counted\nstations", F(BOLD, 32), INK, spacing=7)

# --- contact note, left margin clear of figure ---
text(d, (58, 330), "CONTACT\nabove\nthe net", F(OBL, 32), INK2, spacing=7)

# --- bottom panel: court plan, weights table, hang-time parabola ---
py = RH + 36
d.line([(56, py), (W-56, py)], fill=INK2, width=2)
text(d, (56, py+18), "COURT PLAN (25 px = 1 m)", F(BOLD, 29))
# court 18x9 m at 25px/m = 450x225
cx0, cy0, cx1, cy1 = 56, py+118, 56+450, py+118+225
d.rectangle([cx0, cy0, cx1, cy1], outline=INK, width=3)
mid = (cx0+cx1)//2
d.line([(mid, cy0), (mid, cy1)], fill=INK, width=3)          # centre line / net
for sgn in (-1, 1):                                            # attack lines, 3 m = 75 px
    ax = mid + sgn*75
    for yy in range(cy0, cy1, 18):
        d.line([(ax, yy), (ax, min(yy+10, cy1))], fill=ACCENT, width=3)
arrow(d, (cx0, cy0-26), (cx1, cy0-26))
text(d, (mid, cy0-62), "18 m", F(BOLD, 30), INK, anchor="ma")
arrow(d, (cx1+30, cy0), (cx1+30, cy1))
text(d, (cx1+44, (cy0+cy1)//2), "9 m", F(BOLD, 30), INK, anchor="lm")
text(d, (cx0, cy1+14), "attack line 3 m each side", F(OBL, 27), INK2)

# middle: weights & measures table
tx = 640
text(d, (tx, py+18), "WEIGHTS & MEASURES", F(BOLD, 30))
rows = ["Net (women)      2.24 m", "Ball mass        260-280 g",
        "Ball circumf.    65-67 cm", "Court            18 \u00d7 9 m",
        "Attack line      3 m"]
for i, r in enumerate(rows):
    text(d, (tx, py+78+i*52), r, F(SERIF, 31))
    d.line([(tx, py+122+i*52), (tx+430, py+122+i*52)], fill=(180, 150, 110), width=1)

# right: hang-time parabola inset, counted
ix0, iy1 = 1110, py+330
text(d, (1090, py+18), "HANG TIME", F(BOLD, 30))
text(d, (1090, py+62), "t = 2\u221a(2h/g)", F(BOLD, 34), ACCENT)
pts = []
for i in range(13):
    t = i/12.0
    pts.append((ix0 + 230*t, iy1 - 150*4*t*(1-t)))
for i in range(12):
    d.line([pts[i], pts[i+1]], fill=ACCENT, width=3)
for (x, y) in pts:
    d.ellipse([x-5, y-5, x+5, y+5], fill=ACCENT)
d.line([(ix0-14, iy1), (ix0+248, iy1)], fill=INK, width=2)
h = 0.60; t_hang = 2*math.sqrt(2*h/9.81)
text(d, (1082, iy1+16), f"h=0.60 m, t={t_hang:.2f} s", F(SERIF, 28))

text(d, (56, H-58), "Original house artwork - generic player, no source frame or likeness copied - 2026-12-25",
     F(OBL, 25), INK2)
img.save(OUT)
print("saved", OUT, img.size, "stations", len(stations), "t_hang", round(t_hang, 4))
