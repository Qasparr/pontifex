#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# BUILD_THE_TIFINAGH_AND_AMAZIGH_PDF.PY — Africa Source 3 Teacher's
# Edition MAGVS PDF from seated instruments. MECHANISM mirrors
# the Europe builders; multi_cell new_x/new_y explicit
# (2026-10-04 gotcha); Familia faces + Hebrew + Noto Tifinagh
# fallbacks; missing glyphs base+[U+XXXX], marked never silent.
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
OUT_LOCAL = os.path.join(HERE, "THE-TIFINAGH-AND-AMAZIGH-AUDIT-MAGVS.pdf")
OUT_YOUR = os.path.expanduser(
    "~/workspace/your_files/THE-TIFINAGH-AND-AMAZIGH-AUDIT-MAGVS.pdf")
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
_f = TTFont("/usr/share/fonts/truetype/noto/"
            "NotoSansTifinagh-Regular.ttf")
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
pdf.add_font("tif", "",
             "/usr/share/fonts/truetype/noto/"
             "NotoSansTifinagh-Regular.ttf")
pdf.set_fallback_fonts(["heb", "tif"])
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
# MECHANISM: logo, title block, Flagpole front, SP-ARR-001 v1.2
# invocation, four-element test, instruments entire, authorities,
# forward blobs, colophon, Flagpole back, closing 93.
# DOCTRINE: Teacher's Edition format entire; EE-ARR-FR 1.2 binds.
if os.path.exists(LOGO):
    pdf.image(LOGO, x=(pdf.w - 26) / 2, w=26)
    pdf.ln(2)
pdf.set_font("fam", "B", 18)
pdf.set_text_color(*PURPLE)
pdf.multi_cell(0, 8.5, "THE TIFINAGH AND AMAZIGH AUDIT",
               new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
para("A Scientific Illuminist treatment of Libyco-Berber inscriptions to modern Tifinagh — Source 3 of the Africa Traditions Audit Program — the continuity claim weighed at its coordinates, the evidence boundary printed at size", size=11, style="I", align="C", space=3)
para("Authorship attributed exclusively to Johnathan 'Qasparr' "
     "Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)",
     align="C", space=1)
para(DATE_FACE, align="C", space=1)
para("Classification: Enterprise • Educational • "
     "Research & Development\nMethod of Science, Aim of Religion",
     align="C", space=3)
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, "
     "ARR, All Rights Reserved, Without Prejudice. Right of claim "
     "hereby reserved and coined under the authority of the "
     "Living Man.", style="B", align="C", space=1)
para("All Rights Reserved without Prejudice.\nUnder the Authority "
     "of the Living Man, standing in his Reservation.",
     align="C", space=2)
para("EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions "
     "Clause (source-available, not open-source).", align="C",
     space=2)
rule()

head("I. THE COMMISSION AND THE FOUR-ELEMENT CONTENT TEST")
para("Africa Source 3 seats North Africa's indigenous script: Libyco-Berber inscriptions to modern Tifinagh, the continuity claim between ancient stratum and standardized revival as the claim-seat. Thirty-six claims frozen first. Tally VERIFIED 19, PARTED 11, DESCRIBED 1, NOT-SEATED 0, FAILS 5. The zero point parts at three coordinates: geography (Saharan survival entire, northern road broken and revived), vowels (sign-shapes descend, vowel chairs added 1970s; schwa written 66 in 278,180 letters), direction (variable to fixed left-to-right). Modern corpus seated and hashed: Standard Moroccan Tamazight Wikipedia, 500 articles, 278,180 Tifinagh letters, sha256 be87922b. Ancient-arm battery NOT-SEATED with reasoning, proof, and falsifier. Pontifex: amaziɣ weighs 93 in the IRCAM-order bank, CONSTRUCTED tier printed. ABC both arms UNBUILT (ORDER modal A 19.10 percent, no key; VALUE key holds over tongue frequency, conjunction refuses; survivors accounted FORMULA entire, no Deep Dive with proof). TABVLA and Vestigator 10/10 stand inside.")
para("FONT NOTE, printed on the face: the Familia body face carries Latin and Greek entire, verified against its cmap at build time; Familia Hebrew and Noto Sans Tifinagh seat as fallbacks, so the tongue's own letters print as themselves. Any character no face carries prints as base transliteration plus codepoint, X[U+XXXX] — marked substitution, never a silent tofu box, never a silent drop. The source documents stand entire in this source's folder.",
     style="I")
