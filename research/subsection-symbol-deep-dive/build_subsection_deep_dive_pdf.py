#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "The propeller turns the whole apparatus and keeps its
# own origin in the one subsection no citation reaches." — the
# headline of the instrument this builds.
#
# BUILD_SUBSECTION_DEEP_DIVE_PDF.PY — the Teacher's Edition MAGVS
# PDF of THE SUBSECTION SYMBOL — DEEP DIVE (§, U+00A7), built from
# the seated MD instrument of the same name in this folder.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 16° 55' Sagittarius (256° 55' ecliptical), Luna in 16° 41'
# Sagittarius (256° 41' ecliptical), dies Martis, Moon 10 / Day 12
# of 28, Anno V:xii e.n. — computed from DE421 by the house
# mechanism (doctrine_date.py) for 2026-12-08.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: fpdf2. The body renders from the seated MD (single
# source of text — the PDF can never drift from the instrument).
# Fonts: the Lex Stellarrvm Familia master for the body, SerifBold /
# Oblique from the held shelf for emphasis, and the Familia Hebrew
# face registered as a FALLBACK — the master carries no Hebrew
# glyphs, and fpdf2's fallback seats samekh and shin from the Hebrew
# face without a silent substitution (the limitation and its road
# are printed here, per the house law). House rule: every multi_cell
# passes new_x=XPos.LMARGIN, new_y=YPos.NEXT explicitly. The footer
# carries the resolving page count via {nb}. Tables render through
# the fpdf2 table API in the body face; a table row carrying Hebrew
# glyphs is diverted to a following paragraph so its letters ride
# the fallback instead of dying in the table's single face.
# =====================================================================

import os
import re
import sys

sys.path.insert(0, "/tmp/ddvenv/lib/python3.12/site-packages")
from fpdf import FPDF, XPos, YPos  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
F66 = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm-family-66")
SHELF = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm")
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
PLATE = os.path.join(HERE, "PLATE-SUBSECTION-SYMBOL.png")
SRC = os.path.join(HERE, "THE-SUBSECTION-SYMBOL-DEEP-DIVE.md")
OUT_LOCAL = os.path.join(HERE, "THE-SUBSECTION-SYMBOL-DEEP-DIVE-MAGVS.pdf")
OUT_YOUR = os.path.expanduser(
    "~/workspace/your_files/THE-SUBSECTION-SYMBOL-DEEP-DIVE-MAGVS.pdf")

PURPLE = (0x4B, 0x00, 0x82)
GOLD = (0x8A, 0x6D, 0x00)
BLACK = (0x1A, 0x1A, 0x1A)
GREY = (0x55, 0x55, 0x55)


class Dive(FPDF):
    def footer(self):
        self.set_y(-14)
        self.set_font("fam", "", 8)
        self.set_text_color(*GREY)
        self.cell(0, 8,
                  f"— {self.page_no()} of {{nb}} — | All Rights Reserved, "
                  "Without Prejudice | Flagpole of Claim and Coinage reserved",
                  align="C")


pdf = Dive("P", "mm", "Letter")
pdf.set_auto_page_break(True, margin=18)
pdf.set_margins(20, 18, 20)
pdf.add_font("fam", "", os.path.join(F66, "LexStellarrvm.ttf"))
pdf.add_font("fam", "B", os.path.join(SHELF, "LexStellarrvm-SerifBold.ttf"))
pdf.add_font("fam", "I", os.path.join(SHELF, "LexStellarrvm-Oblique.ttf"))
pdf.add_font("heb", "", os.path.join(F66, "LexStellarrvm-Hebrew.ttf"))
pdf.set_fallback_fonts(["heb"])
pdf.add_page()


