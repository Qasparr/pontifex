#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# BUILD_THE_PALI_CANON_PDF.PY — Strand C builder for the Asian
# Traditions Audit Program, Source 2: The Pali Canon / Tipitaka.
# Assembles the Teacher's Revision MAGVS PDF from the strands as
# seated: Strand A (MAGVS audit + Full Scale of Inquiries), Strand B
# (Pontifex + ABC, both forms, ARM 2 NOT-SEATED printed at its
# seat), TABVLA, VESTIGATOR, the plate, and the QUEUED SEATS ledger
# as the closing section.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-08 e.v. — Dies Martis, Sol in Sagittario, Anno V:xii e.n.
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: mirrors build_the_vedas_pdf.py (Source 1 of record).
# HOUSE GOTCHA (2026-10-04): multi_cell(w=0) leaves the pen at the
# RIGHT margin — every multi_cell passes new_x=XPos.LMARGIN,
# new_y=YPos.NEXT explicitly. Glyphs the Familia master does not
# carry are dropped by the cmap filter in clean(), never rendered
# as tofu. The ABC survivor appendix (1,181 HYBRID lines) is
# summarized in Section IV and seated entire in the repo
# (ABC-ANALYSIS.md appendix + survivor_appendix.md).
# =====================================================================
import os, sys
sys.path.insert(0, os.path.expanduser("~/.local/lib/python3.12/site-packages"))
from fpdf import FPDF, XPos, YPos  # noqa: E402
from fontTools.ttLib import TTFont  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
F66 = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm-family-66")
SHELF = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm")
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
OUT_LOCAL = os.path.join(HERE, "THE-PALI-CANON-AUDIT-MAGVS.pdf")
OUT_YOUR = os.path.expanduser("~/workspace/your_files/THE-PALI-CANON-AUDIT-MAGVS.pdf")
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
pdf.multi_cell(0, 8.5, "THE PALI CANON / TIPITAKA AUDIT", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
para("A Scientific Illuminist treatment of the Pali Canon / Tipitaka — Source 2 of the Asian Traditions Audit Program — weighed claim by claim, number by number, letter by letter", size=11, style="I", align="C", space=3)
para("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)", size=10.5, align="C", space=1)
para(DATE_FACE + " — the program's face of record for 2026-12-08, carried from the Team V assignment and proven at Vestigator C6", size=10.5, align="C", space=1)
para("Classification: Enterprise • Educational • Research & Development\nMethod of Science, Aim of Religion", size=10.5, align="C", space=3)
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.", size=10.5, style="B", align="C", space=1)
para("All Rights Reserved without Prejudice.\nUnder the Authority of the Living Man, standing in his Reservation.", size=10.5, align="C", space=2)
rule()

head("I. THE COMMISSION AND THE FOUR-ELEMENT CONTENT TEST")
para("The Asian Traditions Audit Program runs the Arabic Scriptures Audit Program's instrument entire, per source, by a triad of strands. Source 2 is the Pali Canon / Tipitaka (Pali Bench V-08). Strand A froze 36 claims before weighing and wrote the full MAGVS audit with the Full Scale of Inquiries. Strand B seated the corpus of record at SuttaCentral's bilara-data (the Sutta Pitaka entire), ran the Pontifex weighing in the banks that exist for the tongue (the varnamala order, ATTESTED as order; a letter-position bank DERIVED from it; Katapayadi printed only as a labelled Sanskrit-bank comparison), and ran the ABC Notation battery in both forms from the start — the Latin-filter form of record and the native-tongue arms, ARM 2 printing NOT-SEATED for Pali at its coordinate — with every survivor decomposed under the founder's HYBRID law. Strand C (this instrument) struck the TABVLA, ran the VESTIGATOR proofing (checks C1–C7, 7/7 PASS), rendered the plate, and assembled this Teacher's Revision.")
para("Inputs: the frozen claim list (36 claims); the corpus of record (bilara-data, Mahasangiti edition root texts in roman Pali: the Sutta Pitaka entire, 24 units, 5,764 files, 1,588,042 words, whole-tree SHA-256 seated at seating); the editions and wells named in the strands' Tables of Authorities. Processes: claim-by-claim weighing in the house five verdicts; Pontifex weighing letter by letter; the house ABC battery in two readings run (the third printed NOT-SEATED) with shuffle controls and collision census; HYBRID decomposition of all 1,181 survivors; Strand C recomputation of tallies, hashes, streams and weighings. Outputs: this instrument entire. Tolerances: counts exact for the named edition and convention only; dates printed as ranges; doctrine weighed as doctrine; any seat not reached prints NOT REACHED at its coordinate, never a filled guess. Tally of record: VERIFIED 20 · PARTED 10 · DESCRIBED 5 · NOT-SEATED 0 · FAILS 1 — of 36.")

head("II. STRAND A — THE MAGVS AUDIT (FULL SCALE OF INQUIRIES)")
magvs_body = MAGVS.split("## VIII. QUEUED SEATS")[0]
render_md(magvs_body)

head("III. STRAND B — PONTIFEX: THE PALI SEAT-WORDS IN THE BANKS THAT EXIST FOR THE TONGUE")
render_md(PONT)

head("IV. STRAND B — THE ABC NOTATION ANALYSIS (BOTH FORMS FROM THE START)")
abc_body = ABC.split("## APPENDIX")[0].split("## V. QUEUED SEATS")[0]
render_md(abc_body)
para("The survivor appendix: all 1,181 survivors with their HYBRID decompositions stand generated entire in ABC-ANALYSIS.md's appendix and in survivor_appendix.md, seated in this source's folder in the repo — summarized here, per the commission: Latin-filter 618 (the A-projection family, in substance entire — the photograph of Pali's inherent vowel a in the filter) · ARM 1 · ORDER 563 (the formula-frame and catalog families of the scholastic Khuddaka seats and the suttas' stock frames, and the Apadana verse refrains, verbatim-dominant). ARM 2 · VALUE: no survivors — the arm is NOT-SEATED and was never run. RESIDUE: none surviving in any reading run. NO CATCH.", style="B")

head("V. TABVLA — THE TABLES OF THE AUDIT")
render_md(TAB)

head("VI. VESTIGATOR — THE PROOF REPORT")
render_md(VES)

head("VII. THE PLATE")
para("Plate I — CORPVS + ABC (plates/PLATE-I-CORPVS-ABC.png, 1536×2048, SHA-256 d0e81b74be42e5eeccc3d96d9ef8fab484ec258b861c367a3100c56f3cab4a74): the corpus census and the readings' verdicts at their numbers, with ARM 2's NOT-SEATED seat and the NOT REACHED seats printed on the plate's face.")
pp = os.path.join(HERE, "plates", "PLATE-I-CORPVS-ABC.png")
if os.path.exists(pp):
    pdf.add_page()
    iw = W; ih = iw * 2048 / 1536
    if ih > pdf.h - pdf.t_margin - pdf.b_margin - 14:
        ih = pdf.h - pdf.t_margin - pdf.b_margin - 14; iw = ih * 1536 / 2048
    pdf.image(pp, x=pdf.l_margin + (W - iw) / 2, w=iw, h=ih); pdf.ln(2)
    para("Plate I — The Pali Canon / Tipitaka: corpus census and ABC verdicts plate.", size=9.5, style="I", align="C")

head("VIII. TABLE OF AUTHORITIES (CONDENSED)")
for t in [
    "Strand A of record: CLAIMS-FROZEN.md (36 claims, frozen before weighing) and MAGVS-AUDIT.md entire, with its own Table of Authorities (Harvey; Gethin; Collins; Norman; Geiger; von Hinüber; the Bechert symposium record, 1991–97; Gombrich 1992; Cousins 1996; Salomon 1999; Anālayo's comparative studies; the Sixth Council and CSCD records; the PTS institutional record).",
    "Strand B of record: CORPUS-SEAT.md (bilara-data seat, hashed entire), PONTIFEX-WEIGHING.md (the Pali varnamala as the grammatical tradition seats it; Śaṅkaravarman, Sadratnamālā 3.3 via the house Katapayadi module, for the labelled comparison only), ABC-ANALYSIS.md with pali_abc_battery.py, the three abc_results JSONs and the 48 published streams.",
    "Strand C of record: TABVLA.md, VESTIGATOR-REPORT.md, vestigator_checks.py (6/6 scripted checks PASS; C7 the plate), make_plates.py.",
    "House law: each word weighed in its own tongue, the purpose the bridge (2026-10-07); the three-tier provenance doctrine; the HYBRID law (founder's ruling, 2026-12-08 18:33 EST, Team V Assignment §IV); the Layer Law (2026-12-08 18:38 EST) seating Section IX.",
]:
    para("•  " + t, size=10.5, space=1.2)

head("IX. QUEUED SEATS — THE FORWARD BLOB LEDGER (CLOSING SECTION)")
para("Seated under the Founder's Layer Law (2026-12-08 18:38 EST): 'For each layer may lead to more blobs.' Every entry below is a text or corpus the strikes actually met, lying BEYOND this source's seat. QUEUED ONLY — none is audited here, none is absorbed into any frozen claim list or battery scope. Strand A's ledger (full provenance in MAGVS-AUDIT.md §VIII):", style="I")
QP = ["QP-1 — The Aṭṭhakathā commentarial corpus entire (Buddhaghosa's and successors' commentaries, incl. the Aṭṭhasālinī and Samantapāsādikā)",
      "QP-2 — The Ṭīkā sub-commentaries (Dhammapāla's line and the later ṭīkā literature)",
      "QP-3 — The Chinese Āgama parallels (Dīrgha, Madhyama, Saṃyukta, Ekottarika Āgamas) as corpora",
      "QP-4 — The Tibetan canon (Kangyur/Tengyur) as witness, incl. the Mūlasarvāstivāda Vinaya entire",
      "QP-5 — The Gandhāran fragments entire (British Library, Senior, Schøyen and later collections; the Gāndhārī Dhammapada)",
      "QP-6 — The Milindapañha as a corpus (its layers, its King Menander frame, its Burmese canonisation)",
      "QP-7 — The Nettippakaraṇa and Peṭakopadesa as corpora (the hermeneutic manuals and their Kaccāna attribution)",
      "QP-8 — The Suttasaṅgaha",
      "QP-9 — The Sarvāstivāda Abhidharma's seven books (a different seven) and the schools' Abhidharma corpora",
      "QP-10 — The CSCD, PTS, and Bilara edition corpora as separate seats (their collation bases, variant apparatus, and reference systems)",
      "QP-11 — The Visuddhimagga as a corpus (the Mahāvihāra system entire)",
      "QP-12 — The chronicles as corpora (Dīpavaṃsa, Mahāvaṃsa, and the later vaṃsa literature)",
      "QP-13 — The Fifth Council / Mandalay marble canon (the 729 Kuthodaw slabs as an edition)",
      "QP-14 — The Pyu Pali fragments (the gold-plate excerpts, 5th–6th c. CE)",
      "QP-15 — The lost island recensions — the Abhayagiri and Jetavana lines' canons"]
for q in QP: para("•  " + q, size=10.5, space=1.2)
para("Strand B's ledger (full provenance in ABC-ANALYSIS.md §V):", style="I")
QB2 = ["QB2-1 — Vinaya Piṭaka — the bilara tree at root/pli/ms/vinaya/ (422 files, 6,788,863 bytes)",
       "QB2-2 — Abhidhamma Piṭaka — the bilara tree at root/pli/ms/abhidhamma/ (1,102 files, 11,192,917 bytes)",
       "QB2-3 — The commentarial bilara seats — the comment/pli/ tree of bilara-data (the aṭṭhakathā literature)",
       "QB2-4 — The script-stream corpora — Pali in Sinhala, Burmese, Thai, Khmer and Devanagari scripts",
       "QB2-5 — The CSCD corpus — VRI Chaṭṭha Saṅgāyana Tipiṭaka (a separate edition seat)",
       "QB2-6 — Parallel Āgama / Sanskrit witness corpora — bilara-data's root/san/ and root/lzh/ trees and its translation/en/ tree",
       "QB2-7 — The variant-readings bilara tree — variant/pli/ in bilara-data"]
for q in QB2: para("•  " + q, size=10.5, space=1.2)
para("End of ledger — 22 queued blobs, QP-1–QP-15 and QB2-1–QB2-7. Queued only; no verdict in this instrument touches any of them.")

head("X. COLOPHON")
para("Generated 2026-12-08 under the founder's orders of the same day — the roadmap (18:30 EST) seating this program, the HYBRID ruling (18:33 EST), the Layer Law (18:38 EST) — Strand C of Source 2 of the Asian Traditions Audit Program, from the strands as seated in this folder. Composition: set in the delivered Familia faces (family-66 master for the body; DejaVu Sans lettering on the plate). Exclusive authorship as the title block states. ARR/WP. Method of Science. Aim of Religion.")
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.", style="B", align="C", space=2)
para("93 — Live, Love, and let Love, Live.", style="B", align="C")

pdf.output(OUT_LOCAL); pdf.output(OUT_YOUR)
print(f"pages={pdf.page_no()} -> {OUT_LOCAL} ({os.path.getsize(OUT_LOCAL)} bytes)")
print(f"copy -> {OUT_YOUR} ({os.path.getsize(OUT_YOUR)} bytes)")
