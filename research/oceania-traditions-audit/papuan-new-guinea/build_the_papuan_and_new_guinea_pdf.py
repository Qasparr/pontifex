#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# BUILD_THE_PAPUAN_AND_NEW_GUINEA_PDF.PY — Oceania Source 7 Teacher's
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
OUT_LOCAL = os.path.join(HERE, "THE-PAPUAN-AND-NEW-GUINEA-AUDIT-MAGVS.pdf")
OUT_YOUR = os.path.expanduser(
    "~/workspace/your_files/THE-PAPUAN-AND-NEW-GUINEA-AUDIT-MAGVS.pdf")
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
pdf.multi_cell(0, 8.5, "THE PAPUAN AND NEW GUINEA AUDIT",
               new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
para("A Scientific Illuminist treatment of Papuan and New Guinea traditions — Source 7 of 8 of the Oceania Traditions Audit — the diversity maximum (~840 languages) and the inventory minimum (Rotokas 11 phonemes) in one seat", size=11, style="I", align="C", space=3)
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
     "of the Living Man, standing in his Reservation.\n"
     "EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause\n"
     "SPDX: LicenseRef-EE-ARR-FR-1.2",
     align="C", space=2)
rule()

head("I. THE COMMISSION AND THE FOUR-ELEMENT CONTENT TEST")
para("Oceania Source 7 seats Papuan & New Guinea: 36 claims frozen first. Tally VERIFIED 13, PARTED 11, DESCRIBED 4, NOT-SEATED 2, FAILS 6. Headlines: 840 (Ethnologue) vs 851 (Glottolog) part by 11 at catalogue coordinates, most-diverse verifying in both; Central Rotokas 11 = 6 consonants + 5 vowels verified, 12-letter alphabet closing 12-1=11, unqualified world superlative parted (Aita 14, long vowels, Piraha excluded — it is NOT Papuan); Trans-New Guinea 431 languages in 35 subgroups verified as Pawley & Hammarstrom's strong-evidence count, settled boundaries FAIL; kula soulava clockwise / mwali counter-clockwise verified; Oksapmin 27 body tally, nose 14, verified, base-27 arithmetic parted; Kuk independent agriculture 7,000-6,400 BP verified, 10,000 parted to the possible phase; Tok Pisin creole and official, merely-pidgin FAILS. ABC both arms measured on the Tok Pisin witness (ORDER 9,361 notes, VALUE 9,257, parting exactly 104 w-letters); the only native-arm BUILT sits on 31 words and Deep Dive finds small-unit artifact, composition FAILS. Rotokas special seat: 12 letters onto 7 seats splits S/T, one phoneme, to B/C. Pontifex: no 93 in any bank, nearest TOK PISIN 95, HIRI MOTU 94 — 93 honest. Restricted gates carry reasoning, proof, and lift; none crossed.")
para("FONT NOTE, printed on the face: the Familia body face carries Latin and Greek entire, verified against its cmap at build time; Familia Hebrew seats as fallback. Any character neither face carries prints as base plus codepoint, X[U+XXXX] — marked substitution, never silent. Source instruments stand entire in this source's folder.", style="I")
para("Inputs: 36 frozen claims; PD/open corpus (Seligmann 1910, Malinowski 1922, Williams apparatus, Haddon, Glottolog CC BY, Ethnologue public face, Tok Pisin witness hashed entire); house banks. Processes: freeze, measured courts, five verdicts, full inquiry, TABVLA, Vestigator, ABC both arms + Rotokas seat, Deep Dive on the catch, Pontifex. Outputs: this instrument and the seated folder. Tolerances: counts recomputed; NOT-SEATED over invention; restricted gates never crossed; no claim beyond tier.")

head("II. THE MAGVS AUDIT (FULL SCALE OF INQUIRIES)")
render_md(MAGVS)
head("III. THE CORPUS SEAT")
render_md(CORPUS)
head("IV. PONTIFEX — THE SEAT-WORDS IN EACH TONGUE'S OWN BANK")
render_md(PONT)
head("V. THE ABC NOTATION ANALYSIS (BOTH ARMS + ROTOKAS SPECIAL SEAT)")
render_md(ABC)
head("VI. DEEP DIVE — THE MELANESIA-UNIT COLLISION")
render_md(DEEP)
head("VII. TABVLA — THE TABLES OF THE AUDIT")
render_md(TAB)
head("VIII. VESTIGATOR — THE PROOF REPORT")
render_md(VES)

head("IX. TABLE OF AUTHORITIES (CONDENSED)")
for t in [
    "PD/open corpus: Seligmann, The Melanesians of British New Guinea (1910); Malinowski, Argonauts of the Western Pacific (1922); Haddon Torres Strait Expedition (1898-); Williams Orokaiva Magic (1928) / Society (1930) as apparatus with jurisdiction printed.",
    "Catalogues and courts: Ethnologue public PNG country summary (840 living indigenous); Glottolog 5.4 CC BY 4.0 count (851); Pawley & Hammarstrom, The Trans New Guinea Family (2018) 35 subgroups / 431 languages; Foley (1986) Papuan definition; Firchow & Firchow (1969) and Robinson (2006) Rotokas; Saxe Oksapmin fieldwork; Lean (1992) tally survey; UNESCO Kuk listing no. 887 (2008); Australian/PNG Museum published mask seats.",
    "House law: claim freeze, five verdicts, zero-point coordinates, ABC catch law, gate-proof order 2026-12-14, Layer Law, Oceania charter; SP-ARR-001 v1.2 and EE-ARR-FR 1.2 binding.",
]:
    para("•  " + t, space=1.2)

head("X. QUEUED SEATS — THE FORWARD BLOB LEDGER (CLOSING SECTION)")
para("Seated under the Founder's Layer Law: 'For each layer may lead to more blobs.' QUEUED ONLY — none audited here, none absorbed, none auto-executed.", style="I")
for q in [
    "QB7-1 — Rotokas text corpus under a reached open licence; fires the ABC battery over Rotokas entire (S/T split seat measured first)",
    "QB7-2 — larger Tok Pisin corpus (print/Baibel seats by licence) to retest the Melanesia-unit collision at scale",
    "QB7-3 — Kilivila dictionary court for teytu year/yam (PNG-25 upgrade path)",
    "QB7-4 — TNG subgroup courts one by one (Madang 107 first) against Glottolog Nuclear TNG",
    "QB7-5 — body-tally atlas: Kobon reversal, Foi 37, Mek 25-cycle seats mapped",
    "QB7-6 — Sepik published-art catalogue seat, community-authorized faces only (Gate A lift path)",
    "QB7-7 — Ethnologue licensed seat or printed PNG digest, edition-cited (Gate B lift path)",
]:
    para("•  " + q, space=1.2)
para("End of ledger — 7 queued blobs. Queued only; no verdict in this instrument touches any of them.")

head("XI. COLOPHON")
para("Generated under the Oceania charter of 2026-12-14, Source 7 of 8, from the instruments as seated in this source folder. Composition: Familia faces (family-66 master; Familia Hebrew fallback); uncarried characters substituted as base + codepoint, marked in Section I. Exclusive authorship as the title block states. EE-ARR-FR 1.2 binding (Free to Learn, Visible Credit, Billions Clause). ARR/WP. Method of Science. Aim of Religion.")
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
