#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Indeed, this is in the former scrolls — the scrolls of
# Abraham and Moses." — Quran 87:18-19 (Sahih International). The
# audit's standing fact: the scrolls are attested; they do not
# survive. This instrument prints the witnesses whole and the
# absence at its coordinate — it invents no text for an empty seat.
#
# BUILD_SUHUF_AUDIT_PDF.PY — Coordinator's builder for the Arabic
# Scriptures Audit Program: THE SUHUF (Scrolls of Abraham and
# Moses). Assembles the Teacher's Revision MAGVS PDF from the
# three strands as seated in this folder at build time.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM:
#   STEP 1 — INGEST. Read MAGVS-AUDIT.md (Strand A),
#     PONTIFEX-WEIGHING.md and ABC-ANALYSIS.md (Strand B), and
#     TABVLA.md + VESTIGATOR.md (Strand C) from this folder AT
#     BUILD TIME. A file absent at build time is NOT invented: its
#     section prints NOT REACHED at its coordinate.
#   STEP 2 — PLATES. If plates/PLATE-I-ATTESTATION.png,
#     PLATE-II-FIVE-SEATS.png, PLATE-III-ATTESTATION-MAP.png are
#     absent, run build_plates.py beside this script to strike
#     them; a plate still absent after that prints NOT REACHED.
#   STEP 3 — PDF. fpdf2, Teacher's Edition format entire: title
#     block, Flagpole front and back, Roman-numbered sections
#     carrying the strands' own words (light markdown carriage —
#     headings, tables, bullets, prose — never rewritten), the
#     plates embedded, page footers, Table of Authorities,
#     Colophon. HOUSE GOTCHA (seated 2026-10-04): multi_cell(w=0)
#     leaves the pen at the RIGHT margin — every multi_cell in
#     this file passes new_x=XPos.LMARGIN, new_y=YPos.NEXT
#     explicitly, or is followed by ln().
# DOCTRINE:
#   Fonts: body in the delivered Familia faces (family-66 master +
#     SerifBold/Oblique from the held shelf), Arabic spans in the
#     family-66 Arabic face (census-proven at 253 codepoints,
#     U+0600-U+06FF, in the Quran audit's Vestigator V6 of record;
#     the master face carries no Arabic and Arabic never routes
#     through it).
#   Inscriptional orthography (V for U) governs display registers
#     only — titles, plate names — never body prose, never a quote.
#   The Suhuf seat prints LOST - NO TEXT wherever it stands. No
#     section of this instrument reconstructs the scrolls.
# =====================================================================

import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.expanduser("~/.local/lib/python3.12/site-packages"))
from fpdf import FPDF, XPos, YPos  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
PLATES = os.path.join(HERE, "plates")
F66 = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm-family-66")
SHELF = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm")
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
OUT_LOCAL = os.path.join(HERE, "THE-SUHUF-AUDIT-MAGVS.pdf")
OUT_YOUR = os.path.expanduser("~/workspace/your_files/THE-SUHUF-AUDIT-MAGVS.pdf")

# The Thelemic date face, struck by the house mechanism
# (doctrine_date.py, DE421 road) for 2026-12-08 and verified in
# Strand C's VESTIGATOR (check V5).
DATE_FACE = ("Sol in 16° 37' Sagittarius (256° 37' ecliptical), Luna in "
             "13° 01' Sagittarius (253° 01' ecliptical), dies Martis, "
             "Moon 10 / Day 12 of 28, Anno V:xii e.n.")

PURPLE = (0x4B, 0x00, 0x82)
BLACK = (0x1A, 0x1A, 0x1A)
GREY = (0x55, 0x55, 0x55)
RED = (0x8B, 0x00, 0x00)


def read_file(name):
    """Return file text or None. Absence is a fact, never an error."""
    p = os.path.join(HERE, name)
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8", errors="replace") as fh:
        return fh.read()


A_AUDIT = read_file("MAGVS-AUDIT.md")
B_WEIGH = read_file("PONTIFEX-WEIGHING.md")
B_ABC = read_file("ABC-ANALYSIS.md")
C_TABVLA = read_file("TABVLA.md")
C_VEST = read_file("VESTIGATOR.md")

# ------------------------------------------------------------- plates prep
PLATE_FILES = ["PLATE-I-ATTESTATION.png", "PLATE-II-FIVE-SEATS.png",
               "PLATE-III-ATTESTATION-MAP.png"]
if not all(os.path.exists(os.path.join(PLATES, f)) for f in PLATE_FILES):
    bp = os.path.join(HERE, "build_plates.py")
    if os.path.exists(bp):
        subprocess.run([sys.executable, bp], cwd=HERE,
                       capture_output=True, text=True, timeout=300)

