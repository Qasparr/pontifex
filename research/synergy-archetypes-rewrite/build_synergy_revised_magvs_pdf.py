#!/usr/bin/env python3
# =============================================================================
# 93 — build_synergy_revised_magvs_pdf.py
#
#   "Prove all things; hold fast that which is good."
#   — 1 Thessalonians 5:21
#
# XXIX day of November, Dies Solis, Sol in 7 deg 07' Sagittarius,
# Luna in 17 deg 19' Leo, Moon 10 / Day 3 of 28, Anno V:xii e.n. — 93
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion.
#
# MECHANISM: builds SYNERGY-OF-ARCHETYPES-REVISED-MAGVS.pdf from the
# Markdown master in the goal's files/, set in the Lex Stellarrvm family
# registered from pontifex/fonts/lex-stellarrvm/ (Serif body, SerifBold
# headings, Sans for the celestial glyphs of the date line), Letter
# portrait, the resolving house footer on every page via the {nb} alias.
# Every multi_cell passes new_x=XPos.LMARGIN, new_y=YPos.NEXT — the
# fpdf2 pen law of the house.
#
# DOCTRINE: the date line was computed from the JPL DE421 ephemeris via
# Skyfield (Sol 247.11 deg, Luna 137.32 deg ecliptical, noon Eastern on
# the build day); the Moon/Day count runs from the Vernal Equinox in the
# thirteen-Moon, twenty-eight-day year. Sol/Luna are computed, never
# guessed, per the doctrine-date-format skill.
#
# FONT LAW: coverage is audited against every non-ASCII codepoint of
# the master BEFORE the build, against the registered faces' union; an
# unheld glyph aborts the build and is named. No silent drops. The
# celestial glyphs (Sun U+2609, Moon U+263D) are held by the family's
# Sans face only — the date line is set in Sans for that reason, and the
# composition is printed honestly in the colophon. No supplementary face
# was required.
#
# CONTENT TEST: Inputs — the Markdown master, the Doctrine logo, the
# Lex faces. Processes — coverage audit, registration, line-wise
# rendering. Outputs — the MAGVS PDF beside the master and a copy in
# this research folder. Tolerances — the footer count resolves; the
# page count prints at the end of the build.
#
# 93 — Live, Love, and let Love, Live.
# =============================================================================

import sys
from pathlib import Path

import site
sys.path.insert(0, site.getusersitepackages())

from fontTools.ttLib import TTFont
from fpdf import FPDF
from fpdf.enums import XPos, YPos

HOME = Path.home()
BASE = HOME / "workspace/goals/cross-gematria-777-gap-filling/files"
MASTER = BASE / "SYNERGY-OF-ARCHETYPES-REVISED.md"
OUTPUT = BASE / "SYNERGY-OF-ARCHETYPES-REVISED-MAGVS.pdf"
RESEARCH = HOME / "workspace/pontifex/research/synergy-archetypes-rewrite"
LOGO = HOME / "workspace/templates/doctrine-logo.png"
FONT_DIR = HOME / "workspace/pontifex/fonts/lex-stellarrvm"
FACES = {"Serif": "LexStellarrvm-Serif.ttf", "SerifBold": "LexStellarrvm-SerifBold.ttf",
         "Sans": "LexStellarrvm-Sans.ttf"}

text = MASTER.read_text(encoding="utf-8")

# FONT LAW: audit coverage of every non-ASCII codepoint against the union.
union = set()
per_face = {}
for name, fn in FACES.items():
    cmap = set(TTFont(str(FONT_DIR / fn)).getBestCmap())
    per_face[name] = cmap
    union |= cmap
missing = sorted({c for c in text if ord(c) > 127 and ord(c) not in union})
if missing:
    print("ABORT — unheld glyphs:", [(c, hex(ord(c))) for c in missing]); sys.exit(1)
non_ascii = sorted({c for c in text if ord(c) > 127})
print(f"font audit: {len(non_ascii)} non-ASCII codepoints, all held by the Lex Stellarrvm union")
celestial = {"\u2609": "SUN U+2609", "\u263d": "MOON U+263D"}
for ch, label in celestial.items():
    holders = [n for n, cmap in per_face.items() if ord(ch) in cmap]
    print(f"  celestial {label} held by: {holders}")
for z in range(0x2648, 0x2654):
    holders = [n for n, cmap in per_face.items() if z in cmap]
    print(f"  zodiac U+{z:04X} held by: {holders}")


class Revised(FPDF):
    def footer(self):
        self.set_y(-14)
        self.set_font("Serif", "", 8)
        self.cell(0, 8, f"— {self.page_no()} of {{nb}} — | All Rights Reserved, "
                        "Without Prejudice | Flagpole of Claim and Coinage reserved",
                  align="C")


pdf = Revised("P", "mm", "Letter")
for name, fn in FACES.items():
    pdf.add_font(name, "", str(FONT_DIR / fn))
pdf.set_auto_page_break(True, margin=18)
pdf.set_margins(19, 16, 19)
pdf.alias_nb_pages()
pdf.add_page()
if LOGO.exists():
    pdf.image(str(LOGO), x=88, w=34)
    pdf.ln(4)

for raw in text.splitlines():
    line = raw.rstrip()
    if not line or line == "---" or line.startswith("— 1 of"):
        if line == "---":
            pdf.ln(3)
        continue
    # Celestial glyphs live in Sans only: set any line carrying them in Sans.
    glyph_line = any(ord(c) in (0x2609, 0x263D) for c in line)
    if line.startswith("# "):
        pdf.set_font("SerifBold", "", 17); pdf.multi_cell(0, 8.5, line[2:], new_x=XPos.LMARGIN, new_y=YPos.NEXT); pdf.ln(2)
    elif line.startswith("## "):
        pdf.set_font("SerifBold", "", 12.5); pdf.multi_cell(0, 6.5, line[3:], new_x=XPos.LMARGIN, new_y=YPos.NEXT); pdf.ln(1.5)
    elif line.startswith("### "):
        pdf.set_font("SerifBold", "", 11); pdf.multi_cell(0, 6, line[4:], new_x=XPos.LMARGIN, new_y=YPos.NEXT); pdf.ln(1)
    elif glyph_line:
        # A bullet carrying celestial glyphs is set whole in Sans.
        body = ("• " + line[2:]) if line.startswith("- ") else line
        pdf.set_font("Sans", "", 10); pdf.multi_cell(0, 5.2, body, new_x=XPos.LMARGIN, new_y=YPos.NEXT); pdf.ln(1 if line.startswith("- ") else 1.6)
    elif line.startswith("- "):
        pdf.set_font("Serif", "", 10); pdf.multi_cell(0, 5.2, "• " + line[2:], new_x=XPos.LMARGIN, new_y=YPos.NEXT); pdf.ln(1)
    else:
        pdf.set_font("Serif", "", 10); pdf.multi_cell(0, 5.2, line, new_x=XPos.LMARGIN, new_y=YPos.NEXT); pdf.ln(1.6)

pdf.output(str(OUTPUT))
(RESEARCH / OUTPUT.name).write_bytes(OUTPUT.read_bytes())
print("built:", OUTPUT, "pages:", pdf.pages_count)
