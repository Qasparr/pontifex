#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# BUILD_THE_HESIOD_ORPHIC_PDF.PY — Source 2 of the Europe
# Traditions Audit Program: Hesiod's Theogony and the Orphic
# Hymns. Assembles the Teacher's Edition MAGVS PDF from the
# instruments as seated: commission + four-element test, MAGVS
# audit (36 claims, tally, Full Inquiry, zero-points), corpus
# seat, Pontifex, ABC three readings with the no-catch gate
# proof, TABVLA, Vestigator, Table of Authorities, queued
# seats, colophon.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 38' Sagittarius (262° 38' ecliptical), Luna in
# 23° 14' Aquarius (323° 14' ecliptical), dies Lunae,
# Moon 10 / Day 18 of 28, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: mirrors build_the_homer_pdf.py (Europe Source 1).
# HOUSE GOTCHA (2026-10-04): multi_cell(w=0) leaves the pen at
# the RIGHT margin — every multi_cell passes
# new_x=XPos.LMARGIN, new_y=YPos.NEXT explicitly.
# FONT NOTE: the Familia body face carries Greek entire
# (verified against its cmap at build time, digamma included);
# any character the face lacks prints as base + [U+XXXX],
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
OUT_LOCAL = os.path.join(HERE, "THE-HESIOD-AND-ORPHIC-HYMNS-AUDIT-MAGVS.pdf")
OUT_YOUR = os.path.expanduser(
    "~/workspace/your_files/THE-HESIOD-AND-ORPHIC-HYMNS-AUDIT-MAGVS.pdf")
DATE_FACE = ("Sol in 22° 38' Sagittarius (262° 38' ecliptical), "
             "Luna in 23° 14' Aquarius (323° 14' ecliptical), "
             "dies Lunae, Moon 10 / Day 18 of 28, "
             "Anno V:xii e.n. (2026 e.v.)")
PURPLE = (0x4B, 0x00, 0x82)
BLACK = (0x1A, 0x1A, 0x1A)
GREY = (0x55, 0x55, 0x55)

