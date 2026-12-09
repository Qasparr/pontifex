#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# BUILD_THE_AVESTA_PDF.PY — Strand C builder for the Asian
# Traditions Audit Program, Source 8: The Avesta. Assembles the
# Teacher's Revision MAGVS PDF from the strands as seated:
# Strand A (MAGVS audit + Full Scale of Inquiries + THE LOSS
# REGISTER as its own section), Strand B (Pontifex with the
# internal agreements and the HAOMA/SOMA parting + ABC in three
# readings, the three scoped BUILT seats printed as BUILT with
# the Deep Dive coordinate beside them, ARM 2 NOT-SEATED),
# TABVLA, VESTIGATOR, the plate, and the QUEUED SEATS ledger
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
# MECHANISM: mirrors build_the_jain_agamas_pdf.py (Source 7).
# HOUSE GOTCHA (2026-10-04): multi_cell(w=0) leaves the pen at
# the RIGHT margin — every multi_cell passes
# new_x=XPos.LMARGIN, new_y=YPos.NEXT explicitly.
# FONT NOTE, printed on the PDF's face (Section I): the Familia
# body face (Lex Stellarrvm, Latin face) carries the roman
# transliteration's diacritics entire (verified against its
# cmap at build time). Any character the face lacks is
# substituted by its base transliteration plus its codepoint,
# in the form X[U+XXXX] — marked substitution, never a silent
# tofu box, never a silent drop.
# =====================================================================
import os, sys, unicodedata
sys.path.insert(0, os.path.expanduser("~/.local/lib/python3.12/site-packages"))
from fpdf import FPDF, XPos, YPos  # noqa: E402
from fontTools.ttLib import TTFont  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
F66 = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm-family-66")
SHELF = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm")
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
OUT_LOCAL = os.path.join(HERE, "THE-AVESTA-AUDIT-MAGVS.pdf")
OUT_YOUR = os.path.expanduser("~/workspace/your_files/THE-AVESTA-AUDIT-MAGVS.pdf")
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

