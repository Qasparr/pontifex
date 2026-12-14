#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# BUILD_THE_YORUBA_IFA_PDF.PY — Africa Source 4 Teacher's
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
OUT_LOCAL = os.path.join(HERE, "THE-YORUBA-IFA-AUDIT-MAGVS.pdf")
OUT_YOUR = os.path.expanduser(
    "~/workspace/your_files/THE-YORUBA-IFA-AUDIT-MAGVS.pdf")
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
pdf.multi_cell(0, 8.5, "THE YORUBA IFA AUDIT",
               new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
para("A Scientific Illuminist treatment of the Odu Ifa oral canon in transcription — Source 4 of 8 of the Africa Traditions Audit Program — 256 Odu as correspondence, the oral boundary printed, the ese seat NOT-SEATED with gate proof", size=11, style="I", align="C", space=3)
para("Authorship attributed exclusively to Johnathan 'Qasparr' "
     "Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)",
     align="C", space=1)
para(DATE_FACE + " — date-face proof in the Vestigator report; no degree guessed", align="C", space=1)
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
para("Africa Source 4 seats the Yoruba Ifa corpus: 36 claims frozen first. Tally VERIFIED 19, PARTED 11, DESCRIBED 4, NOT-SEATED 1, FAILS 1. The 256 architecture verifies entire (16 principal + 240 derived, 2^8); UNESCO around 800 ese per Odu, exact unknown and growing, so the 204,800 total parts at the word fixed. Bascom 1969 and Abimbola 1975-77 apparatus only, exhibits, never wholesale; the ese corpus seat NOT-SEATED with gate proof and falsifier. Yoruba tongue-witness seated hashed entire (14 Wikipedia articles CC BY-SA, 24,740 words, 82,249 letters; 6 roster failures printed) — notation seat, never called ese. Yoruba 25 letters, 7 oral vowels at course 7 with nasal series beside, 3 level tones, ATR harmony parted by dialect. Pontifex DERIVED bank: ESU = ILE-IFE = 48, BABALAWO 60/UNSEATED on its native w. ABC native arms UNBUILT (ORDER 82,249 notes, VALUE 79,771, parting exactly the 2,478 w-letters); Latin filter BUILT at Ede Yoruba only and Deep-Dived entire — finding PARTED, composition FAILS, every survivor occurrence ending in ede the topic word. TABVLA and Vestigator 10/10 stand inside.")
para("FONT NOTE, printed on the face: the Familia body face set "
     "in this PDF carries Latin and Greek entire, verified "
     "against its cmap at build time; the Familia Hebrew face "
     "seats as fallback. Any character neither face carries "
     "prints as base transliteration plus codepoint, "
     "X[U+XXXX] — marked substitution, never a silent tofu "
     "box, never a silent drop. The source documents stand "
     "entire in this source's folder.",
     style="I")
para("Inputs: 36 frozen claims; Bascom/Abimbola/UNESCO apparatus; Yoruba witness hashed entire; house banks Latin ATTESTED, Yoruba DERIVED. Processes: five-verdict weighing, Pontifex, ABC four readings, Deep Dive on the catch, TABVLA, Vestigator. Outputs: this instrument; register Source 4 column. Tolerances: no claim beyond tier; oral boundary printed; ese seat NOT-SEATED with proof.")

head("II. THE MAGVS AUDIT (FULL SCALE OF INQUIRIES)")
render_md(MAGVS)
head("III. THE CORPUS SEAT")
render_md(CORPUS)
head("IV. PONTIFEX — THE SEAT-WORDS IN EACH TONGUE'S OWN BANK")
render_md(PONT)
head("V. THE ABC NOTATION ANALYSIS (FOUR READINGS, TONGUE WITNESS)")
render_md(ABC)
head("VI. DEEP DIVE — THE EDE YORUBA LATIN-FILTER COLLISION")
render_md(DEEP)
head("VII. TABVLA — THE TABLES OF THE AUDIT")
render_md(TAB)
head("VIII. VESTIGATOR — THE PROOF REPORT")
render_md(VES)

head("IX. TABLE OF AUTHORITIES (CONDENSED)")
for t in [
    "Corpus seats: ese Ifa NOT-SEATED with gate proof (Bascom 1969, Abimbola 1975-77 modern apparatus, exhibit-only); Yoruba Wikipedia tongue-witness 14 articles CC BY-SA hashed entire in CORPUS-SEAT, 6 roster failures printed.",
    "Wells: UNESCO Ifa inscription 2005/2008 (256 odu, around 800 ese, exact unknown); Bascom Ifa Divination 1969 and 1978 review; Abimbola Sixteen Great Poems 1975, Exposition 1976, Divination Poetry 1977; Archangeli and Pulleyblank 1989 ATR harmony; Crowther 1843/1852/1884 and CMS 1875 orthography seat; Eglash 1999 Leibniz hypothesis as debated seat.",
    "House law: claim freeze, five verdicts, HYBRID law, ABC catch law, gate-proof order 2026-12-14, Layer Law, native-tongue ABC instrument, Africa charter.",
]:
    para("•  " + t, space=1.2)

head("X. QUEUED SEATS — THE FORWARD BLOB LEDGER (CLOSING SECTION)")
para("Seated under the Founder's Layer Law (2026-12-08 18:38 "
     "EST): 'For each layer may lead to more blobs.' QUEUED ONLY "
     "— none audited here, none absorbed, none auto-executed. "
     "Full provenance in the Team VII Learning Register.",
     style="I")
for q in [
    "QB4-1 — ese Ifa corpus seat under a reached licence in native dress; lifts the YI-32 gate and fires the ABC battery over ese entire",
    "QB4-2 — Bascom/Abimbola verse census as exhibits: selection coordinates against the 256 (never wholesale reproduction)",
    "QB4-3 — Fon Fa and Ewe Afa cognate seats; geomancy direction weighed with Arabic ilm al-raml (YI-35)",
    "QB4-4 — Yoruba dialect harmony seats (Akure, Ife, Ekiti high vowels) at the vowel-course coordinate",
    "QB4-5 — Ajami Yoruba written stratum before the 1843 Latin seat (YI-28)",
    "QB4-6 — diaspora seats: Cuba and Brazil Ifa corpora in their own dress, oral boundary printed",
    "Charter SIV African candidate ground (Akan/Twi, Wolof, Fulfulde Ajami, Somali gabay, Shona, Zulu/Xhosa izibongo, Malagasy, Nubian, Songhai, Timbuktu) — QUEUED by charter, printed, not blobs absorbed here",
]:
    para("•  " + q, space=1.2)
para("End of ledger — 6 queued blobs, charter candidate ground QUEUED beside them. Queued only; no verdict in this instrument touches any of them.")

head("XI. COLOPHON")
para("Generated under the Africa charter of 2026-12-14 (founder tap 11:18 EST), Source 4 of 8, from the instruments as seated in this source folder. Composition: Familia faces (family-66 master for the body; Familia Hebrew as fallback); characters neither face carries substituted as base + codepoint, marked in Section I. Exclusive authorship as the title block states. EE-ARR-FR 1.2 binding (Free to Learn, Visible Credit, Billions Clause). ARR/WP. Method of Science. Aim of Religion.")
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
