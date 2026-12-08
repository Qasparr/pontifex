#!/usr/bin/env python3
# =====================================================================
# 93 — THE YELLOW BRICKS · THE TWELVE — THE PLATE
# ---------------------------------------------------------------------
# Authorship attributed exclusively to Johnathan "Qasparr" Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# A Scientific Illuminist plate in the Oz Road form.
# Method of Science, Aim of Religion.
#
# MECHANISM: one winding road, sixty numbered bricks in twelve
# courses of five, drawn from bricks_twelve.py and from nothing
# else. The counts in the subtitle are computed from the table at
# draw time and asserted (12 seats x 5 bricks = 60) before a single
# pixel is laid — exact node counts by construction, per the Oz
# Road form of record (oz-road-31-nodes.png: gold bricks stand
# built; pale bricks stand ahead; the road is redrawn when a brick
# is laid). Course ribbons name each tongue at its first brick.
# The Sphinx cross-seat rides below the legend, carried from the
# sphinx-oz assignment plate — assignments unchanged, the three
# added seats (GREEN · BLACK · OPAL, founder's order 2026-12-08
# 18:46 EST) printed with their element -> seat mapping.
# =====================================================================
import math
import os
import sys
import textwrap

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bricks_twelve import TWELVE, SPHINX, counts  # noqa: E402
from PIL import Image, ImageDraw, ImageFont  # noqa: E402

HOME = os.path.expanduser("~")
OUT = os.path.join(HOME, "workspace/pontifex/research/oz-road/the-twelve/"
                         "the-twelve-road.png")

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

TOTAL, LAID, AHEAD, PER = counts()
assert TOTAL == 60 and len(TWELVE) == 12

W = 3200
BG = (250, 246, 236)
INK = (26, 20, 40)
PURPLE = (43, 16, 84)
GOLD_FILL = (246, 197, 62)
GOLD_EDGE = (146, 106, 12)
GOLD_DEEP = (196, 148, 26)
PALE_FILL = (243, 238, 222)
GREY = (110, 102, 88)

ROAD_TOP, ROAD_BOT = 430, 1180
LEG_TOP = 1300

# MECHANISM: the canvas height is COMPUTED, not guessed — every
# legend block's height is measured from the same wrap the draw
# pass uses, the Sphinx panel is placed below the taller column,
# and only then is the image created. (First strike's fixed height
# ran the legend through the panel; the count discipline applies
# to layout too.)
_WRAP = 64


def _block_height(row):
    h = 48
    for name, _status, note in row["bricks"]:
        h += 34 * len(textwrap.wrap(f"0. {name} \u2014 " + note, width=_WRAP)) + 10
    return h + 26


def _sphinx_height():
    h = 40 + 74
    for _p, _g, _f, _s, why in SPHINX["assignments"]:
        h += 44 + 34 * len(textwrap.wrap(why, width=118)) + 12
    h += 36 * len(SPHINX["signatures"]) + 8 + 48
    h += 36 * len(SPHINX["additions"])
    h += 34 * len(textwrap.wrap(SPHINX["provenance"], width=118)) + 120
    return h


_col_h = [0, 0]
for _idx, _row in enumerate(TWELVE):
    _col_h[0 if _idx < 6 else 1] += _block_height(_row)
SPHINX_TOP = LEG_TOP + max(_col_h) + 60
H = SPHINX_TOP + _sphinx_height()

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

title = ImageFont.truetype(SERIFB, 92)
sub = ImageFont.truetype(SANS, 40)
subb = ImageFont.truetype(SANSB, 40)
legend_h = ImageFont.truetype(SANSB, 34)
legend = ImageFont.truetype(SANS, 30)
legend_s = ImageFont.truetype(SANS, 27)
node_f = ImageFont.truetype(SANSB, 34)
course_f = ImageFont.truetype(SANSB, 36)
foot = ImageFont.truetype(SANS, 28)

# --- Title block -----------------------------------------------------
d.text((90, 56), "THE YELLOW BRICKS \u2014 THE TWELVE", font=title, fill=PURPLE)
d.text((90, 178),
       f"{TOTAL} Bricks on Twelve Roads of the CLEO Frame \u2014 {LAID} stand laid in gold; "
       f"{AHEAD} stand ahead in pale.",
       font=sub, fill=INK)
d.text((90, 238),
       "The twelve are the Familia\u2019s twelve core tongues (Plate VI of the upgrade), "
       "seated under the CLEO dial\u2019s frame.",
       font=sub, fill=INK)
d.text((90, 298),
       "Each road carries five bricks: the Roster Seat \u00b7 the Face Struck \u00b7 the Bank "
       "Weighed \u00b7 the Canon Audited \u00b7 the Tongue Sung.",
       font=sub, fill=INK)

# --- The road ---------------------------------------------------------
# MECHANISM: the road is a sine course sampled densely; the ribbon is
# two strokes (deep gold under, bright gold over) with brick ticks
# cut across it; nodes sit on the same samples, so the count on the
# road IS the count in the table.
N = TOTAL
pts = []
for i in range(N):
    t = i / (N - 1)
    x = 170 + t * (W - 340)
    y = (ROAD_TOP + ROAD_BOT) / 2 + math.sin(t * math.pi * 3.0) * 235 * -1 \
        + (t - 0.5) * 120
    pts.append((x, y))
