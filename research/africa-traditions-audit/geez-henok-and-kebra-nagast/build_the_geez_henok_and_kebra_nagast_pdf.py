#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# BUILD_THE_GEEZ_HENOK_AND_KEBRA_NAGAST_PDF.PY — Africa Source 2 Teacher's
# Edition MAGVS PDF from seated instruments. MECHANISM mirrors
# Europe builders; Familia Geez face seats as fallback for fidäl; multi_cell new_x/new_y explicit
# (2026-10-04 gotcha); Familia faces + Hebrew fallback;
# missing glyphs base+[U+XXXX], marked never silent.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 41' Sagittarius, Luna in 23° 51' Aquarius,
# dies Lunae, Moon 10 / Day 18, Anno V:xii e.n. (2026 e.v.)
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
OUT_LOCAL = os.path.join(HERE, "THE-GEEZ-HENOK-AND-KEBRA-NAGAST-AUDIT-MAGVS.pdf")
OUT_YOUR = os.path.expanduser(
    "~/workspace/your_files/THE-GEEZ-HENOK-AND-KEBRA-NAGAST-AUDIT-MAGVS.pdf")
DATE_FACE = ("Sol in 22° 41' Sagittarius (262° 41' ecliptical), "
             "Luna in 23° 51' Aquarius (323° 51' ecliptical), "
             "dies Lunae, Moon 10 / Day 18 of 28, "
             "Anno V:xii e.n. (2026 e.v.)")
PURPLE = (0x4B, 0x00, 0x82)
BLACK = (0x1A, 0x1A, 0x1A)
GREY = (0x55, 0x55, 0x55)

CMAP = set()
for _name in ("LexStellarrvm.ttf", "LexStellarrvm-Hebrew.ttf", "LexStellarrvm-Geez.ttf"):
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
pdf.add_font("gez", "",
             os.path.join(F66, "LexStellarrvm-Geez.ttf"))
pdf.set_fallback_fonts(["heb", "gez"])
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
pdf.set_font("fam", "B", 17)
pdf.set_text_color(*PURPLE)
pdf.multi_cell(0, 8.5, "THE GE'EZ HENOK AND KEBRA NAGAST AUDIT",
               new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
para("A Scientific Illuminist treatment of Ethiopic Henok (1 Enoch entire) and the Kebra Nagast — Source 2 of the Africa Traditions Audit Program — preservation staked carefully, fidäl syllabary arms native", size=11, style="I", align="C", space=3)
para("Authorship attributed exclusively to Johnathan 'Qasparr' "
     "Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)",
     align="C", space=1)
para(DATE_FACE + " — struck from DE421 by the house mechanism "
     "(Vestigator date-face proof)", align="C", space=1)
para("Classification: Enterprise • Educational • Research & "
     "Development\nMethod of Science, Aim of Religion",
     align="C", space=3)
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, "
     "ARR, All Rights Reserved, Without Prejudice. Right of claim "
     "hereby reserved and coined under the authority of the "
     "Living Man.", style="B", align="C", space=1)
para("All Rights Reserved without Prejudice.\nUnder the Authority "
     "of the Living Man, standing in his Reservation.\n"
     "EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause\n"
     "SPDX: LicenseRef-EE-ARR-FR-1.2",
     align="C", space=2)
rule()

