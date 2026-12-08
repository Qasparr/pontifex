#!/usr/bin/env python3
# =====================================================================
# 93 — THE YELLOW BRICKS · THE SIXTY-SIX — THE PLATE
# ---------------------------------------------------------------------
# Authorship attributed exclusively to Johnathan "Qasparr" Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# A Scientific Illuminist plate in the Oz Road form.
# Method of Science, Aim of Religion.
#
# MECHANISM: sixty-six stations on one snaking road, drawn from
# bricks_sixty_six.py, which reads the branch manifests of record
# directly — no pairing or status is retyped. Each station carries
# its branch number, its pairing, and a 2x2 cluster of its four
# bricks in road order (1 The Manifest Seated · 2 The Offset Law /
# Head Proof · 3 The Five Outputs Filed · 4 The Pairing Sung),
# gold where LAID, pale where AHEAD. The census asserted at draw
# time: 66 stations x 4 bricks = 264; BUILT 12 · BOUNDARY 30 ·
# UNBUILT 24 in the manifests of record. The full 264-brick legend
# prints in THE-SIXTY-SIX-LEDGER.md; the plate carries the station
# map, the four-brick key, and the twelve BUILT roads named whole.
# =====================================================================
import os
import sys
import textwrap

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bricks_sixty_six import load_branches, counts  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

HOME = os.path.expanduser("~")
OUT = os.path.join(HOME, "workspace/pontifex/research/oz-road/the-sixty-six/"
                         "the-sixty-six-road.png")

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

ROWS = load_branches()
TOTAL, LAID, AHEAD = counts(ROWS)
assert TOTAL == 264 and len(ROWS) == 66

W = 3400
BG = (250, 246, 236)
INK = (26, 20, 40)
PURPLE = (43, 16, 84)
GOLD_FILL = (246, 197, 62)
PALE_FILL = (243, 238, 222)
GREY = (110, 102, 88)

GRID_TOP = 470
CELL_W, CELL_H = 296, 300
COLS, NROWS = 11, 6
LEG_TOP = GRID_TOP + NROWS * CELL_H + 60
H = LEG_TOP + 1010

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

title = ImageFont.truetype(SERIFB, 88)
sub = ImageFont.truetype(SANS, 38)
st_num = ImageFont.truetype(SANSB, 30)
st_pair = ImageFont.truetype(SANS, 24)
legend_h = ImageFont.truetype(SANSB, 34)
legend = ImageFont.truetype(SANS, 29)
foot = ImageFont.truetype(SANS, 28)

d.text((90, 52), "THE YELLOW BRICKS \u2014 THE SIXTY-SIX", font=title, fill=PURPLE)
d.text((90, 168),
       f"{TOTAL} Bricks on Sixty-Six Branch Roads \u2014 {LAID} stand laid in gold; "
       f"{AHEAD} stand ahead in pale.",
       font=sub, fill=INK)
d.text((90, 228),
       "The sixty-six are the Familia\u2019s branch manifests of record, BR-01\u2026BR-66 \u2014 "
       "C(12,2) pairings of the prior twelve tongues,",
       font=sub, fill=INK)
d.text((90, 284),
       "each seated as a manifest that references two tongue families and mints no glyphs "
       "of its own.",
       font=sub, fill=INK)
d.text((90, 352),
       "Each station\u2019s four bricks, in road order:  1 The Manifest Seated \u00b7 2 The Offset "
       "Law / Head Proof \u00b7 3 The Five Outputs Filed \u00b7 4 The Pairing Sung.",
       font=sub, fill=INK)

# --- Stations on a snaking road ---------------------------------------
def station_xy(i):
    """MECHANISM: snake order — odd rows run right-to-left, so the
    road never lifts its pen; station i's cell is exact by formula."""
    r, c = divmod(i, COLS)
    if r % 2 == 1:
        c = COLS - 1 - c
    return 60 + c * CELL_W, GRID_TOP + r * CELL_H

centers = []
for i, row in enumerate(ROWS):
    x0, y0 = station_xy(i)
    cx, cy = x0 + CELL_W / 2, y0 + 96
    centers.append((cx, cy))
d.line(centers, fill=(196, 148, 26), width=10)