dense = []
for i in range(1200):
    t = i / 1199
    x = 170 + t * (W - 340)
    y = (ROAD_TOP + ROAD_BOT) / 2 + math.sin(t * math.pi * 3.0) * 235 * -1 \
        + (t - 0.5) * 120
    dense.append((x, y))
d.line(dense, fill=GOLD_DEEP, width=104)
d.line(dense, fill=GOLD_FILL, width=88)
for i in range(0, 1200, 14):  # brick ticks across the ribbon
    x, y = dense[i]
    d.line([(x, y - 46), (x, y + 46)], fill=GOLD_DEEP, width=3)

num = 0
for si, row in enumerate(TWELVE):
    # MECHANISM: the course ribbon rides over the course's MIDDLE
    # brick, above the road on even courses, below on odd — centred
    # spans keep neighbouring ribbons out of each other's seats.
    mx, my = pts[si * 5 + 2]
    label = f"{row['seat']} \u00b7 {row['tongue']}"
    tw = d.textlength(label, font=course_f)
    ly = my - 128 if (si % 2 == 0) else my + 84
    d.rounded_rectangle([mx - tw / 2 - 16, ly, mx + tw / 2 + 16, ly + 52],
                        radius=10, fill=PURPLE)
    d.text((mx, ly + 7), label, font=course_f, fill=(255, 246, 200),
           anchor="ma")
    for bi, (name, status, _note) in enumerate(row["bricks"]):
        x, y = pts[num]
        num += 1
        fill = GOLD_FILL if status == "LAID" else PALE_FILL
        d.ellipse([x - 31, y - 31, x + 31, y + 31], fill=fill,
                  outline=(30, 24, 10), width=4)
        d.text((x, y - 19), str(num), font=node_f, fill=(20, 16, 8), anchor="ma")

# --- Legend: two columns of six tongue blocks -------------------------
def block(x0, y0, row, first_num):
    l = sum(1 for b in row["bricks"] if b[1] == "LAID")
    d.text((x0, y0), f"{row['seat']} \u00b7 {row['tongue']} \u2014 LAID {l} \u00b7 "
                     f"AHEAD {5 - l} \u2014 {row['vowels']}",
           font=legend_h, fill=PURPLE)
    y = y0 + 48
    n = first_num
    for name, status, note in row["bricks"]:
        tag = "LAID " if status == "LAID" else "AHEAD"
        d.text((x0, y), tag, font=legend_s,
               fill=(168, 118, 10) if status == "LAID" else GREY)
        head = f"{n}. {name} \u2014 "
        lines = textwrap.wrap(head + note, width=64)
        for j, ln in enumerate(lines):
            d.text((x0 + 96, y + j * 34), ln, font=legend_s, fill=INK)
        y += 34 * len(lines) + 10
        n += 1
    return y

col_x = [90, 1640]
col_y = [LEG_TOP, LEG_TOP]
for idx, row in enumerate(TWELVE):
    c = 0 if idx < 6 else 1
    col_y[c] = block(col_x[c], col_y[c], row, idx * 5 + 1) + 26

# --- The Sphinx cross-seat ---------------------------------------------
sy = SPHINX_TOP
d.line([(90, sy - 40), (W - 90, sy - 40)], fill=PURPLE, width=4)
d.text((90, sy), "THE FOUR POWERS OF THE SPHINX \u2014 cross-seated from the "
                 "sphinx-oz assignment plate",
       font=ImageFont.truetype(SERIFB, 44), fill=PURPLE)
sy += 74
for power, gloss, figure, seat, why in SPHINX["assignments"]:
    d.text((90, sy), f"{power} ({gloss}) \u2192 {figure} \u2014 {seat}",
           font=legend_h, fill=INK)
    sy += 44
    for ln in textwrap.wrap(why, width=118):
        d.text((120, sy), ln, font=legend_s, fill=INK)
        sy += 34
    sy += 12
for figure, line in SPHINX["signatures"]:
    d.text((90, sy), f"{figure} \u2014 {line}", font=legend_s, fill=INK)
    sy += 36
sy += 8
d.text((90, sy), "THREE SEATS ADDED \u2014 the Founder\u2019s order, 8 December 2026 e.v.:",
       font=legend_h, fill=PURPLE)
sy += 48
for name, seat, element, why in SPHINX["additions"]:
    d.text((90, sy), f"{name} \u2014 {seat} \u2192 {element}", font=legend_s, fill=INK)
    sy += 36
for ln in textwrap.wrap(SPHINX["provenance"], width=118):
    d.text((90, sy + 6), ln, font=legend_s, fill=GREY)
    sy += 34

d.text((90, H - 64),
       "Plate filed 2026-12-08 \u2014 statuses per the record of record; the road is "
       "redrawn when a brick is laid.",
       font=foot, fill=GREY)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
img.save(OUT)
print("twelve plate:", img.size, "->", OUT)
print(f"counts asserted: {TOTAL} bricks - LAID {LAID} - AHEAD {AHEAD}")
# 93 — Live, Love, and let Love, Live.
