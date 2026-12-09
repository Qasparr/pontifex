#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "A value without its reasoning is not shippable."
#
# MAKE_PLATES.PY — Strand C plates for Source 6 of the Asian
# Traditions Audit Program: The Guru Granth Sahib. Strikes
# PLATE-I-CENSUS-ABC.png (1536x2048, house plate style: obsidian
# ground, purple #4B0082, gold #FFD700, green accent): the corpus
# census, the Ik Onkar exhibit, the ABC verdicts with ARM 2's
# RUNS coordinate, and the tally on the plate's face.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-08 e.v. — Dies Martis, Sol in Sagittario, Anno V:xii e.n.
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# MECHANISM: PIL only; every number is copied from the seated
# Strand B results (CORPUS-SEAT.md; abc_results_*.json verified at
# Vestigator C2/C3/C5/C6) — the plate draws, it does not compute
# verdicts. FONT LAW, marked on the plate's face: no Familia face
# carries Gurmukhi glyphs, so the plate's Gurmukhi is drawn in
# Noto Sans Gurmukhi (system face) — marked, never silent. The
# PDF body face carries no Gurmukhi either and substitutes
# transliteration + codepoints there, marked on its face.
# =====================================================================
import hashlib
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "plates" / "PLATE-I-CENSUS-ABC.png"
DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
DEJAVU_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
GUR = "/usr/share/fonts/truetype/noto/NotoSansGurmukhi-Bold.ttf"
OBS = (11, 12, 17); CARD = (29, 29, 46); PUR = (0x6A, 0x1B, 0xC9)
GOLD = (0xFF, 0xD7, 0x00); GREEN = (0x2E, 0xCC, 0x71)
WHITE = (0xF2, 0xF0, 0xE6); MUTE = (0xC9, 0xC4, 0xD6)
PW, PH = 1536, 2048

def pf(p, s):
    return ImageFont.truetype(p, s)

img = Image.new("RGB", (PW, PH), OBS)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, PW, 14], fill=GOLD)
d.text((76, 64), "PLATE I  •  ASIAN TRADITIONS AUDIT  •  SOURCE 6", font=pf(DEJAVU_B, 40), fill=GOLD)
d.text((76, 122), "GURU GRANTH SAHIB", font=pf(DEJAVU_B, 66), fill=WHITE)
d.text((300, 206), "1,430 angs entire  •  ABC in three readings", font=pf(DEJAVU, 36), fill=MUTE)
d.text((76, 192), "ੴ", font=pf(GUR, 64), fill=GOLD)
d.line([76, 296, PW - 76, 296], fill=GOLD, width=3)

def card(y, h, disc, head, lines, ring=GOLD, disc_gur=False):
    d.rounded_rectangle([60, y, PW - 60, y + h], radius=26, fill=CARD, outline=(90, 90, 120), width=2)
    cx, cy, r = 196, y + h // 2, 92
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=PUR, outline=ring, width=5)
    f = pf(GUR if disc_gur else DEJAVU_B, 72 if disc_gur else 80)
    tw = d.textlength(disc, font=f)
    d.text((cx - tw / 2, cy - (48 if disc_gur else 52)), disc, font=f, fill=WHITE)
    d.text((352, y + 28), head, font=pf(DEJAVU_B, 42), fill=GOLD)
    ly = y + 92
    for ln in lines:
        d.text((352, ly), ln, font=pf(DEJAVU, 36), fill=MUTE)
        ly += 49
    return y + h + 24

y = 326
y = card(y, 246, "§", "CORPUS — BANIDB API, SOURCE G (ENTIRE)",
         ["1,430 angs  •  60,403 verse lines  •  465,545 words",
          "Whole-tree SHA-256 d8b070a0...",
          "Mool Mantar line 29x  •  Satigur Prasad line 523x"])
y = card(y, 246, "ੴ", "EXHIBIT — IK ONKAR (U+0A74), FIRST RANK",
         ["Digit ONE (U+0A67) weighs 1 as a numeral",
          "O (U+0A13) outside the Painti 35: NOT-SEATED",
          "In 568 lines / 9 line-forms  •  no sum seated"], ring=GREEN, disc_gur=True)
y = card(y, 246, "35", "PONTIFEX — PAINTI BANK (DERIVED)",
         ["Order ATTESTED; position bank DERIVED",
          "VAHIGURU 79 (near miss, distance 2 from 77)",
          "No exact bridge in any bank printed"], ring=GREEN)
y = card(y, 246, "L", "READING L — LATIN-FILTER: UNBUILT",
         ["416,094 notes (transliteration CONSTRUCTED)",
          "10 survivors, all A-runs  •  RESIDUE: none",
          "Largest TVD 0.0570 (< 0.10 floor)  •  NO CATCH"], ring=GREEN)
y = card(y, 246, "O", "READING O — ARM 1 ORDER (PAINTI): UNBUILT",
         ["969,379 notes  •  175 survivors",
          "All HYBRID-decomposed  •  RESIDUE: none",
          "TVD 0.0083-0.0251  •  NO CATCH"], ring=GREEN)
y = card(y, 230, "V", "READING V — ARM 2 VALUE (DERIVED): RUNS",
         ["The program's first VALUE arm to run: UNBUILT",
          "Partition = ARM 1's under one-seat relabeling"], ring=GREEN)
d.text((76, y + 4), "TALLY: VERIFIED 21  •  PARTED 15  •  DESCRIBED 1  •  FAILS 1 — of 38", font=pf(DEJAVU_B, 34), fill=GOLD)
d.text((76, y + 56), "Gurmukhi on this plate: Noto Sans Gurmukhi (no Familia face carries it) — marked.", font=pf(DEJAVU, 31), fill=MUTE)
d.rectangle([0, PH - 190, PW, PH], fill=(0, 0, 0))
d.text((76, PH - 168), "MAGVS  •  TEACHER'S REVISION  •  -ARR", font=pf(DEJAVU_B, 36), fill=GOLD)
d.text((76, PH - 112), "Verdicts carried from Strands A/B verbatim — Strand C carries, it does not re-judge.", font=pf(DEJAVU, 31), fill=MUTE)
d.text((76, PH - 62), "Say It. Spray It. Own It.  •  All Rights Reserved without Prejudice.", font=pf(DEJAVU, 32), fill=MUTE)
OUT.parent.mkdir(parents=True, exist_ok=True)
img.save(OUT)
print(f"{OUT} sha256={hashlib.sha256(OUT.read_bytes()).hexdigest()}")
print(f"md5={hashlib.md5(OUT.read_bytes()).hexdigest()} size={OUT.stat().st_size}")

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
