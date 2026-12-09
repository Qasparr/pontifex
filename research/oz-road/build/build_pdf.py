#!/usr/bin/env python3
# =====================================================================
# 93 — THE YELLOW BRICKS · TWELVE AND SIXTY-SIX — THE MAGVS PDF
# ---------------------------------------------------------------------
# Authorship attributed exclusively to Johnathan "Qasparr" Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# A Scientific Illuminist Teacher's Revision of the two roads.
# Method of Science, Aim of Religion.
#
# MECHANISM: one PDF from the same data tables as the plates and
# ledgers (bricks_twelve.py / bricks_sixty_six.py) — the counts in
# this document are computed at build time and asserted against the
# tables (60 = 32 + 28; 264 = 78 + 186). The Twelve plate is taller
# than a page at full width, so it is cropped into two halves and
# set on two pages; no plate is rescaled out of its proportions.
# fpdf2 discipline of record: every multi_cell passes
# new_x=LMARGIN, new_y=NEXT — the pen returns to the left margin.
# =====================================================================
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bricks_twelve import TWELVE, SPHINX, counts as counts12  # noqa: E402
from bricks_sixty_six import load_branches, counts as counts66  # noqa: E402
from fpdf import FPDF, XPos, YPos  # noqa: E402
from PIL import Image  # noqa: E402

HOME = os.path.expanduser("~")
ROOT = os.path.join(HOME, "workspace/pontifex/research/oz-road")
OUT = os.path.join(HOME, "workspace/your_files/"
                         "THE-YELLOW-BRICKS-TWELVE-AND-SIXTY-SIX-MAGVS.pdf")
LOGO = os.path.join(HOME, "workspace/templates/doctrine-logo.png")
PLATE12 = os.path.join(ROOT, "the-twelve/the-twelve-road.png")
PLATE66 = os.path.join(ROOT, "the-sixty-six/the-sixty-six-road.png")
PLATE_SPHINX = os.path.join(ROOT, "sphinx-oz-assignment-plate-green-black-opal.png")

T12, L12, A12, PER12 = counts12()
ROWS66 = load_branches()
T66, L66, A66 = counts66(ROWS66)
assert (T12, L12, A12) == (60, 32, 28)
assert (T66, L66, A66) == (264, 78, 186)

FLAGPOLE = ("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, "
            "All Rights Reserved, Without Prejudice. Right of claim hereby "
            "reserved and coined under the authority of the Living Man.")


class PDF(FPDF):
    def footer(self):
        self.set_y(-14)
        self.set_font("sans", "", 8)
        self.set_text_color(110, 102, 88)
        self.cell(0, 8, f"\u2014 {self.page_no()} of {{nb}} \u2014 | All Rights "
                        "Reserved, Without Prejudice | Flagpole of Claim and "
                        "Coinage reserved", align="C")


