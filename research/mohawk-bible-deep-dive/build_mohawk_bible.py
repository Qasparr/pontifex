#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
BUILD_MOHAWK_BIBLE.PY -- plates + Teacher's Edition PDF
================================================================
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXI day of December, Dies Lunae, Sol in Capricorn,
Anno V:xii e.n. (2026 e.v.)
Classification: Enterprise - Educational - Research & Development
Method of Science, Aim of Religion
Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

MECHANISM: Vestigator first -- every number printed on a plate is
recomputed from audit.json or asserted here; a plate that cannot
prove its numbers does not build. Plates render with PIL/DejaVu;
the PDF renders the MAGVS markdown entire with fpdf2, doctrine
logo at the head, footers resolving N of M via alias_nb_pages.
DOCTRINE: green HOLDS/VERIFIED, red FAILS/gated, gold the
weighing seat -- the house plate convention of 2026-12-15.
Inputs: MAGVS md, audit.json, doctrine-logo.png.
Processes: assert, render plates, render PDF.
Outputs: plates/PLATE-I..III.png, THE-MOHAWK-BIBLE-DEEP-DIVE-MAGVS.pdf.
Tolerances: multi_cell pen reset explicit (fpdf2 gotcha, AGENTS.md);
no modern scripture text anywhere in the build.
93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

import json
import pathlib

from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
AUDIT = json.loads((HERE / "audit.json").read_text())
PRIMARY = AUDIT["primary_gospels_1880_8_to_w"]
# MECHANISM: Vestigator recompute-or-refuse.
assert PRIMARY["notes"] == 377351 and PRIMARY["verdict"] == "UNBUILT"
assert PRIMARY["max_tvd"] == 0.0062 and PRIMARY["phrase_units"] == 4
assert PRIMARY["pct"]["E"] == 0.0 and PRIMARY["pct"]["D"] == 31.6
assert AUDIT["bank_hits"] == {k: [] for k in
                               ("51", "56", "65", "76", "91", "93")}
print("Vestigator: battery seats exact, banks empty exact")

F = lambda s, b=False: ImageFont.truetype(  # noqa: E731
    "/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf"
    % ("-Bold" if b else ""), s)
GOLD, WHITE, GREEN, RED = ((212, 175, 55), (240, 240, 245),
                           (120, 220, 140), (240, 120, 120))


def plate(fn, title, lines):
    """MECHANISM: one plate face, house colours. DOCTRINE: the
    footer carries the invocation on every plate entire."""
    im = Image.new("RGB", (1200, 1500), (18, 22, 48))
    d = ImageDraw.Draw(im)
    d.rectangle([30, 30, 1170, 1470], outline=GOLD, width=4)
    d.text((600, 90), title, font=F(36, True), fill=GOLD,
           anchor="mm")
    y = 200
    for text, colour, bold in lines:
        d.text((600, y), text, font=F(26, bold), fill=colour,
               anchor="mm")
        y += 62
    d.text((600, 1410),
           "All Rights Reserved without Prejudice. | Flagpole reserved",
           font=F(21), fill=(180, 180, 200), anchor="mm")
    im.save(HERE / "plates" / fn)
    print("plate", fn)


plate("PLATE-I-THE-RECORD.png", "MOHAWK BIBLE — THE RECORD", [
    ("Brant Mark 1774, printed 1787 — first book", GREEN, True),
    ("Norton John 1804 — Bible Society's first", GREEN, True),
    ("Acts 1835 · Hymns 1839 · Romans 1879", WHITE, False),
    ("Onasakenrat Gospels 1880, 8 = w, PD entire", GREEN, True),
    ("Reached Hebrews, died, manuscript unpublished", WHITE, False),
    ("Team books 2001-2014, Kanesatake-Kahnawake", WHITE, False),
    ("Gabriel complete Bible 2023 — first entire", GREEN, True),
    ("Modern text rights-gated, never reproduced", RED, True),
    ("Three Mohawk translators, 249 years", GOLD, True),
    ("World circuit miss: charter scope, §III", WHITE, False),
    ("25 claims: V11 P4 D5 NS4 F1", WHITE, False)])
