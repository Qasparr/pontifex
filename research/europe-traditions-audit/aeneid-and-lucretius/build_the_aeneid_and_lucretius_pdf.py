#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# BUILD_THE_AENEID_AND_LUCRETIUS_PDF.PY — Source 4 of the
# Europe Traditions Audit Program: Virgil and Lucretius. Assembles the Teacher's Edition MAGVS PDF from the
# instruments as seated: commission + four-element test, MAGVS
# audit (36 claims, tally, Full Inquiry, zero-points), corpus
# seat, Pontifex, ABC three readings with the no-catch gate
# proof, TABVLA, Vestigator, Table of Authorities, queued
# seats, colophon.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 39' Sagittarius (262° 39' ecliptical), Luna in
# 23° 27' Aquarius (323° 27' ecliptical), dies Lunae,
# Moon 10 / Day 18 of 28, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: mirrors the Source 1-2 builders (Homer; Hesiod).
# HOUSE GOTCHA (2026-10-04): multi_cell(w=0) leaves the pen at
# the RIGHT margin — every multi_cell passes
# new_x=XPos.LMARGIN, new_y=YPos.NEXT explicitly.
# FONT NOTE: the Familia body face carries Greek entire
# (verified against its cmap at build time, digamma included);
# the Familia Hebrew face seats as fallback for the bridge
# words (fpdf2 fallback fonts), so Hebrew prints as itself;
# any character neither face carries prints as base + [U+XXXX],
# marked substitution, never a silent tofu box.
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
OUT_LOCAL = os.path.join(HERE, "THE-AENEID-AND-LUCRETIUS-AUDIT-MAGVS.pdf")
OUT_YOUR = os.path.expanduser(
    "~/workspace/your_files/THE-AENEID-AND-LUCRETIUS-AUDIT-MAGVS.pdf")
