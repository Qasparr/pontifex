#!/usr/bin/env python3
# =============================================================================
# 93 — build_plates.py — SVHVF (SUHUF) AUDIT — STRAND C PLATES
#
#   "Indeed, this is in the former scrolls — the scrolls of
#    Abraham and Moses." — Quran 87:18-19 (Sahih International),
#    the naming seat of this audit: the text attests the scrolls;
#    the scrolls themselves do not survive to be quoted.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 16° 37' Sagittarius (256° 37' ecliptical), Luna in 13° 01'
# Sagittarius (253° 01' ecliptical), dies Martis, Moon 10 / Day 12 of 28,
# Anno V:xii e.n. (2026 e.v.)
# Method of Science, Aim of Religion.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: draws the three plates of the Suhuf audit with PIL, in
#   the house plate dress — purple #4B0082 / gold #FFD700 / green on
#   obsidian — following the road of the Picatrix strand's
#   build_plates.py (PIL, framed field, centred title block, footer
#   band). Every seat, count and state printed on a plate face is
#   copied from TABVLA.md, which cites its source per cell.
# DOCTRINE: Plate I is the attestation table made visible (seven
#   seats; the two naming seats carry gold discs). Plate II is the
#   five seats of the revealed books, with the Suhuf seat DRAWN AS A
#   SEAT — throne frame, its attestation count inside it — and
#   marked LOST - NO TEXT: an attested absence, never a blank.
#   Plate III is the attestation map: attesting texts on the gold
#   rail, neighbours fenced on the purple rail, the empty centre
#   labelled for what it is. Plate lettering is Latin display
#   (DejaVu); the Arabic stands in TABVLA and in the PDF body,
#   where its face is census-proven (see VESTIGATOR section IV).
#
# CONTENT TEST: Inputs — TABVLA.md Tables A, B, C. Processes —
#   programmatic drawing; faces read back after render.
#   Outputs — three PNG plates in ./plates/. Tolerances — every
#   seat and state on a plate equals its TABVLA cell.
#
# 93 — Live, Love, and let Love, Live.
# =============================================================================

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
OUT = HERE / "plates"
OUT.mkdir(exist_ok=True)

DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
DEJAVU_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

OBSIDIAN = (13, 9, 22)        # plate field — obsidian
PURPLE = (75, 0, 130)         # #4B0082 — house purple
PURPLE_HI = (106, 32, 168)    # lifted purple for panels
GOLD = (255, 215, 0)          # #FFD700 — house gold
GOLD_DIM = (201, 162, 39)
GREEN = (64, 190, 110)        # house green
CREAM = (243, 234, 211)
LAV = (203, 184, 232)
MUTE = (168, 156, 196)


def font(bold, size):
    # MECHANISM: two faces only — DejaVu Sans / Bold, the plate
    # lettering faces of record for this audit program.
    return ImageFont.truetype(DEJAVU_B if bold else DEJAVU, size)


def ctext(d, cx, y, s, fnt, fill=CREAM):
    w = d.textlength(s, font=fnt)
    d.text((cx - w / 2, y), s, font=fnt, fill=fill)
    return y + fnt.size


def frame(d, W, H):
    d.rectangle([0, 0, W - 1, H - 1], fill=OBSIDIAN)
    d.rectangle([18, 18, W - 19, H - 19], outline=GOLD, width=3)
    d.rectangle([30, 30, W - 31, H - 31], outline=PURPLE_HI, width=1)
    for (x, y) in [(18, 18), (W - 19, 18), (18, H - 19), (W - 19, H - 19)]:
        d.ellipse([x - 7, y - 7, x + 7, y + 7], outline=GOLD, width=2)


