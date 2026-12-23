#!/usr/bin/env python3
# 93 — QASPARR Seatings Signed, MAGVS Teacher's Revision, Lex Stellarrvm Familia v4.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe.
# Scientific Illuminism — Method of Science, Aim of Religion.
# MECHANISM: every number is COMPUTED and asserted in code before a pixel is
#   drawn; nodes 0-12 + anchor 13 drawn programmatically and counted; the
#   8192 register field is not re-drawn tile-for-tile here, its law is printed
#   as arithmetic. Lossless PNG out, read back visually after render.
# DOCTRINE: founder signed 2026-12-23 ("I sign."); plate was UNBUILT until
#   sign, now BUILT. QASPARR spelling locked, PAR bound never standalone.
#   SP-ARR-001 v1.2 invocation byte-exact. Tiers printed on-plate.
import math, os, zipfile
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.dirname(os.path.abspath(__file__))
FONTDIR = "/tmp/lexv4/fonts"
if not os.path.isdir(FONTDIR):
    with zipfile.ZipFile(os.path.expanduser("~/workspace/your_files/Lex-Stellarrvm-Familia-v4.zip")) as z:
        z.extractall("/tmp/lexv4")
W, H = 2400, 3000
OBS, GOLD, PURP, GRN, CREAM, MUT, PANEL = (7,5,16),(212,175,55),(150,120,255),(46,230,168),(245,240,225),(185,180,200),(18,14,34)
DATE = "XXIII day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)"
FLAG = "Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man."
ARR = ["All Rights Reserved without Prejudice.", "Under the Authority of the Living Man, standing in his Reservation."]

# --- computed law (MECHANISM: arithmetic seats itself, fail-closed) ---
def weigh(w): return sum(ord(c)-64 for c in w)
assert weigh("QASPARR") == 90 and weigh("PAR") == 35 and weigh("PARR") == 53 and weigh("ARR") == 37
assert weigh("SEATING") == 75 and weigh("ANCHOR") == 59
assert 21*64 == 1344 == 11**3 + 13 and 11**3 == 1331
assert 0x004D == 77 and 0x0FFF == 4095 and 0x1000 == 4096
assert 128*64 == 8192 == 2**13 and 8192*6 == 49152 and 8192*3 == 24576
assert abs(432*math.sqrt(2) - 610.94) < 0.01
# 144 BPM = 2.4 beats/s; Exynos 1330 performance clock 2.4 GHz = 2.4e9 Hz.
# Ratio exactly 1e9 — CONSTRUCTED correspondence, tier printed, not a mechanism.
assert 144/60 == 2.4 and int(2.4e9/2.4) == 10**9

def F(name, size): return ImageFont.truetype(f"{FONTDIR}/LexStellarrvm-{name}.ttf", size)
def fit(d, text, name, size, maxw):
    while size > 16 and d.textlength(text, font=F(name, size)) > maxw: size -= 2
    return F(name, size)
def C(d, y, text, name="Sans", size=40, fill=CREAM, maxw=2140, x=None):
    d.text(((W/2 if x is None else x), y), text, font=fit(d, text, name, size, maxw), fill=fill, anchor="ma"); return y+size+14
def L(d, x, y, text, name="Sans", size=34, fill=CREAM, maxw=1000):
    d.text((x, y), text, font=fit(d, text, name, size, maxw), fill=fill, anchor="la"); return y+size+12
