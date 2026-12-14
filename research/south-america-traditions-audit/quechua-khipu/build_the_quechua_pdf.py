#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# BUILD_THE_QUECHUA_PDF.PY — South America Source 1 Teacher's
# Edition MAGVS PDF from seated instruments. MECHANISM mirrors
# the Europe precedent builders; multi_cell new_x/new_y explicit
# (2026-10-04 gotcha); Familia faces + Hebrew fallback;
# missing glyphs base+[U+XXXX], marked never silent.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import os
import unicodedata

from fontTools.ttLib import TTFont
from fpdf import FPDF, XPos, YPos

HERE = os.path.dirname(os.path.abspath(__file__))
F66 = os.path.expanduser(
    "~/workspace/pontifex/fonts/lex-stellarrvm-family-66")
SHELF = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm")
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
OUT_LOCAL = os.path.join(HERE, "THE-QUECHUA-AND-KHIPU-AUDIT-MAGVS.pdf")
OUT_YOUR = os.path.expanduser(
    "~/workspace/your_files/THE-QUECHUA-AND-KHIPU-AUDIT-MAGVS.pdf")
DATE_FACE = ("XIV day of December, Dies Lunae, "
             "Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)")
PURPLE = (0x4B, 0x00, 0x82)
BLACK = (0x1A, 0x1A, 0x1A)
GREY = (0x55, 0x55, 0x55)

CMAP = set()
for _name in ("LexStellarrvm.ttf", "LexStellarrvm-Hebrew.ttf"):
    _f = TTFont(os.path.join(F66, _name))
    CMAP |= set(_f.getBestCmap())
    _f.close()


def read_file(name):
    p = os.path.join(HERE, name)
    return (open(p, encoding="utf-8", errors="replace").read()
            if os.path.exists(p) else "")


MAGVS = read_file("MAGVS-AUDIT.md")
CORPUS = read_file("CORPUS-SEAT.md")
PONT = read_file("PONTIFEX-WEIGHING.md")
ABC = read_file("ABC-ANALYSIS.md")
TAB = read_file("TABVLA.md")
VES = read_file("VESTIGATOR-REPORT.md")
DEEP = read_file("DEEP-DIVE.md")


def subst_missing(s):
    out = []
    for ch in s:
        if ord(ch) in CMAP or ch in "\n\t":
            out.append(ch)
        else:
            base = "".join(
                c for c in unicodedata.normalize("NFD", ch)
                if unicodedata.category(c) != "Mn")
            if base and all(ord(c) in CMAP for c in base):
                out.append(f"{base}[U+{ord(ch):04X}]")
            else:
                out.append(f"[U+{ord(ch):04X}]")
    return "".join(out)


class Audit(FPDF):
    def footer(self):
        self.set_y(-14)
        self.set_font("fam", "", 8)
        self.set_text_color(*GREY)
        self.cell(0, 8,
                  f"— {self.page_no()} of {{nb}} — | All Rights "
                  "Reserved, Without Prejudice | Flagpole of "
                  "Claim and Coinage reserved", align="C")


pdf = Audit("P", "mm", "Letter")
pdf.set_auto_page_break(True, margin=18)
pdf.set_margins(20, 18, 20)
pdf.add_font("fam", "", os.path.join(F66, "LexStellarrvm.ttf"))
pdf.add_font("fam", "B",
             os.path.join(SHELF, "LexStellarrvm-SerifBold.ttf"))
pdf.add_font("fam", "I",
             os.path.join(SHELF, "LexStellarrvm-Oblique.ttf"))
pdf.add_font("heb", "",
             os.path.join(F66, "LexStellarrvm-Hebrew.ttf"))
pdf.set_fallback_fonts(["heb"])
pdf.add_page()
W = pdf.epw


def clean(s):
    s = s.replace("**", "").replace("__", "").replace("`", "")
    return subst_missing(s).strip()


def para(text, size=10.5, style="", color=BLACK, space=2.2,
         align="L"):
    text = clean(text)
    if not text:
        return
    pdf.set_font("fam", style, size)
    pdf.set_text_color(*color)
    pdf.multi_cell(0, 5.4, text, new_x=XPos.LMARGIN,
                   new_y=YPos.NEXT, align=align)
    pdf.ln(space)


def head(text, size=13):
    pdf.ln(2.5)
    pdf.set_font("fam", "B", size)
    pdf.set_text_color(*PURPLE)
    pdf.multi_cell(0, 6.4, clean(text), new_x=XPos.LMARGIN,
                   new_y=YPos.NEXT)
    pdf.ln(1.2)


