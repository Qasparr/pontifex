#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "A value without its reasoning is not shippable."
#
# MAKE_PLATES.PY — Strand C plates for Source 1 of the Asian
# Traditions Audit Program: The Vedas & Upanishads. Strikes
# PLATE-I-CORPVS-ABC.png (1536x2048, house plate style: obsidian
# ground, purple #4B0082, gold #FFD700, green accent): the corpus
# census and the three ABC readings' verdicts at their numbers,
# plus the varnamala -> 7-seat ORDER mapping strip.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-08 e.v. — Dies Martis, Sol in Sagittario, Anno V:xii e.n.
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# MECHANISM: PIL only; every number on the plate is copied from the
# seated Strand B results (abc_results_*.json verified at
# Vestigator C3/C6) — the plate draws, it does not compute verdicts.
# =====================================================================
import hashlib
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "plates" / "PLATE-I-CORPVS-ABC.png"
DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
DEJAVU_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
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
d.text((76, 64), "PLATE I  •  ASIAN TRADITIONS AUDIT  •  SOURCE 1", font=pf(DEJAVU_B, 40), fill=GOLD)
d.text((76, 122), "VEDAS + UPANISHADS", font=pf(DEJAVU_B, 88), fill=WHITE)
d.text((76, 232), "Corpus census  •  ABC in three readings  •  arms never merged", font=pf(DEJAVU, 40), fill=MUTE)
d.line([76, 300, PW - 76, 300], fill=GOLD, width=3)

def card(y, h, disc, head, lines, ring=GOLD):
    d.rounded_rectangle([60, y, PW - 60, y + h], radius=26, fill=CARD, outline=(90, 90, 120), width=2)
    cx, cy, r = 196, y + h // 2, 92
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=PUR, outline=ring, width=5)
    tw = d.textlength(disc, font=pf(DEJAVU_B, 80))
    d.text((cx - tw / 2, cy - 52), disc, font=pf(DEJAVU_B, 80), fill=WHITE)
    d.text((352, y + 30), head, font=pf(DEJAVU_B, 44), fill=GOLD)
    ly = y + 96
    for ln in lines:
        d.text((352, ly), ln, font=pf(DEJAVU, 37), fill=MUTE)
        ly += 50
    return y + h + 26

y = 330
y = card(y, 250, "§", "THE CORPUS OF RECORD (GRETIL)",
         ["Rgveda-Samhita entire: 180,175 words, 10 mandalas",
          "8 principal Upanishads seated: 59,680 words",
          "18 battery units  •  239,855 words  •  9 files, hashed"])
y = card(y, 250, "L", "READING L — LATIN-FILTER: UNBUILT",
         ["445,730 notes  •  Test 3' NOT SANSKRIT FREQ 0/18",
          "KEY HOLDS 3  •  survivors 22, all HYBRID-decomposed",
          "RESIDUE: none surviving  •  NO CATCH"], ring=GREEN)
y = card(y, 250, "O", "READING O — ARM 1 ORDER (varnamala): UNBUILT",
         ["1,194,859 notes  •  Test 3' NOT SANSKRIT FREQ 0/18",
          "KEY HOLDS 0  •  survivors 119, all HYBRID-decomposed",
          "RESIDUE: none surviving  •  NO CATCH"], ring=GREEN)
y = card(y, 250, "V", "READING V — ARM 2 VALUE (Katapayadi): UNBUILT",
         ["516,149 notes  •  Test 3' NOT SANSKRIT FREQ 0/18",
          "KEY HOLDS 2  •  survivors 105, all HYBRID-decomposed",
          "RESIDUE: none surviving  •  NO CATCH"], ring=GREEN)
y = card(y, 230, "!", "NOT REACHED — printed, never vanished",
         ["Kausitaki  •  Kena  •  Katha  •  Mundaka Upanishads",
          "All Devanagari streams (GRETIL serves IAST only)"], ring=RED)
# varnamala -> 7 seats strip
d.text((76, y + 6), "VARNAMALA -> 7 SEATS (ARM 1): position mod 7 — a A · a B · i C · i D · u E · u F · r G · cycle", font=pf(DEJAVU_B, 34), fill=GOLD)
d.text((76, y + 58), "57 FIND: SAMAN 57 = SOMA 57 (Katapayadi) · RGVEDA 57 = BRAHMAN 57 (English ordinal)", font=pf(DEJAVU, 34), fill=MUTE)
d.rectangle([0, PH - 190, PW, PH], fill=(0, 0, 0))
d.text((76, PH - 168), "MAGVS  •  TEACHER'S REVISION  •  -ARR", font=pf(DEJAVU_B, 36), fill=GOLD)
d.text((76, PH - 112), "Verdicts carried from Strand B verbatim — Strand C carries, it does not re-judge.", font=pf(DEJAVU, 32), fill=MUTE)
d.text((76, PH - 62), "Say It. Spray It. Own It.  •  All Rights Reserved without Prejudice.", font=pf(DEJAVU, 32), fill=MUTE)
OUT.parent.mkdir(parents=True, exist_ok=True)
img.save(OUT)
print(f"{OUT} sha256={hashlib.sha256(OUT.read_bytes()).hexdigest()}")
print(f"md5={hashlib.md5(OUT.read_bytes()).hexdigest()} size={OUT.stat().st_size}")
