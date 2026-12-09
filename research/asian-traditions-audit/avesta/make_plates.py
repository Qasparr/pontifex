#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "A value without its reasoning is not shippable."
#
# MAKE_PLATES.PY — Strand C plates for Source 8 of the Asian
# Traditions Audit Program: The Avesta. Strikes
# PLATE-I-LOSS-CENSUS-ABC.png (1536x2048, house plate style:
# obsidian ground, purple #4B0082, gold #FFD700, green accent):
# the LOSS REGISTER's shape, the corpus census with both
# fractions, the Pontifex seats, the ABC verdicts incl. the
# three scoped BUILT seats marked as BUILT with the Deep Dive
# coordinate beside them, and the Strand A tally on its face.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-08 e.v. — Dies Martis, Sol in Sagittario, Anno V:xii e.n.
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# MECHANISM: PIL only; every number is copied from the seated
# Strand A/B results (MAGVS-AUDIT.md; CORPUS-SEAT.md;
# PONTIFEX-WEIGHING.md; ABC-ANALYSIS.md) — the plate draws, it
# does not compute verdicts. FONT LAW: the corpus is roman
# transliteration; the plate is drawn in DejaVu Sans, which
# carries the Latin diacritics entire — no substitution needed
# on the plate, and none is made.
# =====================================================================
import hashlib
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "plates" / "PLATE-I-LOSS-CENSUS-ABC.png"
DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
DEJAVU_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
OBS = (11, 12, 17); CARD = (29, 29, 46); PUR = (0x6A, 0x1B, 0xC9)
GOLD = (0xFF, 0xD7, 0x00); GREEN = (0x2E, 0xCC, 0x71)
WHITE = (0xF2, 0xF0, 0xE6); MUTE = (0xC9, 0xC4, 0xD6)
PW, PH = 1536, 2048

def pf(p, s):
    return ImageFont.truetype(p, s)

img = Image.new("RGB", (PW, PH), OBS)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, PW, 14], fill=GOLD)
d.text((76, 64), "PLATE I  •  ASIAN TRADITIONS AUDIT  •  SOURCE 8", font=pf(DEJAVU_B, 40), fill=GOLD)
d.text((76, 122), "THE AVESTA", font=pf(DEJAVU_B, 66), fill=WHITE)
d.text((76, 206), "A remnant canon  •  21 nasks, one whole  •  ABC in three readings", font=pf(DEJAVU, 34), fill=MUTE)
d.line([76, 282, PW - 76, 282], fill=GOLD, width=3)

def card(y, h, disc, head, lines, ring=GOLD):
    d.rounded_rectangle([60, y, PW - 60, y + h], radius=26, fill=CARD, outline=(90, 90, 120), width=2)
    cx, cy, r = 196, y + h // 2, 92
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=PUR, outline=ring, width=5)
    f = pf(DEJAVU_B, 62 if len(disc) > 2 else 80)
    tw = d.textlength(disc, font=f)
    d.text((cx - tw / 2, cy - 44), disc, font=f, fill=WHITE)
    d.text((352, y + 26), head, font=pf(DEJAVU_B, 40), fill=GOLD)
    ly = y + 88
    for ln in lines:
        d.text((352, ly), ln, font=pf(DEJAVU, 34), fill=MUTE)
        ly += 47
    return y + h + 22

y = 312
y = card(y, 240, "23", "THE LOSS REGISTER — L-01 TO L-23, AS SEATS",
         ["17 nasks LOST ENTIRE  •  L-17 / L-20 FRAGMENTS",
          "L-19 Vendidad SURVIVES ENTIRE  •  L-21 in another form",
          "L-22 archetype lost  •  L-23 DESCRIBED, never seated"], ring=GREEN)
y = card(y, 240, "248", "CORPUS — TITUS (GELDNER), BOTH FRACTIONS",
         ["248 parts  •  19,021,589 bytes  •  tree 524d1170…",
          "194 parts seated: 154,511 words  •  54 Zand parts NOT seated",
          "Extant ≈ quarter of the 21-nask canon; one nask whole"])
y = card(y, 240, "202", "PONTIFEX — DERIVED BANK, 45-SEAT ORDER",
         ["AHURA MAZDA = ANGRA MAINYU = 202  •  MAZDA = VOHU = 103",
          "Zaraθuštra 226  •  Haoma 89  •  Gatha 43  •  Yasna 112",
          "HAOMA/SOMA: NO BRIDGE (89/38 vs 57/48) — a parting"])
y = card(y, 287, "ABC", "ABC — THREE READINGS, ARMS NEVER MERGED",
         ["Latin-filter BUILT — Fragments only (319,210 notes)",
          "ARM 1 ORDER BUILT — Minor texts; Fragments (881,505)",
          "ARM 2 VALUE NOT-SEATED  •  80 HYBRID  •  RESIDUE: none",
          "Deep Dive fired under the standing order; its finding",
          "stands in its own Teacher's Revision"])
y = card(y, 226, "36", "STRAND A TALLY — OF 36 FROZEN CLAIMS",
         ["VERIFIED 21  •  PARTED 11  •  DESCRIBED 3",
          "NOT-SEATED 0  •  FAILS 1 (A-25 absolute; A-26 PARTED)"])

d.text((76, PH - 92), "Strand C — TABVLA + VESTIGATOR  •  Dies Martis, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.)",
       font=pf(DEJAVU, 28), fill=MUTE)
OUT.parent.mkdir(parents=True, exist_ok=True)
img.save(OUT)
b = OUT.read_bytes()
print(f"{OUT} — {len(b)} bytes, SHA-256 {hashlib.sha256(b).hexdigest()}")

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