def rule():
    pdf.set_draw_color(*PURPLE)
    pdf.set_line_width(0.4)
    y = pdf.get_y()
    pdf.line(pdf.l_margin, y, pdf.l_margin + W, y)
    pdf.ln(3)


def render_md(text):
    # Skip the instrument's own title/header block (the PDF's
    # title block seats it); render from the first Roman section.
    lines = text.splitlines()
    start = 0
    for i, s in enumerate(lines):
        if s.startswith("## "):
            start = i
            break
    in_fence = False
    buf = []

    def flush():
        if buf:
            para(" ".join(buf))
            buf.clear()
    for raw in lines[start:]:
        s = raw.rstrip()
        if s.strip().startswith("```"):
            flush()
            in_fence = not in_fence
            continue
        if s.startswith("### "):
            flush()
            head(s[4:], 11.5)
        elif s.startswith("## "):
            flush()
            head(s[3:], 12.5)
        elif s.startswith("# "):
            flush()
            head(s[2:], 13)
        elif s.strip().startswith("|"):
            flush()
            cells = [c.strip() for c in
                     s.strip().strip("|").split("|")]
            if set("".join(cells)) <= set("-: "):
                continue
            para("  |  ".join(cells), size=9)
        elif s.strip().startswith(("- ", "* ")):
            flush()
            para("•  " + s.strip()[2:])
        elif s.strip() == "---":
            flush()
        elif s.strip():
            buf.append(s.strip())
        else:
            flush()
    flush()


# ------------------------------------------------------------ title
if os.path.exists(LOGO):
    pdf.image(LOGO, x=(pdf.w - 26) / 2, w=26)
    pdf.ln(2)
pdf.set_font("fam", "B", 18)
pdf.set_text_color(*PURPLE)
pdf.multi_cell(0, 8.5, "THE QUECHUA AND KHIPU AUDIT",
               new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
para("A Scientific Illuminist treatment of Quechua (runa simi) and the Andean khipu — Source 1 of 8 of the South America Traditions Audit Program — three vowels and twenty-eight chairs measured entire, the oral and knot boundary and restricted gate printed with proof", size=11, style="I", align="C", space=3)
para("Authorship attributed exclusively to Johnathan 'Qasparr' "
     "Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)",
     align="C", space=1)
para(DATE_FACE, align="C", space=1)
para("Classification: Enterprise • Educational • Research & "
     "Development\nMethod of Science, Aim of Religion",
     align="C", space=3)
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, "
     "ARR, All Rights Reserved, Without Prejudice. Right of claim "
     "hereby reserved and coined under the authority of the "
     "Living Man.", style="B", align="C", space=1)
para("All Rights Reserved without Prejudice.\nUnder the Authority "
     "of the Living Man, standing in his Reservation.",
     align="C", space=2)
rule()

head("I. THE COMMISSION AND THE FOUR-ELEMENT CONTENT TEST")
para("South America Source 1 seats Quechua and khipu: 36 claims frozen first. Tally VERIFIED 14, PARTED 16, DESCRIBED 3, NOT-SEATED 1, FAILS 2. Three vowels, twenty-eight chairs; modern witness 63,620 chairs vowels 43.0 percent, aspirates 347, ejectives 306, mean word 6.27 chairs; colonial seats Santo Tomas 1560, Holguin 1607, Garcilaso/Markham 1869 hashed whole. Khipu decimal positional layer verified knot by knot; deciphered phonetic writing FAILS; purely accounting parts. Restricted seat NOT-SEATED with gate proof and lift. ABC ORDER BUILT at Mayu, VALUE BUILT at Wawa (difference exactly the 1,606 w chairs), Latin filter BUILT at five units — all Deep-Dived to list genre, composition FAILS. ALPAKA equals 93 on Agrippa-on-Quechua only, constructed tier. TABVLA and Vestigator 10/10 stand inside.")
para("FONT NOTE, printed on the face: tilde/apostrophe chairs and other characters the Familia faces do not carry print as base plus codepoint, marked substitution, never silent. Source documents stand entire in the source folder.", style="I")
para("Inputs: 36 frozen claims; Santo Tomas 1560, Holguin 1607, Garcilaso/Markham 1869 PD; qu-witness CC BY-SA hashed; reference apparatus. Processes: freeze, count, five-verdict courts, Pontifex, ABC four readings, Deep Dive on the catch, TABVLA, Vestigator. Outputs: this instrument; folder entire; forward blobs queued. Tolerances: no claim beyond tier; oral/knot boundary printed; restricted gate never crossed.")