DATE_FACE = ("Sol in 22° 39' Sagittarius (262° 39' ecliptical), "
             "Luna in 23° 27' Aquarius (323° 27' ecliptical), "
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
pdf.multi_cell(0, 8.5, "THE AENEID AND DE RERVM NATVRA AUDIT",
               new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
para("A Scientific Illuminist treatment of Rome's two poetic "
     "offices — Source 4 of the Europe Traditions Audit Program "
     "— the epic that founded an empire's story and the "
     "didactic that dissolved its gods, the unfinished seat "
     "and the plague seat, the burning wish and the love "
     "potion, weighed claim by claim",
     size=11, style="I", align="C", space=3)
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
para("The Europe Traditions Audit Program runs the continent "
     "circuit's second leg on the founder's order of 2026-12-14 "
     "09:55 EST — \"Open the doors — start the Europe leg\" — "
     "Asia's instrument entire, source by source, stratigraphic "
     "order. Source 4 is Virgil's Aeneid and Lucretius' De "
     "Rerum Natura, the 10-ring's tongue entire in one paired "
     "seat — epic and didactic as Rome's two poetic offices — "
     "doors L10 and L10 of the vowel-circles ledger, reading "
     "against Sources 1–3 (Homer; Hesiod and the Orphic Hymns; "
     "the Septuagint) as neighbour seats. Thirty-six claims "
     "were frozen before weighing (CLAIMS-FROZEN.md) — "
     "preservation twice, absolute (VL-32) and bounded "
     "(VL-33), so the half-lines, lacunae, and archetype gaps "
     "could fail the first without touching the second. The "
     "Latin corpora were seated entire and hashed: PerseusDL "
     "canonical-latinLit TEI, public domain — the Aeneid in "
     "Greenough's edition (Boston, 1881), 12 books, 9,896 "
     "numbered lines, 63,744 words; De Rerum Natura in the "
     "PerseusDL TEI whose header seats \"Lost information\" at "
     "the edition seat, printed lost and never guessed into "
     "Munro or Leonard, 6 books, 7,415 numbered lines, 49,006 "
     "words. Mynors, Munro, Leonard, and Bailey are apparatus, "
     "exhibit quotation only. The alphabet seat is the "
     "classical 23-letter order, the authors' own; display "
     "titles take the inscriptional V-spelling, corpus "
     "quotations keep edition orthography, and the distinction "
     "prints as a seat. Pontifex weighed the seat-words in "
     "Latin's two attested banks, ordinal and Agrippa: ARMA "
     "VIRVMQVE CANO = 1000 exact in Agrippa, NATVRA = RERVM = "
     "76 ordinal, AENEIS = CICERO in both banks, VIRGIL = 77 "
     "and MEMMIUS = 93 in the English bridge court (DERIVED), "
     "no Latin seat exact at 93, 77, or 436. The ABC battery "
     "ran four readings over both poems entire — Latin-filter "
     "form of record (204,079 notes), ARM 1 ORDER on the "
     "23-letter order and ARM 2 VALUE on Agrippa (642,080 "
     "notes each), ordinal convergence witness — and all four "
     "stand UNBUILT: no BUILT unit, no key, no NOT-frequency "
     "unit in any reading (max TVD 0.0348 against the 0.10 "
     "floor); 60 survivors HYBRID-decomposed and read entire, "
     "residue none surviving, the no-catch gate printed with "
     "reasoning and proof in Section V. TABVLA seats the "
     "alphabet, paired, and transmission tables with reasoning "
     "in every cell, empty chairs (J, U as letter, W) printed "
     "empty. The Vestigator recomputed the censuses, named "
     "seats, hashes, streams (72, RAW == RECONSTRUCTED), "
     "battery legs, and weighings: 10/10 PASS. Tally of "
     "record: VERIFIED 18 · PARTED 14 · DESCRIBED 2 · "
     "NOT-SEATED 1 · FAILS 1 — of 36. Rome's two offices "
     "survive every bounded claim and no absolute one.")
para("FONT NOTE, printed on the face: the Familia body face set "
     "in this PDF carries Latin and Greek entire, verified "
     "against its cmap at build time; the Familia Hebrew face "
     "seats as fallback. Any character neither face carries "
     "prints as base transliteration plus codepoint, "
     "X[U+XXXX] — marked substitution, never a silent tofu "
     "box, never a silent drop. The source documents stand "
     "entire in this source's folder.",
     style="I")
para("Inputs: the 36 frozen claims; the seated Latin corpora "
     "entire (hashed; Greenough named, Lucretius edition seat "
     "lost and printed); the wells named in the Table of "
     "Authorities; house banks (Latin ordinal and Agrippa "
     "ATTESTED, Greek isopsephy ATTESTED for kin, English "
     "ordinal DERIVED). Processes: claim-by-claim weighing in "
     "the five verdicts with zero-point coordinates; Pontifex "
     "letter by letter in two Latin banks plus bridge courts; "
     "ABC battery four readings over both poems entire with "
     "shuffle controls, collision census, HYBRID decomposition "
     "and survivor accounting; Vestigator recomputation. "
     "Outputs: this instrument entire. Tolerances: counts "
     "exact for the named edition and counting law only; dates "
     "with their spread, never averaged; tiers on every value; "
     "no seat filled beyond its evidence (VL-35 prints empty "
     "with its falsifier); the Lucretius editor seat prints "
     "lost, never guessed.")

head("II. THE MAGVS AUDIT (FULL SCALE OF INQUIRIES)")
render_md(MAGVS)
head("III. THE CORPUS SEAT")
render_md(CORPUS)
head("IV. PONTIFEX — THE SEAT-WORDS IN EACH TONGUE'S OWN BANK")
render_md(PONT)
head("V. THE ABC NOTATION ANALYSIS (FOUR READINGS; THE NO-CATCH "
     "GATE WITH ITS PROOF)")
render_md(ABC)
head("VI. TABVLA — THE TABLES OF THE AUDIT")
render_md(TAB)
head("VII. VESTIGATOR — THE PROOF REPORT")
render_md(VES)

head("VIII. TABLE OF AUTHORITIES (CONDENSED)")
for t in [
    "Corpora of record: PerseusDL canonical-latinLit TEI — "
    "Aeneid phi0690.phi003.perseus-lat2 (Greenough, The "
    "Bucolics, Aeneid, and Georgics of Virgil, Boston: Ginn "
    "and Company, 1881, public domain entire), De Rerum "
    "Natura phi0550.phi001.perseus-lat1 (edition seat lost in "
    "the file's own header, printed lost), hashed in "
    "CORPUS-SEAT; apparatus roads named — Mynors OCT, Munro, "
    "Leonard, Bailey 1947, the Latin Library, First1KGreek "
    "Latin kin — modern editions exhibit quotation only.",
    "Tradition wells: ancient Lives (Donatus/Suetonius); "
    "Servius; Pliny, NH 7.114; Cicero, QFr 2.9; Jerome, "
    "Chronicon; Thucydides 2.47–54; Dante, Commedia; Poggio's "
    "letters.",
    "Text wells: codices Vaticanus, Mediceus, Palatinus, "
    "Romanus (Aeneid); Oblongus and Quadratus, Leiden "
    "Vossiani (Lucretius); Fendel 2025 on Mynors' 58 "
    "half-lines.",
    "House law: claim-freeze discipline; five verdicts; "
    "absolute/bounded law; HYBRID law (founder's ruling "
    "2026-12-08); gate-proof order (2026-12-14); Layer Law; "
    "native-tongue ABC method instrument; Europe charter "
    "(2026-12-14); inscriptional orthography standing order "
    "(display V-spelling, quotation edition orthography).",
]:
    para("•  " + t, space=1.2)

head("IX. QUEUED SEATS — THE FORWARD BLOB LEDGER (CLOSING SECTION)")
para("Seated under the Founder's Layer Law (2026-12-08 18:38 "
     "EST): 'For each layer may lead to more blobs.' QUEUED ONLY "
     "— none audited here, none absorbed, none auto-executed. "
     "Full provenance in the Team VI Learning Register.",
     style="I")
for q in [
    "QB4-1 — The Georgics and Bucolics corpus (Greenough's "
    "volume entire; VL-31's debt seat counted)",
    "QB4-2 — The ancient Lives and Servius corpus (VL-03/"
    "VL-16's own texts seated)",
    "QB4-3 — Mynors OCT / Bailey apparatus seat as its own "
    "corpus against Greenough/PerseusDL (VL-02/VL-34)",
    "QB4-4 — Epicurus' surviving texts corpus (VL-18's "
    "source seat)",
    "QB4-5 — Dante Commedia corpus (VL-14's receiving seat)",
    "QB4-6 — The Sortes Vergilianae witness corpus (VL-11)",
]:
    para("•  " + q, space=1.2)
para("End of ledger — 6 queued blobs. Queued only; no verdict "
     "in this instrument touches any of them.")

head("X. COLOPHON")
para("Generated under the Europe charter of 2026-12-14 (founder's "
     "tap 09:55 EST), Source 4 of 8, from the instruments as "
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