para("Inputs: 36 frozen claims; zgh corpus hashed entire; epigraphic and standard record as apparatus; house banks Latin ATTESTED, Tifinagh-order DERIVED. Processes: five-verdict weighing, Pontifex, ABC both arms plus witnesses, TABVLA, Vestigator. Outputs: this instrument; register column; forward blobs queued. Tolerances: no claim beyond tier; continuity parted at coordinates; no transliteration seated as glyph corpus.")

head("II. THE MAGVS AUDIT (FULL SCALE OF INQUIRIES)")
render_md(MAGVS)
head("III. THE CORPUS SEAT")
render_md(CORPUS)
head("IV. PONTIFEX — THE SEAT-WORDS IN EACH TONGUE'S OWN BANK")
render_md(PONT)
head("V. THE ABC NOTATION ANALYSIS (BOTH ARMS, WITNESSES BESIDE)")
render_md(ABC)
head("VI. TABVLA — THE TABLES OF THE AUDIT")
render_md(TAB)
head("VII. VESTIGATOR — THE PROOF REPORT")
render_md(VES)

head("VIII. TABLE OF AUTHORITIES (CONDENSED)")
for t in [
    "Corpus: Standard Moroccan Tamazight Wikipedia (zgh, CC BY-SA), 500 articles seated by recorded random-generator tokens, hashed entire (sha256 be87922bfc39a0b68ac474696e1c28e821256d336ae4a431ab96b8acde3b7386); census 12,315 articles. Ancient inscription corpus NOT-SEATED with gate proof; Chabot RIL and successors apparatus, exhibit-only.",
    "Wells: Dougga bilinguals RIL 1/2 (KAI 100/101), de Saulcy 1843, Ghaki bilingual tally; Chaker on etymology; Prasse and Sadiqi on women's transmission; IRCAM standard record 2003; Morocco 2011 constitution, Organic Law 26-16 (2019); Algeria 2016 revision; Unicode 4.1 Tifinagh block; Central Atlas phonology.",
    "House law: claim freeze, five verdicts, zero-point coordinates, gate-proof order 2026-12-14, Layer Law, native-tongue ABC instrument, Africa charter, SP-ARR-001 v1.2, EE-ARR-FR 1.2.",
]:
    para("•  " + t, space=1.2)

head("IX. QUEUED SEATS — THE FORWARD BLOB LEDGER (CLOSING SECTION)")
para("Seated under the Founder's Layer Law (2026-12-08 18:38 "
     "EST): 'For each layer may lead to more blobs.' QUEUED ONLY "
     "— none audited here, none absorbed, none auto-executed. "
     "Full provenance in the Team VII Learning Register.",
     style="I")
for q in [
    "QB3-1 — Ancient-arm battery entire when an open Libyco-Berber glyph corpus or licensed RIL text layer is reached (lifts the CORPUS-SEAT gate by its own terms)",
    "QB3-2 — Tuareg traditional corpus seat (Tamasheq in traditional dress) against the IRCAM standard, both arms",
    "QB3-3 — Kabyle Latin-dress corpus (kab Wikipedia) as the competing-orthography witness, same battery",
    "QB3-4 — Genre-split zgh battery (non-stub articles only) at the phrase court",
    "QB3-5 — Western Libyco-Berber decipherment frontier watch: values as they seat, claims re-weighed at the coordinate",
    "QB3-6 — Guanche and Canary inscription seat entire (colonization dating coordinates)",
]:
    para("•  " + q, space=1.2)
para("End of ledger — 6 queued blobs. Queued only; no verdict "
     "in this instrument touches any of them.")

head("X. COLOPHON")
para("Generated under the Africa charter of 2026-12-14 (founder's "
     "tap 11:18 EST), Source 3 of 8, from the instruments as "
     "seated in this source's folder. Composition: Familia faces "
     "(family-66 master for the body; Familia Hebrew and Noto "
     "Sans Tifinagh as fallbacks); characters no face carries "
     "substituted as base + codepoint, marked in Section I. "
     "Exclusive authorship as the title block states. ARR/WP. "
     "Method of Science. Aim of Religion.")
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