# ------------------------------------------------------------------- PDF
class Audit(FPDF):
    def footer(self):
        self.set_y(-14)
        self.set_font("fam", "", 8)
        self.set_text_color(*GREY)
        self.cell(0, 8,
                  f"— {self.page_no()} of {{nb}} — | All Rights Reserved, "
                  "Without Prejudice | Flagpole of Claim and Coinage "
                  "reserved", align="C")


pdf = Audit("P", "mm", "Letter")
pdf.set_auto_page_break(True, margin=18)
pdf.set_margins(20, 18, 20)
pdf.add_font("fam", "", os.path.join(F66, "LexStellarrvm.ttf"))
pdf.add_font("fam", "B", os.path.join(SHELF, "LexStellarrvm-SerifBold.ttf"))
pdf.add_font("fam", "I", os.path.join(SHELF, "LexStellarrvm-Oblique.ttf"))
pdf.add_font("ara", "", os.path.join(F66, "LexStellarrvm-Arabic.ttf"))
try:
    pdf.set_text_shaping(True)
except Exception:
    pass
pdf.add_page()
W = pdf.epw
ARAB_RE = re.compile(r"[\u0600-\u06FF]")


def clean(s):
    """Strip markdown furniture; keep the words."""
    s = s.replace("**", "").replace("__", "").replace("`", "")
    s = s.replace("✓", "[pass]").replace("✗", "[fail]")
    s = s.replace("§", "S.")
    return s.strip()


def para(text, size=10.5, style="", color=BLACK, space=2.2, align="L"):
    text = clean(text)
    if not text:
        return
    if ARAB_RE.search(text):
        pdf.set_font("ara", "", size + 1)
    else:
        pdf.set_font("fam", style, size)
    pdf.set_text_color(*color)
    pdf.multi_cell(0, 5.4, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT,
                   align=align)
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
    """Light markdown carriage: the strands' own words, carried.

    MECHANISM: headings, table rows (as ruled cell-lines), bullets
    and prose. Code fences print their content as prose. Nothing is
    rewritten; long tables may span pages — the auto page-break
    governs, and the markdown companions carry the tables entire.
    """
    in_fence = False
    for raw in text.splitlines():
        s = raw.rstrip()
        if s.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            para(s, size=9.5)
            continue
        if s.startswith("### "):
            head(s[4:], size=11.5)
        elif s.startswith("## "):
            head(s[3:], size=12.5)
        elif s.startswith("# "):
            head(s[2:], size=13)
        elif s.strip().startswith("|"):
            cells = [c.strip() for c in s.strip().strip("|").split("|")]
            if set("".join(cells)) <= set("-: "):
                continue
            para("  |  ".join(cells), size=9)
        elif s.strip().startswith(("- ", "* ")):
            para("•  " + s.strip()[2:], size=10.5)
        elif s.strip().startswith("> "):
            para(s.strip()[2:], size=10.5, style="I")
        elif s.strip() == "---":
            rule()
        elif s.strip():
            para(s, size=10.5)


def strand_section(title, text, absent_note):
    head(title)
    if text:
        render_md(text)
    else:
        para(absent_note, color=RED)


def plate_page(fname, caption):
    p = os.path.join(PLATES, fname)
    if os.path.exists(p):
        pdf.add_page()
        iw = W
        ih = iw * 1250 / 2000
        pdf.image(p, x=pdf.l_margin, w=iw, h=ih)
        pdf.ln(2)
        para(caption, size=9.5, style="I", align="C")
    else:
        para(f"NOT REACHED — plate {fname} absent at build time; "
             "no image substituted.", color=RED)


# ------------------------------------------------------------- title block
if os.path.exists(LOGO):
    lw = 26
    pdf.image(LOGO, x=(pdf.w - lw) / 2, w=lw)
    pdf.ln(2)
pdf.set_font("fam", "B", 19)
pdf.set_text_color(*PURPLE)
pdf.multi_cell(0, 8.5, "THE SVHVF AUDIT",
               new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
para("The Suhuf — the Scrolls of Abraham and Moses",
     size=12, style="B", align="C", space=1)
para("A Scientific Illuminist Audit of the Suhuf — the Attested Absence",
     size=11, style="I", align="C", space=3)
para("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe "
     "(Greek, -ARR, All Rights Reserved, Without Prejudice)",
     size=10.5, align="C", space=1)
para(DATE_FACE + " — struck by the house mechanism (doctrine_date.py, "
     "DE421 road) and verified at Vestigator V5",
     size=10.5, align="C", space=1)
para("Classification: Enterprise • Educational • Research & Development\n"
     "Method of Science, Aim of Religion", size=10.5, align="C", space=3)
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All "
     "Rights Reserved, Without Prejudice. Right of claim hereby reserved "
     "and coined under the authority of the Living Man.",
     size=10.5, style="B", align="C", space=1)
