#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# BUILD_THE_LUTHER_BIBLE_AND_FAUST_PDF.PY — Europe Source 7 Teacher's
# Edition MAGVS PDF from seated instruments. MECHANISM mirrors
# Sources 1-5 builders; multi_cell new_x/new_y explicit
# (2026-10-04 gotcha); Familia faces + Hebrew fallback;
# missing glyphs base+[U+XXXX], marked never silent.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 40' Sagittarius, Luna in 23° 41' Aquarius,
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
OUT_LOCAL = os.path.join(HERE, "THE-LUTHER-BIBLE-AND-FAUST-AUDIT-MAGVS.pdf")
OUT_YOUR = os.path.expanduser(
    "~/workspace/your_files/THE-LUTHER-BIBLE-AND-FAUST-AUDIT-MAGVS.pdf")
DATE_FACE = ("Sol in 22° 40' Sagittarius (262° 40' ecliptical), "
             "Luna in 23° 41' Aquarius (323° 41' ecliptical), "
             "dies Lunae, Moon 10 / Day 18 of 28, "
             "Anno V:xii e.n. (2026 e.v.)")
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
pdf.multi_cell(0, 8.5, "THE LUTHER BIBLE AND FAUST AUDIT",
               new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
para("A Scientific Illuminist treatment of the Luther Bible of 1545 in its seated witness and Goethe's Faust in first-edition dress — Source 7 of the Europe Traditions Audit Program — the 14-course's tongue at its two founding books, Grimm and Nibelungenlied doors QUEUED and printed", size=11, style="I", align="C", space=3)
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
     "of the Living Man, standing in his Reservation.",
     align="C", space=2)
rule()

head("I. THE COMMISSION AND THE FOUR-ELEMENT CONTENT TEST")
para("Europe Source 7 opens L14 The Luther Bible (1545) and L14 Goethe — Faust; the L14 Grimm Woerterbuch and L15 Nibelungenlied doors stay QUEUED, printed. Thirty-six claims frozen first. Tally VERIFIED 15, PARTED 16, DESCRIBED 1, NOT-SEATED 1, FAILS 3. Faust seated diplomatic entire from Deutsches Textarchiv first editions (1808/1832, 73,409 spoken words); the Luther witness seated honestly in modernized dress (66 books, 31,168 verses, 697,863 words; core Psalms+NT 207,459 words, remainder queued entire), the clean diplomatic 1545 NOT-SEATED as corpus with gate proof and queued, Septembertestament 1522 and 1545 OCR witnesses hashed beside it. The straw phrase counted once in 1522 and dropped after 1534; allein durch den Glauben once entire; Verweile doch once per part; Mehr Licht DESCRIBED. Pontifex in the German DERIVED bank: BIBEL 30, GLAUBEN=GOTT 62, LICHT 52 both books, W unseated in Agrippa. ABC four readings UNBUILT both works (max TVD 0.0554, one filter key over German frequency, 260 survivors formula-accounted, residue none, no Deep Dive with proof); ordinal witness identical to ORDER, measured. TABVLA and Vestigator 10/10 stand inside.")
para("FONT NOTE, printed on the face: the Familia body face set "
     "in this PDF carries Latin and Greek entire, verified "
     "against its cmap at build time; the Familia Hebrew face "
     "seats as fallback. Any character neither face carries "
     "prints as base transliteration plus codepoint, "
     "X[U+XXXX] — marked substitution, never a silent tofu "
     "box, never a silent drop. The source documents stand "
     "entire in this source's folder.",
     style="I")
para("Inputs: 36 frozen claims; Faust DTA first editions hashed, Luther 1545-witness hashed with parting printed, Septembertestament and OCR witnesses; house banks Latin ATTESTED, German DERIVED. Processes: five-verdict weighing, Pontifex, ABC four readings both works, TABVLA, Vestigator. Outputs: this instrument. Tolerances: no claim beyond tier; witness seats printed; Grimm and Nibelungenlied QUEUED.")

