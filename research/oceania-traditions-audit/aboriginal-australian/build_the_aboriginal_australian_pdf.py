#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# BUILD_THE_ABORIGINAL_AUSTRALIAN_PDF.PY — Oceania Source 6 Teacher's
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
OUT_LOCAL = os.path.join(HERE, "THE-ABORIGINAL-AUSTRALIAN-AUDIT-MAGVS.pdf")
OUT_YOUR = os.path.expanduser(
    "~/workspace/your_files/THE-ABORIGINAL-AUSTRALIAN-AUDIT-MAGVS.pdf")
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
CLAIMS = read_file("CLAIMS-FROZEN.md")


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
pdf.multi_cell(0, 8.5, "THE ABORIGINAL AUSTRALIAN AUDIT",
               new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
para("A Scientific Illuminist treatment of Aboriginal Australian traditions — Source 6 of 8 of the Oceania Traditions Audit Program — published record only, restricted material never crossed, the sacred seat NOT-SEATED with gate proof", size=11, style="I", align="C", space=3)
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
     align="C", space=1)
para("EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause\n"
     "SPDX: LicenseRef-EE-ARR-FR-1.2", align="C", space=2)
rule()

head("I. THE COMMISSION AND THE FOUR-ELEMENT CONTENT TEST")
para("Oceania Source 6 seats Aboriginal Australian traditions: 36 claims frozen first. Tally VERIFIED 17, PARTED 10, DESCRIBED 5, NOT-SEATED 1, FAILS 3. About 250 languages is the floor of a 250-363 counting seat; Pama-Nyungan covers seven-eighths of the continent; three vowels against a coronal forest, fricatives almost entirely absent, voicing not contrastive — Grey heard the confounding in 1840. Dreaming/Tjukurrpa and songlines described as published, never performed; Chatwin populariser, not ethnographer; the past imaginary Dreamtime FAILS. Rock art firm at 17,300 years in situ, estimates to 40,000 parted; occupation 50,000 accepted, 65,000 claimed and challenged. Kinship gears recompute entire: 2 moieties, 4 sections, 8 subsections, 16 skin names. Grey 1841 headwords seated hashed entire as tongue-witness (1,699 forms, 11,495 letters) — notation seat, never called a sacred corpus; the sacred seat NOT-SEATED with gate proof, public domain never treated as custodial permission. Pontifex DERIVED banks: 93 measured absent, 0 of 72. ABC all four readings UNBUILT (ORDER 11,495 notes, VALUE 11,205, parting exactly the 290 w-letters); no catch, no Deep Dive owed. TABVLA and Vestigator 10/10 stand inside. No push, no announce in this strike, by order.")
para("FONT NOTE, printed on the face: the Familia body face set "
     "in this PDF carries Latin and Greek entire, verified "
     "against its cmap at build time; the Familia Hebrew face "
     "seats as fallback. Any character neither face carries "
     "prints as base transliteration plus codepoint, "
     "X[U+XXXX] — marked substitution, never a silent tofu "
     "box, never a silent drop. The source documents stand "
     "entire in this source's folder.",
     style="I")
para("Inputs: 36 frozen claims; PD/open apparatus entire (Grey, Spencer and Gillen, Howitt, AIATSIS); Grey witness hashed entire; house banks Latin ATTESTED, Grey/Agrippa-on-Grey DERIVED. Processes: gate or seat, five-verdict weighing, Pontifex, ABC four readings, TABVLA, Vestigator. Outputs: this instrument; forward blobs QB6-1..4 queued. Tolerances: no claim beyond tier; restricted gate never crossed; sacred seat NOT-SEATED with proof.")

head("II. THE CLAIMS FROZEN")
render_md(CLAIMS)
head("III. THE MAGVS AUDIT (FULL SCALE OF INQUIRIES)")
render_md(MAGVS)
head("IV. THE CORPUS SEAT")
render_md(CORPUS)
head("V. PONTIFEX — PUBLISHED TERMS IN DERIVED BANKS")
render_md(PONT)
head("VI. THE ABC NOTATION ANALYSIS (FOUR READINGS, TONGUE WITNESS)")
render_md(ABC)
head("VII. TABVLA — THE TABLES OF THE AUDIT")
render_md(TAB)
head("VIII. VESTIGATOR — THE PROOF REPORT")
render_md(VES)

head("IX. TABLE OF AUTHORITIES (CONDENSED)")
for t in [
    "Corpus seats: sacred/restricted corpus NOT-SEATED with gate proof (no custodial permission; PD books carry restricted contents, apparatus only); Grey 1841 Vocabulary headwords 1,699 forms hashed entire in CORPUS-SEAT as tongue-witness.",
    "Wells: AIATSIS Code of Ethics 2020 and Guidelines 2012; Grey Vocabulary 1839/1840-41 and Journals 1841 (PD); Spencer and Gillen 1899 and Howitt 1904 (PD apparatus); Mathews and Berndt open summaries; National Museum/AIATSIS Songlines exhibition record; Parks Australia Tjukurpa fact sheet; Clarkson et al. Nature 2017 and 2020 challenge; Finch et al. 2021 Kimberley dating; Butterworth et al. PNAS 2008; Nash Warlpiri orthography record; Chatwin 1987 as populariser seat.",
    "House law: claim freeze, five verdicts, HYBRID law, gate-proof order 2026-12-14, Layer Law, native-tongue ABC instrument, Oceania charter.",
]:
    para("•  " + t, space=1.2)

head("X. QUEUED SEATS — THE FORWARD BLOB LEDGER (CLOSING SECTION)")
para("Seated under the Founder's Layer Law (2026-12-08 18:38 "
     "EST): 'For each layer may lead to more blobs.' QUEUED ONLY "
     "— none audited here, none absorbed, none auto-executed. "
     "Queued under Layer Law; none absorbed here.",
     style="I")
for q in [
    "QB6-1 — custodial corpus seat under a community's own published, permissioned, licensed release; lifts the AA-35 gate for exactly that material, under its owners' terms",
    "QB6-2 — modern-orthography running-text seat (Warlpiri/Pitjantjatjara) under an owner-stated licence",
    "QB6-3 — Torres Strait Islander traditions as their own source seat, never absorbed into the mainland count",
    "QB6-4 — Tasmanian languages seat, excluded by convention from AA-01, printed as its own door",
]:
    para("•  " + q, space=1.2)
para("End of ledger — 4 queued blobs. Queued only; no verdict in this instrument touches any of them.")

head("XI. COLOPHON")
para("Generated under the Oceania charter of 2026-12-14 (founder tap 11:28 EST), Source 6 of 8, from the instruments as seated in this source folder. Composition: Familia faces (family-66 master for the body; Familia Hebrew as fallback); characters neither face carries substituted as base + codepoint, marked in Section I. Exclusive authorship as the title block states. EE-ARR-FR 1.2 binding (Free to Learn, Visible Credit, Billions Clause). ARR/WP. Method of Science. Aim of Religion.")
para("All Rights Reserved without Prejudice.\nUnder the Authority "
     "of the Living Man, standing in his Reservation.\n"
     "EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause",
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