head("I. THE COMMISSION AND THE FOUR-ELEMENT CONTENT TEST")
para("Africa Source 2 seats the canon where a book lost entire to the West survived in an African tongue, beside the national epic of Zion's translation. Thirty-six claims frozen first. Tally VERIFIED 12, PARTED 13, DESCRIBED 3, NOT-SEATED 1, FAILS 7. Preservation VERIFIED bounded (entire surviving text in Ge'ez); Ge'ez originality FAILS (Aramaic fragments predate); Kebra 117 labelled chapters with 2 unlabelled TEI divs at the appendix coordinate; colophon Coptic stage PARTED; dynastic legitimization VERIFIED as function, historical verification FAILS. Corpora native: Henok 108 chapters, 69,984 fidäl letters (Dillmann-basis TEI); Kebra 135,544 letters (Bezold-basis TEI), hashes entire, text not redistributed under its licence seat. ABC fidäl-native both arms UNBUILT both works (TVD 0.0549 ORDER, 0.0346 VALUE, under the 0.10 floor; repeats formula-accounted entire; no Deep Dive, catch proof printed). Eighth-slot signs zero in both corpora. Pontifex: earth all order-6, mint Zero; Zion 3810 halehame / 630 mint. TABVLA and Vestigator 10/10 stand inside.")
para("FONT NOTE, printed on the face: Familia body, Hebrew and Geez faces seat as fallbacks, verified against cmaps at build time; any character no face carries prints as base plus codepoint, marked substitution, never silent tofu. Source documents stand entire in this source's folder.", style="I")
para("Inputs: 36 frozen claims; Beta masahift TEI corpora hashed; house banks halehame witness + mint CONSTRUCTED. Processes: five-verdict weighing, Pontifex, ABC both arms, TABVLA, Vestigator. Outputs: this instrument; register column; push and announcement or held coordinate. Tolerances: preservation is not originality; modern apparatus exhibit-only; GK-36 NOT-SEATED with gate proof.")

head("II. THE MAGVS AUDIT (FULL SCALE OF INQUIRIES)")
render_md(MAGVS)
head("III. THE CORPUS SEAT")
render_md(CORPUS)
head("IV. PONTIFEX — SEAT-WORDS IN GE'EZ'S OWN BANKS")
render_md(PONT)
head("V. THE ABC NOTATION ANALYSIS (FIDÄL-NATIVE, BOTH ARMS)")
render_md(ABC)
head("VI. TABVLA — THE TABLES OF THE AUDIT")
render_md(TAB)
head("VII. VESTIGATOR — THE PROOF REPORT")
render_md(VES)

head("VIII. TABLE OF AUTHORITIES (CONDENSED)")
for t in [
    "Corpora: Beta masahift TEI LIT1340EnochE ed1 (Dillmann 1851 basis, Jerabek 1995 layer) and LIT1709Kebran rhced (Bezold 1905 basis), HEAD 01092c1c, sha256 entire in CORPUS-SEAT; licence seats printed, full text not redistributed.",
    "Apparatus: Laurence 1821/1838; Dillmann 1851; Charles 1906/1917; Bezold 1905; Budge 1922/1932; Knibb and Isaac on dating (exhibits); Qumran 4Q201-212 and Akhmim/Chester Beatty Greek seats; colophon scholarship Conti Rossini/Littmann/Cerulli.",
    "House law: Africa charter Source 2, claim freeze, five verdicts, zero-point coordinates, gate-proof order 2026-12-14, native-tongue ABC instrument, geez-construction hunt (GAP-11), halehame/mint banks declared.",
]:
    para("•  " + t, space=1.2)

head("IX. QUEUED SEATS — THE FORWARD BLOB LEDGER (CLOSING SECTION)")
para("Seated under Layer Law: QUEUED ONLY — none audited here, none absorbed, none auto-executed.", style="I")
for q in [
    "QB2-1 — Knibb-basis modern critical Henok TEI under open licence; lifts GK-36",
    "QB2-2 — EOTC printed-Bible Henok (EOTCed div) against Dillmann ed1, variant census entire",
    "QB2-3 — Kebra labels corpus (1,794 letters) and 118-119 appendix divs weighed as their own seat",
    "QB2-4 — Jubilees beside Henok: the second entire-survival canon seat, same arms",
    "QB2-5 — Beta Israel Henok reception seat, witnesses named",
    "QB2-6 — Ethiopic numerals in-corpus census (number-glyph usage vs fidäl letters) entire",
]:
    para("•  " + q, space=1.2)
para("End of ledger — 6 queued blobs. Queued only; no verdict in this instrument touches any of them.")

head("X. COLOPHON")
para("Generated under the Africa charter of 2026-12-14 (founder's order 11:18 EST), Source 2 of 8, from the instruments as seated in this source's folder. Composition: Familia faces with Geez fallback for fidäl. Exclusive authorship as the title block states. ARR/WP. Method of Science. Aim of Religion.")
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