pdf = PDF("P", "mm", "A4")
pdf.set_auto_page_break(True, margin=18)
pdf.set_margins(18, 16, 18)
pdf.add_font("serif", "", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")
pdf.add_font("serif", "B", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf")
pdf.add_font("sans", "", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
pdf.add_font("sans", "B", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
W = 210 - 36  # text width


def mc(text, font="serif", style="", size=10.5, h=5.4, align="J"):
    pdf.set_font(font, style, size)
    pdf.multi_cell(0, h, text, align=align,
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)


def head(text):
    pdf.ln(4)
    pdf.set_font("serif", "B", 14)
    pdf.multi_cell(0, 7, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(1)


def rule():
    pdf.set_draw_color(43, 16, 84)
    pdf.set_line_width(0.5)
    y = pdf.get_y()
    pdf.line(18, y, 18 + W, y)
    pdf.ln(3)


# --- Title block ------------------------------------------------------
pdf.add_page()
if os.path.exists(LOGO):
    pdf.image(LOGO, x=(210 - 34) / 2, w=34)
    pdf.ln(2)
pdf.set_font("serif", "B", 21)
pdf.multi_cell(0, 10, "THE YELLOW BRICKS", align="C",
               new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.set_font("serif", "B", 15)
pdf.multi_cell(0, 8, "Twelve Roads of the CLEO Frame and the Sixty-Six "
                     "Branch Roads of the Familia", align="C",
               new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.set_font("serif", "", 11.5)
pdf.multi_cell(0, 7, "A Scientific Illuminist ledger of the yellow-brick roads",
               align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.ln(3)
mc("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe "
   "(Greek, -ARR, All Rights Reserved, Without Prejudice)", "serif", "", 10.5,
   align="C")
mc("VIII day of December, Dies Martis, Sol in Sagittarius, "
   "Anno V:xii e.n. (2026 e.v.)", "serif", "", 10.5, align="C")
mc("Classification: Enterprise \u2022 Educational \u2022 Research & Development \u2014 "
   "Method of Science, Aim of Religion", "serif", "", 10.5, align="C")
pdf.ln(2)
rule()
mc(FLAGPOLE, "serif", "B", 10)
mc("All Rights Reserved without Prejudice.", "serif", "", 10.5)
mc("Under the Authority of the Living Man, standing in his Reservation.",
   "serif", "", 10.5)
rule()

head("I. The Form of Record")
mc("The form is the Oz Road (blacks-2e/oz-road-31-nodes.png, filed 2026-10-28): "
   "numbered bricks on a winding yellow-brick road \u2014 gold bricks stand built, "
   "pale bricks stand ahead \u2014 and the plate is redrawn when a brick is laid. By the "
   "founder's order of 2026-12-08 (18:40 EST) the form is carried first to the "
   "twelve CLEO seats, then to the Familia's sixty-six. Every count in this "
   "document is exact by construction: the ledgers are tables, the plates are "
   "drawn from the tables, and this PDF is set from the same tables, so no count "
   "can drift between them.")
mc("A brick is LAID only where a file, plate, audit, or render of record can be "
   "named in its note. Work on the floor is AHEAD with the strike named \u2014 a brick "
   "being laid is not yet laid. Reasoning rides with every brick, per the "
   "house rule for correspondence work.")

head("II. The Twelve")
mc("The twelve are the Familia's twelve core tongues, seated under the CLEO "
   "dial's frame. Coordinate: the dial plate (PLATE-CLEO-DIAL.jpg) is titled "
   "CLEOPATRA \u00b7 LEX STELLARRVM \u00b7 FAMILIA; the twelvefold roster is Plate VI of "
   "the Familia upgrade, verified in the Familia Coverage Deep Dive "
   "(pontifex/research/familia-coverage-deep-dive/). Two partings print with "
   "the seating, unsmoothed: the dial's rim letters eleven tongue stations "
   "(I\u2013XI) \u2014 the twelfth seat is the roster's, not a rim letter \u2014 and the "
   "roster parted at the upgrade (Deep Dive D2): six carry over, six are new "
   "seats, six retired tongues keep their built faces unstruck.")
mc("Each road carries five bricks: the Roster Seat \u00b7 the Face Struck \u00b7 the "
   "Bank Weighed \u00b7 the Canon Audited \u00b7 the Tongue Sung. The counts:")
pdf.ln(1)
pdf.set_font("sans", "B", 10)
for txt, wdt in [("Seat", 16), ("Tongue", 62), ("LAID", 30), ("AHEAD", 30),
                 ("The road in one line", 36)]:
    pdf.cell(wdt, 6, txt)
pdf.ln(6)
pdf.set_font("sans", "", 9.5)
ROADLINE = {
    "GREEK": "Bank and canon seated; the sung span untaken",
    "HEBREW": "Bank and canon seated; the sung span untaken",
    "ARABIC": "The fullest canon seat in the house",
    "LATIN": "Bank seated; canon and sung seats ahead",
    "JAPANESE": "Sung first of the foreign tongues; canon on the floor",
    "KOREAN": "Face struck; bank, canon, sung seats ahead",
    "ENGLISH": "The home tongue; its own face unstruck",
    "SPANISH": "Roster seat only; four bricks ahead",
    "FRENCH": "At the bench this day; four bricks ahead",
    "GERMAN": "Roster seat only; four bricks ahead",
    "RUSSIAN": "Seated on its Cyrillic script seat",
    "MANDARIN": "Roster seat only; canon on the floor",
}
for (tongue, l, a), row in zip(PER12, TWELVE):
    pdf.cell(16, 5.6, row["seat"])
    pdf.cell(62, 5.6, tongue.title())
    pdf.cell(30, 5.6, str(l))
    pdf.cell(30, 5.6, str(a))
    pdf.cell(36, 5.6, ROADLINE[tongue])
    pdf.ln(5.6)
pdf.set_font("sans", "B", 10)
pdf.cell(16, 6, "")
pdf.cell(62, 6, "TOTAL \u2014 60 bricks")
pdf.cell(30, 6, str(L12))
pdf.cell(30, 6, str(A12))
pdf.ln(8)
mc("The full ledger \u2014 every brick with its evidence note \u2014 prints in "
   "THE-TWELVE-LEDGER.md (pontifex/research/oz-road/the-twelve/). The plate "
   "follows on the next two pages.")

# The Twelve plate, in two halves at full width.
im = Image.open(PLATE12)
half = im.height // 2
for k, box in enumerate([(0, 0, im.width, half), (0, half, im.width, im.height)]):
    part = f"/tmp/twelve_plate_part{k}.png"
    im.crop(box).save(part)
    pdf.add_page()
    pdf.set_font("serif", "B", 12)
    pdf.multi_cell(0, 7, f"Plate I.{k + 1} \u2014 The Yellow Bricks: The Twelve "
                         f"({'upper' if k == 0 else 'lower'} half)",
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.image(part, x=18, w=W)

head("III. The Sphinx Cross-Seat")
mc("The Four Powers of the Sphinx ride with the twelve, cross-seated from the "
   "sphinx-oz assignment plate \u2014 its assignments carried, not re-invented. "
   "Per that plate, the assignments are the desk's readings offered for the "
   "founder's red pen, not attested doctrine.")
pdf.ln(1)
for power, gloss, figure, seat, _why in SPHINX["assignments"]:
    pdf.set_font("sans", "B", 10)
    pdf.cell(34, 6, power)
    pdf.set_font("sans", "", 10)
    pdf.cell(0, 6, f"({gloss}) \u2192 {figure} \u2014 {seat}")
    pdf.ln(6)
for figure, line in SPHINX["signatures"]:
    pdf.set_font("sans", "", 10)
    pdf.cell(0, 6, f"{figure} \u2014 {line}")
    pdf.ln(6)
pdf.ln(2)
mc("By the founder's addendum of 2026-12-08 (18:46 EST) \u2014 \u201cAdd the green and "
   "black and opal to the sphinx\u201d \u2014 the Sphinx gains three seats, the desk's "
   "element \u2192 seat mapping printed here and on the re-struck plate's face:",
   "serif", "", 10.5)
pdf.ln(1)
for name, seat, element, _why in SPHINX["additions"]:
    pdf.set_font("sans", "B", 10)
    pdf.cell(24, 6, name)
    pdf.set_font("sans", "", 10)
    pdf.cell(0, 6, f"{seat} \u2192 {element}")
    pdf.ln(6)
pdf.ln(2)
mc("OPAL is seated as a material, not a colour \u2014 opal proper, milky body and "
   "play-of-color fire; a colour can be matched, a stone must be seated. The "
   "re-struck plate stands below; the prior plate stands marked, never "
   "vanished (your_files/sphinx-oz/sphinx-oz-assignment-plate.png).")
pdf.add_page()
pdf.set_font("serif", "B", 12)
pdf.multi_cell(0, 7, "Plate II \u2014 The Sphinx Re-Struck: Green \u00b7 Black \u00b7 Opal",
               new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.image(PLATE_SPHINX, x=18, w=W)

head("IV. The Sixty-Six")
mc("The sixty-six are the Familia's branch manifests of record \u2014 BR-01\u2026BR-66, "
   "the C(12,2) = 66 unordered pairings of the prior twelve tongues, seated as "
   "manifest JSONs (pontifex/fonts/lex-stellarrvm-family-66/branches/), each "
   "SHA-256'd in BUILD-DATA.json. A branch references two tongue families; it "
   "mints no glyphs of its own. The parting prints unsmoothed: the seated "
   "manifests pair the prior twelve, while the upgrade's Plate VII counts the "
   "new twelve's pairings \u2014 the number 66 carries, the pairings are two sets, "
   "and this road runs the set that stands manifested and hashed.")
mc("Each branch carries four bricks: the Manifest Seated \u00b7 the Offset Law / "
   "Head Proof \u00b7 the Five Outputs Filed \u00b7 the Pairing Sung. The manifest "
   "census of record: BUILT 12 \u00b7 BOUNDARY 30 \u00b7 UNBUILT 24. Brick 1 stands LAID "
   "for all sixty-six; brick 2 lays only at BUILT; bricks 3 and 4 stand AHEAD "
   f"for all sixty-six, printed honestly. Totals: {T66} bricks \u2014 LAID {L66} \u00b7 "
   f"AHEAD {A66}.")
pdf.add_page()
pdf.set_font("serif", "B", 12)
pdf.multi_cell(0, 7, "Plate III \u2014 The Yellow Bricks: The Sixty-Six",
               new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.image(PLATE66, x=18, w=W)
pdf.ln(4)
mc("The sixty-six roads in one table (full notes in THE-SIXTY-SIX-LEDGER.md):",
   "serif", "", 10.5)
pdf.ln(1)
pdf.set_font("sans", "B", 9.5)
for txt, wdt in [("Branch", 22), ("Pairing", 74), ("Manifest status", 42),
                 ("LAID", 18), ("AHEAD", 18)]:
    pdf.cell(wdt, 6, txt)
pdf.ln(6)
pdf.set_font("sans", "", 9.5)
for r in ROWS66:
    l = sum(1 for b in r["bricks"] if b[1] == "LAID")
    pdf.cell(22, 5.4, r["branch"])
    pdf.cell(74, 5.4, r["pair"])
    pdf.cell(42, 5.4, r["status_code"])
    pdf.cell(18, 5.4, str(l))
    pdf.cell(18, 5.4, str(4 - l))
    pdf.ln(5.4)

head("V. The Four-Element Test")
mc("Inputs: the founder's order of 2026-12-08 (18:40 EST) and addendum "
   "(18:46 EST); the Oz Road plate and its README seat; the CLEO dial plate; "
   "the Familia upgrade's Plate VI and the Coverage Deep Dive; the family-66 "
   "BUILD-DATA.json and the 66 branch manifests; the Branch-Offset Register; "
   "the sphinx-oz assignment plate and its builder.")
mc("Processes: the twelve taken from the dial's house with the coordinate and "
   "both partings printed; brick ledgers seated per tongue and per branch "
   "under one evidence rule; the Sphinx's assignments carried verbatim and "
   "its three added seats drawn at pixel level on the art of record (an "
   "image-model regeneration was refused \u2014 it repainted the record); plates "
   "drawn programmatically from the ledger tables with counts asserted at "
   "draw time.")
mc("Outputs: the two ledgers and two plates in pontifex/research/oz-road/; "
   "the re-struck Sphinx plate in pontifex and in your_files/sphinx-oz/; this "
   "PDF; and, on the founder's check order of 18:56 EST, the reaudit at "
   "\u00a7VI with the Oz Road redrawn at 32 nodes. No announcement was ordered "
   "for this strike and none was made.")
mc("Tolerances: zero on counts \u2014 60 = 32 + 28 and 264 = 78 + 186, asserted in "
   "code at every rendering; zero on statuses \u2014 a brick is LAID only on a "
   "named record; the two roster partings (eleven rim stations vs twelve "
   "core tongues; prior vs new pairings of the 66) print at their coordinates "
   "rather than being smoothed.")

# --- \u00a7VI. The Reaudit (founder's check order, 2026-12-08 18:56 EST) --
# MECHANISM: set from bricks_reaudit.py, the same table that builds
# the reaudit document \u2014 the verdicts cannot drift between seats.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bricks_reaudit import (EMERGED, OZ31, TWELVE66_CHECKS,  # noqa: E402
                            TWELVE_COORDINATE_CHANGE, tally as reaudit_tally)
_RCH, _RST = reaudit_tally()

head("VI. The Reaudit of 2026-12-08 \u2014 Changed \u00b7 Emerged \u00b7 Standing")
mc("By the founder's check order (18:56 EST) the whole yellow-brick record "
   "was re-checked against the day's landings: the HYBRID ruling and its "
   "reaudit certificate (changes 0 over 14 items), the Vowel Circles and "
   "their Forward Blob Ledger, the CLEO-12 possibility expansion, the "
   "Cleopatra Dial upgrade (v2), the Sphinx's three added seats, and the "
   "Black's finale commission. The full check \u2014 every brick with its "
   "evidence \u2014 prints in THE-YELLOW-BRICK-REAUDIT.md "
   "(pontifex/research/oz-road/reaudit/). Its verdicts:")
pdf.ln(1)
pdf.set_font("serif", "B", 12)
pdf.multi_cell(0, 7, "BRICKS CHANGED", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
for num, name, state, _v, note in _RCH:
    mc(f"Brick {num} \u00b7 {name} (of record {state}) \u2014 {note}", "serif", "", 10)
mc(TWELVE_COORDINATE_CHANGE, "serif", "", 10)
pdf.ln(1)
pdf.set_font("serif", "B", 12)
pdf.multi_cell(0, 7, "BRICKS EMERGED", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.set_font("sans", "", 9.5)
for eid, name, ledger, status, _note in EMERGED:
    # MECHANISM: the table's name column fits ~50 glyphs at this
    # size; longer names truncate with the ellipsis \u2014 the full
    # names stand in the reaudit document, this table is its index.
    pdf.cell(12, 5.6, eid)
    pdf.cell(96, 5.6, name if len(name) <= 50 else name[:47] + "\u2026")
    pdf.cell(0, 5.6, status)
    pdf.ln(5.6)
pdf.ln(2)
pdf.set_font("serif", "B", 12)
pdf.multi_cell(0, 7, "BRICKS CHECKED AND STANDING",
               new_x=XPos.LMARGIN, new_y=YPos.NEXT)
mc("The Oz Road's remaining 28 bricks \u2014 1\u201314, 16\u201321, 23\u201330 \u2014 each checked "
   "against the landings that could touch it and each standing, with the "
   "check printed per brick in the reaudit document; the 5th Edition "
   "Refused (5) stands expressly, the finale being built on its ground. "
   "The Twelve's 60 and the Sixty-Six's 264 bricks were checked against "
   "the same landings: no status flips in either ledger.", "serif", "", 10)
for line in TWELVE66_CHECKS:
    mc("\u2022  " + line, "sans", "", 9.5, h=5)
mc("The laying of E1 fired the plate rule: the Oz Road stands redrawn at "
   "32 nodes (oz-road-32-nodes.png, seated with the reaudit and in "
   "blacks-2e), the 31-node plate of 2026-10-28 untouched and marked, "
   "never vanished.", "serif", "", 10)

head("Table of Authorities (condensed)")
for t in [
    "The Oz Road plate and project README \u2014 ~/workspace/blacks-2e/ (form of record).",
    "PLATE-CLEO-DIAL.jpg \u2014 ~/workspace/goals/pentest-sovereign-enclave/files/plates/.",
    "Familia Coverage Deep Dive + Plates VI\u2013VII \u2014 pontifex/research/familia-coverage-deep-dive/.",
    "Family-66 build report, BUILD-DATA.json, branches/BR-01\u2026BR-66 \u2014 pontifex/fonts/lex-stellarrvm-family-66/.",
    "The Branch-Offset Register \u2014 pontifex/research/branch-offsets/.",
    "The sphinx-oz assignment plate and build_plate.py \u2014 ~/workspace/your_files/sphinx-oz/.",
    "The polyglot calibration run report \u2014 ~/workspace/resonance/studio-runs/polyglot-calibration-run1/.",
]:
    mc("\u2022  " + t, "sans", "", 9.5, h=5)

head("Colophon")
mc("Built 2026-12-08 by the desk's builders seated in pontifex/research/"
   "oz-road/build/ (annotated in the educational + thelemic form, per the "
   "standing order). Plates program-drawn with PIL; this PDF set with fpdf2 "
   "in the Teacher's Edition format. Exclusive authorship as the title block "
   "states. Method of Science. Aim of Religion.")
pdf.ln(2)
rule()
mc(FLAGPOLE, "serif", "B", 10)
mc("93 \u2014 Live, Love, and let Love, Live.", "serif", "B", 11, align="C")

os.makedirs(os.path.dirname(OUT), exist_ok=True)
pdf.output(OUT)
print("PDF:", OUT, "-", pdf.page_no(), "pages")
# 93 — Live, Love, and let Love, Live.
