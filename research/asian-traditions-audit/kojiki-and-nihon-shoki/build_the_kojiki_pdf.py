#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# BUILD_THE_KOJIKI_PDF.PY — Strand C builder for the Asian
# Traditions Audit Program, Source 5: The Kojiki & Nihon Shoki.
# Assembles the Teacher's Revision MAGVS PDF from the strands as
# seated: Strand A (MAGVS audit + Full Scale of Inquiries),
# Strand B (Pontifex with the iroha pangram exhibit + ABC, both
# forms run, ARM 2 NOT-SEATED printed at its seat), TABVLA,
# VESTIGATOR, the plate, and the QUEUED SEATS ledger as the
# closing section.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-08 e.v. — Dies Martis, Sol in Sagittario, Anno V:xii e.n.
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: mirrors build_the_analects_pdf.py (Source 4 of
# record). HOUSE GOTCHA (2026-10-04): multi_cell(w=0) leaves the
# pen at the RIGHT margin — every multi_cell passes
# new_x=XPos.LMARGIN, new_y=YPos.NEXT explicitly.
# FONT NOTE, printed on the PDF's face (Section I): the Familia
# body face carries NO CJK/kana glyphs. Every Japanese character
# in the source documents is therefore substituted in this PDF
# by its romaji reading (pykakasi 2.3.0 Hepburn, the corpus's own
# romanization seat) plus its codepoint, in the form
# [romaji U+XXXX] — marked substitution, never a silent tofu box,
# never a silent drop. (The plate, drawn in the Familia Japanese
# face, carries the characters themselves.) The ABC survivor
# appendix (9 survivors, HYBRID-decomposed) is carried entire in
# Section IV.
# =====================================================================
import os, sys
sys.path.insert(0, os.path.expanduser("~/.local/lib/python3.12/site-packages"))
from fpdf import FPDF, XPos, YPos  # noqa: E402
from fontTools.ttLib import TTFont  # noqa: E402
import pykakasi  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
F66 = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm-family-66")
SHELF = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm")
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
OUT_LOCAL = os.path.join(HERE, "THE-KOJIKI-AND-NIHON-SHOKI-AUDIT-MAGVS.pdf")
OUT_YOUR = os.path.expanduser("~/workspace/your_files/THE-KOJIKI-AND-NIHON-SHOKI-AUDIT-MAGVS.pdf")
DATE_FACE = "Dies Martis, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.)"
PURPLE = (0x4B, 0x00, 0x82); BLACK = (0x1A, 0x1A, 0x1A); GREY = (0x55, 0x55, 0x55)

_f = TTFont(os.path.join(F66, "LexStellarrvm.ttf"))
CMAP = _f.getBestCmap(); _f.close()
_KKS = pykakasi.kakasi()
_ROMAJI = {}
def romaji_of(ch):
    if ch not in _ROMAJI:
        try:
            parts = _KKS.convert(ch)
            _ROMAJI[ch] = parts[0]["hepburn"] if parts else ""
        except Exception:
            _ROMAJI[ch] = ""
    return _ROMAJI[ch]

def read_file(name):
    p = os.path.join(HERE, name)
    return open(p, encoding="utf-8", errors="replace").read() if os.path.exists(p) else None

MAGVS = read_file("MAGVS-AUDIT.md") or ""
PONT = read_file("PONTIFEX-WEIGHING.md") or ""
ABC = read_file("ABC-ANALYSIS.md") or ""
TAB = read_file("TABVLA.md") or ""
VES = read_file("VESTIGATOR-REPORT.md") or ""

def is_jp(ch):
    o = ord(ch)
    return (0x4E00 <= o <= 0x9FFF or 0x3400 <= o <= 0x4DBF or 0xF900 <= o <= 0xFAFF
            or 0x3040 <= o <= 0x30FF or 0x31F0 <= o <= 0x31FF)

def subst_jp(s):
    """Each Japanese character -> [romaji U+XXXX]; runs of
    characters are substituted character by character."""
    out, i = [], 0
    while i < len(s):
        if is_jp(s[i]):
            j = i
            while j < len(s) and is_jp(s[j]): j += 1
            run = s[i:j]
            toks = []
            for c in run:
                r = romaji_of(c)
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
    s = subst_jp(s)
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
pdf.multi_cell(0, 8.5, "THE KOJIKI & NIHON SHOKI AUDIT", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
para("A Scientific Illuminist treatment of the Kojiki & Nihon Shoki — Source 5 of the Asian Traditions Audit Program — weighed claim by claim, number by number, kana by kana", size=11, style="I", align="C", space=3)
para("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)", size=10.5, align="C", space=1)
para(DATE_FACE + " — the program's face of record for 2026-12-08, carried from the Team V assignment and proven at Vestigator C7", size=10.5, align="C", space=1)
para("Classification: Enterprise • Educational • Research & Development\nMethod of Science, Aim of Religion", size=10.5, align="C", space=3)
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.", size=10.5, style="B", align="C", space=1)
para("All Rights Reserved without Prejudice.\nUnder the Authority of the Living Man, standing in his Reservation.", size=10.5, align="C", space=2)
rule()

head("I. THE COMMISSION AND THE FOUR-ELEMENT CONTENT TEST")
para("The Asian Traditions Audit Program runs the Arabic Scriptures Audit Program's instrument entire, per source, by a triad of strands. Source 5 is the Kojiki & Nihon Shoki — the Kiki (Japanese Bench V-06 + V-26), two works printed as two at every coordinate: the Kojiki (presented 712) and the Nihon Shoki (completed 720). Strand A froze 38 claims before weighing and wrote the full MAGVS audit with the Full Scale of Inquiries, under this source's preface law: claims resting on O no Yasumaro's preface alone verify as the preface's claims of record, the preface being a witness testifying about itself. Strand B seated TWO corpora, printed as two seats — Seat 1, the zh.wikisource kanbun / man'yogana original stream (Kojiki 3 volumes, 46,687 cleaned CJK characters; Nihon Shoki ALL 30 volumes, 183,624 cleaned characters; whole-tree SHA-256 65b7c90c...; the stream carries ZERO kana), and Seat 2, the Aozora Takeda ruby Kojiki (524,105 bytes), the kana-bearing seat for ARM 1 only — ran the Pontifex weighing in the banks that honestly exist for the tongue (the iroha order ATTESTED as order, its pangram verified mechanically — 47 kana, each exactly once; a position bank DERIVED from it; the kanji names weighed only as a labelled Chinese-bank comparison), and ran the ABC Notation battery in both forms from the start — the Latin-filter form over a modern romanization seat (UNBUILT; 9 survivors, all HYBRID-decomposed, RESIDUE none, NO CATCH), ARM 1 ORDER on the iroha over the kana seat (UNBUILT; 0 survivors; its Nihon Shoki coordinate NOT REACHED), ARM 2 VALUE printing NOT-SEATED for Japanese at its coordinate. Strand C (this instrument) struck the TABVLA, ran the VESTIGATOR proofing (checks C1-C8, 8/8 PASS — the pangram re-verified 47/47/exactly-once, the cleaned-char recounts reproduced exact, RAW == RECONSTRUCTED on the 12 published streams), rendered the plate, and assembled this Teacher's Revision.")
para("FONT NOTE, printed on the face: the Familia body face set in this PDF carries no CJK or kana glyphs. Every Japanese character in the source documents is therefore printed here in substituted form — its romaji reading (pykakasi 2.3.0 Hepburn, the corpus's own romanization seat) plus its codepoint, as [romaji U+XXXX] — a marked substitution, never a silent tofu box and never a silent drop. The characters themselves stand in the source documents in this source's folder, and on the plate (Section VII), which is drawn in the Familia Japanese face that carries them.")
para("Inputs: the frozen claim list (38 claims); the corpora of record (two seats, hashed entire at seating; the Unihan instrument seat of Source 3, ATTESTED, for the labelled comparison only); the editions and wells named in the strands' Tables of Authorities. Processes: claim-by-claim weighing in the house five verdicts; Pontifex weighing kana by kana with the unseated-letter law applied in the open (one PARTIAL sum, its letters named and counted); the house ABC battery in two readings run (the third printed NOT-SEATED) with shuffle controls and collision census; HYBRID decomposition of every survivor; Strand C recomputation of tallies, corpus counts, hashes, streams, the pangram and the weighings. Outputs: this instrument entire. Tolerances: counts exact for the named work and convention only; dates before the 6th century CE printed as the texts' computed frame or as scholarly ranges, never as settled points; any seat not reached prints NOT REACHED at its coordinate, never a filled guess. Tally of record: VERIFIED 25 · PARTED 7 · DESCRIBED 5 · NOT-SEATED 0 · FAILS 1 — of 38. The zero-point pair: K-21 DESCRIBED (the texts' own Jinmu arithmetic, complete) beside K-22 FAILS (660 BCE as history, unseated at three coordinates) — never merged.")

head("II. STRAND A — THE MAGVS AUDIT (FULL SCALE OF INQUIRIES)")
magvs_body = MAGVS.split("## XIII. QUEUED SEATS")[0].split("## HANDOFF NOTE")[0]
render_md(magvs_body)

head("III. STRAND B — PONTIFEX: THE JAPANESE SEAT-WORDS IN THE BANKS THAT EXIST FOR THE TONGUE (THE IROHA PANGRAM EXHIBIT FIRST)")
render_md(PONT)

head("IV. STRAND B — THE ABC NOTATION ANALYSIS (BOTH FORMS FROM THE START)")
abc_body = ABC.split("## V. QUEUED SEATS")[0]
render_md(abc_body)

head("V. TABVLA — THE TABLES OF THE AUDIT")
render_md(TAB)

head("VI. VESTIGATOR — THE PROOF REPORT")
render_md(VES)

head("VII. THE PLATE")
para("Plate I — CORPVS + ABC (plates/PLATE-I-CORPVS-ABC.png, 1536x2048, SHA-256 58d044454024ec2571aafc1f0f0d8cffc42141b7f51d255da46c1d90c6cf1afb): the two corpus seats printed as two, the iroha pangram exhibit, the readings' verdicts at their numbers, and the NOT REACHED seats printed on the plate's face.")
pp = os.path.join(HERE, "plates", "PLATE-I-CORPVS-ABC.png")
if os.path.exists(pp):
    pdf.add_page()
    iw = W; ih = iw * 2048 / 1536
    if ih > pdf.h - pdf.t_margin - pdf.b_margin - 14:
        ih = pdf.h - pdf.t_margin - pdf.b_margin - 14; iw = ih * 1536 / 2048
    pdf.image(pp, x=pdf.l_margin + (W - iw) / 2, w=iw, h=ih); pdf.ln(2)
    para("Plate I — The Kojiki & Nihon Shoki: corpus census, pangram exhibit and ABC verdicts plate.", size=9.5, style="I", align="C")

head("VIII. TABLE OF AUTHORITIES (CONDENSED)")
for t in [
    "Strand A of record: CLAIMS-FROZEN.md (38 claims, frozen before weighing) and MAGVS-AUDIT.md entire, with its own Table of Authorities (the Kojiki preface as reported; the Nihon Shoki; the Shoku Nihongi, Yoro 4 entry; Chamberlain 1882, introduction; Aston 1896; Philippi 1968; Heldt 2014 on the Yamaguchi-Konoshi 1997 base; Britannica, Japanese chronology; the Cambridge History of Japanese Literature seat; the Old Japanese corpus record; the 1979 Konose excavation and epitaph record; the Shinpukuji-bon and National Treasures / e-Museum manuscript records; the Kojiki-den and Norinaga records; the DIJ Foundation Day record; the Tsuda Sokichi record; Brownlee as reported). Named but NOT REACHED in Strand A, printed at its coordinates: a total census of the Nihon Shoki's issuo variant notes (feature and per-episode maximum 11 reached; no total); a total Kojiki character count at a seatable grade in Strand A's wells (Strand B's counted seat prints beside K-10 in the TABVLA).",
    "Strand B of record: CORPUS-SEAT.md (Seat 1 zh.wikisource, hashed entire, whole-tree SHA-256 65b7c90c...; Seat 2 Aozora Takeda ruby Kojiki; the Kokushi Taikei stubs and the JTI seat NOT REACHED at their coordinates), PONTIFEX-WEIGHING.md (the iroha poem as the tradition seats it; the gojuon table; the Unihan Database via Source 3's seated copy, the comparison bank's facts only), ABC-ANALYSIS.md with japanese_abc_battery.py, the three abc_results JSONs and the 12 published streams; pykakasi 2.3.0 (the romanization seat, at its printed tier).",
    "Strand C of record: TABVLA.md, VESTIGATOR-REPORT.md, vestigator_checks.py (8/8 checks PASS), make_plates.py.",
    "House law: each word weighed in its own tongue, the purpose the bridge (2026-10-07); the three-tier provenance doctrine; the HYBRID law (founder's ruling, 2026-12-08 18:33 EST, Team V Assignment SIV); the Layer Law (2026-12-08 18:38 EST) seating Section IX.",
]:
    para("•  " + t, size=10.5, space=1.2)

head("IX. QUEUED SEATS — THE FORWARD BLOB LEDGER (CLOSING SECTION)")
para("Seated under the Founder's Layer Law (2026-12-08 18:38 EST): 'For each layer may lead to more blobs.' Every entry below is a text or corpus the strikes actually met, lying BEYOND this source's seat. QUEUED ONLY — none is audited here, none is absorbed into any frozen claim list or battery scope. Strand A's ledger (full provenance in MAGVS-AUDIT.md SXIII):", style="I")
QK = ["QK-1 — The Fudoki corpus entire — the Izumo no Kuni Fudoki (733) nearly complete, with the surviving Harima, Hizen, Bungo and Hitachi gazetteers and the fragment-quotations of the rest",
      "QK-2 — The Shoku Nihongi (797) entire — the second national history, covering 697-791",
      "QK-3 — The Six National Histories (Rikkokushi) line entire, beyond the first — Nihon Koki, Shoku Nihon Koki, Nihon Montoku Tenno Jitsuroku, Nihon Sandai Jitsuroku, with the Shoku Nihongi (QK-2) at its head",
      "QK-4 — The Man'yoshu corpus entire — 4,500-plus poems in 20 books, c. 759",
      "QK-5 — The Engishiki (927) entire — the compendium of court and shrine procedure, 50 volumes",
      "QK-6 — The Kogo Shui (807) — the Imbe house's counter-history",
      "QK-7 — The Norito corpus — the ritual prayers inside the Engishiki (Book 8), 27 norito in the common census (entered separately from its container, QK-5, the double entry printed as such)",
      "QK-8 — The Sendai Kuji Hongi (Kujiki) — the forgery-question corpus seat of its own (claimed 7th-century authorship, seated by the modern record as a Heian-period forgery, possibly preserving genuine early material in parts)",
      "QK-9 — The Baekje source records cited inside the Nihon Shoki — the Kudara-ki and its sibling Paekche documents, lost except as quoted there",
      "QK-10 — The lost-source seat entire — Teiki, Kyuji (K-08) and Tennoki, Kokki (K-09), with the Nihon Shoki's lost genealogy volume (K-15) — a marked seat with no corpus, entered so the losses stand in the register, never vanished"]
for q in QK: para("•  " + q, size=10.5, space=1.2)
para("Strand B's ledger (full provenance in ABC-ANALYSIS.md SV, where the entries are numbered Q1-Q7):", style="I")
QB5 = ["QB5-1 — The Fudoki texts (Izumo, Harima, Bungo, Hizen, Hitachi) — a separate early-prose seat; queued by name, never absorbed",
       "QB5-2 — The Man'yoshu corpus — the song-corpus seat entire; not fetched",
       "QB5-3 — The kana-bearing editions as separate seats — a kana-bearing Nihon Shoki (the coordinate ARM 1 printed NOT REACHED) and further kana-bearing Kojiki editions beside the Takeda seat",
       "QB5-4 — The JTI corpus entire (Japanese Text Initiative, University of Virginia /etext) — met by probe; queued entire as a library seat",
       "QB5-5 — The Kokushi Taikei transcriptions (the NDL seats named on the ja.wikisource stubs) — not reached; queued, never substituted for Seat 1",
       "QB5-6 — The Nihon Shoki Shiki — the zh.wikisource commentary pages met in the prefix listing; not fetched",
       "QB5-7 — The standalone Kojiki preface pages as separate seats (the two preface pages at Seat 1) — seated as files, not run as units; queued as independent witnesses"]
for q in QB5: para("•  " + q, size=10.5, space=1.2)
para("End of ledger — 17 queued blobs, QK-1–QK-10 and QB5-1–QB5-7. Queued only; no verdict in this instrument touches any of them.")

head("X. COLOPHON")
para("Generated 2026-12-08 under the founder's orders of the same day — the roadmap (18:30 EST) seating this program, the HYBRID ruling (18:33 EST), the Layer Law (18:38 EST) — Strand C of Source 5 of the Asian Traditions Audit Program, from the strands as seated in this folder. Composition: set in the delivered Familia faces (family-66 master for the body; DejaVu Sans lettering and the Familia Japanese face on the plate); Japanese characters substituted in the body as romaji + codepoint, marked in Section I. Exclusive authorship as the title block states. ARR/WP. Method of Science. Aim of Religion.")
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.", style="B", align="C", space=2)
para("93 — Live, Love, and let Love, Live.", style="B", align="C")

pdf.output(OUT_LOCAL); pdf.output(OUT_YOUR)
print(f"pages={pdf.page_no()} -> {OUT_LOCAL} ({os.path.getsize(OUT_LOCAL)} bytes)")
print(f"copy -> {OUT_YOUR} ({os.path.getsize(OUT_YOUR)} bytes)")
