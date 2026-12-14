# 93
# THE FIJIAN AND MELANESIAN AUDIT -- TEACHER'S EDITION PDF BUILDER
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism -- Method of Science, Aim of Religion
# EE-ARR-FR 1.2 (Free to Learn, Visible Credit, Billions Clause;
# Source-Available, NOT Open-Source).
# MECHANISM: fpdf2, logo heads p.1, Roman sections from the seated
# instruments, resolving footers "N of M" via alias, multi_cell always
# new_x=LMARGIN/new_y=NEXT (house pen gotcha 2026-10-04).
# DOCTRINE: Flagpole front and back, SP-ARR-001 invocation byte-for-byte,
# four-element test, authorities, colophon, 93 close.
import pathlib, re
from fpdf import FPDF
from fpdf.enums import XPos, YPos
ROOT=pathlib.Path(__file__).parent
OUT1=ROOT/"THE-FIJIAN-AND-MELANESIAN-AUDIT-MAGVS.pdf"
OUT2=pathlib.Path.home()/"workspace/your_files/THE-FIJIAN-AND-MELANESIAN-AUDIT-MAGVS.pdf"
LOGO=pathlib.Path.home()/"workspace/templates/doctrine-logo.png"

def clean(s):
    s=s.replace("\u2022","-").replace("\u2014","--").replace("\u2013","-")
    return s.encode("latin-1","replace").decode("latin-1")

class PDF(FPDF):
    def footer(self):
        self.set_y(-15); self.set_font("helvetica","I",7)
        self.cell(0,8,clean(f"-- {self.page_no()} of {{nb}} -- | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved"),align="C")
    def para(self,text,size=10,style="",align="L",space=2):
        self.set_font("helvetica",style,size)
        self.multi_cell(0,5.2,clean(text),align=align,new_x=XPos.LMARGIN,new_y=YPos.NEXT)
        self.ln(space)

pdf=PDF(); pdf.set_auto_page_break(True,20); pdf.add_page()
if LOGO.exists():
    try: pdf.image(str(LOGO),x=85,y=12,w=40)
    except Exception as e: print("logo",e)
pdf.set_y(56)
pdf.para("THE FIJIAN AND MELANESIAN AUDIT",16,"B","C")
pdf.para("Prenasalized Stops, Vanua, Mana, Tabu -- Vanuatu and Solomon Seats",11,"I","C")
pdf.para("A Scientific Illuminist Teacher's Edition of Oceania Source 5 of 8",10,"","C",6)
pdf.para("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe\n(Greek, -ARR, All Rights Reserved, Without Prejudice)\nXIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)",10,"","C",6)
pdf.para("Classification: Enterprise - Educational - Research & Development\nMethod of Science, Aim of Religion",10,"B","C",6)
pdf.para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.",10,"","C",4)
pdf.para("All Rights Reserved without Prejudice.\nUnder the Authority of the Living Man, standing in his Reservation.",10,"B","C",4)
pdf.para("EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause (Source-Available, NOT Open-Source), SP-ARR-001 v1.2 invocation above.",9,"I","C",8)
pdf.para("TALLY: VERIFIED 21 / PARTED 5 / DESCRIBED 2 / NOT-SEATED 1 / FAILS 7 -- of 36 claims frozen. Prior legs: Asia 296, Europe 288, Africa 284.",10,"B","C")

# MECHANISM: body = seated instruments in order, headings Roman as written.
for fname in ["MAGVS-AUDIT.md","CORPUS-SEAT.md","TABVLA.md","ABC-ANALYSIS.md","PONTIFEX-WEIGHING.md","VESTIGATOR-REPORT.md","CLAIMS-FROZEN.md"]:
    text=(ROOT/fname).read_text()
    # strip repeated header/footer blocks; title block already seated p.1
    text=re.sub(r"\[LOGO.*?SP-ARR-001 v1\.2 invocation above\.\n","",text,flags=re.S)
    text=text.split("\nFlagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,\nAll Rights Reserved")[0]
    pdf.add_page()
    for line in text.splitlines():
        line=line.strip()
        if not line or line=="---": continue
        if line.startswith("# "): pdf.para(line[2:],13,"B","L",4)
        elif line.startswith("## "): pdf.para(line[3:],11,"B","L",3)
        elif line.startswith("|"): pdf.para(line.replace("|","  "),8,"","L",1)
        else: pdf.para(line.replace("**","").replace("*",""),10,"","L",2)

pdf.add_page()
pdf.para("COLOPHON",12,"B")
pdf.para("Struck XIV December 2026 e.v. by the desk under the founder Johnathan 'Qasparr' Monroe's Oceania order of 2026-12-14, Source 5 of 8. Exclusive authorship as headed. Instruments: CLAIMS-FROZEN, CORPUS-SEAT, MAGVS-AUDIT, TABVLA, VESTIGATOR-REPORT, ABC-ANALYSIS, PONTIFEX-WEIGHING, build_instruments.py, build_pdf.py, data/instruments.json. No push, no announce in this strike, per commission. Method of Science. Aim of Religion.",10)
pdf.para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.",10,"","L",6)
pdf.para("93 -- Live, Love, and let Love, Live.",12,"B","C")
pdf.output(str(OUT1)); pdf.output(str(OUT2))
print(OUT1, OUT1.stat().st_size); print(OUT2, OUT2.stat().st_size)
# 93 -- Live, Love, and let Love, Live.