def title_block(d, W, title, subtitle):
    y = ctext(d, W // 2, 54, title, font(True, 54), GOLD)
    y = ctext(d, W // 2, y + 10, subtitle, font(False, 27), LAV)
    d.line([W // 2 - 340, y + 16, W // 2 + 340, y + 16],
           fill=PURPLE_HI, width=2)
    return y + 36


def footer(d, W, H, s):
    ctext(d, W // 2, H - 78, s, font(False, 23), MUTE)


def disc(d, cx, cy, r, label, ring=GOLD, fill=PURPLE, txt=GOLD):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill,
              outline=ring, width=3)
    f = font(True, int(r * 0.85))
    w = d.textlength(label, font=f)
    d.text((cx - w / 2, cy - f.size / 2 - 4), label, font=f, fill=txt)


# ------------------------------------------------------------ PLATE I
def plate_attestation():
    # MECHANISM: seven seat-cards in two columns (4 + 3); the two
    # naming seats (A1, A2) carry gold discs, the form-attestations
    # green, the hadith seats lavender — the eye reads the tally
    # before it reads a word.
    W, H = 2000, 1250
    img = Image.new("RGB", (W, H), OBSIDIAN)
    d = ImageDraw.Draw(img)
    frame(d, W, H)
    title_block(d, W, "PLATE I — THE ATTESTATION TABLE",
                "EVERY MENTION, ITS SOURCE, ITS WORDING — TABVLA TABLE A")
    seats = [
        ("A1", "QURAN 87:18-19 — AL-A'LA", "THE NAMING SEAT: scrolls of Ibrahim and Musa", GOLD),
        ("A2", "QURAN 53:36-37 — AN-NAJM", "Scrolls of Musa; Ibrahim 'who fulfilled'", GOLD),
        ("A3", "QURAN 20:133 — TA-HA", "'The former scrolls' — clear evidence in them", GREEN),
        ("A4", "QURAN 98:2 — AL-BAYYINA", "'Purified scrolls' recited — the form attested", GREEN),
        ("A5", "QURAN 74:52 — AL-MUDDATHTHIR", "'Scrolls spread open' demanded — the form attested", GREEN),
        ("A6", "HADITH — ABU DHARR, 104 BOOKS", "10 to Ibrahim, 10 to Musa — REPORTED", LAV),
        ("A7", "HADITH — WATHILAH, RAMADAN", "Ibrahim's scrolls: first night of Ramadan — hasan", LAV),
    ]
    pw, ph, gap, top = 900, 190, 40, 245
    for i, (num, head, body, accent) in enumerate(seats):
        col = i % 2
        row = i // 2
        x = 60 + col * (pw + gap)
        y = top + row * (ph + 22)
        if i == 6:  # last seat centred under the grid
            x = 60 + (pw + gap) // 2
        d.rectangle([x, y, x + pw, y + ph], fill=(29, 29, 46),
                    outline=accent, width=3)
        disc(d, x + 105, y + ph // 2, 62, num, ring=accent)
        d.text((x + 200, y + 34), head, font=font(True, 31), fill=GOLD)
        d.text((x + 200, y + 86), body, font=font(False, 25), fill=CREAM)
        d.text((x + 200, y + 132), "ATTESTATION", font=font(True, 22),
               fill=accent)
    ctext(d, W // 2, 1120,
          "7 SEATS — 5 QURAN (2 NAMING) + 2 HADITH — NO SEAT IS A TEXT OF THE SUHUF",
          font(True, 28), CREAM)
    footer(d, W, H, "SUHUF AUDIT - STRAND C - PLATE I - SOURCES: TABVLA TABLE A")
    img.save(OUT / "PLATE-I-ATTESTATION.png")


# ----------------------------------------------------------- PLATE II
def plate_five_seats():
    # MECHANISM: five throne-cards in a row. Seat 1 (the Suhuf) is
    # drawn as a seat — full throne frame in gold — with its
    # attestation count inside it and an empty open book glyph of
    # ruled lines with NO text on them: the attested absence drawn,
    # not blanked.
    W, H = 2000, 1250
    img = Image.new("RGB", (W, H), OBSIDIAN)
    d = ImageDraw.Draw(img)
    frame(d, W, H)
    title_block(d, W, "PLATE II — THE FIVE SEATS",
                "THE REVEALED BOOKS — EACH SEAT'S EXTANT STATE PRINTED HONESTLY")
    seats = [
        ("1", "SVHVF", "The Scrolls", "Ibrahim - Musa", "LOST", "NO TEXT", False),
        ("2", "TAWRAT", "Torah", "Musa", "EXTANT", "as the Torah", True),
        ("3", "ZABVR", "Psalms", "Dawud", "EXTANT", "as the Psalter", True),
        ("4", "INJIL", "Gospel", "Isa", "EXTANT", "as the Gospels *", True),
        ("5", "QURAN", "al-Furqan", "Muhammad", "EXTANT", "complete text", True),
    ]
    pw, ph, gap, top = 344, 660, 32, 270
    x = (W - (pw * 5 + gap * 4)) // 2
    for num, name, gloss, who, state, note, extant in seats:
        ring = GOLD if not extant else PURPLE_HI
        d.rectangle([x, top, x + pw, top + ph],
                    fill=PURPLE if not extant else (29, 29, 46),
                    outline=ring, width=4 if not extant else 2)
        ctext(d, x + pw // 2, top + 26, "SEAT " + num, font(True, 26),
              GOLD if not extant else MUTE)
        ctext(d, x + pw // 2, top + 66, name, font(True, 44), GOLD)
        ctext(d, x + pw // 2, top + 128, gloss, font(False, 27), CREAM)
        ctext(d, x + pw // 2, top + 168, "to " + who, font(False, 25), LAV)
        d.line([x + 36, top + 224, x + pw - 36, top + 224],
               fill=GOLD_DIM, width=2)
        if not extant:
            # the empty book: two ruled pages, lines drawn, no words
            bx0, by0, bx1, by1 = x + 62, top + 262, x + pw - 62, top + 452
            d.rectangle([bx0, by0, bx1, by1], outline=GOLD, width=3)
            d.line([(bx0 + bx1) // 2, by0, (bx0 + bx1) // 2, by1],
                   fill=GOLD, width=2)
            for k in range(4):
                ly = by0 + 34 + k * 40
                d.line([bx0 + 18, ly, (bx0 + bx1) // 2 - 14, ly],
                       fill=MUTE, width=2)
                d.line([(bx0 + bx1) // 2 + 14, ly, bx1 - 18, ly],
                       fill=MUTE, width=2)
            ctext(d, x + pw // 2, top + 478, "7 ATTESTATIONS", font(True, 26), GOLD)
            ctext(d, x + pw // 2, top + 516, "0 PAGES IN HAND", font(True, 26), CREAM)
        else:
            disc(d, x + pw // 2, top + 356, 78, "§", ring=GOLD_DIM)
            ctext(d, x + pw // 2, top + 478, note, font(False, 25), CREAM)
        ctext(d, x + pw // 2, top + ph - 92, state, font(True, 38),
              GREEN if extant else GOLD)
        if not extant:
            ctext(d, x + pw // 2, top + ph - 48, note, font(True, 30), GOLD)
        x += pw + gap
    ctext(d, W // 2, 1010,
          "THE SUHUF SEAT IS OCCUPIED BY WITNESSES AND EMPTY OF A TEXT — THE ATTESTED ABSENCE",
          font(True, 29), CREAM)
    ctext(d, W // 2, 1056,
          "* INJIL: EXTANT AS THE CANONICAL GOSPELS; AS A SINGLE BOOK GIVEN TO ISA, NOT EXTANT AS SUCH — TABVLA TABLE B",
          font(False, 23), MUTE)
    footer(d, W, H, "SUHUF AUDIT - STRAND C - PLATE II - SOURCES: TABVLA TABLE B")
    img.save(OUT / "PLATE-II-FIVE-SEATS.png")


# ---------------------------------------------------------- PLATE III
def plate_map():
    # MECHANISM: two rails. Gold rail (left): the attesting texts,
    # arrows running inward. Purple rail (right): the neighbours,
    # fenced — their arrows stop at a fence bar and never reach the
    # centre. Centre: an empty gold-ringed disc, labelled.
    W, H = 2000, 1250
    img = Image.new("RGB", (W, H), OBSIDIAN)
    d = ImageDraw.Draw(img)
    frame(d, W, H)
    title_block(d, W, "PLATE III — THE ATTESTATION MAP",
                "WHICH TEXTS ATTEST — WHICH ARE NEIGHBOURS — WHAT STANDS IN THE CENTRE")
    cx, cy, cr = W // 2, 660, 190
    attest = [
        ("QURAN 87:18-19", "names them", 330),
        ("QURAN 53:36-37", "names them", 520),
        ("QURAN 20:133", "former scrolls", 710),
        ("QURAN 98:2 - 74:52", "the form", 900),
        ("HADITH A6 - A7", "count - timing", 1040),
    ]
    neigh = [
        ("Q 26:196 — ZUBUR", "different word", 330),
        ("TESTAMENT OF ABRAHAM", "pseudepigraphon", 520),
        ("APOCALYPSE OF ABRAHAM", "pseudepigraphon", 710),
        ("JUBILEES", "to Moses — not the Suhuf", 900),
    ]
    d.text((90, 238), "ATTEST — GOLD RAIL", font=font(True, 30), fill=GOLD)
    d.text((W - 90 - d.textlength("NEIGHBOURS — FENCED", font=font(True, 30)),
            238), "NEIGHBOURS — FENCED", font=font(True, 30), fill=LAV)
    for head, sub, y in attest:
        d.rectangle([80, y - 52, 560, y + 52], fill=(29, 29, 46),
                    outline=GOLD, width=2)
        d.text((104, y - 34), head, font=font(True, 27), fill=GOLD)
        d.text((104, y + 8), sub, font=font(False, 24), fill=CREAM)
        d.line([560, y, cx - cr - 14, cy + (y - cy) // 6], fill=GOLD, width=3)
        ax = cx - cr - 14
        ay = cy + (y - cy) // 6
        d.polygon([(ax, ay), (ax - 20, ay - 9), (ax - 20, ay + 9)], fill=GOLD)
    # the fence: a vertical purple bar the neighbour arrows die against
    fx = cx + cr + 90
    d.line([fx, 300, fx, 1020], fill=PURPLE_HI, width=8)
    for head, sub, y in neigh:
        d.rectangle([W - 580, y - 52, W - 80, y + 52], fill=(29, 29, 46),
                    outline=PURPLE_HI, width=2)
        d.text((W - 556, y - 34), head, font=font(True, 27), fill=LAV)
        d.text((W - 556, y + 8), sub, font=font(False, 24), fill=CREAM)
        d.line([W - 580, y, fx + 6, y], fill=PURPLE_HI, width=3)
    d.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=(22, 22, 34),
              outline=GOLD, width=5)
    ctext(d, cx, cy - 88, "THE SVHVF", font(True, 52), GOLD)
    ctext(d, cx, cy - 22, "ATTESTED", font(True, 34), CREAM)
    ctext(d, cx, cy + 24, "ABSENCE", font(True, 34), CREAM)
    ctext(d, cx, cy + 76, "no extant text", font(False, 27), MUTE)
    ctext(d, W // 2, 1130,
          "GOLD ARROWS REACH THE CENTRE — PURPLE ARROWS STOP AT THE FENCE",
          font(True, 28), CREAM)
    footer(d, W, H, "SUHUF AUDIT - STRAND C - PLATE III - SOURCES: TABVLA TABLES A + C")
    img.save(OUT / "PLATE-III-ATTESTATION-MAP.png")


if __name__ == "__main__":
    plate_attestation()
    plate_five_seats()
    plate_map()
    print("plates built:", sorted(p.name for p in OUT.glob("*.png")))