_f = TTFont(os.path.join(F66, "LexStellarrvm.ttf"))
CMAP = _f.getBestCmap()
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
pdf.multi_cell(0, 8.5, "HESIOD'S THEOGONY AND THE ORPHIC "
               "HYMNS AUDIT",
               new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
para("A Scientific Illuminist treatment of the archaic religious "
     "stratum and its late-antique heir — Source 2 of the Europe "
     "Traditions Audit Program — a shepherd of Helicon who names "
     "himself, a succession of heaven-kings with eastern kin, an "
     "unnamed first woman who gains a name in the companion poem, "
     "and eighty-seven hymns sung under Orpheus's name a "
     "millennium after Hesiod, weighed claim by claim",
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
     "order. Source 2 is Hesiod's Theogony and the Orphic Hymns, "
     "the archaic religious stratum beside Homer's heroic one, "
     "doors L7 of the vowel-circles ledger, reading against "
     "Source 1 as its neighbour seat (blob QB1-5 cross-referenced, "
     "still queued, never absorbed). Thirty-six claims were "
     "frozen before weighing (CLAIMS-FROZEN.md) — preservation "
     "twice per corpus, absolute (HO-16, HO-32) and bounded "
     "(HO-17, HO-33), so the bracketed lines and the archetype "
     "gap could fail the first without touching the second. The "
     "Greek corpora were seated entire and hashed: Hesiod from "
     "PerseusDL canonical-greekLit TEI on Evelyn-White (1914) — "
     "Theogony 1,042 line elements against the common-form "
     "1,022, the +20 lettered-line parting printed at its "
     "coordinate, Works and Days as witness seat — and the "
     "Orphic Hymns from Abel's Orphica (1885) via Greek "
     "Wikisource, the Perseus road having failed at its printed "
     "coordinate (no Orphica seat; First1KGreek seats Fragmenta "
     "only): proem + 87 hymns, 1,066 lines, fumigation rubrics "
     "78 of 87. Pontifex weighed the seat-words in Greek "
     "isopsephy (ATTESTED): the headline seat ἀοιδή = 93 exact "
     "at Theogony 60, with Νύξ = Κρόνος = Νέμεσις = 510 and "
     "Ἐλπίς = κλέος = 325 beside it, MUSES = 77 in the English "
     "bridge court. The ABC battery ran three readings over 21 "
     "~100-line blocks — Latin-filter form of record (24,035 "
     "notes, its F seat empty entire, keys in 7 Theogony blocks "
     "over Greek frequency), ARM 1 ORDER on the alphabetic "
     "order and ARM 2 VALUE on isopsephy (77,070 notes each) — "
     "and all three stand UNBUILT: no BUILT unit, no "
     "NOT-frequency unit in any reading (max native TVD 0.0561 "
     "against the 0.10 floor); 25 survivors HYBRID-decomposed "
     "and read entire, residue none surviving, the no-catch "
     "gate printed with reasoning and proof in Section V. "
     "TABVLA seats the alphabet, paired, and transmission "
     "tables with reasoning in every cell, empty chairs "
     "(digamma, koppa, sampi) printed empty. The Vestigator "
     "recomputed the census, named seats, hashes, streams (63, "
     "RAW == RECONSTRUCTED), battery legs, and weighings: 10/10 "
     "PASS. Tally of record: VERIFIED 16 · PARTED 15 · "
     "DESCRIBED 1 · NOT-SEATED 1 · FAILS 3 — of 36. Both "
     "corpora survive every bounded claim and no absolute one.")
para("FONT NOTE, printed on the face: the Familia body face set "
     "in this PDF carries Greek entire — polytonic accents, "
     "breathings, iota subscript, and the digamma ϝ itself stand "
     "in the face's cmap, verified at build time, and print as "
     "themselves. Any character the face lacks prints as base "
     "transliteration plus codepoint, X[U+XXXX] — marked "
     "substitution, never a silent tofu box, never a silent drop. "
     "The source documents stand entire in this source's folder.",
     style="I")
para("Inputs: the 36 frozen claims; the seated Greek corpora "
     "entire (hashed; Abel 1885 scoped on every Orphic count); "
     "the wells named in the Table of Authorities; house banks "
     "(Greek isopsephy ATTESTED, English ordinal DERIVED). "
     "Processes: claim-by-claim weighing in the five verdicts "
     "with zero-point coordinates; Pontifex letter by letter; "
     "ABC battery three readings with shuffle controls, "
     "collision census, HYBRID decomposition and survivor "
     "accounting; Vestigator recomputation. Outputs: this "
     "instrument entire. Tolerances: counts exact for the named "
     "edition and counting law only; dates with their spread, "
     "never averaged; tiers on every value; no seat filled "
     "beyond its evidence (HO-36 prints empty with its "
     "falsifier).")

head("II. THE MAGVS AUDIT (FULL SCALE OF INQUIRIES)")
render_md(MAGVS)
head("III. THE CORPUS SEAT")
render_md(CORPUS)
head("IV. PONTIFEX — THE SEAT-WORDS IN THE TONGUE'S OWN BANK")
render_md(PONT)
head("V. THE ABC NOTATION ANALYSIS (THREE READINGS; THE NO-CATCH "
     "GATE WITH ITS PROOF)")
render_md(ABC)
head("VI. TABVLA — THE TABLES OF THE AUDIT")
render_md(TAB)
head("VII. VESTIGATOR — THE PROOF REPORT")
render_md(VES)

head("VIII. TABLE OF AUTHORITIES (CONDENSED)")
for t in [
    "Corpora of record: PerseusDL canonical-greekLit TEI — "
    "Theogony tlg0020.tlg001.perseus-grc2 and Works and Days "
    "tlg0020.tlg002.perseus-grc2 (Evelyn-White, Hesiod, the "
    "Homeric Hymns and Homerica, Loeb 1914), CC BY-SA with "
    "Perseus attribution; Orphic Hymns in Abel, Orphica "
    "(Leipzig, 1885) via Greek Wikisource proofread pages, CC "
    "BY-SA — the Perseus Orphica seat absent (404) and "
    "First1KGreek Fragmenta-only, both printed in CORPUS-SEAT; "
    "texts public domain, modern editions apparatus.",
    "Hesiod wells: West's Theogony and Works and Days "
    "commentaries; Solmsen's edition; Strauss Clay on the "
    "proem (1988); Stoddard on persona (2004); the Kumarbi "
    "cycle and the Near Eastern relay record; Herodotus 2.53; "
    "Aristotle, Metaphysics 983b.",
    "Orphic wells: Quandt (1941/1955) and Morand (2001) "
    "editions as apparatus; Kern on Pergamon (1911); "
    "Athanassakis-Wolkow (2013); the Derveni papyrus; the gold "
    "tablets record; Plato, Republic 364e and Cratylus 400c, "
    "on Orphic books and rites; Aurispa 1423 and Giunta's "
    "Florence editio princeps 1500.",
    "House law: claim-freeze discipline; five verdicts; "
    "absolute/bounded law; HYBRID law (founder's ruling "
    "2026-12-08); gate-proof order (2026-12-14); Layer Law; "
    "native-tongue ABC method instrument; Europe charter "
    "(2026-12-14); Source 1 (Homer) as neighbour seat, QB1-5 "
    "cross-referenced and still queued.",
]:
    para("•  " + t, space=1.2)

head("IX. QUEUED SEATS — THE FORWARD BLOB LEDGER (CLOSING SECTION)")
para("Seated under the Founder's Layer Law (2026-12-08 18:38 "
     "EST): 'For each layer may lead to more blobs.' QUEUED ONLY "
     "— none audited here, none absorbed, none auto-executed. "
     "Full provenance in the Team VI Learning Register.",
     style="I")
for q in [
    "QB2-1 — Quandt/Morand Orphic text seat (modern critical "
    "texts as their own corpora against Abel 1885)",
    "QB2-2 — The Derveni papyrus corpus (HO-29's archaic "
    "Orphic theogony entire)",
    "QB2-3 — The gold tablets corpus (HO-28's kin witness "
    "counted)",
    "QB2-4 — Hesiod's Catalogue of Women fragments and Shield "
    "of Heracles (the shelf-name seats, HO-01)",
    "QB2-5 — The Rhapsodic Theogony fragments (HO-27's other "
    "side: Zeus swallowing Phanes)",
    "QB2-6 — Hesiod scholia as corpus entire",
    "QB1-5 — The Hesiod bridge seat, Homer-pool form (queued "
    "from Source 1; this strike is its neighbour seat, HO-34 "
    "cross-referenced, the direct re-run still queued)",
]:
    para("•  " + q, space=1.2)
para("End of ledger — 6 new queued blobs, QB1-5 carried queued "
     "from Source 1. Queued only; no verdict in this "
     "instrument touches any of them.")

head("X. COLOPHON")
para("Generated under the Europe charter of 2026-12-14 (founder's "
     "tap 09:55 EST), Source 2 of 8, from the instruments as "
     "seated in this source's folder. Composition: Familia faces "
     "(family-66 master for the body, Greek entire in the face); "
     "characters the face lacks substituted as base + codepoint, "
     "marked in Section I. Exclusive authorship as the title "
     "block states. ARR/WP. Method of Science. Aim of Religion.")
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
