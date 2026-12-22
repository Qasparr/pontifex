#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  BUILD_META_AI_ARSENAL.PY — MAGVS TEACHER'S REVISION BUILDER
#  "Method of Science, Aim of Religion."
#  XXI day of December, Dies Lunae, Sol in Sagittario,
#  Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism: Enterprise • Educational •
#  Research & Development.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
#  All Rights Reserved, Without Prejudice. Right of claim hereby
#  reserved and coined under the authority of the Living Man.
#
#  MECHANISM: renders the MAGVS markdown to PDF (fpdf2, doctrine
#  logo at head, resolving page footers "— N of M —") and draws
#  Plates I–II (PIL, Purple/Gold/Green on Obsidian, Opal
#  shadowing). Greek/typographic glyphs transliterate for the
#  PDF text layer; the markdown remains the byte-exact record.
#  DOCTRINE: marked, never vanished; exact measure governs over
#  rounded station names; gates print with reasoning/proof/lift.
#  FOUR-ELEMENT: Inputs MD+logo; Processes render+draw; Outputs
#  PDF+2 PNG; Tolerances footers resolve, plates 1200x1500 exact.
# ═══════════════════════════════════════════════════════════════════
from pathlib import Path
from fpdf import FPDF
from fpdf.enums import XPos, YPos
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
MD = HERE / "THE-META-AI-ARSENAL-TEACHERS-REVISION-MAGVS.md"
PDF = HERE / "THE-META-AI-ARSENAL-TEACHERS-REVISION-MAGVS.pdf"
LOGO = Path.home() / "workspace/templates/doctrine-logo.png"
OBS, PUR, GOLD, GRN, OPAL = (7, 6, 13), (150, 110, 230), (217, 164, 65), (47, 191, 113), (232, 228, 218)


def plate(name, title, subtitle, lines):
    im = Image.new("RGB", (1200, 1500), OBS)
    d = ImageDraw.Draw(im)
    try:
        F = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", s)
    except Exception:
        F = lambda s: ImageFont.load_default()
    d.rectangle([30, 30, 1170, 1470], outline=GOLD, width=3)
    d.rectangle([44, 44, 1156, 1456], outline=PUR, width=1)
    d.text((600, 105), title, font=F(42), fill=GOLD, anchor="mm")
    d.text((600, 162), subtitle, font=F(23), fill=PUR, anchor="mm")
    y = 262
    for ln, col in lines:
        d.text((90, y), ln, font=F(29), fill=col)
        y += 62
    d.text((600, 1392), "93 - Live, Love, and let Love, Live.", font=F(25), fill=OPAL, anchor="mm")
    d.text((600, 1432), "-ARR  All Rights Reserved, Without Prejudice", font=F(19), fill=GOLD, anchor="mm")
    im.save(HERE / "plates" / name)
    print("plate", name)


plate("PLATE-I-THE-SEATS.png", "THE META-AI ARSENAL", "MAGVS TEACHER'S REVISION - COURTED, BUILT, PROOFED", [
    ("HALE 44 + KALI 61 = 105 (Greek bank)", GOLD),
    ("mirror H-K / E-I, constructed tier", OPAL),
    ("93 bars @105 = 3:33 - 113 @124 = 3:39", OPAL),
    ("TRITONAL 432 / 610.94 / 864 Hz", GRN),
    ("126 codons - 9 x 14 - 84 bit/ch", GRN),
    ("bed rendered + FFT-verified 44 s", GRN),
    ("LIQUID FLOW rebuilt from the table", PUR),
    ("original destroyed - gate + lift printed", PUR),
    ("tests 12 + 9 + 6 = 27/27 green", GOLD),
])
plate("PLATE-II-ARSENAL.png", "DELIVERY VAULT + AUDITOR", "MAGVS TEACHER'S REVISION - THE MACHINE ARM", [
    ("BUILD-DEPOSIT-HASH-LEDGER-DELIVER", GOLD),
    ("chain SHA256(prev || canonical JSON)", OPAL),
    ("force never edits a hash", OPAL),
    ("EMPTY SHARE AUDITOR: SHELL caught", GRN),
    ("BRANCH_PLATES_66: 39-byte shell FAILS", GRN),
    ("validator built, lift = re-deposit", GRN),
    ("ENTRY 00 NULL - attested empty,", PUR),
    ("not filled by invention", PUR),
    ("vault suite 21/21 - total 48/48", GOLD),
])


class Doc(FPDF):
    def footer(self):
        self.set_y(-15)
        self.set_font("helvetica", "", 8)
        self.set_text_color(90, 90, 90)
        self.cell(0, 10, f"- {self.page_no()} of {{nb}} - | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved", align="C")


pdf = Doc()
pdf.set_auto_page_break(True, 20)
pdf.set_title("THE META-AI ARSENAL - MAGVS TEACHER'S REVISION")
pdf.set_author("Johnathan 'Qasparr' Monroe")
pdf.add_page()
if LOGO.exists():
    pdf.image(str(LOGO), x=85, w=40)
    pdf.ln(44)
SUBS = {"—": "-", "–": "-", "·": ".", "Δ": "D", "′": "'", "×": "x", "→": "->",
        "≤": "<=", "≠": "!=", "Η": "H", "Α": "A", "Λ": "L", "Ε": "E", "Κ": "K",
        "Ι": "I", "√": "sqrt", "↔": "<->", "‖": "||", "•": "-", "…": "..."}
for raw in MD.read_text().splitlines():
    line = raw
    for k, v in SUBS.items():
        line = line.replace(k, v)
    line = line.encode("latin-1", "replace").decode("latin-1")
    if line.startswith("# "):
        pdf.set_font("helvetica", "B", 16); t = line[2:]; pdf.ln(2)
    elif line.startswith("## "):
        pdf.set_font("helvetica", "B", 13); t = line[3:]; pdf.ln(4)
    elif not line.strip():
        pdf.ln(3); continue
    else:
        pdf.set_font("helvetica", "", 10.5); t = line
    pdf.multi_cell(0, 6, t, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.output(str(PDF))
print("PDF pages", pdf.page_no(), PDF)
# 93 — Method of Science. Aim of Religion.
