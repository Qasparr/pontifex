#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# BUILD_THE_GURU_GRANTH_PDF.PY — Strand C builder for the Asian
# Traditions Audit Program, Source 6: The Guru Granth Sahib.
# Assembles the Teacher's Revision MAGVS PDF from the strands as
# seated: Strand A (MAGVS audit + Full Scale of Inquiries),
# Strand B (Pontifex with the Ik Onkar exhibit + ABC in three
# readings, ARM 2 RUNS on the DERIVED bank), TABVLA, VESTIGATOR,
# the plate, and the QUEUED SEATS ledger as the closing section.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-08 e.v. — Dies Martis, Sol in Sagittario, Anno V:xii e.n.
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: mirrors build_the_kojiki_pdf.py (Source 5 of record).
# HOUSE GOTCHA (2026-10-04): multi_cell(w=0) leaves the pen at
# the RIGHT margin — every multi_cell passes
# new_x=XPos.LMARGIN, new_y=YPos.NEXT explicitly.
# FONT NOTE, printed on the PDF's face (Section I): the Familia
# body face carries NO Gurmukhi glyphs. Every Gurmukhi character
# in the source documents is therefore substituted in this PDF
# by its transliteration (the battery's own desk transliteration
# table, ROMAN, re-entered below) plus its codepoint, in the
# form [roman U+XXXX] — marked substitution, never a silent
# tofu box, never a silent drop. (The plate carries the Ik
# Onkar glyph itself, drawn in Noto Sans Gurmukhi — no Familia
# face carries Gurmukhi — marked on the plate's face.)
# =====================================================================
import os, sys
sys.path.insert(0, os.path.expanduser("~/.local/lib/python3.12/site-packages"))
from fpdf import FPDF, XPos, YPos  # noqa: E402
from fontTools.ttLib import TTFont  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
F66 = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm-family-66")
SHELF = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm")
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
OUT_LOCAL = os.path.join(HERE, "THE-GURU-GRANTH-SAHIB-AUDIT-MAGVS.pdf")
OUT_YOUR = os.path.expanduser("~/workspace/your_files/THE-GURU-GRANTH-SAHIB-AUDIT-MAGVS.pdf")
DATE_FACE = "Dies Martis, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.)"
PURPLE = (0x4B, 0x00, 0x82); BLACK = (0x1A, 0x1A, 0x1A); GREY = (0x55, 0x55, 0x55)

_f = TTFont(os.path.join(F66, "LexStellarrvm.ttf"))
CMAP = _f.getBestCmap(); _f.close()

# The battery's desk transliteration table (gurmukhi_abc_battery.py,
# ROMAN), re-entered for the substitution law.
ROMAN = {"ੳ": "u", "ਅ": "a", "ੲ": "i", "ਸ": "s", "ਹ": "h",
         "ਕ": "k", "ਖ": "kh", "ਗ": "g", "ਘ": "gh", "ਙ": "ng",
         "ਚ": "ch", "ਛ": "chh", "ਜ": "j", "ਝ": "jh", "ਞ": "ny",
         "ਟ": "t", "ਠ": "th", "ਡ": "d", "ਢ": "dh", "ਣ": "n",
         "ਤ": "t", "ਥ": "th", "ਦ": "d", "ਧ": "dh", "ਨ": "n",
         "ਪ": "p", "ਫ": "ph", "ਬ": "b", "ਭ": "bh", "ਮ": "m",
         "ਯ": "y", "ਰ": "r", "ਲ": "l", "ਵ": "v", "ੜ": "rh", "ਲ਼": "l",
         "ਆ": "a", "ਇ": "i", "ਈ": "i", "ਉ": "u", "ਊ": "u",
         "ਏ": "e", "ਐ": "ai", "ਓ": "o", "ਔ": "au",
         "ਾ": "a", "ਿ": "i", "ੀ": "i", "ੁ": "u", "ੂ": "u",
         "ੇ": "e", "ੈ": "ai", "ੋ": "o", "ੌ": "au",
         "ਂ": "n", "ੰ": "n", "ਃ": "h",
         "੧": "1", "੨": "2", "੩": "3", "੪": "4", "੫": "5",
         "੬": "6", "੭": "7", "੮": "8", "੯": "9", "੦": "0",
         "ੴ": "Ik Onkar"}