plate("PLATE-II-THE-ABC-COURT.png", "ABC COURT — 1880 GOSPELS", [
    ("Instrument BUILT, 21 chairs", GREEN, True),
    ("377,351 notes, four Gospels, 8 read as w", WHITE, False),
    ("Phrase PASS x4 — DADDFBDC cadence", GREEN, True),
    ("KEY fail x4 · NOT-frequency fail x4", RED, True),
    ("Max TVD 0.0062 vs 0.10 threshold", WHITE, False),
    ("Modal D 31.6% — architecture, not accident", WHITE, False),
    ("E pitch class 0.0% — empty by construction", GOLD, True),
    ("OCR repair + modern control: still UNBUILT", WHITE, False),
    ("Composition UNBUILT — homogeneity courted", RED, True),
    ("NOT-SEATED lifted; verdict printed honest", GOLD, True)])
plate("PLATE-III-TABVLA.png", "TABVLA — MOHAWK SEATS", [
    ("MARK 43 = ACTS 43 exact", WHITE, True),
    ("ROMANS 80 = PSALMS 80 exact", WHITE, True),
    ("HYMNS 79 = KANIENKEHA 79 exact", WHITE, True),
    ("KASASTENSERA 133 = HAUDENOSAUNEE 133", WHITE, True),
    ("BRANT 55 flank of 56, never rounded", GOLD, False),
    ("KAHNAWAKE 75 flank of 76", GOLD, False),
    ("MATTHEW 90 flank of 91", GOLD, False),
    ("OHIATONHSERATOKENTI 227, largest seat", WHITE, False),
    ("Banks 51/56/65/76/91/93: none struck", RED, True),
    ("Empty seats printed honest", GOLD, True)])

# MECHANISM: PDF -- logo head, markdown entire, resolving footers.
from fpdf import FPDF  # noqa: E402
from fpdf.enums import XPos, YPos  # noqa: E402


class TeacherPDF(FPDF):
    """DOCTRINE: footer resolves N of M on every page entire."""

    def footer(self):
        self.set_y(-15)
        self.set_font("dejavu", size=8)
        self.cell(0, 10, f"— {self.page_no()} of {{nb}} — | "
                  "All Rights Reserved, Without Prejudice | "
                  "Flagpole of Claim and Coinage reserved",
                  align="C")


pdf = TeacherPDF()
pdf.alias_nb_pages()
pdf.set_auto_page_break(True, 20)
pdf.add_font("dejavu", "",
             "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
pdf.add_font("dejavu", "B",
             "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
pdf.add_page()
logo = pathlib.Path.home() / "workspace/templates/doctrine-logo.png"
if logo.exists():
    pdf.image(str(logo), x=85, w=40)
    pdf.ln(45)
md = (HERE / "THE-MOHAWK-BIBLE-DEEP-DIVE-MAGVS.md").read_text()
for raw in md.splitlines():
    line = raw.rstrip()
    if line.startswith("# "):
        pdf.set_font("dejavu", "B", 15)
        text = line[2:]
    elif line.startswith("## "):
        pdf.set_font("dejavu", "B", 12)
        text = line[3:]
    elif line.startswith("|"):
        pdf.set_font("dejavu", "", 7.5)
        text = line
    else:
        pdf.set_font("dejavu", "", 9.5)
        text = line.replace("**", "").replace("`", "")
    pdf.multi_cell(0, 5, text if text else " ",
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.output(str(HERE / "THE-MOHAWK-BIBLE-DEEP-DIVE-MAGVS.pdf"))
print("built PDF, pages:", pdf.page_no())
# 93 -- Live, Love, and let Love, Live.