def mc(text, size=10.5, style="", align="J", lh=5.4, color=BLACK, space_after=2.2):
    pdf.set_font("fam", style, size)
    pdf.set_text_color(*color)
    pdf.multi_cell(0, lh, text, markdown=True, align=align,
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(space_after)


def rule():
    pdf.set_draw_color(*GOLD)
    pdf.set_line_width(0.4)
    y = pdf.get_y()
    pdf.line(20, y, 196, y)
    pdf.ln(4)


# ---------------- Title block (built, per the Teacher's format) ----
pdf.image(LOGO, x=88, w=40)
pdf.ln(2)
mc("THE SUBSECTION SYMBOL — DEEP DIVE", 19, "B", "C", 8, PURPLE, 1)
mc("A Scientific Illuminist treatment of the section sign § — the atom of "
   "the legal apparatus — its origin, its name, its sibling, its law, its "
   "digital exile, its form, and its weight", 10.5, "I", "C", 5.2, BLACK, 3)
mc("§ — AS THE PROPELLER", 14, "B", "C", 6.5, GOLD, 1)
mc("The founder's epithet for the mark, in his own spaced hand "
   "(2026-12-08 19:21 EST): \"As the pro pel ler\" — the small sign that "
   "drives the whole apparatus: every statute, every code, every subsection "
   "turns on it. Tier DESCRIBED (his framing; the spaced form stands in this "
   "epithet line exactly as spaced by him; \"propeller\" is regularized in "
   "body text).", 10, "", "C", 5, BLACK, 3)
mc("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe\n"
   "(Greek, -ARR, All Rights Reserved, Without Prejudice)", 10.5, "", "C", 5.2, BLACK, 1)
mc("Sol in 16° 55' Sagittarius (256° 55' ecliptical), Luna in 16° 41' "
   "Sagittarius (256° 41' ecliptical), dies Martis, Moon 10 / Day 12 of 28, "
   "Anno V:xii e.n. — computed from DE421 by the house mechanism "
   "(doctrine_date.py) for 2026-12-08", 9.5, "", "C", 4.8, GREY, 3)
mc("Classification: Enterprise • Educational • Research & Development\n"
   "Method of Science, Aim of Religion", 10.5, "", "C", 5.2, BLACK, 3)
mc("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All "
   "Rights Reserved, Without Prejudice. Right of claim hereby reserved and "
   "coined under the authority of the Living Man.", 10.5, "", "C", 5.2, BLACK, 1)
mc("All Rights Reserved without Prejudice.\n"
   "Under the Authority of the Living Man, standing in his Reservation.",
   10.5, "B", "C", 5.2, PURPLE, 2)
rule()

# ---------------- Body: rendered from the seated MD ------------------
lines = open(SRC, encoding="utf-8").read().splitlines()
start = next(i for i, ln in enumerate(lines) if ln.startswith("## I. "))
body = lines[start:]

HEB = re.compile(r"[֐-׿]")


def render_table(rows):
    """rows: list of cell-lists, row 0 = header. Hebrew rows divert out."""
    diverted = [r for r in rows[1:] if any(HEB.search(c) for c in r)]
    clean = [rows[0]] + [r for r in rows[1:] if r not in diverted]
    ncol = len(clean[0])
    widths = (3, 2, 5, 6) if ncol == 4 else (2, 2, 9) if ncol == 3 else None
    with pdf.table(col_widths=widths, text_align="LEFT",
                   line_height=4.6, cell_fill_color=(246, 243, 238),
                   cell_fill_mode="ROWS") as table:
        for ri, row in enumerate(clean):
            tr = table.row()
            for cell in row:
                tr.cell(cell.replace("**", "").replace("\\*", "*"))
    pdf.ln(2)
    for r in diverted:
        mc("**" + r[0] + "** — " + " · ".join(r[1:]), 10)


i = 0
plate_done = False
while i < len(body):
    ln = body[i]
    if ln.startswith("## "):
        title = ln[3:].strip()
        if title.startswith("IX.") and not plate_done:
            pdf.add_page()
            mc("PLATE — THE FORMS OF THE MARK", 13, "B", "C", 6, PURPLE, 2)
            pdf.image(PLATE, x=15, w=186)
            mc("The plate of forms: the mark as it stands, the sibling's road "
               "(schematic), the plural and the queue, the ductus and the "
               "propeller (DESCRIBED). Every historical-form seat is a "
               "schematic redraw, labeled as such on the plate's face.",
               9.5, "I", "C", 4.8, GREY, 2)
            pdf.add_page()
            plate_done = True
        pdf.ln(2.5)
        mc(title, 13.5, "B", "L", 6.2, PURPLE, 2)
        i += 1
        continue
    if ln.startswith("|"):
        rows = []
        while i < len(body) and body[i].startswith("|"):
            cells = [c.strip() for c in body[i].strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-{2,}:?", c or "-") for c in cells):
                rows.append(cells)
            i += 1
        render_table(rows)
        continue
    if ln.strip() == "---":
        rule()
        i += 1
        continue
    if not ln.strip():
        i += 1
        continue
    # paragraph (gather wrapped lines)
    para = [ln]
    i += 1
    while i < len(body) and body[i].strip() and not body[i].startswith(("## ", "|", "---")):
        para.append(body[i])
        i += 1
    text = " ".join(p.strip() for p in para)
    if text.startswith("- "):
        mc("•  " + text[2:], 10.5)
    elif text.startswith("*Wells insert"):
        mc(text, 10, "I")
    else:
        mc(text, 10.5)

pdf.output(OUT_LOCAL)
pdf.output(OUT_YOUR)
print("pages:", pdf.pages_count)
print("wrote", OUT_LOCAL)
print("wrote", OUT_YOUR)

# 93 — Live, Love, and let Love, Live.
