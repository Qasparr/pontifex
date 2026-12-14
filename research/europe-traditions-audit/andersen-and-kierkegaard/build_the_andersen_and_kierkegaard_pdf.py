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
OUT_LOCAL = os.path.join(HERE, "THE-ANDERSEN-AND-KIERKEGAARD-AUDIT-MAGVS.pdf")
OUT_YOUR = os.path.expanduser(
    "~/workspace/your_files/THE-ANDERSEN-AND-KIERKEGAARD-AUDIT-MAGVS.pdf")
DATE_FACE = ("Sol in 22° 41' Sagittarius (262° 41' ecliptical), "
             "Luna in 23° 47' Aquarius (323° 47' ecliptical), "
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
pdf.multi_cell(0, 8.5, "THE ANDERSEN AND KIERKEGAARD AUDIT",
               new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
para("A Scientific Illuminist treatment of Andersen's Eventyr and Kierkegaard's Enten-Eller — Source 8, the final source, of the Europe Traditions Audit Program — the parted tongue's two world corpora, Basboell and Groennum doors QUEUED and printed", size=11, style="I", align="C", space=3)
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
para("Europe Source 8 opens L26 Andersen — Eventyr and L26 Kierkegaard — Enten-Eller and closes the program 8 of 8; Basboell (L26), Groennum list (L20), and Swedish/Norwegian doors stay QUEUED, printed. Thirty-six claims frozen first. Tally VERIFIED 19, PARTED 14, DESCRIBED 1, NOT-SEATED 1, FAILS 1. Eight-source totals recomputed: 288 claims, VERIFIED 133, PARTED 103, DESCRIBED 15, NOT-SEATED 9, FAILS 28. Andersen 17 tales seated in period dress (54,900 words; remainder 139 queued entire; Lille Claus seat the named hole); Enten-Eller both Deele entire in the Reitzel 1878 witness (288,163 words; ELLER counted 999, ANGEST 0). Orthography measured: aa-ring glyph 0 both corpora, aa digraphs 18,391. Course 26 parts 25/26/27 at the central seats; the Europe superlative FAILS as stated. Pontifex Danish DERIVED bank: AELLING=HAVFRUE=81, ANGEST=HJERTE=66, WILHELM unseated in Agrippa. ABC four readings UNBUILT both works (max TVD 0.0862 filter, 0.0769 ORDER, 0.0422 VALUE; 210 survivors accounted, modal 183, no Deep Dive with proof); ordinal identical to ORDER measured. TABVLA and Vestigator 10/10 stand inside.")
para("FONT NOTE, printed on the face: the Familia body face set "
     "in this PDF carries Latin and Greek entire, verified "
     "against its cmap at build time; the Familia Hebrew face "
     "seats as fallback. Any character neither face carries "
     "prints as base transliteration plus codepoint, "
     "X[U+XXXX] — marked substitution, never a silent tofu "
     "box, never a silent drop. The source documents stand "
     "entire in this source's folder.",
     style="I")
para("Inputs: 36 frozen claims; Andersen subset and Enten-Eller witness hashed entire; course 26 parting; house banks Latin ATTESTED, Danish DERIVED. Processes: five-verdict weighing, Pontifex, ABC four readings both works, TABVLA, Vestigator. Outputs: this instrument; program-closing column in the register. Tolerances: no claim beyond tier; witness seats printed; Basboell, Groennum, Swedish/Norwegian QUEUED.")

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
    "Corpora: Andersen Eventyr subset (17 tales, Wikisource DA period-dress seats hashed in CORPUS-SEAT; remainder 139 queued); Kierkegaard Enten-Eller both Deele entire, Reitzel Kjobenhavn 1878 fourth edition witness hashed entire. SKS and DSL modern editions apparatus named, exhibit-only; SKS licence seat NOT-SEATED with gate proof.",
    "Wells: first-booklet record 1835 and HCA numbering; Mit Livs Eventyr 1855; Enten-Eller title/Forord and Diapsalmata in the seated witness; 1843 cluster record; Brandes reception; vowel-circles course 26 (Basboell 25, chart 26, Groennum 27, stod, morphophonemes 21).",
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
    "QB8-1 — Andersen remainder entire (139 tales of the 156, incl. the Lille Claus seat) through the same ABC battery",
    "QB8-2 — Enten-Eller 1843 first-edition diplomatic seat against the 1878 witness",
    "QB8-3 — SKS text-layer seat under a reached licence; lifts the AK-28 gate",
    "QB8-4 — Frygt og Baeven and Gjentagelsen 1843 corpora (the cluster entire)",
    "QB8-5 — Af en endnu Levendes Papirer 1838 corpus (the corpora's first meeting)",
    "QB8-6 — Taellelyset seat and the 156/157 inclusion census entire",
    "Basboell Phonology of Danish door (L26), Groennum list door (L20), Swedish (L17/L18) and Norwegian (L19) doors — QUEUED by charter, printed, not blobs absorbed here",
]:
    para("•  " + q, space=1.2)
para("End of ledger — 6 queued blobs, Basboell, Groennum, Swedish and Norwegian doors QUEUED beside them. Queued only; no verdict "
     "in this instrument touches any of them.")

head("X. COLOPHON")
para("Generated under the Europe charter of 2026-12-14 (founder's "
     "tap 09:55 EST), Source 8 of 8 — the program closes, from the instruments as "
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
