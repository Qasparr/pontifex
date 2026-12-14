#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Method of Science, Aim of Religion."
# BUILD_THE_EGYPTIAN_AND_COPTIC_PDF.PY — Africa Source 1 Teacher's
# Edition MAGVS PDF from seated instruments.
# MECHANISM: fpdf2, logo head, Roman sections as seated in
# MAGVS-AUDIT + TABVLA + ABC + PONTIFEX + CORPUS + VESTIGATOR;
# multi_cell new_x/new_y explicit (2026-10-04 gotcha); footer
# N of M resolving via alias; glyphs outside Familia cmap print
# as [U+XXXX], marked never silent.
# DOCTRINE: Flagpole front/back, SP-ARR-001 v1.2 byte-for-byte,
# EE-ARR-FR 1.2, reasoning inline, tiers, four-element test,
# Table of Authorities, colophon, closing 93.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.) — Scientific Illuminism
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import os, sys
sys.path.insert(0, "/tmp/pylibs")
from fontTools.ttLib import TTFont
from fpdf import FPDF, XPos, YPos

HERE = os.path.dirname(os.path.abspath(__file__))
F66 = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm-family-66")
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
OUT = os.path.expanduser(
    "~/workspace/your_files/THE-EGYPTIAN-AND-COPTIC-AUDIT-MAGVS.pdf")
OUT_LOCAL = os.path.join(HERE, "THE-EGYPTIAN-AND-COPTIC-AUDIT-MAGVS.pdf")

CMAP = set()
for name in ("LexStellarrvm.ttf", "LexStellarrvm-Coptic.ttf",
             "LexStellarrvm-Latin.ttf"):
    f = TTFont(os.path.join(F66, name))
    CMAP |= set(f.getBestCmap()); f.close()


def clean(text):
    out = []
    for c in text:
        if c in "\n\t" or ord(c) in CMAP:
            out.append(c)
        elif c in "—–":
            out.append("-")
        elif c in "‘’":
            out.append("'")
        elif c in "“”":
            out.append('"')
        elif c == "•":
            out.append("|")
        else:
            out.append(f"[U+{ord(c):04X}]")
    return "".join(out)


class PDF(FPDF):
    def footer(self):
        self.set_y(-15)
        self.set_font("lex", "", 8)
        self.cell(0, 10, clean(
            f"— {self.page_no()} of {{nb}} — | All Rights Reserved, "
            "Without Prejudice | Flagpole of Claim and Coinage reserved"),
            align="C")


def main():
    pdf = PDF()
    pdf.set_auto_page_break(True, 20)
    pdf.add_font("lex", "", os.path.join(F66, "LexStellarrvm.ttf"))
    pdf.add_font("lex", "B", os.path.join(F66, "LexStellarrvm.ttf"))
    pdf.add_font("coptic", "", os.path.join(F66, "LexStellarrvm-Coptic.ttf"))
    pdf.set_fallback_fonts(["coptic"])
    pdf.add_page()
    if os.path.exists(LOGO):
        pdf.image(LOGO, x=85, w=40)
        pdf.ln(4)
    parts = ["MAGVS-AUDIT.md", "TABVLA.md", "ABC-ANALYSIS.md",
             "PONTIFEX-WEIGHING.md", "CORPUS-SEAT.md",
             "VESTIGATOR-REPORT.md", "FORWARD-BLOBS.md"]
    for i, name in enumerate(parts):
        if i:
            pdf.add_page()
        text = open(os.path.join(HERE, name), encoding="utf-8").read()
        for line in text.splitlines():
            line = clean(line.rstrip())
            if line.startswith("# "):
                pdf.set_font("lex", "B", 16)
                pdf.multi_cell(0, 8, line[2:], new_x=XPos.LMARGIN,
                               new_y=YPos.NEXT)
            elif line.startswith("## "):
                pdf.set_font("lex", "B", 12)
                pdf.multi_cell(0, 7, line[3:], new_x=XPos.LMARGIN,
                               new_y=YPos.NEXT)
            elif line.strip() in ("", "---"):
                pdf.ln(3)
            else:
                pdf.set_font("lex", "", 10)
                pdf.multi_cell(0, 5.5, line, new_x=XPos.LMARGIN,
                               new_y=YPos.NEXT)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    pdf.output(OUT)
    pdf.output(OUT_LOCAL)
    print("pages:", pdf.pages_count, OUT)


if __name__ == "__main__":
    main()
