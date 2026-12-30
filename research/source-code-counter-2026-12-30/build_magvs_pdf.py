# MAESTRO MAGVS PDF builder — Source Code Counter
# 93 — Live, Love, and let Love, Live.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR,
# All Rights Reserved, Without Prejudice). EE-ARR-FR 1.2.
# MECHANISM: render the MAGVS markdown entire, seal-headed, resolving footers.
# DOCTRINE: the sheet of record ships whole; nothing struck, dispositions marked.
from pathlib import Path
from fpdf import FPDF
from fpdf.enums import XPos, YPos

HERE = Path(__file__).parent
LOGO = Path.home() / "workspace/templates/doctrine-logo.png"
OUT = HERE / "MAGVS-TEACHERS-REVISION.pdf"

class Doc(FPDF):
    def footer(self):
        self.set_y(-15); self.set_font("helvetica", "I", 8)
        self.cell(0, 10, f"-- {self.page_no()} of {{nb}} -- | All Rights Reserved, Without Prejudice | "
                         "Flagpole of Claim and Coinage reserved", align="C")

def main():
    text = (HERE / "MAGVS-TEACHERS-REVISION.md").read_text()
    pdf = Doc(); pdf.set_auto_page_break(True, 20); pdf.add_page()
    if LOGO.exists():
        pdf.image(str(LOGO), x=(210 - 34) / 2, w=34); pdf.ln(4)
    for raw in text.splitlines():
        line = raw.rstrip()
        if not line:
            pdf.ln(3); continue
        if line.startswith("# "):
            pdf.set_font("helvetica", "B", 15); body = line[2:]
        elif line.startswith("## "):
            pdf.set_font("helvetica", "B", 12); body = line[3:]
        else:
            pdf.set_font("helvetica", "", 10.5); body = line
        body = body.replace("\u2014","--").replace("\u00b7",".").replace("\u2019","'").replace("\u2192","->")
        body = body.encode("latin-1", "replace").decode("latin-1")
        pdf.multi_cell(0, 6, body, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.output(str(OUT))
    print(f"built {OUT.name}: {pdf.pages_count} pages")

if __name__ == "__main__":
    main()
