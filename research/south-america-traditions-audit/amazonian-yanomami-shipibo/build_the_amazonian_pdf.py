#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# BUILD_THE_AMAZONIAN_PDF.PY - Teacher's Edition PDF, Source 5.
# MECHANISM: fpdf2; logo head; title/authorship/Thelemic date;
# Classification; Flagpole front+back; byte-exact SP-ARR-001 v1.2
# invocation; EE-ARR-FR 1.2; Roman sections from MAGVS-AUDIT.md plus
# claim table, TABVLA summary, ABC/VESTIGATOR/PONTIFEX seats;
# resolving footer "- N of M - | All Rights Reserved, Without
# Prejudice | Flagpole of Claim and Coinage reserved" via {nb} alias.
# multi_cell pen gotcha honoured: ln() after every multi_cell.
# DOCTRINE: restricted material absent by construction; gates print
# reasoning+proof+lift in the claim table.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism - Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 - Free to Learn, Visible Credit, Billions Clause
import re, shutil
from pathlib import Path
from fpdf import FPDF
HERE=Path(__file__).resolve().parent
LOGO=Path.home()/"workspace/templates/doctrine-logo.png"
OUT=HERE/"THE-AMAZONIAN-YANOMAMI-AND-SHIPIBO-AUDIT-MAGVS.pdf"
class PDF(FPDF):
    def footer(self):
        self.set_y(-15); self.set_font("helvetica","",8)
        self.cell(0,10,f"- {self.page_no()} of {{nb}} - | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved",align="C")
def clean(t):
    return t.replace("—","-").replace("–","-").replace("ë","e").replace("’","'").replace("“",'"').replace("”",'"').encode("latin-1","replace").decode("latin-1")
pdf=PDF(); pdf.set_auto_page_break(True,20); pdf.add_page()
if LOGO.exists(): pdf.image(str(LOGO),x=85,w=40); pdf.ln(42)
def C(t,size=11,style="",align="C"):
    pdf.set_font("helvetica",style,size); pdf.multi_cell(0,6,clean(t),align=align); pdf.ln(1)
def P(t,size=10.5):
    pdf.set_font("helvetica","",size); pdf.multi_cell(0,5.5,clean(t)); pdf.ln(1)
def H(t):
    pdf.ln(3); pdf.set_font("helvetica","B",13); pdf.multi_cell(0,7,clean(t)); pdf.ln(1)
C("THE AMAZONIAN AUDIT - YANOMAMI & SHIPIBO",16,"B")
C("A Scientific Illuminist treatment of the diversity maximum and the kene seat",11,"I")
C("South America Traditions Audit Program, Source 5 of 8 - Team IX",11)
C("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)")
C("XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)")
C("Classification: Enterprise - Educational - Research & Development")
C("Method of Science, Aim of Religion",11,"B")
C("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.")
C("All Rights Reserved without Prejudice.",11,"B")
C("Under the Authority of the Living Man, standing in his Reservation.",11,"B")
C("EE-ARR-FR 1.2 - Free to Learn, Visible Credit, Billions Clause (source-available, not open-source). SPDX: LicenseRef-EE-ARR-FR-1.2")
# Body: MAGVS-AUDIT sections (skip its header block)
magvs=(HERE/"MAGVS-AUDIT.md").read_text(encoding="utf-8")
body=magvs.split("---",1)[1] if "---" in magvs else magvs
for block in re.split(r"\n\s*\n",body):
    b=block.strip()
    if not b or b.startswith("[LOGO") or b.startswith("*Colophon"): continue
    b=b.replace("**","")
    if b.startswith("## "): H(b[3:])
    elif b.startswith("Flagpole of Claim"): C(b)
    elif b.startswith("93 —") or b.startswith("93 -"): C("93 - Live, Love, and let Love, Live.",12,"B")
    else: P(" ".join(b.splitlines()))
# Claim table appendix from CLAIMS-FROZEN
H("APPENDIX - THE 36 CLAIMS, VERDICTS, REASONING")
claims=(HERE/"CLAIMS-FROZEN.md").read_text(encoding="utf-8")
for block in re.split(r"\n\s*\n",claims):
    b=block.strip().replace("**","")
    if b.startswith("AM-"): P(" ".join(b.splitlines()),9.5)
H("APPENDIX - ABC, VESTIGATOR, PONTIFEX SEATS")
for f in ["ABC-ANALYSIS.md","DEEP-DIVE.md","VESTIGATOR-REPORT.md","PONTIFEX-WEIGHING.md","TABVLA.md","CORPUS-SEAT.md"]:
    txt=(HERE/f).read_text(encoding="utf-8")
    sec=txt.split("---",1)[1] if "---" in txt else txt
    H(f.replace(".md",""))
    for block in re.split(r"\n\s*\n",sec):
        b=block.strip().replace("**","")
        if not b or b.startswith("*Colophon") or b.startswith("Flagpole") or b.startswith("93"): continue
        if b.startswith("## "): H(b[3:])
        elif b.startswith("|"): P(" ".join(b.splitlines()),8.5)
        else: P(" ".join(b.splitlines()),9.5)
C("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.")
C("All Rights Reserved without Prejudice.",11,"B")
C("Under the Authority of the Living Man, standing in his Reservation.",11,"B")
C("Colophon: generated at the desk under the South America charter, Source 5 of 8, Team IX; exclusive authorship as headed. Method of Science. Aim of Religion.")
C("93 - Live, Love, and let Love, Live.",12,"B")
pdf.output(str(OUT))
dest=Path.home()/"workspace/your_files"/OUT.name; dest.parent.mkdir(parents=True,exist_ok=True)
shutil.copyfile(OUT,dest)
print("pages",pdf.page_no(),"bytes",OUT.stat().st_size,"copied",dest)
# 93 - Live, Love, and let Love, Live.