para("All Rights Reserved without Prejudice.\n"
     "Under the Authority of the Living Man, standing in his Reservation.",
     size=10.5, align="C", space=2)
rule()

head("I. THE COMMISSION AND THE FOUR-ELEMENT CONTENT TEST")
para("The Arabic Scriptures Audit Program weighs its sources one at a "
     "time, in the MAGVS manner: claims frozen first, every claim "
     "weighed in its court, every seat printed at its coordinate. This "
     "source is unlike every other in the program: the Suhuf — the "
     "Scrolls of Abraham and Moses — have NO EXTANT TEXT. They survive "
     "only as attestations inside other scriptures. The audit's centre "
     "is therefore the attestation table: every mention, its source, "
     "its wording — Quran 87:18-19 and 53:36-37 naming the scrolls of "
     "Ibrahim and Musa; 20:133 attesting the former scrolls; 98:2 and "
     "74:52 attesting the scroll-form; the Abu Dharr hadith reporting "
     "their count (104 books in all; ten scrolls to Ibrahim, ten to "
     "Musa — reported, with its chain's critics printed in the same "
     "seat); the Wathilah hadith reporting their timing (Ibrahim's "
     "scrolls on the first night of Ramadan). The neighbour texts — "
     "Quran 26:196's zubur, the Testament of Abraham, the Apocalypse "
     "of Abraham, Jubilees — are seated as neighbours, never as the "
     "Suhuf. Three strands built this instrument in parallel: Strand A "
     "the MAGVS audit, Strand B the PONTIFEX weighing and ABC "
     "analysis, Strand C the TABVLA, the VESTIGATOR, and the plates.")
para("Inputs: the attesting passages as seated in the house Quran "
     "corpus of record (Tanzil Uthmani, Hafs) and the reached hadith "
     "record; the three strands as seated in this folder at build "
     "time. Processes: attestation tabulation with relation fencing "
     "(ATTESTATION vs NEIGHBOUR); cross-checks between attestations — "
     "counts, contents, timing, transmissions (the Vestigator); plate "
     "rendering in the house style. Outputs: this instrument — the "
     "audit entire, the TABVLA, the VESTIGATOR, three plates — in "
     "Markdown companions and this MAGVS PDF. Tolerances: zero at "
     "the gate — a seat with no evidence prints NOT REACHED; the "
     "Suhuf seat prints LOST - NO TEXT; no wording of the scrolls is "
     "reconstructed at any coordinate. Footnotes to this section, "
     "from more than one tradition, as the format commands: the "
     "Quran's own naming stands at 87:18-19; the law's form stands in "
     "Black's — a witness testifies to what he has seen, and hearsay "
     "is marked as hearsay; the oral tradition's form is the "
     "cipher's — every voice answers for its own bars, and no voice "
     "speaks another's lost verse as its own.")
for label, txt in (("Strand A — MAGVS-AUDIT.md", A_AUDIT),
                   ("Strand B — PONTIFEX-WEIGHING.md", B_WEIGH),
                   ("Strand B — ABC-ANALYSIS.md", B_ABC),
                   ("Strand C — TABVLA.md", C_TABVLA),
                   ("Strand C — VESTIGATOR.md", C_VEST)):
    state = "SEATED" if txt else "NOT REACHED"
    para(f"Receipt — {label}: {state} at build time."
         + ("" if txt else " Its section in this instrument prints "
            "NOT REACHED at its coordinate; nothing is invented in "
            "its place."), size=10.5)

strand_section(
    "II. STRAND A — THE MAGVS AUDIT", A_AUDIT,
    "NOT REACHED — MAGVS-AUDIT.md was absent from the shared folder "
    "at build time. This section stands open at its coordinate; the "
    "coordinator seats Strand A's text on arrival and this "
    "instrument is re-struck. No audit prose has been invented in "
    "Strand A's name.")

strand_section(
    "III. STRAND B — PONTIFEX WEIGHING", B_WEIGH,
    "NOT REACHED — PONTIFEX-WEIGHING.md was absent from the shared "
    "folder at build time. No abjad value is printed without Strand "
    "B's text, tier and reasoning; the seat stands open.")

strand_section(
    "IV. STRAND B — ABC ANALYSIS", B_ABC,
    "NOT REACHED — ABC-ANALYSIS.md was absent from the shared folder "
    "at build time. No ABC result is printed without Strand B's "
    "text; the seat stands open.")

strand_section(
    "V. TABVLA — THE TABLES OF THE AUDIT", C_TABVLA,
    "NOT REACHED — TABVLA.md absent at build time. Strand C's tables "
    "are the centre of this audit; without them this instrument "
    "does not stand, and it prints the absence rather than a "
    "substitute.")

