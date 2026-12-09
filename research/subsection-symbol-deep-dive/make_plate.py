#!/usr/bin/env python3
# =====================================================================
# 93 — THE SUBSECTION SYMBOL DEEP DIVE · PLATE OF FORMS
# A Scientific Illuminist instrument of the Deep Dive into § (U+00A7)
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 16° 55' Sagittarius, Luna in 16° 41' Sagittarius, dies Martis,
# Moon 10 / Day 12 of 28, Anno V:xii e.n. (2026-12-08 e.v.)
# Method of Science, Aim of Religion
#
# MECHANISM: draws the plate in four panels with PIL. The modern § and ¶
# are set in DejaVu Serif (a living typeface's face — a representation,
# printed as such). EVERY historical-form seat is a schematic redraw —
# bezier strokes drawn by this instrument — and is labeled SCHEMATIC on
# the plate's face: the record reached supplies the roads (Lewis 1894),
# not facsimile forms, and no redraw may pass as history.
# DOCTRINE: a form the record doesn't reach prints NOT REACHED or
# SCHEMATIC, never a confident fake. The propeller panel is the founder's
# epithet seat: DESCRIBED resemblance, his seeing filed as witness.
# =====================================================================

import math

from PIL import Image, ImageDraw, ImageFont

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

W, H = 2400, 1560
BG = (250, 246, 238)
INK = (30, 26, 22)
GOLD = (150, 110, 20)
FAINT = (110, 100, 88)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)


def F(path, size):
    return ImageFont.truetype(path, size)


def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)


def s_curve(cx, cy, w, h, width=10, flip=False, fill=INK):
    """Draw one S ductus as two opposed arcs (schematic stroke)."""
    pts = []
    for i in range(81):
        t = i / 80.0
        # parametric S: x oscillates, y descends steadily
        x = cx + (w / 2) * math.sin((t * 2 - 1) * math.pi * 0.82) * (1 if not flip else -1)
        y = cy - h / 2 + t * h
        pts.append((x, y))
    d.line(pts, fill=fill, width=width, joint="curve")


# ---- Title ----------------------------------------------------------
text(W / 2, 60, "THE SUBSECTION SYMBOL § — PLATE OF FORMS", F(SERIF_B, 64), anchor="ma")
text(W / 2, 140, "§ — AS THE PROPELLER (the founder's epithet, DESCRIBED)", F(SERIF, 40), fill=GOLD, anchor="ma")
d.line([(80, 205), (W - 80, 205)], fill=GOLD, width=4)

# ---- Panel 1: the modern mark ---------------------------------------
text(90, 240, "I. THE MARK AS IT STANDS", F(SERIF_B, 44))
text(330, 300, "§", F(SERIF, 460), anchor="ma")
text(330, 800, "set in a living face (DejaVu Serif) —\na representation, printed as such", F(SERIF, 30), fill=FAINT, anchor="ma")
text(120, 900, "Two common representations stand in the record:\nthe stacked-circle form and the open-ductus form.\nOne character, U+00A7, under both faces.", F(SERIF, 32))

# ---- Panel 2: the sibling's road (SCHEMATIC) -------------------------
text(900, 240, "II. THE SIBLING'S ROAD — ¶ (SCHEMATIC)", F(SERIF_B, 40))
road = [("—", "stroke"), ("Γ", "gamma"), ("K", "caput"), ("C", "capitulum"), ("¶", "stroked C → ¶")]
x = 930
for glyph, label in road:
    text(x + 60, 330, glyph, F(SERIF_B, 92), anchor="ma")
    text(x + 60, 450, label, F(SERIF, 27), fill=FAINT, anchor="ma")
    if label != "stroked C → ¶":
        text(x + 138, 360, "→", F(SERIF, 54), fill=GOLD)
    x += 245
text(930, 560, "Redrawn seats on the road of record (Lewis 1894):\nparagraphos stroke → gamma → K → C → the rubricator's\nstroked C, drawn fast for a thousand years, becomes ¶.\nSCHEMATIC — the record supplies the road, not facsimiles.", F(SERIF, 32))
text(930, 760, "¶ itself, set in the living face:", F(SERIF, 32))
text(970, 800, "¶", F(SERIF, 150))

# ---- Panel 3: the plural and the queue -------------------------------
text(90, 1010, "III. THE PLURAL AND THE QUEUE", F(SERIF_B, 44))
text(120, 1080, "§§", F(SERIF, 120))
text(330, 1105, "the plural, read “sections” — the sign doubled,\nas pp. doubles for pages (VERIFIED, DD-9)", F(SERIF, 32))
text(120, 1260, "*  †  ‡  §  ‖  ¶", F(SERIF_B, 64))
text(120, 1350, "the footnote reference-mark sequence — § fourth (VERIFIED, DD-10)", F(SERIF, 32))

# ---- Panel 4: the ductus and the propeller (SCHEMATIC / DESCRIBED) ---
text(1300, 1010, "IV. THE DUCTUS — AND THE PROPELLER", F(SERIF_B, 38))
# schematic ductus: two opposed S loops on one stroke
s_curve(1450, 1215, 120, 230, width=12)
text(1450, 1365, "SCHEMATIC ductus:\ntwo opposed loops,\none continuous stroke", F(SERIF, 27), fill=FAINT, anchor="ma")
# schematic propeller: hub + two opposed blades
cx, cy, r = 1830, 1215, 28
d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=8)
for ang in (35, 215):
    a = math.radians(ang)
    bx, by = cx + 150 * math.cos(a), cy + 95 * math.sin(a)
    d.line([(cx, cy), (bx, by)], fill=INK, width=26)
    d.ellipse([bx - 34, by - 34, bx + 34, by + 34], outline=INK, width=7)
text(1830, 1365, "SCHEMATIC propeller:\ntwo blades opposed\non one shaft", F(SERIF, 27), fill=FAINT, anchor="ma")
text(2075, 1120, "The resemblance\nis the founder's,\nfiled as witness\n(DESCRIBED) —\nnever put to\ninstruments.", F(SERIF, 25), fill=GOLD)

d.line([(80, H - 58), (W - 80, H - 58)], fill=GOLD, width=3)
text(W / 2, H - 48, "Every historical-form seat on this plate is a SCHEMATIC redraw, labeled as such. No form is passed as history that the record does not reach.",
     F(SERIF, 27), fill=FAINT, anchor="ma")

img.save("/home/hatch/workspace/pontifex/research/subsection-symbol-deep-dive/PLATE-SUBSECTION-SYMBOL.png")
print("plate saved")

# 93 — Live, Love, and let Love, Live.