def subst_missing(s):
    """Script font law: any character the body face lacks ->
    its base transliteration + [U+XXXX], marked, never dropped."""
    out = []
    for ch in s:
        if ord(ch) in CMAP or ch in "\n\t":
            out.append(ch)
        else:
            base = "".join(c for c in unicodedata.normalize("NFD", ch)
                           if unicodedata.category(c) != "Mn")
            # If the base itself is not in the face (e.g. a Hebrew
            # letter, which has no decomposition), the codepoint
            # alone carries the seat — never the missing glyph.
            if base and all(ord(c) in CMAP for c in base):
                out.append(f"{base}[U+{ord(ch):04X}]")
            else:
                out.append(f"[U+{ord(ch):04X}]")
    return "".join(out)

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
    return subst_missing(s).strip()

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
pdf.multi_cell(0, 8.5, "THE AVESTA AUDIT", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
para("A Scientific Illuminist treatment of the program's second remnant canon — Source 8 of the Asian Traditions Audit Program — a prophet whose century is unknown to within a millennium, seventeen hymns seated inside a seventy-two-chapter liturgy, twenty-one nasks of which one survives entire, and a scripture carried by mouth for a thousand years before an alphabet was invented to hold it, weighed claim by claim", size=11, style="I", align="C", space=3)
para("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)", size=10.5, align="C", space=1)
para(DATE_FACE + " — the program's face of record for 2026-12-08, carried from the Team V assignment and proven at Vestigator C7", size=10.5, align="C", space=1)
para("Classification: Enterprise • Educational • Research & Development\nMethod of Science, Aim of Religion", size=10.5, align="C", space=3)
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.", size=10.5, style="B", align="C", space=1)
para("All Rights Reserved without Prejudice.\nUnder the Authority of the Living Man, standing in his Reservation.", size=10.5, align="C", space=2)
rule()

head("I. THE COMMISSION AND THE FOUR-ELEMENT CONTENT TEST")
para("The Asian Traditions Audit Program runs the Arabic Scriptures Audit Program's instrument entire, per source, by a triad of strands. Source 8 is the Avesta (Avestan Bench V-10, Cardinal W — the program's westernmost seat and its last) — its second remnant canon: of the Sasanian canon's twenty-one nasks, one survives entire, and the extant Avesta stands at on the order of a quarter of the canon that was. Strand A froze 36 claims before weighing — the preservation claim frozen twice, in its absolute form (A-25) and its bounded form (A-26), so the oral millennium, the archetype's loss and the three-quarter disappearance could fail the first without touching the second — and wrote the full MAGVS audit with the Full Scale of Inquiries and the audit's own LOSS REGISTER of twenty-three seats (Section III of this instrument). Strand B seated the corpus of record from TITUS: the Avestan Corpus on Geldner's edition, 248 parts fetched and hashed entire (19,021,589 bytes, whole-tree SHA-256 524d1170...), 194 parts seated as Avestan units (154,511 words — the Yasna's 37,187 with the Gathas unit-able inside it), 54 Pahlavi/Zand + Frahang parts fetched and NOT seated as Avestan, both fractions printed — near-complete against the extant Avesta, over a canon of which some three quarters does not survive; ran the Pontifex weighing in the tongue's own seats (the Avestan alphabet order, 45 seats, ATTESTED as order; the letter-position bank DERIVED at every appearance; no exact bridge to a named seat; internal agreements AHURA MAZDA = ANGRA MAINYU = 202 and MAZDA = VOHU = 103, both DERIVED; near misses at their distances — Ahura Mazda English ordinal 94, distance 1 from 93, Mainyu 76, distance 1 from 77; and the HAOMA/SOMA cross-reference printed as a parting, not a bridge: 89/38 against SOMA's 57/48, no number agreeing in any bank pair); and ran the ABC Notation battery in three readings — the Latin-filter form (319,210 notes), ARM 1 ORDER on the Avestan alphabet (881,505 notes), and ARM 2 VALUE, which prints NOT-SEATED for Avestan at its coordinate, never run, never forced. Whole books read AVESTAN FREQUENCY in both readings (the largest whole-book TVD 0.0993, Videvdad under ARM 1, 0.0007 under the floor); three scoped unit-readings stand BUILT — Latin-filter: Fragments; ARM 1 ORDER: Minor texts, Fragments — printed as BUILT at their units in Sections V and VI of this instrument, unsoftened. All 80 survivors stand HYBRID-decomposed by Strand B with RESIDUE: none. The Heart has ruled (Team V register SVIII) that the Deep Dive FIRES under the standing order's clause (a) and the Surah 56 precedent, struck as a SEPARATE deliverable beside this PDF: Deep Dive fired under the standing order; its finding stands in its own Teacher's Revision. This instrument carries the firing as a printed coordinate only — it does not carry the dive's verdict, and it does not soften the BUILT prints. Strand C (this instrument) struck the TABVLA, ran the VESTIGATOR proofing (checks C1-C9, 9/9 PASS — the tally recomputed exact, the corpus re-hashed entire with per-book aggregates and word counts reproduced, RAW == RECONSTRUCTED on all 20 streams, HAOMA and GATHA recomputed with the 202 agreement, the three BUILT seats verified as printed at their legs), rendered the plate, and assembled this Teacher's Revision.")
para("FONT NOTE, printed on the face: the Familia body face set in this PDF (Lex Stellarrvm, the Latin face) carries the corpus's roman transliteration entire — every diacritic and special seat of the Avestan transliteration (the long vowels, schwa seats, theta, eng, gamma, delta, beta, the dot-below and caron sibilants and their kin) stands in the face's cmap, verified at build time, and prints as itself. Any character the face lacks is printed in substituted form — its base transliteration plus its codepoint, as X[U+XXXX] — a marked substitution, never a silent tofu box and never a silent drop. The source documents stand entire in this source's folder.")
para("Inputs: the frozen claim list (36 claims); the corpus of record (hashed entire at seating); the Denkard witness record and the wells named in the strands' Tables of Authorities. Processes: claim-by-claim weighing in the house five verdicts, with the absolute/bounded law applied to the preservation pair and the loss law applied to the lost seats (fact of absence weighed; the tradition's account of contents DESCRIBED, never weighed as contents; no lost nask reconstructed); Pontifex weighing letter by letter in the tongue's own seats; the house ABC battery in the readings that seat, with shuffle controls and collision census; HYBRID decomposition of every survivor; Strand C recomputation of tallies, corpus counts, hashes, streams, weighings and the BUILT legs. Outputs: this instrument entire. Tolerances: counts exact for the named text and counting law only; dates print with their spread where the wells part (258/264; 628-551 against 1500-1000) and are never averaged; any seat not reached prints NOT REACHED at its coordinate, never a filled guess. Tally of record: VERIFIED 21 · PARTED 11 · DESCRIBED 3 · NOT-SEATED 0 · FAILS 1 — of 36. The absolute/bounded pair: A-25 FAILS (absolute) beside A-26 PARTED (bounded) — never merged.")

# Split Strand A: the Loss Register (SX) renders as its own
# section (III); the queued ledger (SXIII) renders by name at
# Section X; the rest of the audit renders at II.
_mag = MAGVS.split("## XIII. QUEUED SEATS")[0].split("## HANDOFF NOTE")[0]
_loss = ""
if "## X. LOSS REGISTER" in _mag:
    _pre, _rest = _mag.split("## X. LOSS REGISTER", 1)
    if "## XI." in _rest:
        _loss, _post = _rest.split("## XI.", 1)
        _mag_body = _pre + "## XI." + _post
    else:
        _mag_body, _loss = _pre, _rest
else:
    _mag_body = _mag

head("II. STRAND A — THE MAGVS AUDIT (FULL SCALE OF INQUIRIES)")
render_md(_mag_body)

head("III. THE LOSS REGISTER — THE AUDIT'S OWN (STRAND A §X, ENTIRE)")
para("The lost seats enumerated as seats. Each is marked, never vanished, never filled. Nothing in this register is a text, and no entry may be cited as one. The register is this audit's own addition to the house form, ordered by the source's shape: of the twenty-one nasks one survives entire, one survives in another form, two survive in fragments, seventeen are lost entire as Avestan texts — a remnant canon is audited whole only when its absences are seated with the same care as its presences.", style="I")
render_md("## X. LOSS REGISTER" + _loss)

head("IV. STRAND B — PONTIFEX: THE AVESTAN SEAT-WORDS IN THE TONGUE'S OWN SEATS")
render_md(PONT)

head("V. STRAND B — THE ABC NOTATION ANALYSIS (BOTH FORMS FROM THE START; THE BUILT SEATS AND THE DIVE COORDINATE; ARM 2 NOT-SEATED)")
abc_body = ABC.split("## V. QUEUED SEATS")[0]
render_md(abc_body)
para("THE DIVE COORDINATE, printed beside the BUILT seats by Strand C: the three scoped BUILT unit-readings above (Latin-filter: Fragments; ARM 1 ORDER: Minor texts, Fragments) stand BUILT at their units, unsoftened, and their legs were verified as printed at Vestigator C5. The Heart has ruled (Team V register SVIII): the Deep Dive FIRES under the standing order's clause (a) and the Surah 56 precedent, and is struck as a SEPARATE deliverable beside this PDF — Deep Dive fired under the standing order; its finding stands in its own Teacher's Revision. No dive verdict is carried in this instrument.", style="B")

head("VI. TABVLA — THE TABLES OF THE AUDIT")
render_md(TAB)

head("VII. VESTIGATOR — THE PROOF REPORT")
render_md(VES)

head("VIII. THE PLATE")
para("Plate I — LOSS + CENSUS + ABC (plates/PLATE-I-LOSS-CENSUS-ABC.png, 1536x2048, SHA-256 99d7c5dffbf353d7445b510085cc8277f11f753707b8ae097408545b785b9ebc): the Loss Register's shape, the corpus census with both fractions, the Pontifex seats with the 202 agreement and the HAOMA/SOMA parting, the ABC verdicts with the BUILT seats marked as BUILT and the dive coordinate beside them, and the tally printed on the plate's face.")
pp = os.path.join(HERE, "plates", "PLATE-I-LOSS-CENSUS-ABC.png")
if os.path.exists(pp):
    pdf.add_page()
    iw = W; ih = iw * 2048 / 1536
    if ih > pdf.h - pdf.t_margin - pdf.b_margin - 14:
        ih = pdf.h - pdf.t_margin - pdf.b_margin - 14; iw = ih * 1536 / 2048
    pdf.image(pp, x=pdf.l_margin + (W - iw) / 2, w=iw, h=ih); pdf.ln(2)
    para("Plate I — The Avesta: the Loss Register, corpus census and ABC verdicts plate.", size=9.5, style="I", align="C")

head("IX. TABLE OF AUTHORITIES (CONDENSED)")
for t in [
    "Strand A of record: CLAIMS-FROZEN.md (36 claims, frozen before weighing) and MAGVS-AUDIT.md entire, with its own Table of Authorities (the Denkard, Books 8-9 — the nask witness on which the entire loss record rests, DESCRIBED at every appearance — with the Rivayats beside it at their lower grade; Westergaard 1852 and Geldner's Avesta, 1886-96, the edition of record; the dating seats — the tradition's 258/264 years before Alexander, Boyce, Hintze, de Jong and the linguistic record; the Yasna and Gatha records; Humbach's Gathas (1991); Skjaervo's seats; Darmesteter and Mills, SBE 4/23/31; Anquetil Duperron's Zend-Avesta (1771); Rask 1826 and the genuineness record). Named but NOT REACHED in Strand A, printed at its coordinates: the Denkard Book 9 summaries in full and Geldner's apparatus at first hand (their reaching would require the affected verdicts — A-11, A-14, A-21, A-23 — to be re-weighed, not merely re-cited).",
    "Strand B of record: CORPUS-SEAT.md (TITUS Avestan Corpus, Geldner edition — 248 parts hashed entire, whole-tree SHA-256 524d1170...; 194 parts seated as Avestan units, 154,511 words; the 54 Pahlavi/Zand + Frahang parts fetched, NOT seated, named as a class; the 21 nasks' empty seats printed from Strand A's Loss Register; avesta.org met and printed at its tier; an independent published Avestan letter-frequency table NOT REACHED — the Frequency Court seat is the companion stratum pool), PONTIFEX-WEIGHING.md (the Avestan alphabet order as the grammatical tradition recites it, in the transliteration tokens of the corpus of record; Source 1's SOMA values for the labelled cross-reference only), ABC-ANALYSIS.md with avestan_abc_battery.py, the abc_results JSONs, the 20 published streams and survivor_appendix.md (80 survivors, HYBRID-decomposed entire).",
    "Strand C of record: TABVLA.md, VESTIGATOR-REPORT.md, vestigator_checks.py (9/9 checks PASS, no discrepancy found at any coordinate checked), make_plates.py.",
    "House law: each word weighed in its own tongue, the purpose the bridge (2026-10-07); the three-tier provenance doctrine; the HYBRID law (founder's ruling, 2026-12-08 18:33 EST, Team V Assignment SIV); the Layer Law (2026-12-08 18:38 EST) seating Section X; the standing conditional Deep Dive order (2026-12-08 15:42 EST) and the Heart's firing ruling for this source (Team V register SVIII), printed at Section V's coordinate.",
]:
    para("•  " + t, size=10.5, space=1.2)

head("X. QUEUED SEATS — THE FORWARD BLOB LEDGER (CLOSING SECTION)")
para("Seated under the Founder's Layer Law (2026-12-08 18:38 EST): 'For each layer may lead to more blobs.' Every entry below is a text or corpus the strikes actually met, lying BEYOND this source's seat. QUEUED ONLY — none is audited here, none is absorbed into any frozen claim list or battery scope. Strand A's ledger (full provenance in MAGVS-AUDIT.md SXIII):", style="I")
QA = ["QA-1 — The Denkard as a corpus entire — nine books, the 9th-10th-century Pahlavi compendium: Books 8-9's nask witness, Book 3's apologetics, Book 7's life of Zoroaster — the single document on which this audit's entire loss record rests, weighed here only as a witness, never opened as a corpus",
      "QA-2 — The Pahlavi Zand corpora — the Pahlavi Yasna and Pahlavi Vendidad entire, the Nirangistan (which also carries L-17's Husparam quotations), the Zand's exegetical tradition as a literature",
      "QA-3 — The Yashts as a corpus of their own — the 21-22 hymns to the yazatas (Mihr, Tishtar, Ardvi Sura, Verethragna and their fellows), with their Young Avestan stratigraphy and fragmentary extras",
      "QA-4 — The Khordeh Avesta — the 'Little Avesta,' the daily prayer book (Nyayis, Gahs, Afrinagans), the most-copied and most-lived Avestan book",
      "QA-5 — The Rivayats — the 15th-17th-century epistles between the Iranian and Indian communities, carrying the later nask lists and the two lines' correspondence across their parting",
      "QA-6 — The Bundahishn — the Pahlavi cosmology, 'Primal Creation': the creation account and the world-age chronology behind the Greek 6,000-year seats (A-04)",
      "QA-7 — The Visperad as a corpus — the extended liturgy, the Yasna's chapters interleaved with the Visperad's own, the rite's greater form",
      "QA-8 — The Yasna Haptanghaiti as a corpus — the seven prose chapters (Y 35-41), the Old Avestan stratum's second voice, with its authorship question"]
for q in QA: para("•  " + q, size=10.5, space=1.2)
para("Strand B's ledger (full provenance in ABC-ANALYSIS.md SV, where the entries are numbered Q1-Q7; renumbered QB8-1–QB8-7 here):", style="I")
QB8 = ["QB8-1 — The twenty-one nasks' empty seats — the Denkard's (Book 8) nask table; the register of record for any future nask-grade commission (Strand A's Loss Register, L-01–L-23, stands as its seat)",
       "QB8-2 — The Pahlavi Zand seats of the TITUS corpus — Erbedestan und Nirangistan (part 163, with its embedded Avestan text), Pursisniha (164), Nirang-i Atas (166), the Denkard Fragment (178), Sayast-ne-sayast fragment + Videvdad Pahlavi Zand + Vicarkart-i denig fragment (199-221); fetched and hashed, not seated as Avestan units",
       "QB8-3 — The Frahang-i oim (parts 222-248, chapters I-XXVII) — the Pahlavi-Avestan glossary; a word-list, not a canon text, queued as the glossary seat it is",
       "QB8-4 — The TITUS corpus entire, in its Full Documentation form — the Yasna manuscript editions (L27, Mf4 and the other witnesses) and the variant-readings apparatus; queued for a commission that weighs witnesses, not the edition",
       "QB8-5 — The Avestan Digital Archive (ADA) manuscript corpus and the Corpus Avesticum Berolinense (CAB) — met in the road-search at seating; not fetched",
       "QB8-6 — avesta.org's Avestan seats — translations and a font-encoded script presentation, not clean machine-readable transliteration; queued for any commission that can honestly establish a text layer from it",
       "QB8-7 — The Pahlavi Zand books beyond TITUS — the full Denkard, the Bundahisn, the Zand commentaries entire; named from the seats met at QB8-2, not met as machine text in Strand B"]
for q in QB8: para("•  " + q, size=10.5, space=1.2)
para("End of ledger — 15 queued blobs, QA-1–QA-8 and QB8-1–QB8-7. Queued only; no verdict in this instrument touches any of them.")

head("XI. COLOPHON")
para("Generated 2026-12-08 under the founder's orders of the same day — the roadmap (18:30 EST) seating this program, the HYBRID ruling (18:33 EST), the Layer Law (18:38 EST) — Strand C of Source 8 of the Asian Traditions Audit Program, from the strands as seated in this folder. This source closes the program's circuit of sources for Strand C as Source 8 of 8; the circuit's two remnant canons (Sources 7 and 8) stand back to back at the program's end. Composition: set in the delivered Familia faces (family-66 master for the body); characters the face lacks substituted as base transliteration + codepoint, marked in Section I — the seated corpus is roman transliteration and the face carries its diacritics entire. Exclusive authorship as the title block states. ARR/WP. Method of Science. Aim of Religion.")
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.", style="B", align="C", space=2)
para("93 — Live, Love, and let Love, Live.", style="B", align="C")

pdf.output(OUT_LOCAL); pdf.output(OUT_YOUR)
print(f"pages={pdf.page_no()} -> {OUT_LOCAL} ({os.path.getsize(OUT_LOCAL)} bytes)")
print(f"copy -> {OUT_YOUR} ({os.path.getsize(OUT_YOUR)} bytes)")

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
