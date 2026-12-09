#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "A value without its reasoning is not shippable."
#
# MAKE_PLATES.PY — Strand C plates for Source 5 of the Asian
# Traditions Audit Program: The Kojiki & Nihon Shoki. Strikes
# PLATE-I-CORPVS-ABC.png (1536x2048, house plate style: obsidian
# ground, purple #4B0082, gold #FFD700, green accent): the corpus
# census (two seats printed as two), the ABC verdicts, the IROHA
# PANGRAM exhibit, and the NOT REACHED seats on the plate's face.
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
# Vestigator C2/C3/C6) — the plate draws, it does not compute
# verdicts. Japanese glyphs are drawn in the Familia Japanese
# face, which carries them; the PDF body face does not, and the
# PDF substitutes [romaji U+XXXX] instead (marked on its face).
# =====================================================================
import hashlib
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "plates" / "PLATE-I-CORPVS-ABC.png"
DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
DEJAVU_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CJK = str(Path.home() / "workspace/pontifex/fonts/lex-stellarrvm-family-66/LexStellarrvm-Japanese.ttf")
OBS = (11, 12, 17); CARD = (29, 29, 46); PUR = (0x6A, 0x1B, 0xC9)
GOLD = (0xFF, 0xD7, 0x00); GREEN = (0x2E, 0xCC, 0x71)
WHITE = (0xF2, 0xF0, 0xE6); MUTE = (0xC9, 0xC4, 0xD6)
RED = (255, 90, 90)
PW, PH = 1536, 2048

def pf(p, s):
    return ImageFont.truetype(p, s)

img = Image.new("RGB", (PW, PH), OBS)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, PW, 14], fill=GOLD)
d.text((76, 64), "PLATE I  •  ASIAN TRADITIONS AUDIT  •  SOURCE 5", font=pf(DEJAVU_B, 40), fill=GOLD)
d.text((76, 122), "KOJIKI & NIHON SHOKI", font=pf(DEJAVU_B, 66), fill=WHITE)
d.text((352, 206), "Two seats printed as two  •  ABC in three readings", font=pf(DEJAVU, 36), fill=MUTE)
d.text((76, 196), "古事記", font=pf(CJK, 52), fill=GOLD)
d.line([76, 296, PW - 76, 296], fill=GOLD, width=3)

def card(y, h, disc, head, lines, ring=GOLD, disc_cjk=False):
    d.rounded_rectangle([60, y, PW - 60, y + h], radius=26, fill=CARD, outline=(90, 90, 120), width=2)
    cx, cy, r = 196, y + h // 2, 92
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=PUR, outline=ring, width=5)
    f = pf(CJK if disc_cjk else DEJAVU_B, 60 if disc_cjk else 80)
    tw = d.textlength(disc, font=f)
    d.text((cx - tw / 2, cy - (40 if disc_cjk else 52)), disc, font=f, fill=WHITE)
    d.text((352, y + 28), head, font=pf(DEJAVU_B, 42), fill=GOLD)
    ly = y + 92
    for ln in lines:
        d.text((352, ly), ln, font=pf(DEJAVU, 36), fill=MUTE)
        ly += 49
    return y + h + 24

y = 326
y = card(y, 246, "§", "SEAT 1 — ZH.WIKISOURCE (SPINE)",
         ["Kojiki 3 vols: 46,687 cleaned CJK chars",
          "Nihon Shoki ALL 30 vols: 183,624 chars",
          "Whole-tree SHA-256 65b7c90c...  •  kana count 0"])
y = card(y, 246, "2", "SEAT 2 — AOZORA TAKEDA (KANA-BEARING)",
         ["Ruby Kojiki only (ARM 1): 524,105 bytes",
          "SHA-256 7f9f7a7d...  •  historical kana + rubi",
          "No Nihon Shoki kana seat reached"], ring=GREEN)
y = card(y, 246, "47", "EXHIBIT — THE IROHA PANGRAM: VERIFIED",
         ["47 kana  •  47 distinct  •  each exactly once",
          "Iroha-position bank DERIVED: KAMI 55, TAMA 46",
          "NIHONSHOKI 89 PARTIAL — n / small yo unseated"], ring=GREEN)
y = card(y, 246, "L", "READING L — LATIN-FILTER: UNBUILT",
         ["146,311 notes  •  9 units  •  survivors 9",
          "All 9 HYBRID-decomposed  •  RESIDUE: none",
          "NO CATCH  •  largest TVD 0.0608 (< 0.10 floor)"], ring=GREEN)
y = card(y, 246, "O", "READING O — ARM 1 ORDER (IROHA): UNBUILT",
         ["71,156 notes  •  3 volumes  •  survivors 0",
          "TVD 0.009-0.0135  •  NS coordinate NOT REACHED",
          "RESIDUE: none  •  NO CATCH"], ring=GREEN)
y = card(y, 230, "V", "READING V — ARM 2 VALUE: NOT-SEATED",
         ["No attested kana value system seats (SSV)",
          "Printed at its coordinate — never run"], ring=RED)
d.text((76, y + 4), "TALLY: VERIFIED 25  •  PARTED 7  •  DESCRIBED 5  •  FAILS 1 — of 38", font=pf(DEJAVU_B, 34), fill=GOLD)
d.text((76, y + 56), "NOT REACHED: Kokushi Taikei stubs  •  JTI (no NS)  •  NS kana seat", font=pf(DEJAVU, 33), fill=MUTE)
d.rectangle([0, PH - 190, PW, PH], fill=(0, 0, 0))
d.text((76, PH - 168), "MAGVS  •  TEACHER'S REVISION  •  -ARR", font=pf(DEJAVU_B, 36), fill=GOLD)
d.text((76, PH - 112), "Verdicts carried from Strands A/B verbatim — Strand C carries, it does not re-judge.", font=pf(DEJAVU, 31), fill=MUTE)
d.text((76, PH - 62), "Say It. Spray It. Own It.  •  All Rights Reserved without Prejudice.", font=pf(DEJAVU, 32), fill=MUTE)
OUT.parent.mkdir(parents=True, exist_ok=True)
img.save(OUT)
print(f"{OUT} sha256={hashlib.sha256(OUT.read_bytes()).hexdigest()}")
print(f"md5={hashlib.md5(OUT.read_bytes()).hexdigest()} size={OUT.stat().st_size}")