strand_section(
    "VI. VESTIGATOR — THE PROOF REPORT", C_VEST,
    "NOT REACHED — VESTIGATOR.md absent at build time. The proof "
    "report's seat stands open at its coordinate.")

head("VII. THE PLATES")
para("Three plates follow, struck in the house plate style (obsidian, "
     "purple #4B0082, gold #FFD700, green accent) at 2000x1250. The "
     "plate PNGs stand byte-preserved in plates/ beside this "
     "instrument; the images embedded here are those files. Plate II "
     "draws the Suhuf seat as a seat — throne frame, its attestation "
     "count inside it, an open book with ruled lines and no words — "
     "marked LOST - NO TEXT: the attested absence drawn, never "
     "blanked.")
plate_page("PLATE-I-ATTESTATION.png",
           "Plate I — The Attestation Table: the seven seats of record.")
plate_page("PLATE-II-FIVE-SEATS.png",
           "Plate II — The Five Seats: the Suhuf seat drawn as a seat, "
           "LOST - NO TEXT; the other four seats EXTANT as qualified.")
plate_page("PLATE-III-ATTESTATION-MAP.png",
           "Plate III — The Attestation Map: gold arrows reach the "
           "centre; purple arrows stop at the fence.")

head("VIII. TABLE OF AUTHORITIES (CONDENSED)")
for t in [
    "The Quran — the attesting book: 87:18-19; 53:36-37; 20:133; "
    "98:2; 74:52 (Arabic: house corpus of record, Tanzil Uthmani, "
    "Hafs; English: Sahih International). Neighbour: 26:196 (zubur).",
    "The hadith record as reached: Sahih Ibn Hibban (Al-Ihsan "
    "2/76-77) and Musnad Ahmad for the Abu Dharr 104-books hadith — "
    "with the critics' verdict on its chain (Abu Hatim; Abu Zur'ah; "
    "Ibn Kathir; Ibn Rajab; IslamQA 302121); Musnad Ahmad, al-Bayhaqi "
    "and al-Tabarani for the Wathilah Ramadan-timing hadith (hasan "
    "per al-Albani; the Jabir variant via Ibn Mardawayh).",
    "Al-Zamakhshari, al-Kashshaf on Q 87:18 — the Adam/Musa variant "
    "seat, parted at its coordinate in the Vestigator (C3).",
    "Strands of record: MAGVS-AUDIT.md (A), PONTIFEX-WEIGHING.md "
    "and ABC-ANALYSIS.md (B), TABVLA.md and VESTIGATOR.md (C) — "
    "seated or NOT REACHED as receipted in Section I.",
    "House law: every correspondence carries its reasoning inline; "
    "a value without its reasoning is not shippable; dispositions "
    "marked, never vanished — the founder's word 'Suraf' (2026-12-08 "
    "15:40 EST), read SUHUF and confirmed by the founder 15:41 EST, "
    "stands in the Vestigator's receipt line.",
    "The doctrine-date mechanism (doctrine_date.py, DE421) for the "
    "title-block face — verified at Vestigator V5.",
]:
    para("•  " + t, size=10.5, space=1.2)

head("IX. COLOPHON")
para("Generated at the desk under the Arabic Scriptures Audit "
     "Program, the Suhuf commission, from the strands as seated at "
     "build time; absences print NOT REACHED at their coordinates "
     "and no strand's content has been invented. Composition: set in "
     "the delivered Familia faces — the family-66 master for the "
     "body, the Arabic face for Arabic spans, DejaVu Sans lettering "
     "on the plates. Exclusive authorship as the title block "
     "states. ARR/WP. Method of Science. Aim of Religion.")
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, "
     "All Rights Reserved, Without Prejudice. Right of claim hereby "
     "reserved and coined under the authority of the Living Man.",
     style="B", align="C", space=2)
para("93 — Live, Love, and let Love, Live.", style="B", align="C")

pdf.output(OUT_LOCAL)
try:
    pdf.output(OUT_YOUR)
    print(f"copy  -> {OUT_YOUR}")
except Exception as exc:
    print(f"your_files copy failed: {exc}")
print(f"strands: A={'SEATED' if A_AUDIT else 'NOT REACHED'} "
      f"B-weigh={'SEATED' if B_WEIGH else 'NOT REACHED'} "
      f"B-abc={'SEATED' if B_ABC else 'NOT REACHED'} "
      f"C-tabvla={'SEATED' if C_TABVLA else 'NOT REACHED'} "
      f"C-vest={'SEATED' if C_VEST else 'NOT REACHED'}")
print(f"pages={pdf.page_no()} -> {OUT_LOCAL}")