head("II. THE MAGVS AUDIT (FULL SCALE OF INQUIRIES)")
render_md(MAGVS)
head("III. THE CORPUS SEAT")
render_md(CORPUS)
head("IV. PONTIFEX — THE SEAT-WORDS IN EACH TONGUE'S OWN BANK")
render_md(PONT)
head("V. THE ABC NOTATION ANALYSIS (FOUR READINGS, BOTH WORKS)")
render_md(ABC)
head("VI. TABVLA — THE TABLES OF THE AUDIT")
render_md(TAB)
head("VII. VESTIGATOR — THE PROOF REPORT")
render_md(VES)

head("VIII. TABLE OF AUTHORITIES (CONDENSED)")
for t in [
    "Corpora: Goethe, Faust Part I (Cotta, Tuebingen 1808) and Part II (Cotta, Stuttgart 1832), Deutsches Textarchiv TEI hashed in CORPUS-SEAT; Luther Bible 1545-witness in modernized dress (sermon-online ASCII tradition, Wilhelm 2005) hashed with parting printed; Septembertestament 1522 DTA TEI and archive.org 1545 Wittenberg OCR witnesses hashed. Weimarer Ausgabe and Volz/Biblia Germanica apparatus named, modern editions exhibit-only.",
    "Wells: Luther, Sendbrief vom Dolmetschen (1530) and 1522 prefaces in the seated Septembertestament; Schaff, History of the Christian Church VII on editions and revisions; Emser 1527 and Dietenberger 1534 seats; Spies Faustbuch 1587 and English Faust Book 1592 relay; Eckermann Conversations and the sealed-manuscript record; Mueller and Vogel deathbed accounts.",
    "House law: claim freeze, five verdicts, absolute/bounded law, HYBRID law, gate-proof order 2026-12-14, Layer Law, native-tongue ABC instrument, Europe charter.",
]:
    para("•  " + t, space=1.2)

head("IX. QUEUED SEATS — THE FORWARD BLOB LEDGER (CLOSING SECTION)")
para("Seated under the Founder's Layer Law (2026-12-08 18:38 "
     "EST): 'For each layer may lead to more blobs.' QUEUED ONLY "
     "— none audited here, none absorbed, none auto-executed. "
     "Full provenance in the Team VI Learning Register.",
     style="I")
for q in [
    "QB7-1 — Luther remainder battery entire (38 Old Testament books, 490,404 words) through the same ABC battery",
    "QB7-2 — Diplomatic 1545 transcription seat (stated-edition clean text) against the modernized witness; lifts the corpus gate",
    "QB7-3 — The 1545 Apocrypha corpus (between the Testaments, LF-04) absent from the seated 66-book shelf",
    "QB7-4 — Urfaust manuscript seat (1886 copy) against Fragment 1790 and Part I 1808",
    "QB7-5 — Faustbuch 1587 and Marlowe Doctor Faustus relay corpora (LF-25)",
    "QB7-6 — Sendbrief vom Dolmetschen 1530 corpus (LF-07/08/18 principle seat entire)",
    "Grimm Deutsches Woerterbuch door (L14) and Nibelungenlied door (L15) — QUEUED by charter, printed, not blobs absorbed here",
]:
    para("•  " + q, space=1.2)
para("End of ledger — 6 queued blobs, Grimm and Nibelungenlied doors QUEUED beside them. Queued only; no verdict "
     "in this instrument touches any of them.")

head("X. COLOPHON")
para("Generated under the Europe charter of 2026-12-14 (founder's "
     "tap 09:55 EST), Source 7 of 8, from the instruments as "
     "seated in this source's folder. Composition: Familia faces "
     "(family-66 master for the body; Familia Hebrew as "
     "fallback); characters neither face carries substituted "
     "as base + codepoint, marked in Section I. Exclusive "
     "authorship as the title block states. ARR/WP. Method of "
     "Science. Aim of Religion.")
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
