#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# BUILD_THE_TLINGIT_HAIDA_MIKMAQ_PDF.PY — North America Source 8 Teacher's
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
OUT_LOCAL = os.path.join(HERE, "THE-TLINGIT-HAIDA-AND-MIKMAQ-AUDIT-MAGVS.pdf")
OUT_YOUR = os.path.expanduser(
    "~/workspace/your_files/THE-TLINGIT-HAIDA-AND-MIKMAQ-AUDIT-MAGVS.pdf")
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
pdf.multi_cell(0, 8.5, "THE TLINGIT, HAIDA AND MI'KMAQ AUDIT",
               new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
para("A Scientific Illuminist treatment of Tlingit, Haida and Mi'kmaq hieroglyphs — Source 8 of 8 of the North America Traditions Audit Program — consonant-complexity maximum against a pictographic-script honesty court, 47 counted to 42+5, the gate printed with proof", size=11, style="I", align="C", space=3)
para("Authorship attributed exclusively to Johnathan 'Qasparr' "
     "Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)",
     align="C", space=1)
para(DATE_FACE, align="C", space=1)
para("Classification: Enterprise \u2022 Educational \u2022 Research & "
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
para("North America Source 8 seats Tlingit, Haida and Mi'kmaq hieroglyphs: 36 claims frozen first. Tally VERIFIED 13, PARTED 16, DESCRIBED 3, NOT-SEATED 1, FAILS 3. Tlingit 47 consonants counted 42 core + 5 marginal, four vowels doubled by length, fourteen ejectives with the sh' gap; Haida generally isolate with Enrico dissent, 32 Northern consonant chairs, pharyngeals north; Mi'kmaq six vowels, thirteen consonants, glyph counts 2,700 against 5,700 parted, Le Clercq 1691 characters he formed in the PD text counted entire, pre-contact full writing PARTED at the evidence coordinate, Egyptian origin FAILS. Crest property described from published record only; restricted seat NOT-SEATED with gate proof and lift. ABC native arms UNBUILT in three tongues, Latin-filter BUILT at Mi'kmaq Article 18 alone, Deep-Dived — composition FAILS. The 93 seat is empty in three tongues: SIPEKNE'KATIK 94, HLGAA GILDA 94, XUUYA 92 bridge. TABVLA and Vestigator 10/10 stand inside.")
para("FONT NOTE, printed on the face: underlined uvulars, schwa and glottal chairs and other characters the Familia faces do not carry print as base plus codepoint, marked substitution, never silent. Source documents stand entire in the source folder.", style="I")
para("Inputs: 36 frozen claims; Le Clercq PD text hashed; lemma wordlists CC BY-SA; UDHR Mi'kmaq witness counted; inventory apparatus. Processes: freeze, count, five-verdict courts, Pontifex, ABC nine readings, Deep Dive on the catch, TABVLA, Vestigator. Outputs: this instrument; folder entire; forward blobs queued. Tolerances: no claim beyond tier; oral/script boundaries printed; restricted gate never crossed.")

head("II. THE MAGVS AUDIT (FULL SCALE OF INQUIRIES)")
render_md(MAGVS)
head("III. THE CORPUS SEAT")
render_md(CORPUS)
head("IV. PONTIFEX \u2014 THE SEAT-WORDS IN EACH TONGUE'S OWN BANK")
render_md(PONT)
head("V. THE ABC NOTATION ANALYSIS (NINE READINGS, THREE TONGUES)")
render_md(ABC)
head("VI. DEEP DIVE \u2014 THE LATIN-FILTER COLLISION")
render_md(DEEP)
head("VII. TABVLA \u2014 THE TABLES OF THE AUDIT")
render_md(TAB)
head("VIII. VESTIGATOR \u2014 THE PROOF REPORT")
render_md(VES)

head("IX. TABLE OF AUTHORITIES (CONDENSED)")
for t_ in [
    "Corpus seats: Le Clercq Nouvelle relation de la Gaspesie (Paris 1691) in Ganong/Champlain Society 1910 PD text, hashed; en.wiktionary lemma wordlists CC BY-SA (Tlingit 613, Haida 199, Mi'kmaq 210); UDHR Mi'kmaq witness 21 units counted; roster failures printed in CORPUS-SEAT.",
    "Wells: UNESCO Atlas of the World's Languages in Danger; Statistics Canada Census 2016; Lachler Dictionary of Alaskan Haida 2010; Schmidt and Marshall 1995; Goddard and Fitzhugh 1978; Enrico 2004; Crippen 2019; Dauenhauer and Dauenhauer Tlingit Oratory; Miawpukek prayer-book seat.",
    "House law: claim freeze, five verdicts, catch law, gate-proof order 2026-12-14, Layer Law, native-tongue ABC instrument, North America charter.",
]:
    para("\u2022  " + t_, space=1.2)

head("X. QUEUED SEATS \u2014 THE FORWARD BLOB LEDGER (CLOSING SECTION)")
para("Seated under the Founder's Layer Law (2026-12-08 18:38 "
     "EST): 'For each layer may lead to more blobs.' QUEUED ONLY "
     "\u2014 none audited here, none absorbed, none auto-executed. "
     "Full provenance in MAGVS-AUDIT Section VII.",
     style="I")
for q in [
    "QB-NA8-1 Tlingit/Haida prose corpus seat, ABC re-run (THM-33)",
    "QB-NA8-2 glyph catalogue court, type counts reconciled (THM-26)",
    "QB-NA8-3 pre-contact depth court, published seats only (THM-28/32)",
    "QB-NA8-4 speaker-measure court, three tongues (THM-08/19/31)",
    "QB-NA8-5 Skidegate vs Northern Haida inventory pair (THM-15/18)",
    "QB-NA8-6 wider seat-word 93 sweep (THM-34)",
    "QB-NA8-7 restricted seat lift, holder-published open seats (THM-35)",
]:
    para("\u2022  " + q, space=1.2)
para("End of ledger \u2014 7 queued blobs. Queued only; no verdict in this instrument touches any of them.")

head("XI. COLOPHON")
para("Generated under the North America charter of 2026-12-14 (founder order 11:50 EST, Open the doors), Source 8 of 8, from the instruments as seated in this source folder. Composition: Familia faces (family-66 master for the body; Familia Hebrew as fallback); characters neither face carries substituted as base + codepoint, marked in Section I. Exclusive authorship as the title block states. EE-ARR-FR 1.2 binding (Free to Learn, Visible Credit, Billions Clause). ARR/WP. Method of Science. Aim of Religion.")
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, "
     "ARR, All Rights Reserved, Without Prejudice. Right of claim "
     "hereby reserved and coined under the authority of the "
     "Living Man.", style="B", align="C", space=1)
para("All Rights Reserved without Prejudice.\nUnder the Authority "
     "of the Living Man, standing in his Reservation.",
     align="C", space=2)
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
