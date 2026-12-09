#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "A value without its reasoning is not shippable."
#
# MAKE_PLATES.PY — Strand C plates for Source 7 of the Asian
# Traditions Audit Program: The Jain Agamas. Strikes
# PLATE-I-CENSUS-LOSS-ABC.png (1536x2048, house plate style:
# obsidian ground, purple #4B0082, gold #FFD700, green accent):
# the census as counting laws, the LOSS REGISTER's shape, the
# corpus census with the empty seat, the three 77 FINDs, the
# ABC verdicts and the Strand A tally on the plate's face.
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
OUT = HERE / "plates" / "PLATE-I-CENSUS-LOSS-ABC.png"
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
d.text((76, 64), "PLATE I  •  ASIAN TRADITIONS AUDIT  •  SOURCE 7", font=pf(DEJAVU_B, 40), fill=GOLD)
d.text((76, 122), "THE JAIN AGAMAS", font=pf(DEJAVU_B, 66), fill=WHITE)
d.text((76, 206), "A remnant canon  •  census as counting laws  •  ABC in three readings", font=pf(DEJAVU, 34), fill=MUTE)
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
y = card(y, 240, "45", "CENSUS — COUNTING LAWS, NOT BARE NUMBERS",
         ["45 = 11+12+6+4+10+2  VERIFIED (Mūrtipūjak)",
          "32 Sthānakavāsī / Terāpanth  VERIFIED",
          "84 PARTED — attested, enumeration NOT REACHED"])
y = card(y, 240, "20", "THE LOSS REGISTER — L-01 TO L-20, AS SEATS",
         ["L-01 Dṛṣṭivāda entire  •  L-02–L-15 the 14 Purvas",
          "L-16 Mahāpariṇṇā lost  •  L-17 extent shortfall",
          "L-18 Digambara line  •  L-19 / L-20 marked, never filled"], ring=GREEN)
y = card(y, 240, "5", "CORPUS — GRETIL, 5 TEXTS OF 45 (≈11%)",
         ["662,636 bytes  •  72,366 words  •  5 files",
          "EMPTY SEAT: Dṛṣṭivāda — 0 files / 0 bytes, as a seat",
          "ḷ = 0 in the seated stream (retroflex lateral) in the seated stream"])
y = card(y, 240, "77", "PONTIFEX — THREE 77 FINDs AT THEIR TIERS",
         ["USABHA = 77 (DERIVED bank; ṚṢABHA fails closed)",
          "SYĀDVĀDA = 77  •  PĀRŚVA = 77 (English ordinal)",
          "JINA = ĀGAMA = 48  •  ANEKĀNTAVĀDA = SYĀDVĀDA = 166"])
y = card(y, 240, "ABC", "ABC — THREE READINGS, ARMS NEVER MERGED",
         ["Latin-filter UNBUILT (139,409 notes, 31 survivors)",
          "ARM 1 ORDER UNBUILT (344,722 notes, 70 survivors)",
          "ARM 2 VALUE NOT-SEATED  •  101 HYBRID  •  NO CATCH"])
y = card(y, 226, "36", "STRAND A TALLY — OF 36 FROZEN CLAIMS",
         ["VERIFIED 16  •  PARTED 16  •  DESCRIBED 3",
          "NOT-SEATED 0  •  FAILS 1 (J-31 absolute; J-32 VERIFIED)"])

d.text((76, PH - 92), "Strand C — TABVLA + VESTIGATOR  •  Dies Martis, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.)",
       font=pf(DEJAVU, 28), fill=MUTE)
OUT.parent.mkdir(parents=True, exist_ok=True)
img.save(OUT)
b = OUT.read_bytes()
print(f"{OUT} — {len(b)} bytes, SHA-256 {hashlib.sha256(b).hexdigest()}")

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
