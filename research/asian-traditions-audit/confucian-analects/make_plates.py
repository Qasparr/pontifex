#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "A value without its reasoning is not shippable."
#
# MAKE_PLATES.PY — Strand C plates for Source 4 of the Asian
# Traditions Audit Program: The Confucian Analects. Strikes
# PLATE-I-CORPVS-ABC.png (1536x2048, house plate style: obsidian
# ground, purple #4B0082, gold #FFD700, green accent): the corpus
# census and the readings' verdicts at their numbers, the census-
# coordinate spread, and the NOT REACHED seats printed on the
# plate's face.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-08 e.v. — Dies Martis, Sol in Sagittario, Anno V:xii e.n.
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# MECHANISM: PIL only; every number on the plate is copied from the
# seated Strand B results (CORPUS-SEAT.md; abc_results_*.json
# verified at Vestigator C2/C3/C5) — the plate draws, it does not
# compute verdicts. CJK glyphs on the plate are drawn in the
# Familia Japanese face, which carries them; the PDF body face
# does not, and the PDF substitutes pinyin + codepoint instead
# (marked on its face).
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
d.text((76, 64), "PLATE I  •  ASIAN TRADITIONS AUDIT  •  SOURCE 4", font=pf(DEJAVU_B, 40), fill=GOLD)
d.text((76, 122), "CONFUCIAN ANALECTS", font=pf(DEJAVU_B, 72), fill=WHITE)
d.text((352, 210), "Corpus census  •  ABC in three readings  •  arms never merged", font=pf(DEJAVU, 36), fill=MUTE)
d.text((76, 200), "論語", font=pf(CJK, 52), fill=GOLD)
d.line([76, 300, PW - 76, 300], fill=GOLD, width=3)

def card(y, h, disc, head, lines, ring=GOLD, disc_cjk=False):
    d.rounded_rectangle([60, y, PW - 60, y + h], radius=26, fill=CARD, outline=(90, 90, 120), width=2)
    cx, cy, r = 196, y + h // 2, 92
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=PUR, outline=ring, width=5)
    f = pf(CJK if disc_cjk else DEJAVU_B, 64 if disc_cjk else 80)
    tw = d.textlength(disc, font=f)
    d.text((cx - tw / 2, cy - (42 if disc_cjk else 52)), disc, font=f, fill=WHITE)
    d.text((352, y + 30), head, font=pf(DEJAVU_B, 44), fill=GOLD)
    ly = y + 96
    for ln in lines:
        d.text((352, ly), ln, font=pf(DEJAVU, 37), fill=MUTE)
        ly += 50
    return y + h + 26

y = 330
y = card(y, 250, "§", "THE CORPUS OF RECORD (WIKISOURCE ROAD)",
         ["Analects received text: 20 pian, 501 sections",
          "15,948 Han characters  •  extraction SHA a3753030...",
          "ctext NOT REACHED — Wikisource seated, ctext queued"])
y = card(y, 250, "≠", "THE CENSUS-COORDINATE SPREAD — none smoothed",
         ["Sections: tradition 492 vs corpus 501 (+9); Strand A",
          "spread 494 / 501 / 512 by edition. Characters: index",
          "12,000 vs counted 15,948 (+3,948); A: c.12,000–15,971"])
y = card(y, 250, "L", "READING L — LATIN-FILTER (PINYIN): UNBUILT",
         ["10,918 notes  •  Test 3' NOT CHINESE FREQ 1/20",
          "KEY HOLDS 5  •  survivors 0 — repeat field decomposed",
          "RESIDUE: none  •  NO CATCH"], ring=GREEN)
y = card(y, 250, "O", "READING O — ARM 1 ORDER (KANGXI): UNBUILT",
         ["15,948 notes  •  0 characters dropped  •  FREQ 1/20",
          "KEY HOLDS 0  •  survivors 0 — repeat field decomposed",
          "RESIDUE: none  •  NO CATCH"], ring=GREEN)
y = card(y, 250, "V", "READING V — ARM 2 VALUE: NOT-SEATED",
         ["No letter-value system attests for Chinese (SSV)",
          "Printed at its coordinate — never run, never forced",
          "The DERIVED stroke bank does not seat this arm"], ring=RED)
y = card(y, 230, "!", "NOT REACHED — printed, never vanished",
         ["ctext.org (auth wall + bot check)  •  Dingzhou bamboo",
          "Analects  •  published frequency table"], ring=RED)
d.text((76, y + 6), "STROKE BANK (DERIVED): LUNYU 29  •  YI = DAO = 13  •  ZHI = TIANMING = 12", font=pf(DEJAVU_B, 33), fill=GOLD)
d.text((76, y + 58), "No bridge to a named seat; nothing within distance 2 — printed where the numbers fall", font=pf(DEJAVU, 33), fill=MUTE)
d.rectangle([0, PH - 190, PW, PH], fill=(0, 0, 0))
d.text((76, PH - 168), "MAGVS  •  TEACHER'S REVISION  •  -ARR", font=pf(DEJAVU_B, 36), fill=GOLD)
d.text((76, PH - 112), "Verdicts carried from Strand B verbatim — Strand C carries, it does not re-judge.", font=pf(DEJAVU, 32), fill=MUTE)
d.text((76, PH - 62), "Say It. Spray It. Own It.  •  All Rights Reserved without Prejudice.", font=pf(DEJAVU, 32), fill=MUTE)
OUT.parent.mkdir(parents=True, exist_ok=True)
img.save(OUT)
print(f"{OUT} sha256={hashlib.sha256(OUT.read_bytes()).hexdigest()}")
print(f"md5={hashlib.md5(OUT.read_bytes()).hexdigest()} size={OUT.stat().st_size}")
