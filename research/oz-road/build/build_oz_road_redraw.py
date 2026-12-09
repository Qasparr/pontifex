#!/usr/bin/env python3
# =====================================================================
# 93 — THE OZ ROAD, REDRAWN — 32 NODES
# ---------------------------------------------------------------------
# Authorship attributed exclusively to Johnathan "Qasparr" Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# A Scientific Illuminist redrawing of the Black's road.
# Method of Science, Aim of Religion.
#
# MECHANISM: the plate of record (oz-road-31-nodes.png, filed
# 2026-10-28) rules: "the road is redrawn when a brick is laid."
# The reaudit of 2026-12-08 found one brick laid \u2014 E1, The Finale
# Commissioned, emerged and laid at its ordering \u2014 so the road is
# redrawn with 32 nodes in the plate's own form: the same winding
# course, the same 2027 tower, bricks 1\u201331 at their numbers and
# names of record (unchanged), E1 seated in gold between 20 and 21
# at the road's present frontier. Change marks ride the legend:
# \u2020 brick 15 (standing changed), \u2021 brick 22 (scope enlarged),
# \u00a7 brick 31 (parted) \u2014 each keyed to the Reaudit. The 31-node
# plate is NOT touched: it stands at its path, marked, never
# vanished; this file is its successor, not its replacement.
# =====================================================================
import math
import os

from PIL import Image, ImageDraw, ImageFont

HOME = os.path.expanduser("~")
OUTS = [
    os.path.join(HOME, "workspace/blacks-2e/oz-road-32-nodes.png"),
    os.path.join(HOME, "workspace/pontifex/research/blacks-teachers-editions/"
                       "final/oz-road-32-nodes.png"),
    os.path.join(HOME, "workspace/pontifex/research/oz-road/reaudit/"
                       "oz-road-32-nodes.png"),
]

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

# (label, name-line, state) in road order \u2014 1\u201320 of record, E1
# emerged, 21\u201331 of record. Legend text is the plate of record's own.
NODES = [
    ("1", "The Word Given \u2014 the project ordered, 2026-10-04", "DONE"),
    ("2", "Source Secured \u2014 the 1910 djvu text in hand", "DONE"),
    ("3", "Title Page Verified \u2014 2nd ed., West, 1910", "DONE"),
    ("4", "The Method Filed \u2014 TRVVTH-METHOD.md", "DONE"),
    ("5", "The 5th Edition Refused \u2014 copyright to 2074; the public-domain road chosen", "DONE"),
    ("6", "Full-Text Parse \u2014 13,145 entries", "DONE"),
    ("7", "The Wells at Work \u2014 4,502 footnotes set", "DONE"),
    ("8", "The KJV Diff \u2014 1,424 exact; 8 corrections in the errata", "DONE"),
    ("9", "The 5e Census \u2014 21,979 headwords, metadata only", "DONE"),
    ("10", "The 253 Reconciled \u2014 the between-parses gap closed to zero", "DONE"),
    ("11", "The Marriage \u2014 2e x 5e attestation, 58 pp", "DONE"),
    ("12", "Vol. I Layered \u2014 the 3,342 pp pipeline proven", "DONE"),
    ("13", "Scan Markers Set \u2014 775 markers over 772 entries", "DONE"),
    ("14", "SANS JOUR Marked \u2014 struck in place, never vanished", "DONE"),
    ("15", "Final Teacher's Edition \u2014 3,735 pp, pushed \u2020", "DONE"),
    ("16", "Covers Ruled \u2014 Scales of Ma'at; the Open Word", "DONE"),
    ("17", "The Binder's Package \u2014 goatskin spec and mockups", "DONE"),
    ("18", "MAGVS Red Letter \u2014 the purple, green, and gold design", "DONE"),
    ("19", "The RFQ Drafted \u2014 5,000 units to quote", "DONE"),
    ("20", "The Triptych Rendered \u2014 front, spine, and back", "DONE"),
    ("E1", "The Finale Commissioned \u2014 the single-PDF synthesis ordered, 2026-12-08", "EMERGED"),
    ("21", "Scan-Verification Audit \u2014 every entry against the page images", "AHEAD"),
    ("22", "Inserts Rebuilt \u2014 When, Where, Why, and How \u2021", "AHEAD"),
    ("23", "The Ten Flags \u2014 GALLOWS and its fellows, the author's pen", "AHEAD"),
    ("24", "Changed-Form Resolved \u2014 the UNCHARTED cleared or confirmed", "AHEAD"),
    ("25", "The Volume Cut \u2014 Vol. I and Vol. II divided for binding", "AHEAD"),
    ("26", "Quotes Returned \u2014 the binders answer", "AHEAD"),
    ("27", "Dies Struck \u2014 feather, seal, and sign in brass", "AHEAD"),
    ("28", "The Proof Copy \u2014 one bound sample approved", "AHEAD"),
    ("29", "The Final Red-Pen Pass \u2014 the author's hand over all", "AHEAD"),
    ("30", "The Run \u2014 5,000 units bound and embossed", "AHEAD"),
    ("31", "The 2027 Set \u2014 delivered; the road's end is a door \u00a7", "AHEAD"),
]
assert len(NODES) == 32

