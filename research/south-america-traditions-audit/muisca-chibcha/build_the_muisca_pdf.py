#!/usr/bin/env python3
# 93
# Epigraph: "Method of Science, Aim of Religion."
# BVILD_THE_MVISCA_PDF.PY — South America Source 6 Teacher's Edition.
# MECHANISM: fpdf2, DejaVu unicode, doctrine logo head, Roman sections
# from MAGVS-AUDIT + TABVLA + ABC-ANALYSIS + PONTIFEX-WEIGHING +
# VESTIGATOR-REPORT; two-pass so footers resolve "— N of M —".
# multi_cell pen: new_x=LMARGIN/new_y=NEXT explicit (AGENTS gotcha).
# DOCTRINE: Flagpole front and back, byte-exact SP-ARR-001 v1.2
# invocation, EE-ARR-FR 1.2, four-element in body, colophon, 93.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
import re
from pathlib import Path
from fpdf import FPDF
from fpdf.enums import XPos, YPos
HERE = Path(__file__).resolve().parent
LOGO = Path.home()/"workspace/templates/doctrine-logo.png"
OUT = HERE/"THE-MUISCA-AND-CHIBCHA-AUDIT-MAGVS.pdf"
DOCS = ["MAGVS-AUDIT.md", "TABVLA.md", "ABC-ANALYSIS.md",
        "DEEP-DIVE.md", "PONTIFEX-WEIGHING.md", "VESTIGATOR-REPORT.md"]
class PDF(FPDF):
    total = 0
    def footer(self):
        self.set_y(-15); self.set_font("dejavu", "", 8)
        self.cell(0, 10, f"— {self.page_no()} of {self.total} — | All Rights Reserved, "
                         "Without Prejudice | Flagpole of Claim and Coinage reserved",
                  align="C")
def clean(line):
    line = re.sub(r"\[LOGO[^\]]*\]", "", line)
    line = line.replace("**", "").replace("`", "")
    return line.strip()
def build(total):
    pdf = PDF(); pdf.total = total
    pdf.add_font("dejavu", "", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")
    pdf.add_font("dejavu", "B", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf")
    pdf.set_auto_page_break(True, 20); pdf.add_page()
    if LOGO.exists():
        pdf.image(str(LOGO), x=85, w=40); pdf.ln(42)
    for doc in DOCS:
        for raw in (HERE/doc).read_text().splitlines():
            line = clean(raw)
            if not line or line == "---":
                pdf.ln(3); continue
            if raw.startswith("# "):
                pdf.set_font("dejavu", "B", 16)
            elif raw.startswith("## "):
                pdf.set_font("dejavu", "B", 13); line = line[3:]
            elif raw.startswith("|"):
                pdf.set_font("dejavu", "", 8)
            else:
                pdf.set_font("dejavu", "", 10.5)
            if line.startswith("# "): line = line[2:]
            pdf.multi_cell(0, 6, line, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.add_page()
    # closing Flagpole + 93 (last page content, drop trailing blank by design)
    pdf.set_font("dejavu", "", 10.5)
    pdf.multi_cell(0, 6, "Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, "
                   "All Rights Reserved, Without Prejudice. Right of claim hereby reserved "
                   "and coined under the authority of the Living Man.",
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.multi_cell(0, 6, "All Rights Reserved without Prejudice.",
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.multi_cell(0, 6, "Under the Authority of the Living Man, standing in his Reservation.",
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.multi_cell(0, 6, "93 — Live, Love, and let Love, Live.",
                   new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    return pdf
if __name__ == "__main__":
    first = build(0); pages = first.page_no()
    final = build(pages); final.output(str(OUT))
    print("pages", pages, "out", OUT, OUT.stat().st_size)
# 93 — Live, Love, and let Love, Live.