head("II. THE MAGVS AUDIT (FULL SCALE OF INQUIRIES)")
render_md(MAGVS)
head("III. THE CORPUS SEAT")
render_md(CORPUS)
head("IV. PONTIFEX — THE SEAT-WORDS IN EACH TONGUE'S OWN BANK")
render_md(PONT)
head("V. THE ABC NOTATION ANALYSIS (FOUR READINGS, TONGUE WITNESS)")
render_md(ABC)
head("VI. DEEP DIVE — THE LIST-GENRE BUILTS")
render_md(DEEP)
head("VII. TABVLA — THE TABLES OF THE AUDIT")
render_md(TAB)
head("VIII. VESTIGATOR — THE PROOF REPORT")
render_md(VES)

head("IX. TABLE OF AUTHORITIES (CONDENSED)")
for t in [
    "Corpus seats: Santo Tomas Lexicon 1560, Holguin Gramatica 1607, Garcilaso/Markham Royal Commentaries 1869 PD whole and hashed; qu.wikipedia witness 21 articles CC BY-SA; roster failures printed in CORPUS-SEAT.",
    "Wells: Garcilaso Comentarios Reales 1609; Huarochiri Manuscript c.1608; Guaman Poma c.1615; Locke 1923; Ascher and Ascher; Urton 2003; Salomon 2004; Peru 1975/1985; Bolivia 2009; Peru Census 2017.",
    "House law: claim freeze, five verdicts, catch law, gate-proof order 2026-12-14, Layer Law, native-tongue ABC instrument, South America charter.",
]:
    para("•  " + t, space=1.2)

head("X. QUEUED SEATS — THE FORWARD BLOB LEDGER (CLOSING SECTION)")
para("Seated under the Founder's Layer Law (2026-12-08 18:38 "
     "EST): 'For each layer may lead to more blobs.' QUEUED ONLY "
     "— none audited here, none absorbed, none auto-executed. "
     "Full provenance in MAGVS-AUDIT Section VII.",
     style="I")
for q in [
    "QB-SA1-1 restricted seat lift: holder-published open ceremonial/khipu seats (QQ-35)",
    "QB-SA1-2 Ayacucho witness seat beside Cusco witness (QQ-04)",
    "QB-SA1-3 Holguin Vocabulario 1608 PD seat whole (QQ-12)",
    "QB-SA1-4 Huarochiri Quechua text lawful seat (QQ-14)",
    "QB-SA1-5 Khipu Database open data knot-place census (QQ-19/20/24)",
    "QB-SA1-6 five-vowel party corpus seat, e/o court both ways (QQ-02/36)",
    "QB-SA1-7 ALPAKA 93 beside Aymara camelid weighings (QQ-34)",
    "QB-SA1-8 Ollantay PD text seat, verse economy (QQ-18)",
]:
    para("•  " + q, space=1.2)
para("End of ledger — 8 queued blobs. Queued only; no verdict in this instrument touches any of them.")

head("XI. COLOPHON")
para("Generated under the South America charter of 2026-12-14 (founder tap 11:39 EST), Source 1 of 8, from the instruments as seated in this source folder. Composition: Familia faces (family-66 master for the body; Familia Hebrew as fallback); characters neither face carries substituted as base + codepoint, marked in Section I. Exclusive authorship as the title block states. EE-ARR-FR 1.2 binding (Free to Learn, Visible Credit, Billions Clause). ARR/WP. Method of Science. Aim of Religion.")
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, "
     "ARR, All Rights Reserved, Without Prejudice. Right of claim "
     "hereby reserved and coined under the authority of the "
     "Living Man.", style="B", align="C", space=2)
para("93 — Live, Love, and let Love, Live.", style="B", align="C")

os.makedirs(os.path.dirname(OUT_YOUR), exist_ok=True)
pdf.output(OUT_LOCAL)
pdf.output(OUT_YOUR)
print(f"pages={pdf.page_no()} -> {OUT_LOCAL} "
      f"({os.path.getsize(OUT_LOCAL)} bytes)")
print(f"copy -> {OUT_YOUR} ({os.path.getsize(OUT_YOUR)} bytes)")

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