W, H = 3200, 2600  # height carries the 21-line gold column + marks line + footer
BG = (250, 246, 236)
INK = (26, 20, 40)
PURPLE = (43, 16, 84)
GOLD_FILL = (246, 197, 62)
GOLD_DEEP = (196, 148, 26)
PALE_FILL = (243, 238, 222)
GREY = (110, 102, 88)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
title = ImageFont.truetype(SERIFB, 96)
sub = ImageFont.truetype(SANS, 40)
node_f = ImageFont.truetype(SANSB, 32)
node_e = ImageFont.truetype(SANSB, 27)
legend = ImageFont.truetype(SANS, 30)
legend_b = ImageFont.truetype(SANSB, 30)
foot = ImageFont.truetype(SANS, 27)

d.text((90, 52), "THE OZ ROAD", font=title, fill=PURPLE)
d.text((90, 172),
       "32 Nodes of the Black's 2nd Edition Project \u2014 the yellowbricked roadmap, "
       "redrawn 2026-12-08.", font=sub, fill=INK)
d.text((90, 228),
       "Gold bricks stand built; pale bricks stand ahead; the purple-sealed brick "
       "emerged today.", font=sub, fill=INK)

# --- The road (the plate of record's own course) ----------------------
def road_y(t):
    return 800 + math.sin(t * math.pi * 3.0) * 235 * -1 + (t - 0.5) * 120

dense = [(170 + (i / 1199) * (W - 340), road_y(i / 1199)) for i in range(1200)]
d.line(dense, fill=GOLD_DEEP, width=104)
d.line(dense, fill=GOLD_FILL, width=88)
for i in range(0, 1200, 14):
    x, y = dense[i]
    d.line([(x, y - 46), (x, y + 46)], fill=GOLD_DEEP, width=3)

# The 2027 tower at the road's end (the plate of record's device).
tx, ty = W - 250, road_y(1.0) - 330
d.rectangle([tx, ty + 90, tx + 130, ty + 330], outline=PURPLE, width=7)
d.polygon([(tx - 18, ty + 90), (tx + 65, ty), (tx + 148, ty + 90)],
          outline=PURPLE, width=7)
d.text((tx + 65, ty + 130), "2027", font=ImageFont.truetype(SANSB, 40),
       fill=PURPLE, anchor="ma")

for i, (label, _line, state) in enumerate(NODES):
    t = i / (len(NODES) - 1)
    x, y = 170 + t * (W - 340), road_y(t)
    if state == "EMERGED":
        d.ellipse([x - 34, y - 34, x + 34, y + 34], fill=GOLD_FILL,
                  outline=PURPLE, width=6)
        d.text((x, y - 16), label, font=node_e, fill=PURPLE, anchor="ma")
    else:
        fill = GOLD_FILL if state == "DONE" else PALE_FILL
        d.ellipse([x - 31, y - 31, x + 31, y + 31], fill=fill,
                  outline=(30, 24, 10), width=4)
        d.text((x, y - 19), label, font=node_f, fill=(20, 16, 8), anchor="ma")

# --- Legend: the plate of record's two columns, E1 in the gold column --
def legend_block(x0, y0, rows):
    y = y0
    for label, line, state in rows:
        if state == "EMERGED":
            d.text((x0, y), "EMERGED", font=legend_b, fill=PURPLE)
            d.text((x0 + 150, y), f"{label}. {line}", font=legend, fill=INK)
        else:
            tag = "DONE " if state == "DONE" else "AHEAD"
            d.text((x0, y), tag, font=legend_b,
                   fill=(168, 118, 10) if state == "DONE" else GREY)
            d.text((x0 + 110, y), f"{label}. {line}", font=legend, fill=INK)
        y += 46
    return y

left = [n for n in NODES if n[2] in ("DONE", "EMERGED")]
right = [n for n in NODES if n[2] == "AHEAD"]
legend_block(90, 1420, left)
legend_block(90, 1420 + 46 * len(left) + 8, [])  # (spacing anchor, no-op)
legend_block(1660, 1420, right)

fy = 1420 + 46 * len(left) + 26
d.text((90, fy),
       "\u2020 Brick 15 \u2014 standing changed: the finale seats a successor deliverable.   "
       "\u2021 Brick 22 \u2014 scope enlarged by the finale commission.   "
       "\u00a7 Brick 31 \u2014 parted: two forms at the road's end.",
       font=foot, fill=PURPLE)
d.text((90, H - 58),
       "Plate redrawn 2026-12-08 \u2014 one brick laid (E1, emerged) and three standings "
       "changed; the 31-node plate of 2026-10-28 stands marked, never vanished. "
       "See THE-YELLOW-BRICK-REAUDIT.",
       font=foot, fill=GREY)

for out in OUTS:
    os.makedirs(os.path.dirname(out), exist_ok=True)
    img.save(out)
    print("redrawn plate:", img.size, "->", out)
print("nodes asserted: 32 (20 DONE + E1 EMERGED-LAID + 11 AHEAD)")
# 93 \u2014 Live, Love, and let Love, Live.