def read_file(name):
    p = os.path.join(HERE, name)
    return open(p, encoding="utf-8", errors="replace").read() if os.path.exists(p) else None

MAGVS = read_file("MAGVS-AUDIT.md") or ""
PONT = read_file("PONTIFEX-WEIGHING.md") or ""
ABC = read_file("ABC-ANALYSIS.md") or ""
TAB = read_file("TABVLA.md") or ""
VES = read_file("VESTIGATOR-REPORT.md") or ""

def is_gur(ch):
    return 0x0A00 <= ord(ch) <= 0x0A7F or ord(ch) in (0x0964, 0x0965)

def subst_gur(s):
    """Each Gurmukhi character -> [transliteration U+XXXX]."""
    out, i = [], 0
    while i < len(s):
        if is_gur(s[i]):
            j = i
            while j < len(s) and is_gur(s[j]): j += 1
            toks = []
            for c in s[i:j]:
                r = ROMAN.get(c, "")
                toks.append(f"[{r} U+{ord(c):04X}]" if r else f"[U+{ord(c):04X}]")
            out.append(" ".join(toks)); i = j
        else:
            out.append(s[i]); i += 1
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
    s = subst_gur(s)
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
pdf.multi_cell(0, 8.5, "THE GURU GRANTH SAHIB AUDIT", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
para("A Scientific Illuminist treatment of the Sikh scripture — Source 6 of the Asian Traditions Audit Program — its two compilations, its three recensions, its census and its ragas, its opening formula and its closing catalogue, weighed claim by claim", size=11, style="I", align="C", space=3)
para("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)", size=10.5, align="C", space=1)
para(DATE_FACE + " — the program's face of record for 2026-12-08, carried from the Team V assignment and proven at Vestigator C7", size=10.5, align="C", space=1)
para("Classification: Enterprise • Educational • Research & Development\nMethod of Science, Aim of Religion", size=10.5, align="C", space=3)
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.", size=10.5, style="B", align="C", space=1)
para("All Rights Reserved without Prejudice.\nUnder the Authority of the Living Man, standing in his Reservation.", size=10.5, align="C", space=2)
rule()

head("I. THE COMMISSION AND THE FOUR-ELEMENT CONTENT TEST")
para("The Asian Traditions Audit Program runs the Arabic Scriptures Audit Program's instrument entire, per source, by a triad of strands. Source 6 is the Guru Granth Sahib (Gurmukhi Bench V-09, Cardinal S) — a text that descends not in one line but in three named recensions (Kartarpur, Banno, Damdama), whose partings are themselves evidence and are printed as partings throughout. Strand A froze 38 claims before weighing — the 'unchanged since 1708' claim frozen twice, in its absolute form (G-33) and its bounded form (G-34), so the recension evidence could fail the first without touching the second — and wrote the full MAGVS audit with the Full Scale of Inquiries. Strand B seated the corpus of record entire from the BaniDB API (source G, the standard printed edition's text): 1,430 angs, 60,403 verse lines, 465,545 words, whole-tree SHA-256 d8b070a0...; ran the Pontifex weighing in the tongue's own seats (the Painti order ATTESTED as order; the Painti-position bank DERIVED at every appearance — the same bank Team IV weighs DOWAP in; the Ik Onkar exhibit at the first rank: the digit ONE weighs 1 as a numeral, O stands outside the 35, the fused glyph NOT-SEATED in the bank; no exact bridge; VAHIGURU 79 a near miss at distance 2 from 77); and ran the ABC Notation battery in three readings — the Latin-filter form over a desk-generated transliteration stream (tier CONSTRUCTED, printed on its face; UNBUILT, 10 survivors), ARM 1 ORDER on the Painti (UNBUILT, 175 survivors), and ARM 2 VALUE on the Painti-DERIVED bank, which RUNS — the program's first VALUE arm to run, Sources 2-5 having printed ARM 2 NOT-SEATED at their coordinates — returning UNBUILT with 175 survivors, its partition verified as ARM 1's under a one-seat relabeling. All 360 survivors stand HYBRID-decomposed; RESIDUE: none; NO CATCH. Strand C (this instrument) struck the TABVLA, ran the VESTIGATOR proofing (checks C1-C9, 9/9 PASS — the tally recomputed exact, the corpus re-hashed entire, RAW == RECONSTRUCTED on all 45 streams, the Painti seats recomputed and the O-membership check passed, the relabeling claim verified from the JSONs and the streams), rendered the plate, and assembled this Teacher's Revision.")
para("FONT NOTE, printed on the face: the Familia body face set in this PDF carries no Gurmukhi glyphs. Every Gurmukhi character in the source documents is therefore printed here in substituted form — its transliteration (the battery's own desk transliteration table) plus its codepoint, as [roman U+XXXX] — a marked substitution, never a silent tofu box and never a silent drop. The characters themselves stand in the source documents in this source's folder, and the Ik Onkar glyph stands on the plate (Section VII), drawn in Noto Sans Gurmukhi — no Familia face carries Gurmukhi — marked on the plate's face.")
para("Inputs: the frozen claim list (38 claims); the corpus of record (hashed entire at seating); the recension record and the wells named in the strands' Tables of Authorities. Processes: claim-by-claim weighing in the house five verdicts, with the absolute/bounded law applied to the 'unchanged' pair; Pontifex weighing letter by letter under the printed token law; the house ABC battery in three readings with shuffle controls and collision census; HYBRID decomposition of every survivor; Strand C recomputation of tallies, corpus counts, hashes, streams, weighings and the relabeling claim. Outputs: this instrument entire. Tolerances: counts exact for the named edition and counting law only — 5,894 prints only with its grain, the raga totals 31 / 36 / 84 only with their laws, the contributor total as 36 with 35 beside it; dates in the samvat conversions print with their spread; any seat not reached prints NOT REACHED at its coordinate, never a filled guess. Tally of record: VERIFIED 21 · PARTED 15 · DESCRIBED 1 · NOT-SEATED 0 · FAILS 1 — of 38. The zero-point pair: G-33 FAILS (absolute 'unchanged since 1708') beside G-34 VERIFIED (the Damdama line since print standardization) — never merged.")

head("II. STRAND A — THE MAGVS AUDIT (FULL SCALE OF INQUIRIES)")
magvs_body = MAGVS.split("## XIII. QUEUED SEATS")[0].split("## HANDOFF NOTE")[0]
render_md(magvs_body)

head("III. STRAND B — PONTIFEX: THE GURMUKHI SEAT-WORDS IN THE TONGUE'S OWN SEATS (THE IK ONKAR EXHIBIT FIRST)")
render_md(PONT)

head("IV. STRAND B — THE ABC NOTATION ANALYSIS (BOTH FORMS FROM THE START; ARM 2 RUNS)")
abc_body = ABC.split("## V. QUEUED SEATS")[0]
render_md(abc_body)

head("V. TABVLA — THE TABLES OF THE AUDIT")
render_md(TAB)

head("VI. VESTIGATOR — THE PROOF REPORT")
render_md(VES)

head("VII. THE PLATE")
para("Plate I — CENSUS + ABC (plates/PLATE-I-CENSUS-ABC.png, 1536x2048, SHA-256 10ca451c716b366dd215a0a425ffe9d46c236d597f8068bc43049e3881c98cd6): the corpus census, the Ik Onkar exhibit, the Pontifex bank at its numbers, the three readings' verdicts, and ARM 2's RUNS coordinate printed on the plate's face.")
pp = os.path.join(HERE, "plates", "PLATE-I-CENSUS-ABC.png")
if os.path.exists(pp):
    pdf.add_page()
    iw = W; ih = iw * 2048 / 1536
    if ih > pdf.h - pdf.t_margin - pdf.b_margin - 14:
        ih = pdf.h - pdf.t_margin - pdf.b_margin - 14; iw = ih * 1536 / 2048
    pdf.image(pp, x=pdf.l_margin + (W - iw) / 2, w=iw, h=ih); pdf.ln(2)
    para("Plate I — The Guru Granth Sahib: corpus census, Ik Onkar exhibit and ABC verdicts plate.", size=9.5, style="I", align="C")

head("VIII. TABLE OF AUTHORITIES (CONDENSED)")
for t in [
    "Strand A of record: CLAIMS-FROZEN.md (38 claims, frozen before weighing) and MAGVS-AUDIT.md entire, with its own Table of Authorities (the standard edition itself; the Sikh Rehat Maryada; the Kartarpur completion note as reported; the Encyclopaedia of Sikhism seats as reported; Gurinder Singh Mann, The Making of Sikh Scripture, Oxford 2001; Jasbir Singh Mann's recension study; the Kartarpur custody record and Daljit Singh; the Pashaura Singh record; the Bhatt Vahi / Narbud Singh attestation as reported; the Gurmukhi script record; the Mool Mantar and Ragmala records; Trumpp 1877; Macauliffe 1909; Gopal Singh 1960; Manmohan Singh 1962-69; Sant Singh Khalsa). Named but NOT REACHED in Strand A, printed at its coordinates: a full published collation of the Banno Bir; the Kartarpur Bir's leaves at first hand; per-language hymn counts at a seatable grade; the 1864 lithograph process at finer than summary grade; the Bhatt Vahi manuscripts at first hand.",
    "Strand B of record: CORPUS-SEAT.md (BaniDB API source G, hashed entire, whole-tree SHA-256 d8b070a0...; the transliteration stream desk-generated, tier CONSTRUCTED; the Dasam Granth and the recension witnesses NOT REACHED as texts), PONTIFEX-WEIGHING.md (the Painti Akkhar as the tradition seats it; the Team V Assignment SV Gurmukhi row; the Team IV / DOWAP cross-seat), ABC-ANALYSIS.md with gurmukhi_abc_battery.py, the three abc_results JSONs, the 45 published streams and survivor_appendix.md (360 survivors, HYBRID-decomposed entire).",
    "Strand C of record: TABVLA.md, VESTIGATOR-REPORT.md, vestigator_checks.py (9/9 checks PASS), make_plates.py.",
    "House law: each word weighed in its own tongue, the purpose the bridge (2026-10-07); the three-tier provenance doctrine; the HYBRID law (founder's ruling, 2026-12-08 18:33 EST, Team V Assignment SIV); the Layer Law (2026-12-08 18:38 EST) seating Section IX.",
]:
    para("•  " + t, size=10.5, space=1.2)

head("IX. QUEUED SEATS — THE FORWARD BLOB LEDGER (CLOSING SECTION)")
para("Seated under the Founder's Layer Law (2026-12-08 18:38 EST): 'For each layer may lead to more blobs.' Every entry below is a text or corpus the strikes actually met, lying BEYOND this source's seat. QUEUED ONLY — none is audited here, none is absorbed into any frozen claim list or battery scope. Strand A's ledger (full provenance in MAGVS-AUDIT.md SXIII):", style="I")
QG = ["QG-1 — The Dasam Granth entire — the volume of compositions attributed to Guru Gobind Singh, its own authorship question standing open in the record",
      "QG-2 — The Sarbloh Granth — the 'All-Iron' volume attributed to Guru Gobind Singh's circle, of contested date and authorship (met at margin grade, printed as such)",
      "QG-3 — The Janamsakhi corpus entire — the birth-narrative traditions of Guru Nanak (Bala, Miharban, Adi Sakhis, Puratan lines)",
      "QG-4 — The Vars of Bhai Gurdas (Var 1-40) — the scribe of 1604 as the tradition's first exegete, his Vars called the 'key' to the Granth",
      "QG-5 — The Kartarpur Bir as a manuscript corpus — the volume entire, leaf by leaf (the codicological strike G-05's restriction defers)",
      "QG-6 — The Damdama-line birs as a manuscript corpus — incl. the 1707 copy in the Toshakhana at Nanded and Baba Deep Singh's four copies of 1726",
      "QG-7 — The Banno / Khari birs as a manuscript corpus — the rival line entire, copies of 1642-1705 and their descendants",
      "QG-8 — The Bhatt Vahis entire — the bards' genealogical scrolls, incl. the Narbud Singh entry for 1708",
      "QG-9 — The rahit-nama literature entire — the codes of conduct, with the modern Rehat Maryada as their descendant seat",
      "QG-10 — The Goindval (Mohan) pothis and the early pothi line entire — incl. GNDU Manuscript 1245 (c. 1599)",
      "QG-11 — The Gurbilas literature entire — incl. Sri Gur Pratap Suraj Granth of Kavi Santokh Singh (1843)"]
for q in QG: para("•  " + q, size=10.5, space=1.2)
para("Strand B's ledger (full provenance in ABC-ANALYSIS.md SV, where the entries are numbered Q1-Q8):", style="I")
QB6 = ["QB6-1 — The Dasam Granth — the second Granth of the tradition; a separate corpus seat, not fetched",
       "QB6-2 — The Open Granth corpus (opengranth/open-granth) — one Markdown file per ang, Gurmukhi source layer + a CC0 roman transliteration layer; a witness seat and a transliteration-dataset seat",
       "QB6-3 — The Shabad OS database (shabados/database) — the structured Gurbani database from which the BaniDB text descends",
       "QB6-4 — GurbaniDB (Sikher) — the older Gurbani database/API project, with its transliteration sets",
       "QB6-5 — The Banno witness — the Banno recension text; NOT REACHED as a text at this desk",
       "QB6-6 — The Damdama witness as a distinct text — a witness-level collation text; NOT REACHED at this desk",
       "QB6-7 — The Kartarpur witness — the Kartarpur Bir text; NOT REACHED as a text",
       "QB6-8 — The SikhLibrary dataset (Hugging Face, gated) — a large Sikh-text library carrying the Granth with the Dasam and Sarbloh Granths; gated, not fetched"]
for q in QB6: para("•  " + q, size=10.5, space=1.2)
para("End of ledger — 19 queued blobs, QG-1–QG-11 and QB6-1–QB6-8. Queued only; no verdict in this instrument touches any of them.")

head("X. COLOPHON")
para("Generated 2026-12-08 under the founder's orders of the same day — the roadmap (18:30 EST) seating this program, the HYBRID ruling (18:33 EST), the Layer Law (18:38 EST) — Strand C of Source 6 of the Asian Traditions Audit Program, from the strands as seated in this folder. Composition: set in the delivered Familia faces (family-66 master for the body; Noto Sans Gurmukhi lettering for the plate's Gurmukhi, marked there); Gurmukhi characters substituted in the body as transliteration + codepoint, marked in Section I. Exclusive authorship as the title block states. ARR/WP. Method of Science. Aim of Religion.")
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.", style="B", align="C", space=2)
para("93 — Live, Love, and let Love, Live.", style="B", align="C")

pdf.output(OUT_LOCAL); pdf.output(OUT_YOUR)
print(f"pages={pdf.page_no()} -> {OUT_LOCAL} ({os.path.getsize(OUT_LOCAL)} bytes)")
print(f"copy -> {OUT_YOUR} ({os.path.getsize(OUT_YOUR)} bytes)")

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
