#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Method of Science, Aim of Religion." -- the house
# classification, every document. BUILD_THE_SAMOAN_AND_TONGAN_PDF.PY
# -- Oceania Source 3/8 Teacher's Edition MAGVS PDF from the
# seated instruments entire. MECHANISM: fpdf2, Doctrine logo
# at head, title block, authorship, Thelemic date, classification,
# Flagpole verbatim front and back, invocation, EE-ARR-FR 1.2,
# Roman sections as seated in the instruments, multi-tradition
# footnotes, four-element test, resolving page footers
# (- N of M -), Table of Authorities, Colophon, 93 close.
# multi_cell always new_x=LMARGIN, new_y=NEXT (2026-10-04
# pen gotcha). DOCTRINE: the PDF renders the seated markdown
# instruments; it invents no text of its own beyond the title
# block, so print and record cannot drift apart.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import os, re, shutil
from fpdf import FPDF, XPos, YPos

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
OUT_LOCAL = os.path.join(HERE, "THE-SAMOAN-AND-TONGAN-AUDIT-MAGVS.pdf")
OUT_YOUR = os.path.expanduser(
    "~/workspace/your_files/THE-SAMOAN-AND-TONGAN-AUDIT-MAGVS.pdf")
FLAGPOLE = ("Flagpole of Claim and Coinage: Johnathan 'Qasparr' "
            "Monroe, ARR, All Rights Reserved, Without Prejudice. "
            "Right of claim hereby reserved and coined under the "
            "authority of the Living Man.")
DOCS = ["CORPUS-SEAT.md", "CLAIMS-FROZEN.md", "MAGVS-AUDIT.md",
        "TABVLA.md", "ABC-ANALYSIS.md", "PONTIFEX-WEIGHING.md",
        "VESTIGATOR-REPORT.md"]
BLACK, GREY, PURPLE = (26, 26, 26), (85, 85, 85), (75, 0, 130)

class Audit(FPDF):
    def footer(self):
        self.set_y(-14)
        self.set_font("dejavu", "", 8)
        self.set_text_color(*GREY)
        self.cell(0, 8, f"— {self.page_no()} of {{nb}} — | All Rights "
                        "Reserved, Without Prejudice | Flagpole of "
                        "Claim and Coinage reserved", align="C")

pdf = Audit("P", "mm", "Letter")
pdf.set_auto_page_break(True, margin=18)
pdf.set_margins(20, 18, 20)
pdf.add_font("dejavu", "", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")
pdf.add_font("dejavu", "B", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf")
pdf.add_font("dejavu", "I", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf")  # no italic face on host; serif stands
pdf.add_font("mono", "", "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf")

def clean(s):
    return s.replace("**", "").replace("`", "").strip()

def para(text, size=10.5, style="", color=BLACK, space=2.2, align="L"):
    text = clean(text)
    if not text:
        return
    pdf.set_font("dejavu", style, size)
    pdf.set_text_color(*color)
    pdf.multi_cell(0, 5.4, text, new_x=XPos.LMARGIN,
                   new_y=YPos.NEXT, align=align)
    pdf.ln(space)

def mono(text):
    pdf.set_font("mono", "", 7.5)
    pdf.set_text_color(*BLACK)
    for line in text.splitlines():
        pdf.multi_cell(0, 4.2, line[:110], new_x=XPos.LMARGIN,
                       new_y=YPos.NEXT)
    pdf.ln(2)

# ---- Title page: logo, title block, authorship, date,
# classification, Flagpole, invocation (Teacher's Edition).
pdf.add_page()
if os.path.exists(LOGO):
    pdf.image(LOGO, x=(pdf.w - 42) / 2, w=42)
    pdf.ln(4)
para("THE SAMOAN AND TONGAN AUDIT", 20, "B", PURPLE, 3, "C")
para("A Scientific Illuminist treatment of western Polynesia — "
     "the conservative seats, chiefly registers, the definitive "
     "accent, Tagaloa and Maui", 11.5, "I", BLACK, 4, "C")
para("Oceania Traditions Audit Program, Source 3 of 8", 11, "", GREY, 4, "C")
para("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe "
     "(Greek, -ARR, All Rights Reserved, Without Prejudice)", 10.5, "", BLACK, 2, "C")
para("XIV day of December, Dies Lunae, Sol in Sagittarius, "
     "Anno V:xii e.n. (2026 e.v.)", 10.5, "", BLACK, 4, "C")
para("Classification: Enterprise • Educational • Research & Development", 10.5, "B", BLACK, 1, "C")
para("Method of Science, Aim of Religion", 10.5, "I", BLACK, 4, "C")
para(FLAGPOLE, 10, "", BLACK, 3, "C")
para("All Rights Reserved without Prejudice.", 10.5, "", BLACK, 1, "C")
para("Under the Authority of the Living Man, standing in his Reservation.", 10.5, "", BLACK, 1, "C")
para("EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause", 10, "", GREY, 6, "C")
para("Tally of record: 36 claims — VERIFIED 17 · PARTED 11 · "
     "DESCRIBED 4 · NOT-SEATED 1 · FAILS 3. ABC UNBUILT in all "
     "eight readings; no Deep Dive, with proof. VESTIGATOR 10/10. "
     "No seat-word weighs 93; searched, printed honest.", 10.5, "", BLACK, 2, "C")

# ---- Body: the seated instruments, header blocks stripped
# (the title page carries the header entire), Roman sections
# and footnotes as seated.
for name in DOCS:
    text = open(os.path.join(HERE, name), encoding="utf-8").read()
    body = text.split("\n---\n", 1)[1] if "\n---\n" in text else text
    title = text.splitlines()[0].lstrip("# ").strip()
    pdf.add_page()
    para(title, 15, "B", PURPLE, 4)
    in_code, code, in_close = False, [], False
    buf = []
    def flush():
        if buf:
            para(" ".join(buf))
            buf.clear()
    for line in body.splitlines():
        if line.strip().startswith("```"):
            flush()
            if in_code:
                mono("\n".join(code)); code = []
            in_code = not in_code
            continue
        if in_code:
            code.append(line); continue
        if line.startswith("## "):
            flush(); para(line[3:], 12.5, "B", PURPLE, 3)
        elif line.startswith("|"):
            flush(); mono(line)
        elif line.strip() in ("---", ""):
            flush()
        elif line.startswith("*Colophon"):
            flush(); in_close = True  # colophon/flagpole/93 close the PDF entire, once
        elif in_close:
            continue
        else:
            buf.append(line.strip())
    flush()

# ---- Close: Flagpole verbatim, colophon, 93.
pdf.ln(4)
para(FLAGPOLE, 10.5, "", BLACK, 3, "C")
para("Colophon: generated at the desk under the Oceania charter, "
     "Source 3 of 8, from the seated instruments entire; exclusive "
     "authorship as headed. All Rights Reserved, Without Prejudice. "
     "Method of Science. Aim of Religion.", 10, "I", GREY, 3, "C")
para("93 — Live, Love, and let Love, Live.", 12, "B", PURPLE, 2, "C")

pdf.output(OUT_LOCAL)
os.makedirs(os.path.dirname(OUT_YOUR), exist_ok=True)
shutil.copyfile(OUT_LOCAL, OUT_YOUR)
print("pages", pdf.page_no(), "local", OUT_LOCAL, "your_files", OUT_YOUR,
      "bytes", os.path.getsize(OUT_LOCAL))
# 93 -- Live, Love, and let Love, Live.
