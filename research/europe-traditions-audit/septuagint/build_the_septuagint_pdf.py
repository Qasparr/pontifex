#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# BUILD_THE_SEPTUAGINT_PDF.PY — Source 3 of the Europe
# Traditions Audit Program: the Septuagint. Assembles the Teacher's Edition MAGVS PDF from the
# instruments as seated: commission + four-element test, MAGVS
# audit (36 claims, tally, Full Inquiry, zero-points), corpus
# seat, Pontifex, ABC three readings with the no-catch gate
# proof, TABVLA, Vestigator, Table of Authorities, queued
# seats, colophon.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 39' Sagittarius (262° 39' ecliptical), Luna in
# 23° 21' Aquarius (323° 21' ecliptical), dies Lunae,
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
OUT_LOCAL = os.path.join(HERE, "THE-SEPTUAGINT-AUDIT-MAGVS.pdf")
OUT_YOUR = os.path.expanduser(
    "~/workspace/your_files/THE-SEPTUAGINT-AUDIT-MAGVS.pdf")
DATE_FACE = ("Sol in 22° 39' Sagittarius (262° 39' ecliptical), "
             "Luna in 23° 21' Aquarius (323° 21' ecliptical), "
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
pdf.multi_cell(0, 8.5, "THE SEPTUAGINT AUDIT",
               new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
para("A Scientific Illuminist treatment of the translation corpus "
     "where Hebrew scripture crosses into the 7-ring's tongue — "
     "Source 3 of the Europe Traditions Audit Program — the "
     "Seventy, the king who is said to have commissioned them, "
     "the books that part in count and order from the Masoretic "
     "shelf, and the Greek words — κύριος, παρθένος, σημεῖον — on "
     "which later centuries turned, weighed claim by claim",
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
     "order. Source 3 is the Septuagint, the Greek scripture "
     "seat and the program's first bridge seat by construction, "
     "door L7 of the vowel-circles ledger, reading against "
     "Sources 1–2 (Homer; Hesiod and the Orphic Hymns) as "
     "neighbour seats. The Greek New Testament door (L7) stays "
     "QUEUED, printed here as the charter orders — archaic and "
     "translation strata first; the NT is named, not dropped. "
     "Thirty-six claims were frozen before weighing "
     "(CLAIMS-FROZEN.md) — preservation twice, absolute (LX-24) "
     "and bounded (LX-25), so the recensions and the archetype "
     "gap could fail the first without touching the second. The "
     "Greek corpus was seated entire and hashed: Swete's Old "
     "Testament in Greek (1887–1894; 4th ed. 1909–1912, repr. "
     "to 1930), public domain entire, diplomatic text following "
     "Codex Vaticanus in the main, in the eliranwong/"
     "LXX-Swete-1930 word-list form — 60 book-seats, 30,533 "
     "verses, 609,522 words, 3,006,858 letters, doublets "
     "seated as Swete prints them. Rahlfs and Göttingen are "
     "apparatus, exhibit quotation only; CenterBLC LXX is the "
     "named cross-check road. Scope decision, frozen with "
     "reasoning: census, TABVLA, and Vestigator over the whole "
     "shelf; the ABC battery over the Pentateuch + Psalms + "
     "Isaiah core (185,593 words, 99 blocks of 100 verses); "
     "the unrun remainder — 53 book-seats, 423,929 words — "
     "queued as blob QB3-1 entire, never silently dropped. "
     "Pontifex weighed the seat-words in Greek isopsephy "
     "(ATTESTED) with the Hebrew bank (ATTESTED) for the bridge "
     "seats: ἀγάπη = 93 exact, κύριος = πίστις = 800, and the "
     "Concordance bridge σημεῖον = שבועה = 383 standing at "
     "Isaiah 7:14 beside παρθένος, PHAROS = 77 and SWETE = 72 "
     "in the English bridge court (DERIVED). The ABC battery "
     "ran three readings over the core — Latin-filter form of "
     "record (264,093 notes, its F seat empty entire, keys in "
     "17 blocks over Greek frequency), ARM 1 ORDER and ARM 2 "
     "VALUE (895,170 notes each) — and all three stand UNBUILT: "
     "no BUILT unit, no NOT-frequency unit in any reading (max "
     "native TVD 0.0847 against the 0.10 floor); 412 survivors "
     "HYBRID-decomposed and read entire, residue none "
     "surviving, the no-catch gate printed with reasoning and "
     "proof in Section V. TABVLA seats the alphabet, shelf, and "
     "transmission tables with reasoning in every cell, empty "
     "chairs (digamma, koppa, sampi) printed empty. The "
     "Vestigator recomputed the census, named seats, hashes, "
     "streams (297, RAW == RECONSTRUCTED), battery legs, and "
     "weighings: 10/10 PASS. Tally of record: VERIFIED 23 · "
     "PARTED 9 · DESCRIBED 2 · NOT-SEATED 1 · FAILS 1 — of 36. "
     "The translation corpus survives every bounded claim and "
     "no absolute one.")
para("FONT NOTE, printed on the face: the Familia body face set "
     "in this PDF carries Greek entire — polytonic accents, "
     "breathings, iota subscript, and the digamma ϝ itself stand "
     "in the face's cmap, verified at build time, and print as "
     "themselves; the Familia Hebrew face seats as fallback so "
     "the bridge words print as themselves. Any character "
     "neither face carries prints as base transliteration plus "
     "codepoint, X[U+XXXX] — marked substitution, never a "
     "silent tofu box, never a silent drop. The source "
     "documents stand entire in this source's folder.",
     style="I")
para("Inputs: the 36 frozen claims; the seated Greek corpus "
     "entire (hashed; Swete scoped on every count); the wells "
     "named in the Table of Authorities; house banks (Greek "
     "isopsephy ATTESTED, Hebrew ATTESTED, English ordinal "
     "DERIVED). Processes: claim-by-claim weighing in the five "
     "verdicts with zero-point coordinates; Pontifex letter by "
     "letter in three banks; ABC battery three readings over "
     "the core with shuffle controls, collision census, HYBRID "
     "decomposition and survivor accounting; Vestigator "
     "recomputation. Outputs: this instrument entire. "
     "Tolerances: counts exact for the named edition and "
     "counting law only; ABC verdicts scoped to the core, "
     "remainder queued entire; dates with their spread, never "
     "averaged; tiers on every value; no seat filled beyond "
     "its evidence (LX-35 prints empty with its falsifier); "
     "the Quran count parting cited, not settled; the Greek "
     "NT door QUEUED, printed.")

head("II. THE MAGVS AUDIT (FULL SCALE OF INQUIRIES)")
render_md(MAGVS)
head("III. THE CORPUS SEAT")
render_md(CORPUS)
head("IV. PONTIFEX — THE SEAT-WORDS IN EACH TONGUE'S OWN BANK")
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
    "Corpus of record: Swete, The Old Testament in Greek "
    "according to the Septuagint (Cambridge, 1887–1894; Vol. I "
    "Genesis–IV Kings 4th ed. 1909 repr. 1925; Vol. II I "
    "Chronicles–Tobit 3rd ed. 1907; Vol. III Hosea–IV "
    "Maccabees 4th ed. 1912 repr. 1930), public domain entire, "
    "in eliranwong/LXX-Swete-1930 word-list form (GPL-3.0 "
    "digitisation layer), hashed in CORPUS-SEAT; apparatus "
    "roads named — Rahlfs 1935 / Rahlfs–Hanhart 2006, the "
    "Göttingen editions, CenterBLC LXX Text-Fabric "
    "(Rahlfs-based, morphologically tagged), First1KGreek/"
    "Perseus partial books — modern editions exhibit quotation "
    "only.",
    "Tradition wells: Letter of Aristeas; Philo, Mos. 2; "
    "Josephus, Ant. 12; Sirach prologue (c. 132 BCE).",
    "Text wells: Qumran scrolls (4QJer^b,d, 4QSam^a, "
    "4QDeut^q, 4Q120, Nahal Hever); the kaige record "
    "(Barthélemy); Aquila, Symmachus, Theodotion fragments; "
    "Origen's Hexapla record; codices Vaticanus, Sinaiticus, "
    "Alexandrinus.",
    "House law: claim-freeze discipline; five verdicts; "
    "absolute/bounded law; HYBRID law (founder's ruling "
    "2026-12-08); gate-proof order (2026-12-14); Layer Law; "
    "native-tongue ABC method instrument; Europe charter "
    "(2026-12-14); Twelve-Tongue Concordance bridge seat cited "
    "at LX-36; Arabic Scriptures Quran count parting cited at "
    "LX-06, not settled; Greek New Testament door (L7) QUEUED.",
]:
    para("•  " + t, space=1.2)

head("IX. QUEUED SEATS — THE FORWARD BLOB LEDGER (CLOSING SECTION)")
para("Seated under the Founder's Layer Law (2026-12-08 18:38 "
     "EST): 'For each layer may lead to more blobs.' QUEUED ONLY "
     "— none audited here, none absorbed, none auto-executed. "
     "Full provenance in the Team VI Learning Register. The "
     "Greek New Testament door (vowel-ledger L7) stays QUEUED "
     "entire beside them, named in the charter, not a blob of "
     "this source.",
     style="I")
for q in [
    "QB3-1 — The unrun remainder entire: 53 book-seats, "
    "423,929 words, through the same ABC battery (the core "
    "scope's other half, queued never dropped)",
    "QB3-2 — The Letter of Aristeas corpus (LX-01/LX-22's own "
    "text seated and weighed)",
    "QB3-3 — The Rahlfs/CenterBLC tagged seat as its own "
    "corpus against Swete (LX-26's other edition)",
    "QB3-4 — Aquila/Symmachus/Theodotion fragments corpus "
    "(LX-14)",
    "QB3-5 — The Hexapla fragments corpus (LX-15)",
    "QB3-6 — The Qumran Greek fragments seat (LX-12/LX-17)",
]:
    para("•  " + q, space=1.2)
para("End of ledger — 6 queued blobs. Queued only; no verdict "
     "in this instrument touches any of them.")

head("X. COLOPHON")
para("Generated under the Europe charter of 2026-12-14 (founder's "
     "tap 09:55 EST), Source 3 of 8, from the instruments as "
     "seated in this source's folder. Composition: Familia faces "
     "(family-66 master for the body, Greek entire in the face; "
     "Familia Hebrew as fallback for the bridge words); "
     "characters neither face carries substituted as base + "
     "codepoint, marked in Section I. Exclusive authorship as "
     "the title block states. ARR/WP. Method of Science. Aim of "
     "Religion.")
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
