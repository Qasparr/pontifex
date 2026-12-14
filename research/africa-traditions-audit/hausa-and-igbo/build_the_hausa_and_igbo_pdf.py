#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# BUILD_THE_ANDERSEN_AND_KIERKEGAARD_PDF.PY — Europe Source 8 (FINAL) Teacher's
# Edition MAGVS PDF from seated instruments. MECHANISM mirrors
# Sources 1-5 builders; multi_cell new_x/new_y explicit
# (2026-10-04 gotcha); Familia faces + Hebrew fallback;
# missing glyphs base+[U+XXXX], marked never silent.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 41' Sagittarius, Luna in 23° 47' Aquarius,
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
OUT_LOCAL = os.path.join(HERE, "THE-HAUSA-AND-IGBO-AUDIT-MAGVS.pdf")
OUT_YOUR = os.path.expanduser(
    "~/workspace/your_files/THE-HAUSA-AND-IGBO-AUDIT-MAGVS.pdf")
DATE_FACE = "XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)"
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
DIVE = read_file("ABC-DEEP-DIVE.md")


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
pdf.multi_cell(0, 8.5, "THE HAUSA AND IGBO AUDIT",
               new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
para("A Scientific Illuminist treatment of Hausa Ajami/Boko written stratum beside Igbo oral-proverb and narrative corpus — Source 6 of 8, Africa Traditions Audit — mission-orthography coordinate printed, oral boundary honest", size=11, style="I", align="C", space=3)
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
para("Africa Source 6 pairs Hausa (Ajami/Boko chronicles and poetry stratum) with Igbo (oral proverb and narrative corpus; written seat modern, mission orthographies to Onwu 1961). Thirty-six claims frozen first. Tally VERIFIED 26, PARTED 6, DESCRIBED 0, NOT-SEATED 2, FAILS 2. Corpus hashed entire (22 files): Hausa Boko wiki 6 units, 18,356 words, 80,520 letters; Igbo Onwu wiki 10 units, 6,328 words, 22,980 letters; public-domain collections Schon 1885, Merrick 1905, Rattray 1913, Basden 1921 as witnesses; Tatoeba hau 21,850 sentences against ibo 46, the thinness a coordinate. Ajami native-script machine corpus and open ilu corpus NOT-SEATED with reasoning, proof, falsifier. ABC: Hausa native ORDER-28 and VALUE UNBUILT; Igbo scoped BUILT at Ora Abia (ORDER) and Uche (VALUE), Latin filter scoped BUILT both tongues — catch law fired the Deep Dive inside; promotion FAILS at every seat, survivors formula-accounted. Pontifex: boko = kuka = oji = 51 ordinal, CONSTRUCTED. TABVLA and Vestigator 10/10 stand inside.")
para("FONT NOTE, printed on the face: Familia faces verified against cmap at build; characters neither face carries print as base plus codepoint, marked substitution, never silent. Source documents stand entire in this source folder.", style="I")
para("Inputs: 36 frozen claims; hashed witnesses; DERIVED banks. Processes: five verdicts, Pontifex, ABC both arms both tongues plus filter, Deep Dive, TABVLA, Vestigator. Outputs: this instrument; Team VII register column. Tolerances: no claim beyond tier; oral boundary printed; modern text exhibits only.")
head("II. THE MAGVS AUDIT (FULL SCALE OF INQUIRIES)")
render_md(MAGVS)
head("III. THE CORPUS SEAT")
render_md(CORPUS)
head("IV. PONTIFEX — THE SEAT-WORDS IN EACH TONGUE'S OWN BANK")
render_md(PONT)
head("V. THE ABC NOTATION ANALYSIS (FOUR READINGS, BOTH WORKS)")
render_md(ABC)
head("VI. ABC DEEP DIVE — THE SCOPED BUILT SEATS")
render_md(DIVE)
head("VII. TABVLA — THE TABLES OF THE AUDIT")
render_md(TAB)
head("VIII. VESTIGATOR — THE PROOF REPORT")
render_md(VES)

head("IX. TABLE OF AUTHORITIES (CONDENSED)")
for t in [
    "Corpora hashed in CORPUS-SEAT: ha/ig Wikipedia native seats (CC BY-SA); Tatoeba hau/ibo (CC-BY); Schon Magana Hausa 1885, Merrick Hausa Proverbs 1905, Rattray Hausa Folk-Lore 1913, Basden Among the Ibos 1921 (public domain, archive.org djvu text). Modern literature apparatus only.",
    "Wells: Hausa Ajami and Boko records, Kano Chronicle, Sokoto/Asma'u record, East 1933 competition; Oldendorp 1777, Equiano 1789, Crowther/Jonas 1857, Union Bible, Lepsius, Africa Orthography, Onwu 1961; Hausa and Igbo phonology (tone, length, harmony, glottalised and labial-velar seats).",
    "House law: claim freeze, five verdicts, zero-point, HYBRID and catch law, gate-proof order 2026-12-14, Layer Law, native-tongue ABC instrument, Africa charter, SP-ARR-001 v1.2, EE-ARR-FR 1.2.",
]:
    para("•  " + t, space=1.2)

head("X. QUEUED SEATS — THE FORWARD BLOB LEDGER (CLOSING SECTION)")
para("Seated under the Founder's Layer Law (2026-12-08 18:38 "
     "EST): 'For each layer may lead to more blobs.' QUEUED ONLY "
     "— none audited here, none absorbed, none auto-executed. "
     "Full provenance in the Team VII Learning Register.",
     style="I")
for q in [
    "QB6-1 — Tale/proverb-genre ABC at scale when an open ilu/tatsuniya corpus seats; re-opens Deep Dive promotion falsifier",
    "QB6-2 — Hausa Ajami native-script corpus seat (manuscript digitisation road); Ajami abjad ORDER/VALUE arm entire",
    "QB6-3 — Nana Asma'u corpus in native dress, four tongues weighed",
    "QB6-4 — Kano Chronicle diplomatic seat against Palmer-class translations (apparatus)",
    "QB6-5 — Nsibidi sign-list strike beside Onwu; Nwagu Aneke/Ndebe/Akagu seats",
    "QB6-6 — Igbo dialect-corpus seats (Onitsha/Owerri parting measured in native text)",
]:
    para("•  " + q, space=1.2)
para("End of ledger — 6 queued blobs, Basboell, Groennum, Swedish and Norwegian doors QUEUED beside them. Queued only; no verdict "
     "in this instrument touches any of them.")

head("XI. COLOPHON")
para("Generated under the Africa charter of 2026-12-14 (founder tap 11:18 EST), Source 6 of 8, from the instruments seated in this source folder. EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause; source-available, not open-source. Exclusive authorship as the title block states. ARR/WP. Method of Science. Aim of Religion.")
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