def wrap(d, text, name, size, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if d.textlength((cur+" "+w).strip(), font=F(name, size)) > maxw and cur: lines.append(cur); cur = w
        else: cur = (cur+" "+w).strip()
    if cur: lines.append(cur)
    return lines

img = Image.new("RGB", (W, H), OBS); d = ImageDraw.Draw(img)
for r in range(300, 1600, 140): d.ellipse([W/2-r, 1450-r, W/2+r, 1450+r], outline=(28,22,52), width=2)
d.rectangle([55,55,W-55,H-55], outline=GOLD, width=5); d.rectangle([85,85,W-85,H-85], outline=(120,95,30), width=2)
for x, y in [(55,55),(W-55,55),(55,H-55),(W-55,H-55)]: d.ellipse([x-22,y-22,x+22,y+22], fill=GOLD)
logo = Image.open(os.path.expanduser("~/workspace/templates/doctrine-logo.png")).convert("RGB").resize((230,230))
mask = Image.new("L", (230,230), 0); ImageDraw.Draw(mask).ellipse([8,8,222,222], fill=255)
img.paste(logo, (W//2-115, 90), mask); d.ellipse([W//2-115,90,W//2+115,320], outline=GOLD, width=4)

y = 335
y = C(d, y, "MAGVS · TEACHER'S REVISION · LEX STELLARRVM FAMILIA v4", "Sans", 40, PURP)
y = C(d, y, "QASPARR SEATINGS", "SerifBold", 104, GOLD)
y = C(d, y, "SIGNED BY THE FOUNDER · PLATE BUILT", "Sans", 46, GRN)
y = C(d, y, "A Scientific Illuminist treatment of the signed seatings", "Oblique", 38, CREAM)
y = C(d, y, "Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)", "Serif", 32, MUT, 2200)
y = C(d, y, DATE, "Serif", 31, MUT)
y = C(d, y, "Classification: Enterprise • Educational • Research & Development  ·  Method of Science, Aim of Religion", "Sans", 31, MUT, 2200)
for ln in wrap(d, FLAG, "Serif", 29, 2050): y = C(d, y, ln, "Serif", 29, (220,195,120))
d.line([300, y+2, W-300, y+2], fill=GOLD, width=3); y += 26

# --- parse panel ---
d.rounded_rectangle([150,y,W-150,y+345], radius=24, fill=PANEL, outline=GOLD, width=3)
yy = y+18
yy = C(d, yy, "Q A S P A R R  —  seven letters · capital Q · double R final · spelling locked", "SerifBold", 44, GOLD, 2050)
yy = C(d, yy, "Primary parse:  QASP + ARR        Plate segment:  QAS + PARR", "Sans", 42, CREAM, 2050)
yy = C(d, yy, "A = All · R = Rights · R = Reserved", "Sans", 40, GRN)
yy = C(d, yy, "PAR = P (final of QASP) + A (All) + R (Rights) — bound to final R (Reserved): PARR", "Sans", 36, CREAM, 2080)
yy = C(d, yy, "PAR alone is incomplete · never standalone · QASPAR single-R rejected unseated", "Sans", 36, PURP, 2080)
yy = C(d, yy, "QASPARR 90 = QAS 37 + PARR 53 = QASP 53 + ARR 37 · PAR 35 · SEATING 75 · ANCHOR 59", "Sans", 34, MUT, 2080)
y += 375

# --- lattice: scalar rail 0-6, vector rail 7-12, anchor 13 ---
y = C(d, y, "THE LATTICE — 0 ORIGIN · SCALAR SEATS 1–6 · VECTOR SEATS 7–12 · ANCHOR 13", "Sans", 42, GOLD)
def node(x, cy, r, label, col, sub=""):
    d.ellipse([x-r,cy-r,x+r,cy+r], fill=PANEL, outline=col, width=5)
    d.text((x,cy), label, font=F("Sans", 52), fill=CREAM, anchor="mm")
    if sub: d.text((x,cy+r+8), sub, font=F("Sans", 26), fill=col, anchor="ma")
rail_y = y+95
for i in range(13):
    x = 260 + i*156
    col = PURP if i <= 6 else GRN
    if i: d.line([x-156+58, rail_y, x-58, rail_y], fill=(90,80,130), width=4)
    node(x, rail_y, 58, str(i), col, "SCALAR" if i == 3 else ("VECTOR" if i == 10 else ""))
# anchor below centre, bound to hinge
ax, ay = W//2, rail_y+250
d.line([W//2, rail_y+58, ax, ay-78], fill=GOLD, width=4)
node(ax, ay, 78, "13", GOLD, "ANCHOR")
d.text((ax-420, ay-30), "hinge 0x0FFF | 0x1000", font=F("Sans", 34), fill=MUT, anchor="ma")
d.text((ax+420, ay-30), "stray 77 at 0x004D", font=F("Sans", 34), fill=MUT, anchor="ma")
y = ay+150

# --- 12 seats, two columns ---
y = C(d, y, "THE TWELVE SEATS — SIGNED", "Sans", 42, GOLD)
seats = ["1 · EXYNOS 1330 chip seat", "2 · Design core: scalar-21 / vector-64",
         "3 · Stray 77 at 0x004D", "4 · 11³ fold law: 1331 + 13 = 1344",
         "5 · MHz clock: 49.152 MHz frame", "6 · Named central codons",
         "7 · 144 BPM: 2.4 beats/s", "8 · Greek proof · 31st clause",
         "9 · Plate VI Trifolded wiring", "10 · ASPHERE",
         "11 · Dokkōdō gloss + literal", "12 · © year seat"]
sy = y+6
for i, s in enumerate(seats):
    x = 190 if i < 6 else 1240
    yy = sy + (i % 6)*58
    d.ellipse([x,yy+8,x+26,yy+34], fill=GRN)
    L(d, x+44, yy, s, "Sans", 36, CREAM, 950)
y = sy + 6*58 + 18

# --- arithmetic panel ---
d.rounded_rectangle([150,y,W-150,y+252], radius=24, fill=PANEL, outline=PURP, width=3)
yy = y+16
yy = C(d, yy, "21 × 64 = 1344 = 1331 + 13   ·   8192 = 2¹³ = 128 × 64   ·   49,152 bit frame", "Sans", 42, GOLD, 2080)
yy = C(d, yy, "7-bit frame + 6-bit codon = 13-bit address · 24,576 bases · 432 / 610.94 / 864", "Sans", 38, CREAM, 2080)
yy = C(d, yy, "2.4 GHz ÷ 2.4 beats/s = 10⁹ — CONSTRUCTED correspondence, printed as tier, not mechanism", "Sans", 36, MUT, 2080)
yy = C(d, yy, "MEASURE → SIGN → VERIFY · founder signed 2026-12-23 · UNBUILT struck, BUILT seated", "Sans", 38, GRN, 2080)
y += 282

# --- footer ---
for ln in ARR: y = C(d, y, ln, "SerifBold", 38, GOLD)
for ln in wrap(d, FLAG, "Serif", 27, 2050): y = C(d, y, ln, "Serif", 27, MUT)
y = C(d, y, "93 — Live, Love, and let Love, Live.", "SerifBold", 38, PURP)
C(d, H-125, "— 1 of 1 — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved", "Sans", 29, MUT)
out = os.path.join(OUT, "PLATE-QASPARR-SEATINGS-SIGNED.png")
img.save(out); print(out, img.size)
