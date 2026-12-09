#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# BUILD_THE_JAIN_AGAMAS_PDF.PY — Strand C builder for the Asian
# Traditions Audit Program, Source 7: The Jain Agamas. Assembles
# the Teacher's Revision MAGVS PDF from the strands as seated:
# Strand A (MAGVS audit + Full Scale of Inquiries + THE LOSS
# REGISTER as its own section), Strand B (Pontifex with the
# three 77 FINDs + ABC in three readings, ARM 2 NOT-SEATED),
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
# MECHANISM: mirrors build_the_guru_granth_pdf.py (Source 6).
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
OUT_LOCAL = os.path.join(HERE, "THE-JAIN-AGAMAS-AUDIT-MAGVS.pdf")
OUT_YOUR = os.path.expanduser("~/workspace/your_files/THE-JAIN-AGAMAS-AUDIT-MAGVS.pdf")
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
pdf.multi_cell(0, 8.5, "THE JAIN AGAMAS AUDIT", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
para("A Scientific Illuminist treatment of a remnant canon — Source 7 of the Asian Traditions Audit Program — the forty-five that survive, the thirty-two a stricter seat keeps, the twelfth Aṅga that does not, the fourteen Pūrvas behind it, and the second tradition for which the canon is lost entire, weighed claim by claim", size=11, style="I", align="C", space=3)
para("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)", size=10.5, align="C", space=1)
para(DATE_FACE + " — the program's face of record for 2026-12-08, carried from the Team V assignment and proven at Vestigator C7", size=10.5, align="C", space=1)
para("Classification: Enterprise • Educational • Research & Development\nMethod of Science, Aim of Religion", size=10.5, align="C", space=3)
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.", size=10.5, style="B", align="C", space=1)
para("All Rights Reserved without Prejudice.\nUnder the Authority of the Living Man, standing in his Reservation.", size=10.5, align="C", space=2)
rule()

head("I. THE COMMISSION AND THE FOUR-ELEMENT CONTENT TEST")
para("The Asian Traditions Audit Program runs the Arabic Scriptures Audit Program's instrument entire, per source, by a triad of strands. Source 7 is the Jain Agamas (Jain Bench V-27, Use II — the Small Water) — a remnant canon: the Svetambara canon of record counts 45 texts under its counting law, a stricter seat keeps 32, an 84-count attests without its list, and the twelfth Anga, the Drstivada with the fourteen Purvas behind it, is lost entire on both great traditions' own telling. Strand A froze 36 claims before weighing — the 'Mahavira's very words, unchanged' claim frozen twice, in its absolute form (J-31) and its bounded form (J-32), so the oral millennium and the Valabhi redaction could fail the first without touching the second — and wrote the full MAGVS audit with the Full Scale of Inquiries and the audit's own LOSS REGISTER of twenty seats (Section III of this instrument). Strand B seated the corpus of record from GRETIL's Prakrit section: five Agama texts in roman transliteration, 662,636 bytes, 72,366 words, whole-tree SHA-256 67ffc183... — 5 of the 45 texts (about 11%), over a canon that is itself a remnant, the Drstivada's empty seat printed as a seat (0 files / 0 bytes); ran the Pontifex weighing in the tongue's own seats (the Prakrit varnamala order, 40 seats, ATTESTED as order, its partings printed — the sibilant merger, no vocalic r/l seats, no ai/au, no visarga; the letter-position bank DERIVED at every appearance; THREE 77 FINDs: USABHA = 77 in the DERIVED bank, the citation spelling RSABHA failing closed in that bank, SYADVADA = 77 and PARSVA = 77 in English ordinal; internal agreements JINA = AGAMA = 48, ANEKANTAVADA = SYADVADA = 166); and ran the ABC Notation battery in three readings — the Latin-filter form (UNBUILT, 139,409 notes, 31 survivors), ARM 1 ORDER on the varnamala (UNBUILT, 344,722 notes, 70 survivors), and ARM 2 VALUE, which prints NOT-SEATED for Prakrit at its coordinate, never run, never forced. All 101 survivors stand HYBRID-decomposed; RESIDUE: none; NO CATCH. Strand C (this instrument) struck the TABVLA, ran the VESTIGATOR proofing (checks C1-C9, 9/9 PASS — the tally recomputed exact, the corpus re-hashed entire with the l = 0 count and the empty seat verified, RAW == RECONSTRUCTED on all 10 streams, the three 77s recomputed independently with both fail-closed spellings verified mechanically, the census arithmetic printed as a check), rendered the plate, and assembled this Teacher's Revision.")
para("FONT NOTE, printed on the face: the Familia body face set in this PDF (Lex Stellarrvm, the Latin face) carries the corpus's roman transliteration entire — every diacritic of the Prakrit seats (a, i, u, r, l, m, n, t, d, n, s, s, h and their kin) stands in the face's cmap, verified at build time, and prints as itself. Any character the face lacks is printed in substituted form — its base transliteration plus its codepoint, as X[U+XXXX] — a marked substitution, never a silent tofu box and never a silent drop. The source documents stand entire in this source's folder.")
para("Inputs: the frozen claim list (36 claims); the corpus of record (hashed entire at seating); the Digambara counter-record and the wells named in the strands' Tables of Authorities. Processes: claim-by-claim weighing in the house five verdicts, with the absolute/bounded law applied to the 'unchanged' pair and the loss law applied to the lost seats (fact of absence weighed; the tradition's account of contents DESCRIBED, never weighed as contents); Pontifex weighing letter by letter, words carrying unseated letters failing closed; the house ABC battery in the readings that seat, with shuffle controls and collision census; HYBRID decomposition of every survivor; Strand C recomputation of tallies, corpus counts, hashes, streams, weighings and the census arithmetic. Outputs: this instrument entire. Tolerances: counts exact for the named tradition and counting law only — 45 / 32 print only with their compositions, the 84 only as PARTED with its enumeration NOT REACHED; dates in the Vira Nirvana Samvat conversions print with their spread and with the nirvana seat each was computed from; any seat not reached prints NOT REACHED at its coordinate, never a filled guess. Tally of record: VERIFIED 16 · PARTED 16 · DESCRIBED 3 · NOT-SEATED 0 · FAILS 1 — of 36. The zero-point pair: J-31 FAILS (absolute 'Mahavira's very words, unchanged') beside J-32 VERIFIED (the Valabhi line since the writing-down) — never merged.")

# Split Strand A: the Loss Register (SXII) renders as its own
# section (III); the rest of the audit renders at II.
_mag = MAGVS.split("## XVI. QUEUED SEATS")[0].split("## HANDOFF NOTE")[0]
_loss = ""
if "## XII. LOSS REGISTER" in _mag:
    _pre, _rest = _mag.split("## XII. LOSS REGISTER", 1)
    if "## XIII." in _rest:
        _loss, _post = _rest.split("## XIII.", 1)
        _mag_body = _pre + "## XIII." + _post
    else:
        _mag_body, _loss = _pre, _rest
else:
    _mag_body = _mag

head("II. STRAND A — THE MAGVS AUDIT (FULL SCALE OF INQUIRIES)")
render_md(_mag_body)

head("III. THE LOSS REGISTER — THE AUDIT'S OWN (STRAND A §XII, ENTIRE)")
para("The lost seats enumerated as seats. Each is marked, never vanished, never filled. 'How known' prints the strongest form in which the seat reaches this audit; nothing in this register is a text, and no entry may be cited as one. The register is this audit's own addition to the house form, ordered by the source's shape: a remnant canon is audited whole only when its absences are seated with the same care as its presences.", style="I")
render_md("## XII. LOSS REGISTER" + _loss)

head("IV. STRAND B — PONTIFEX: THE PRAKRIT SEAT-WORDS IN THE TONGUE'S OWN SEATS (THE THREE 77 FINDs)")
render_md(PONT)

head("V. STRAND B — THE ABC NOTATION ANALYSIS (BOTH FORMS FROM THE START; ARM 2 NOT-SEATED)")
abc_body = ABC.split("## V. QUEUED SEATS")[0]
render_md(abc_body)

head("VI. TABVLA — THE TABLES OF THE AUDIT")
render_md(TAB)

head("VII. VESTIGATOR — THE PROOF REPORT")
render_md(VES)

head("VIII. THE PLATE")
para("Plate I — CENSUS + LOSS + ABC (plates/PLATE-I-CENSUS-LOSS-ABC.png, 1536x2048, SHA-256 b3e400c5040a82b92b39b82ece3dd6f3354458ccaa068716410f2fd8205bdf30): the census as counting laws, the Loss Register's shape, the corpus census with the empty seat, the three 77 FINDs at their tiers, the ABC verdicts and the tally printed on the plate's face.")
pp = os.path.join(HERE, "plates", "PLATE-I-CENSUS-LOSS-ABC.png")
if os.path.exists(pp):
    pdf.add_page()
    iw = W; ih = iw * 2048 / 1536
    if ih > pdf.h - pdf.t_margin - pdf.b_margin - 14:
        ih = pdf.h - pdf.t_margin - pdf.b_margin - 14; iw = ih * 1536 / 2048
    pdf.image(pp, x=pdf.l_margin + (W - iw) / 2, w=iw, h=ih); pdf.ln(2)
    para("Plate I — The Jain Agamas: census as counting laws, the Loss Register, corpus and ABC verdicts plate.", size=9.5, style="I", align="C")

head("IX. TABLE OF AUTHORITIES (CONDENSED)")
for t in [
    "Strand A of record: CLAIMS-FROZEN.md (36 claims, frozen before weighing) and MAGVS-AUDIT.md entire, with its own Table of Authorities (the canon's own lists and frames — the Nandi and Samavayanga descriptions of the Drstivada and the Purvas, the Sthananga's ten name-forms, the Kalpa Sutra's Sthaviravali; Britannica's Jaina canon record; Paul Dundas's dating seats as reported; the Jainpedia council seats; the Drstivada and Purva records; the Satkhandagama / Kasayapahuda records; Chandra on the Agama language and Sagarmal Jain's refutation, both as reported; the stratigraphy record — Winternitz, Schubring, Ohira as reported; Khadabadi on the exegetical literature; the Jaisalmer and Patan catalogues; the SBE record, vols. 22 and 45; the Agamodaya Samiti, Jaina-Agama-Series and Terapanth edition seats). Named but NOT REACHED in Strand A, printed at its coordinates: the 84-Agama enumeration (J-02); a full collation of Mathura against Valabhi readings (J-08); Chandra's and Sagarmal Jain's monographs in full text; the Satkhandagama's Mudbidri manuscripts at first hand; any Purva fragment, anywhere — none is claimed by any well reached.",
    "Strand B of record: CORPUS-SEAT.md (GRETIL Prakrit section, five texts hashed entire, whole-tree SHA-256 67ffc183...; the Drstivada's empty seat printed as a seat; the Jain eLibrary PDFs, the Digambara corpora and the independent frequency table NOT REACHED), PONTIFEX-WEIGHING.md (the Prakrit varnamala as the tradition seats it; the seated corpus's own letter census — l at 0 tokens; Uttaradhyayana 23 in the seated corpus; the Team V Assignment SV Prakrit row; Sadratnamala 3.3 via the house Katapayadi module, the comparison bank only), ABC-ANALYSIS.md with jain_abc_battery.py, the abc_results JSONs, the 10 published streams and survivor_appendix.md (101 survivors, HYBRID-decomposed entire).",
    "Strand C of record: TABVLA.md, VESTIGATOR-REPORT.md, vestigator_checks.py (9/9 checks PASS; one comment-coordinate discrepancy printed at VESTIGATOR SII — the 72,371 figure in a Strand B code comment against the seated 72,366), make_plates.py.",
    "House law: each word weighed in its own tongue, the purpose the bridge (2026-10-07); the three-tier provenance doctrine; the HYBRID law (founder's ruling, 2026-12-08 18:33 EST, Team V Assignment SIV); the Layer Law (2026-12-08 18:38 EST) seating Section X.",
]:
    para("•  " + t, size=10.5, space=1.2)

head("X. QUEUED SEATS — THE FORWARD BLOB LEDGER (CLOSING SECTION)")
para("Seated under the Founder's Layer Law (2026-12-08 18:38 EST): 'For each layer may lead to more blobs.' Every entry below is a text or corpus the strikes actually met, lying BEYOND this source's seat. QUEUED ONLY — none is audited here, none is absorbed into any frozen claim list or battery scope. Strand A's ledger (full provenance in MAGVS-AUDIT.md SXVI):", style="I")
QJ = ["QJ-1 — The Satkhandagama as a corpus entire — six khandas, c. 6,000 sutras, with the Dhavala/Mahadhavala commentaries (Virasena, to 816 CE) and the Mudbidri manuscript line",
      "QJ-2 — The Kasayapahuda as a corpus — Gunadhara's gathas, Yativrsabha's Curni-sutras, the Jayadhavala (837 CE)",
      "QJ-3 — The Digambara canon-substitute corpora entire — Kundakunda's works (Samayasara, Pravacanasara, Niyamasara, Pancastikayasara), the four Anuyogas' twenty-plus texts, the later acarya line seated 'in place of' the Angas",
      "QJ-4 — The commentarial strata as corpora — the ten Niryuktis, eleven Bhasyas, the Curnis, the Tika line (Haribhadra, Silanka, Abhayadeva, Malayagiri), with the Digambara Dhavala trilogy beside them",
      "QJ-5 — The Tattvartha Sutra of Umasvati/Umasvamin — the one text both great traditions accept as authoritative, in Sanskrit, its two recensions and commentaries parting — a bridge-corpus seat of the first rank",
      "QJ-6 — The bhandar manuscript corpora — Jaisalmer (402 palm-leaf, 1,000+ paper), Patan (23,241 paper, 1,489 palm-leaf), Khambhat and the wider western-Indian constellation, as corpora",
      "QJ-7 — The Mudbidri Siddhanta manuscripts — the Satkhandagama/Kasayapahuda palm-leaves held under restricted custody for centuries, edited only in the 20th century (Hiralal Jain, 1939-58)",
      "QJ-8 — Hemacandra's Paristhaparvan (Sthaviravali-carita) as a corpus — the 12th-century narrative carrying the council and Bhadrabahu accounts weighed at report grade",
      "QJ-9 — The illustrated Kalpa Sutra manuscript corpus — the painted and gold-illuminated copies from the 14th century onward"]
for q in QJ: para("•  " + q, size=10.5, space=1.2)
para("Strand B's ledger (full provenance in ABC-ANALYSIS.md SV, where the entries are numbered Q1-Q7; renumbered QB7-1–QB7-7 here):", style="I")
QB7 = ["QB7-1 — The unseated Svetambara Agamas — 40 of the 45 (Angas 3-11, Sutrakrtanga book 2, the 12 Upangas, the 6 Chedasutras, the remaining Mula seats, the 10 Prakirnakas beyond Rsibhasita's seat, Nandi and Anuyogadvāra)",
       "QB7-2 — DRSTIVADA — Anga 12, with the fourteen Purvas — the empty seat; queued only as the record of the loss, no commission reaches it",
       "QB7-3 — The Satkhandagama corpus (with the Kasayaprabhrta) — Sauraseni Prakrit, the Digambara canon's root seat; not met as machine text",
       "QB7-4 — The Digambara text corpora entire — the four Anuyogas, the Karma-granthas, the commentarial seats on QB7-3",
       "QB7-5 — The commentarial text seats — the Niryukti / Bhasya / Curni / Tika layers on the seated Agamas, incl. Silanka on the Acaranga and Sutrakrtanga",
       "QB7-6 — The Jain eLibrary Agama PDFs — scanned seats, printed NOT REACHED as machine text; queued for a commission that can honestly establish a text layer",
       "QB7-7 — GRETIL's non-Agama Prakrit seats — Hala's Sattasai, Haribhadra's Dhurtakhyana, Svayambhu's Paumacariu — met in the GRETIL listing; not seated, never absorbed"]
for q in QB7: para("•  " + q, size=10.5, space=1.2)
para("End of ledger — 16 queued blobs, QJ-1–QJ-9 and QB7-1–QB7-7. Queued only; no verdict in this instrument touches any of them.")

head("XI. COLOPHON")
para("Generated 2026-12-08 under the founder's orders of the same day — the roadmap (18:30 EST) seating this program, the HYBRID ruling (18:33 EST), the Layer Law (18:38 EST) — Strand C of Source 7 of the Asian Traditions Audit Program, from the strands as seated in this folder. Composition: set in the delivered Familia faces (family-66 master for the body); characters the face lacks substituted as base transliteration + codepoint, marked in Section I — the seated corpus is roman transliteration and the face carries its diacritics entire. Exclusive authorship as the title block states. ARR/WP. Method of Science. Aim of Religion.")
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.", style="B", align="C", space=2)
para("93 — Live, Love, and let Love, Live.", style="B", align="C")

pdf.output(OUT_LOCAL); pdf.output(OUT_YOUR)
print(f"pages={pdf.page_no()} -> {OUT_LOCAL} ({os.path.getsize(OUT_LOCAL)} bytes)")
print(f"copy -> {OUT_YOUR} ({os.path.getsize(OUT_YOUR)} bytes)")

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
