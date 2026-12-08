#!/usr/bin/env python3
# =====================================================================
# 93 — THE SPHINX RE-STRUCK — GREEN · BLACK · OPAL
# ---------------------------------------------------------------------
# Authorship attributed exclusively to Johnathan "Qasparr" Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# A Scientific Illuminist re-striking of the sphinx-oz assignment
# plate. Method of Science, Aim of Religion.
#
# FOUNDER'S ORDER (2026-12-08 18:46 EST): "Add the green and black
# and opal to the sphinx." Three seats are ADDED; nothing seated is
# repainted. The prior plate stands marked, never vanished.
#
# MECHANISM: the plate is rebuilt by the folder's own construction
# (your_files/sphinx-oz/build_plate.py): the art of record
# (media-generation-...-8cf8439a...webp) is set at 4704 wide between
# typeset bands whose every letter is deterministic (PIL). The three
# additions are drawn onto the art at pixel level BEFORE the bands
# are set, at coordinates fixed by visual grounding on the art
# itself (0-1000 normalized): forehead ornament (542, 340), throat
# pendant (563, 552), the slab (536, 670). An earlier image-model
# edit was REFUSED for this strike: it regenerated the whole
# composition — medallions, geometry, and lettering redrawn — which
# repaints the record. Pixel additions on the art of record are the
# road that adds without repainting.
#
# DOCTRINE — THE ELEMENT -> SEAT MAPPING (the desk's design seat,
# printed on the plate's face so the additions are auditable):
#   GREEN — the Emerald seat -> the cabochon at her throat: the
#           Emerald worn at the voice, the city's stone on the body.
#   BLACK — the Obsidian seat -> the plinth she stands on: black
#           basalt, the ground of record (the house palette already
#           seats green on obsidian; here the obsidian is named).
#   OPAL  — the Stone seat -> the crown's centre stone: opal proper,
#           a material seat, not a colour — milky body, play-of-color
#           fire. A colour can be matched; a stone must be seated.
# The Four Powers bands of the built plate carry over VERBATIM.
# =====================================================================
import os
import random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HOME = os.path.expanduser("~")
ART = os.path.join(HOME, "workspace/your_files/sphinx-oz/"
                          "media-generation-sphinx-oz-assignment-plate-art-0-"
                          "8cf8439a-ffc3-48d4-a4fe-75ae0705ba85.webp")
OUT1 = os.path.join(HOME, "workspace/your_files/sphinx-oz/"
                          "sphinx-oz-assignment-plate-green-black-opal.png")
OUT2 = os.path.join(HOME, "workspace/pontifex/research/oz-road/"
                          "sphinx-oz-assignment-plate-green-black-opal.png")

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
GOLD = (233, 199, 103)
PALE = (214, 186, 120)

W = 4704
art = Image.open(ART).convert("RGB")
art_h = int(W * art.height / art.width)
art = art.resize((W, art_h), Image.LANCZOS)
d = ImageDraw.Draw(art, "RGBA")


def n2p(nx, ny):
    """MECHANISM: grounding coordinates are 0-1000 normalized over
    the art; convert to plate-art pixels."""
    return (nx / 1000.0 * W, ny / 1000.0 * art_h)


def cabochon(cx, cy, r, body, deep, hi, speckles=None, seed=0):
    """MECHANISM: a set stone in four courses — gold rim, dark
    setting, shaded body (three nested ellipses), specular point;
    opal speckles ride the body when a speckle palette is given."""
    d.ellipse([cx - r * 1.18, cy - r * 1.18, cx + r * 1.18, cy + r * 1.18],
              fill=(146, 110, 34, 255))                      # gold rim
    d.ellipse([cx - r * 1.05, cy - r * 1.05, cx + r * 1.05, cy + r * 1.05],
              fill=(24, 20, 16, 255))                        # setting
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=deep)   # body, deep
    d.ellipse([cx - r * 0.82, cy - r * 0.88, cx + r * 0.82, cy + r * 0.62],
              fill=body)                                     # body, lit
    if speckles:
        rng = random.Random(seed)
        for _ in range(260):
            a = rng.uniform(0, 6.2832)
            rr = r * (rng.random() ** 0.5) * 0.86
            sx, sy = cx + rr * 1.0 * __import__("math").cos(a), \
                cy + rr * __import__("math").sin(a)
            c = speckles[rng.randrange(len(speckles))]
            s = rng.uniform(2.0, 6.5)
            d.ellipse([sx - s, sy - s * 0.7, sx + s, sy + s * 0.7],
                      fill=c + (150,))
    d.ellipse([cx - r * 0.42, cy - r * 0.58, cx - r * 0.10, cy - r * 0.30],
              fill=hi + (170,))                              # specular


# --- OPAL at the crown's centre stone (forehead ornament) ----------
ox, oy = n2p(542, 340)
cabochon(ox, oy, 44, body=(238, 234, 222), deep=(196, 190, 178),
         hi=(255, 255, 255),
         speckles=[(64, 224, 208), (255, 105, 180), (255, 165, 0),
                   (124, 252, 0), (135, 206, 250), (255, 215, 0)],
         seed=777)