for i, row in enumerate(ROWS):
    x0, y0 = station_xy(i)
    cx, cy = x0 + CELL_W / 2, y0 + 96
    d.ellipse([cx - 52, cy - 52, cx + 52, cy + 52], fill=(255, 252, 244),
              outline=(30, 24, 10), width=4)
    d.text((cx, cy - 34), "BR", font=ImageFont.truetype(SANSB, 22),
           fill=GREY, anchor="ma")
    d.text((cx, cy - 8), row["branch"].split("-")[1], font=st_num,
           fill=INK, anchor="ma")
    pair = row["pair"]
    d.text((cx, cy + 62), pair, font=st_pair, fill=INK, anchor="ma")
    # the 2x2 brick cluster, road order: 1 2 / 3 4
    bx, by = cx - 62, cy + 96
    for k, (_n, status, _note) in enumerate(row["bricks"]):
        dx, dy = (k % 2) * 64, (k // 2) * 40
        fill = GOLD_FILL if status == "LAID" else PALE_FILL
        d.rounded_rectangle([bx + dx, by + dy, bx + dx + 56, by + dy + 32],
                            radius=6, fill=fill, outline=(120, 96, 30), width=2)
        d.text((bx + dx + 28, by + dy + 4), str(k + 1),
               font=ImageFont.truetype(SANSB, 22), fill=(20, 16, 8), anchor="ma")
    # MECHANISM: the road's vertical runs pass through the corner
    # stations' status words; a field-coloured pad behind the word
    # keeps the census legible without moving the road.
    _sw = d.textlength(row["status_code"], font=st_pair)
    d.rectangle([cx - _sw / 2 - 6, by + 84, cx + _sw / 2 + 6, by + 118],
                fill=BG)
    d.text((cx, by + 88), row["status_code"], font=st_pair,
           fill=(168, 118, 10) if row["status_code"] == "BUILT" else GREY,
           anchor="ma")

# --- Legend band ---------------------------------------------------------
ly = LEG_TOP
d.line([(90, ly - 30), (W - 90, ly - 30)], fill=PURPLE, width=4)
d.text((90, ly), "THE CENSUS OF RECORD \u2014 the manifests\u2019 own words: "
                 "BUILT 12 \u00b7 BOUNDARY 30 \u00b7 UNBUILT 24",
       font=legend_h, fill=PURPLE)
ly += 56
built = [r for r in ROWS if r["status_code"] == "BUILT"]
built_txt = "The twelve BUILT roads, named whole: " + "; ".join(
    f"{r['branch']} {r['pair']}" for r in built) + "."
for ln in textwrap.wrap(built_txt, width=112):
    d.text((90, ly), ln, font=legend, fill=INK)
    ly += 38
ly += 14
notes = [
    "Brick 1, The Manifest Seated, stands LAID for all sixty-six \u2014 every manifest file "
    "stands, SHA-256\u2019d in BUILD-DATA.json.",
    "Brick 2 lays only where the manifest\u2019s status is BUILT; at BOUNDARY the register "
    "prints where it stops, and at UNBUILT the cell-by-cell check is owed \u2014 both stand AHEAD.",
    "Bricks 3 and 4 stand AHEAD for all sixty-six, printed honestly: no five-output dossier "
    "stands filed complete, and no seated pairing has been sung.",
    "THE PARTING, printed not smoothed: the seated manifests pair the PRIOR twelve, while "
    "the upgrade\u2019s Plate VII counts the NEW twelve\u2019s pairings. The number 66 carries; "
    "the pairings are two sets \u2014 this road runs the set that stands manifested and hashed.",
    "The full ledger \u2014 every branch, every brick, every note \u2014 prints in "
    "THE-SIXTY-SIX-LEDGER.md beside this plate.",
]
for nt in notes:
    for ln in textwrap.wrap(nt, width=112):
        d.text((90, ly), ln, font=legend, fill=INK)
        ly += 38
    ly += 12

d.text((90, H - 64),
       "Plate filed 2026-12-08 \u2014 statuses per the manifests of record; the road is "
       "redrawn when a brick is laid.",
       font=foot, fill=GREY)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
img.save(OUT)
print("sixty-six plate:", img.size, "->", OUT)
print(f"counts asserted: {TOTAL} bricks - LAID {LAID} - AHEAD {AHEAD}")
# 93 — Live, Love, and let Love, Live.
