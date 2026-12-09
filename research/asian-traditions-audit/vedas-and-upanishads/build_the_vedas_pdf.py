#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# BUILD_THE_VEDAS_PDF.PY — Strand C builder for the Asian Traditions
# Audit Program, Source 1: The Vedas & Upanishads. Assembles the
# Teacher's Revision MAGVS PDF from the strands as seated: Strand A
# (MAGVS audit + Full Scale of Inquiries), Strand B (Pontifex +
# ABC, both forms), TABVLA, VESTIGATOR, the plate, and the QUEUED
# SEATS ledger as the closing section.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-08 e.v. — Dies Martis, Sol in Sagittario, Anno V:xii e.n.
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: mirrors build_quran_audit_pdf.py (Arabic program of
# record). HOUSE GOTCHA (2026-10-04): multi_cell(w=0) leaves the pen
# at the RIGHT margin — every multi_cell passes new_x=XPos.LMARGIN,
# new_y=YPos.NEXT explicitly. Glyphs the Familia master does not
# carry (Devanagari spans, whose seats print in IAST throughout the
# strands' tables) are dropped by the cmap filter in clean(), never
# rendered as tofu. The ABC survivor appendix (246 HYBRID lines) is
# summarized in Section IV and seated entire in the repo
# (ABC-ANALYSIS.md appendix + survivor_appendix.md).
# =====================================================================
import os, re, sys
sys.path.insert(0, os.path.expanduser("~/.local/lib/python3.12/site-packages"))
from fpdf import FPDF, XPos, YPos  # noqa: E402
from fontTools.ttLib import TTFont  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
F66 = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm-family-66")
SHELF = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm")
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
OUT_LOCAL = os.path.join(HERE, "THE-VEDAS-AND-UPANISHADS-AUDIT-MAGVS.pdf")
OUT_YOUR = os.path.expanduser("~/workspace/your_files/THE-VEDAS-AND-UPANISHADS-AUDIT-MAGVS.pdf")
DATE_FACE = "Dies Martis, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.)"
PURPLE = (0x4B, 0x00, 0x82); BLACK = (0x1A, 0x1A, 0x1A); GREY = (0x55, 0x55, 0x55)

_f = TTFont(os.path.join(F66, "LexStellarrvm.ttf"))
CMAP = _f.getBestCmap(); _f.close()

def read_file(name):
    p = os.path.join(HERE, name)
    return open(p, encoding="utf-8", errors="replace").read() if os.path.exists(p) else None

MAGVS = read_file("MAGVS-AUDIT.md") or ""
PONT = read_file("PONTIFEX-WEIGHING.md") or ""
ABC = read_file("ABC-ANALYSIS.md") or ""
TAB = read_file("TABVLA.md") or ""
VES = read_file("VESTIGATOR-REPORT.md") or ""

class Audit(FPDF):
    def footer(self):
        self.set_y(-14); self.set_font("fam", "", 8); self.set_text_color(*GREY)
        self.cell(0, 8, f"— {self.page_no()} of {{nb}} — | All Rights Reserved, "
                        "Without Prejudice | Flagpole of Claim and Coinage reserved", align="C")

pdf = Audit("P", "mm", "Letter")
pdf.set_auto_page_break(True, margin=18); pdf.set_margins(20, 18, 20)
pdf.add_font("fam", "", os.path.join(F66, "LexStellarrvm.ttf"))
pdf.add_font("fam", "B", os.path.join(SHELF, "LexStellarrvm-SerifBold.ttf"))
pdf.add_font("fam", "I", os.path.join(SHELF, "LexStellarrvm-Oblique.ttf"))
pdf.add_page(); W = pdf.epw

def clean(s):
    s = s.replace("**", "").replace("__", "").replace("`", "")
    s = "".join(ch for ch in s if ord(ch) in CMAP or ch in "\n\t")
    return s.strip()

def para(text, size=10.5, style="", color=BLACK, space=2.2, align="L"):
    text = clean(text)
    if not text: return
    pdf.set_font("fam", style, size); pdf.set_text_color(*color)
    pdf.multi_cell(0, 5.4, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT, align=align)
    pdf.ln(space)

def head(text, size=13):
    pdf.ln(2.5); pdf.set_font("fam", "B", size); pdf.set_text_color(*PURPLE)
    pdf.multi_cell(0, 6.4, clean(text), new_x=XPos.LMARGIN, new_y=YPos.NEXT); pdf.ln(1.2)

def rule():
    pdf.set_draw_color(*PURPLE); pdf.set_line_width(0.4)
    y = pdf.get_y(); pdf.line(pdf.l_margin, y, pdf.l_margin + W, y); pdf.ln(3)

def render_md(text):
    in_fence = False
    for raw in text.splitlines():
        s = raw.rstrip()
        if s.strip().startswith("```"):
            in_fence = not in_fence; continue
        if s.startswith("### "): head(s[4:], 11.5)
        elif s.startswith("## "): head(s[3:], 12.5)
        elif s.startswith("# "): head(s[2:], 13)
        elif s.strip().startswith("|"):
            cells = [c.strip() for c in s.strip().strip("|").split("|")]
            if set("".join(cells)) <= set("-: "): continue
            para("  |  ".join(cells), size=9)
        elif s.strip().startswith(("- ", "* ")): para("•  " + s.strip()[2:], size=10.5)
        elif s.strip(): para(s, size=10.5)

# ------------------------------------------------------------ title block
if os.path.exists(LOGO):
    pdf.image(LOGO, x=(pdf.w - 26) / 2, w=26); pdf.ln(2)
pdf.set_font("fam", "B", 18); pdf.set_text_color(*PURPLE)
pdf.multi_cell(0, 8.5, "THE VEDAS & UPANISHADS AUDIT", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
para("A Scientific Illuminist treatment of the Vedas & Upanishads — Source 1 of the Asian Traditions Audit Program — weighed claim by claim, number by number, letter by letter", size=11, style="I", align="C", space=3)
para("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)", size=10.5, align="C", space=1)
para(DATE_FACE + " — the program's face of record for 2026-12-08, carried from the Team V assignment and proven at Vestigator C7", size=10.5, align="C", space=1)
para("Classification: Enterprise • Educational • Research & Development\nMethod of Science, Aim of Religion", size=10.5, align="C", space=3)
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.", size=10.5, style="B", align="C", space=1)
para("All Rights Reserved without Prejudice.\nUnder the Authority of the Living Man, standing in his Reservation.", size=10.5, align="C", space=2)
rule()

head("I. THE COMMISSION AND THE FOUR-ELEMENT CONTENT TEST")
para("The Asian Traditions Audit Program runs the Arabic Scriptures Audit Program's instrument entire, per source, by a triad of strands. Source 1 is the Vedas & Upanishads (Sanskrit Bench V-07). Strand A froze 38 claims before weighing and wrote the full MAGVS audit with the Full Scale of Inquiries. Strand B seated the corpus of record at GRETIL, ran the Pontifex weighing in Sanskrit's own systems (varnamala order; Katapayadi), and ran the ABC Notation battery in both forms from the start — the Latin-filter form of record and the two native-tongue arms — with every survivor decomposed under the founder's HYBRID law. Strand C (this instrument) struck the TABVLA, ran the VESTIGATOR proofing (checks C1–C8, 8/8 PASS), rendered the plate, and assembled this Teacher's Revision.")
para("Inputs: the frozen claim list (38 claims); the corpus of record (GRETIL: the Ṛgveda-Saṃhitā entire and eight principal Upanishads, 18 units, 239,855 words, hashed at seating); the editions and wells named in the strands' Tables of Authorities. Processes: claim-by-claim weighing in the house five verdicts; Pontifex decoding letter by letter; the house ABC battery in three readings with shuffle controls and collision census; HYBRID decomposition of all 246 survivors; Strand C recomputation of tallies, hashes, streams and decodings. Outputs: this instrument entire. Tolerances: counts exact for the named recension and convention only; dates printed as ranges; doctrine weighed as doctrine; any seat not reached prints NOT REACHED at its coordinate, never a filled guess. Tally of record: VERIFIED 20 · PARTED 11 · DESCRIBED 5 · NOT-SEATED 0 · FAILS 2 — of 38.")

head("II. STRAND A — THE MAGVS AUDIT (FULL SCALE OF INQUIRIES)")
magvs_body = MAGVS.split("## IX. QUEUED SEATS")[0]
render_md(magvs_body)

head("III. STRAND B — PONTIFEX: THE SANSKRIT SEAT-WORDS IN THEIR OWN SYSTEMS")
render_md(PONT)

head("IV. STRAND B — THE ABC NOTATION ANALYSIS (BOTH FORMS FROM THE START)")
abc_body = ABC.split("## APPENDIX")[0].split("## QUEUED SEATS")[0]
render_md(abc_body)
para("The survivor appendix: all 246 survivors with their HYBRID decompositions stand generated entire in ABC-ANALYSIS.md's appendix and in survivor_appendix.md, seated in this source's folder in the repo — summarized here, per the commission: Latin-filter 22 (the monotone-A family dominant, a projection of the letter a) · ARM 1 · ORDER 119 (the formula-frame families of the prose Upanishads and the Ṛgveda refrains) · ARM 2 · VALUE 105 (the refrain family, c. 95% verbatim on its face). RESIDUE: none surviving in any reading. NO CATCH.", style="B")

head("V. TABVLA — THE TABLES OF THE AUDIT")
render_md(TAB)

head("VI. VESTIGATOR — THE PROOF REPORT")
render_md(VES)

head("VII. THE PLATE")
para("Plate I — CORPVS + ABC (plates/PLATE-I-CORPVS-ABC.png, 1536×2048, SHA-256 601ec4451b4c6679f207d591f02e0a3e74c5d41ee10d72d1dfb4eb1107f9e459): the corpus census and the three readings' verdicts at their numbers, with the NOT REACHED seats printed on the plate's face.")
pp = os.path.join(HERE, "plates", "PLATE-I-CORPVS-ABC.png")
if os.path.exists(pp):
    pdf.add_page()
    iw = W; ih = iw * 2048 / 1536
    if ih > pdf.h - pdf.t_margin - pdf.b_margin - 14:
        ih = pdf.h - pdf.t_margin - pdf.b_margin - 14; iw = ih * 1536 / 2048
    pdf.image(pp, x=pdf.l_margin + (W - iw) / 2, w=iw, h=ih); pdf.ln(2)
    para("Plate I — The Vedas & Upanishads: corpus census and ABC verdicts plate.", size=9.5, style="I", align="C")

head("VIII. TABLE OF AUTHORITIES (CONDENSED)")
for t in [
    "Strand A of record: CLAIMS-FROZEN.md (38 claims, frozen before weighing) and MAGVS-AUDIT.md entire, with its own Table of Authorities (Witzel 2003; Jamison & Brereton 2014; Hume 1921; Olivelle 1996/1998; Müller 1849–1874; the UNESCO registers; the Mitanni treaty record).",
    "Strand B of record: CORPUS-SEAT.md (GRETIL seats, hashed), PONTIFEX-WEIGHING.md (Śaṅkaravarman, Sadratnamālā 3.3; the house pontifex.katapayadi module), ABC-ANALYSIS.md with vedas_abc_battery.py, the three abc_results JSONs and the 54 published streams.",
    "Strand C of record: TABVLA.md, VESTIGATOR-REPORT.md, vestigator_checks.py (7/7 scripted checks PASS; C8 the plate), make_plates.py.",
    "House law: each word weighed in its own tongue, the purpose the bridge (2026-10-07); the three-tier provenance doctrine; the HYBRID law (founder's ruling, 2026-12-08 18:33 EST, Team V Assignment §IV); the Layer Law (2026-12-08 18:38 EST) seating Section IX.",
]:
    para("•  " + t, size=10.5, space=1.2)

head("IX. QUEUED SEATS — THE FORWARD BLOB LEDGER (CLOSING SECTION)")
para("Seated under the Founder's Layer Law (2026-12-08 18:38 EST): 'For each layer may lead to more blobs.' Every entry below is a text or corpus the strikes actually met, lying BEYOND this source's seat. QUEUED ONLY — none is audited here, none is absorbed into any frozen claim list or battery scope. Strand A's ledger (full provenance in MAGVS-AUDIT.md §IX):", style="I")
QV = ["QV-1 — Sāyaṇa's Ṛgveda-bhāṣya (the full commentarial corpus, 14th c.)",
      "QV-2 — The Brāhmaṇa corpus as separate corpora (Śatapatha Brāhmaṇa foremost)",
      "QV-3 — The Āraṇyaka corpus as separate corpora (Aitareya, Taittirīya)",
      "QV-4 — The later Upaniṣads beyond the principal set (the remaining c. 95 of the Muktikā list)",
      "QV-5 — The post-Muktikā Upaniṣads (incl. the Allah Upaniṣad)",
      "QV-6 — The six Vedāṅgas (incl. Yāska's Nirukta and the Prātiśākhyas)",
      "QV-7 — The Anukramaṇī corpus (the hymn indices)",
      "QV-8 — The Bāṣkala Ṛgveda recension and the khila/vālakhilya appendix material",
      "QV-9 — The Paippalāda Atharvaveda (Kashmir and Orissa lines)",
      "QV-10 — The individual Yajurveda Saṃhitās as separate corpora",
      "QV-11 — The Sāmaveda's chant-books beyond the verse count (the Gāna collections; the Jaiminīya tradition)",
      "QV-12 — Sirr-i-Akbar and the Oupnek'hat — the Persian/Latin relay corpus as a corpus",
      "QV-13 — The Mitanni Indo-Aryan corpus (Šattiwaza treaty theonyms; the Kikkuli text)",
      "QV-14 — Geldner's Der Rig-Veda (1951) and the Witzel–Gotō German translation as translation corpora",
      "QV-15 — The lost śākhā record (the Caraṇavyūha enumerations; the non-surviving schools)"]
for q in QV: para("•  " + q, size=10.5, space=1.2)
para("Strand B's ledger (full provenance in ABC-ANALYSIS.md, Queued Seats):", style="I")
QB = ["QB-1 — Ṛgveda Padapāṭha (the word-by-word recitation text, GRETIL seat)",
      "QB-2 — Ṛgveda in the legacy REE encoding (collation witness)",
      "QB-3 — Bṛhadāraṇyaka Upaniṣad with the commentary ascribed to Śaṅkara (commented version)",
      "QB-4 — Chāndogya Upaniṣad with Śaṅkara's commentary (GRETIL TEI)",
      "QB-5 — Taittirīya Śaṅkarabhāṣya — the commentary layer inside the seated TEI file",
      "QB-6 — Śvetāśvatara Upaniṣad, alternate edition (Gita Press line), with its pada index",
      "QB-7 — The TITUS electronic versions of the principal Upanishads (collation seat)",
      "QB-8 — Kauṣītaki · Kena · Kaṭha · Muṇḍaka — the four unseated principals (their own seats, unseated)",
      "QB-9 — The Devanagari streams of the seated texts (the native arms' first-form seat)",
      "QB-10 — The sibling Saṃhitās — Sāmaveda, Yajurveda, Atharvaveda seats at GRETIL",
      "QB-11 — The remainder of GRETIL's Upanishad directory beyond the principal twelve"]
for q in QB: para("•  " + q, size=10.5, space=1.2)
para("End of ledger — 26 queued blobs, QV-1–QV-15 and QB-1–QB-11. Queued only; no verdict in this instrument touches any of them.")

head("X. COLOPHON")
para("Generated 2026-12-08 under the founder's orders of the same day — the roadmap (18:30 EST) seating this program, the HYBRID ruling (18:33 EST), the Layer Law (18:38 EST) — Strand C of Source 1 of the Asian Traditions Audit Program, from the strands as seated in this folder. Composition: set in the delivered Familia faces (family-66 master for the body; DejaVu Sans lettering on the plate). Exclusive authorship as the title block states. ARR/WP. Method of Science. Aim of Religion.")
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.", style="B", align="C", space=2)
para("93 — Live, Love, and let Love, Live.", style="B", align="C")

pdf.output(OUT_LOCAL); pdf.output(OUT_YOUR)
print(f"pages={pdf.page_no()} -> {OUT_LOCAL} ({os.path.getsize(OUT_LOCAL)} bytes)")
print(f"copy -> {OUT_YOUR} ({os.path.getsize(OUT_YOUR)} bytes)")