# --- GREEN, the Emerald at her throat -------------------------------
ex, ey = n2p(563, 552)
cabochon(ex, ey, 60, body=(18, 178, 102), deep=(2, 84, 44),
         hi=(190, 255, 220))

# --- BLACK, the Obsidian plinth -------------------------------------
# MECHANISM: the slab is a trapezoid under the body; mask it, lay
# near-black basalt over it at strength, restore one gloss course.
slab = [n2p(398, 646), n2p(668, 646), n2p(650, 690), n2p(416, 690)]
mask = Image.new("L", art.size, 0)
ImageDraw.Draw(mask).polygon(slab, fill=235)
black = Image.new("RGB", art.size, (10, 9, 12))
art.paste(black, (0, 0), mask)
art = art.filter(ImageFilter.GaussianBlur(0.4))
d = ImageDraw.Draw(art, "RGBA")
gx0, gy0 = n2p(420, 652)
gx1, gy1 = n2p(640, 652)
d.line([gx0, gy0, gx1, gy1], fill=(120, 120, 135, 90), width=5)  # gloss

# --- The bands: the built plate's own words, verbatim, plus the map -
field = art.getpixel((8, 8))
TOP = 210
lines = [
    "I \u00b7 TO KNOW (SCIRE 54) \u2014 the Scarecrow as faculty \u00b7 the Man Behind the Curtain as registry",
    "II \u00b7 TO KEEP SILENCE (TACERE 52) \u2014 the Scarecrow, the watcher \u00b7 counterfeited by the Wizard",
    "III \u00b7 TO DARE (AVDERE 54 = LOVE) \u2014 the Cowardly Lion, worthy thereby TO WILL (VELLE 56 = LIGHT)",
    "IV \u00b7 TO WILL (VELLE 56) \u2014 the Tin Man \u00b7 his gift HEART weighs 52 = TACERE",
    "V \u00b7 TO GO (IRE 32 = LIFE) \u2014 Dorothy \u00b7 HOME 41 = OZ 41 \u00b7 DOROTHY 105 = SCARECROW 105 \u00b7 COURAGE 70 = TOTO 70",
]
seat_head = "THE THREE SEATS ADDED \u2014 by the Founder\u2019s order, 8 December 2026 e.v."
seat_lines = [
    "GREEN \u2014 the Emerald seat \u2192 the cabochon at her throat: the Emerald worn at the voice",
    "BLACK \u2014 the Obsidian seat \u2192 the plinth she stands on: black basalt, the ground of record",
    "OPAL \u2014 the Stone seat \u2192 the crown\u2019s centre stone: opal proper, its fire play-of-color \u2014 a material, not a colour",
]
prior_line = ("The prior plate stands marked, never vanished: sphinx-oz-assignment-plate.png "
              "(coined 28 October 2026 e.v.) \u2014 the additions ADD; they do not repaint.")
BOT = 34 + 62 * len(lines) + 30 + 58 + 54 * len(seat_lines) + 54 + 46 + 46 + 30

canvas = Image.new("RGB", (W, TOP + art_h + BOT), field)
canvas.paste(art, (0, TOP))
d = ImageDraw.Draw(canvas)


def center(text, y, font, fill=GOLD):
    d.text((W // 2, y), text, font=font, fill=fill, anchor="ma")


title = ImageFont.truetype(SERIFB, 96)
sub = ImageFont.truetype(SERIF, 46)
line = ImageFont.truetype(SERIF, 41)
seatf = ImageFont.truetype(SERIFB, 44)
seatline = ImageFont.truetype(SERIF, 40)
foot = ImageFont.truetype(SERIF, 30)

center("THE SPHINX\u2013OZ ASSIGNMENT", 34, title)
center("The Four Powers of the Sphinx \u2014 and the Fifth \u2014 seated upon the Archetypes of Oz",
       148, sub, PALE)

y = TOP + art_h + 34
for t in lines:
    center(t, y, line)
    y += 62
y += 30
center(seat_head, y, seatf)
y += 58
for t in seat_lines:
    center(t, y, seatline, PALE)
    y += 54
center(prior_line, y, foot, PALE)
y += 54
center("Flagpole of Claim and Coinage: Johnathan \u2018Qasparr\u2019 Monroe, ARR \u2014 "
       "All Rights Reserved, Without Prejudice", y, foot, PALE)
y += 46
center("Coined 28 October 2026 e.v. \u00b7 Tier CONSTRUCTED: the mapping is the author\u2019s "
       "coinage; Baum\u2019s intent unattested", y, foot, PALE)

os.makedirs(os.path.dirname(OUT1), exist_ok=True)
os.makedirs(os.path.dirname(OUT2), exist_ok=True)
canvas.save(OUT1)
canvas.save(OUT2)
print("re-struck plate:", canvas.size, "->", OUT1)
print("seated copy:   ", "->", OUT2)
# 93 — Live, Love, and let Love, Live.
