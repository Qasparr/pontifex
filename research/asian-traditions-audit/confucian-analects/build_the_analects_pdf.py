#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# BUILD_THE_ANALECTS_PDF.PY — Strand C builder for the Asian
# Traditions Audit Program, Source 4: The Confucian Analects.
# Assembles the Teacher's Revision MAGVS PDF from the strands as
# seated: Strand A (MAGVS audit + Full Scale of Inquiries, with the
# Five Classics seat lifted into its own section), Strand B
# (Pontifex + ABC, both forms run, ARM 2 NOT-SEATED printed at its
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
# MECHANISM: mirrors build_the_daodejing_pdf.py (Source 3 of
# record). HOUSE GOTCHA (2026-10-04): multi_cell(w=0) leaves the
# pen at the RIGHT margin — every multi_cell passes
# new_x=XPos.LMARGIN, new_y=YPos.NEXT explicitly.
# FONT NOTE, printed on the PDF's face (Section I): the Familia
# body face carries NO CJK glyphs. Every Chinese character in the
# source documents is therefore substituted in this PDF by its
# pinyin reading (pypinyin 0.55.0, the corpus's own romanization
# seat) plus its codepoint, in the form [pinyin U+XXXX] — marked
# substitution, never a silent tofu box, never a silent drop.
# (The plate, drawn in the Familia Japanese face, carries the
# characters themselves.) The ABC survivor appendix (no survivors
# in either reading) is carried entire in Section V.
# =====================================================================
import os, sys
sys.path.insert(0, os.path.expanduser("~/.local/lib/python3.12/site-packages"))
from fpdf import FPDF, XPos, YPos  # noqa: E402
from fontTools.ttLib import TTFont  # noqa: E402
from pypinyin import lazy_pinyin  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
F66 = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm-family-66")
SHELF = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm")
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
OUT_LOCAL = os.path.join(HERE, "THE-CONFUCIAN-ANALECTS-AUDIT-MAGVS.pdf")
OUT_YOUR = os.path.expanduser("~/workspace/your_files/THE-CONFUCIAN-ANALECTS-AUDIT-MAGVS.pdf")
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

def is_cjk(ch):
    o = ord(ch)
    return 0x4E00 <= o <= 0x9FFF or 0x3400 <= o <= 0x4DBF or 0xF900 <= o <= 0xFAFF

def subst_cjk(s):
    """Each CJK character -> [pinyin U+XXXX]; runs of characters are
    substituted character by character, spaces between tokens."""
    out, i = [], 0
    while i < len(s):
        if is_cjk(s[i]):
            j = i
            while j < len(s) and is_cjk(s[j]): j += 1
            run = s[i:j]
            py = lazy_pinyin(run)
            toks = [f"[{p} U+{ord(c):04X}]" if p else f"[U+{ord(c):04X}]"
                    for c, p in zip(run, py + [""] * (len(run) - len(py)))]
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
    s = subst_cjk(s)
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
pdf.multi_cell(0, 8.5, "THE CONFUCIAN ANALECTS AUDIT", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
para("A Scientific Illuminist treatment of the Confucian Analects — Source 4 of the Asian Traditions Audit Program — weighed claim by claim, number by number, character by character, with the Five Classics seat printed beside it", size=11, style="I", align="C", space=3)
para("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)", size=10.5, align="C", space=1)
para(DATE_FACE + " — the program's face of record for 2026-12-08, carried from the Team V assignment and proven at Vestigator C6", size=10.5, align="C", space=1)
para("Classification: Enterprise • Educational • Research & Development\nMethod of Science, Aim of Religion", size=10.5, align="C", space=3)
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.", size=10.5, style="B", align="C", space=1)
para("All Rights Reserved without Prejudice.\nUnder the Authority of the Living Man, standing in his Reservation.", size=10.5, align="C", space=2)
rule()

head("I. THE COMMISSION AND THE FOUR-ELEMENT CONTENT TEST")
para("The Asian Traditions Audit Program runs the Arabic Scriptures Audit Program's instrument entire, per source, by a triad of strands. Source 4 is the Confucian Analects (Confucian Bench V-05), with the Five Classics seat printed beside it — named, scoped, not silently audited (Section III). Strand A froze 37 claims before weighing and wrote the full MAGVS audit with the Full Scale of Inquiries. Strand B seated the corpus of record on the Wikisource road after the ctext roads printed NOT REACHED (the received Analects, 20 pian, 501 sections, 15,948 Han characters; Dingzhou NOT REACHED), ran the Pontifex weighing in the bank that honestly exists for the tongue (the character seats ATTESTED from the Unihan dictionary seat, reused from Source 3 with the copy printed byte-identical; a stroke-count bank DERIVED from those facts), and ran the ABC Notation battery in both forms from the start — the Latin-filter form over a modern pinyin seat, ARM 1 ORDER on the Kangxi radical order, ARM 2 VALUE printing NOT-SEATED for Chinese at its coordinate — with the repeat field decomposed whole under the founder's HYBRID law: no survivors, RESIDUE none, NO CATCH. Strand C (this instrument) struck the TABVLA, ran the VESTIGATOR proofing (checks C1–C7, 7/7 PASS, the 15,948 / 501 recount reproduced exact), rendered the plate, and assembled this Teacher's Revision.")
para("FONT NOTE, printed on the face: the Familia body face set in this PDF carries no CJK glyphs. Every Chinese character in the source documents is therefore printed here in substituted form — its pinyin reading (pypinyin 0.55.0, the corpus's own romanization seat) plus its codepoint, as [pinyin U+XXXX] — a marked substitution, never a silent tofu box and never a silent drop. The characters themselves stand in the source documents in this source's folder, and on the plate (Section VIII), which is drawn in a face that carries them.")
para("Inputs: the frozen claim list (37 claims); the corpus of record (Wikisource seat, hashed entire at seating; the Unihan instrument seat, ATTESTED, reused from Source 3 with the copy printed); the editions and wells named in the strands' Tables of Authorities. Processes: claim-by-claim weighing in the house five verdicts; Pontifex weighing character by character; the house ABC battery in two readings run (the third printed NOT-SEATED) with shuffle controls and collision census; HYBRID decomposition of the whole repeat field; Strand C recomputation of tallies, corpus counts, hashes, streams and weighings. Outputs: this instrument entire. Tolerances: counts exact for the named recension and convention only; dates printed as ranges or with their question marks; any seat not reached prints NOT REACHED at its coordinate, never a filled guess. Tally of record: VERIFIED 27 · PARTED 8 · DESCRIBED 0 · NOT-SEATED 0 · FAILS 2 — of 37. The census coordinates: sections 494 / 501 / 512 by edition and characters c. 12,000–16,000 in Strand A's spread, with Strand B's counted 15,948 / 501 printed beside them, none smoothed. The Five Classics seat carries no frozen claims and enters no tally.")

head("II. STRAND A — THE MAGVS AUDIT (FULL SCALE OF INQUIRIES)")
_magvs_full = MAGVS.split("## XIII. QUEUED SEATS")[0]
_seat_start = _magvs_full.find("## VII. THE FIVE CLASSICS SEAT")
_seat_end = _magvs_full.find("## VIII. CANONIZATION")
FIVE_CLASSICS = _magvs_full[_seat_start:_seat_end] if _seat_start >= 0 and _seat_end > _seat_start else ""
magvs_body = (_magvs_full[:_seat_start] + _magvs_full[_seat_end:]) if FIVE_CLASSICS else _magvs_full
para("Note of arrangement, printed on the face: Strand A's Section VII — the Five Classics seat — is lifted entire into Section III of this instrument, where it stands as its own section under the assignment's seat law. Nothing is reworded; the seat's text below is Strand A's, verbatim.", style="I")
render_md(magvs_body)

head("III. THE FIVE CLASSICS SEAT — PRINTED, NAMED, SCOPED, NOT AUDITED")
render_md(FIVE_CLASSICS)

head("IV. STRAND B — PONTIFEX: THE CHINESE SEAT-WORDS IN THE BANKS THAT EXIST FOR THE TONGUE")
render_md(PONT)

head("V. STRAND B — THE ABC NOTATION ANALYSIS (BOTH FORMS FROM THE START)")
abc_body = ABC.split("## V. QUEUED SEATS")[0]
render_md(abc_body)

head("VI. TABVLA — THE TABLES OF THE AUDIT")
render_md(TAB)

head("VII. VESTIGATOR — THE PROOF REPORT")
render_md(VES)

head("VIII. THE PLATE")
para("Plate I — CORPVS + ABC (plates/PLATE-I-CORPVS-ABC.png, 1536x2048, SHA-256 afa7e1c898fc151426b14264954ede48eb184b198e3423fb215f6659777cf82e): the corpus census and the readings' verdicts at their numbers, with the census-coordinate spread, ARM 2's NOT-SEATED seat and the NOT REACHED seats printed on the plate's face.")
pp = os.path.join(HERE, "plates", "PLATE-I-CORPVS-ABC.png")
if os.path.exists(pp):
    pdf.add_page()
    iw = W; ih = iw * 2048 / 1536
    if ih > pdf.h - pdf.t_margin - pdf.b_margin - 14:
        ih = pdf.h - pdf.t_margin - pdf.b_margin - 14; iw = ih * 1536 / 2048
    pdf.image(pp, x=pdf.l_margin + (W - iw) / 2, w=iw, h=ih); pdf.ln(2)
    para("Plate I — The Confucian Analects: corpus census and ABC verdicts plate.", size=9.5, style="I", align="C")

head("IX. TABLE OF AUTHORITIES (CONDENSED)")
for t in [
    "Strand A of record: CLAIMS-FROZEN.md (37 claims, frozen before weighing) and MAGVS-AUDIT.md entire, with its own Table of Authorities (Shiji 47 and Hanshu (Ban Gu); Hou Hanshu, Cai Yong biography; He Yan's Lunyu jijie preface tradition; SEP Confucius; Britannica, Confucius; chinaknowledge Lunyu; Dingzhou Han mu zhujian Lunyu, Wenwu 1997, and van Els 2018; Cui Shu, Ito Jinsai, Waley 1938; Brooks & Brooks 1998 with the Slingerland/Brooks exchange, Philosophy East and West 50:1, 2000, the Watson record and Kim & Csikszentmihalyi; Legge, The Chinese Classics vol. 1, 1861/rev. 1893; Lau 1979; Ames & Rosemont 1998; Slingerland 2003). Named but NOT REACHED in Strand A, printed at its coordinates: the Dingzhou publication in its own volume; the P'yongyang Analects in a named edition; Cheng Shude's Lunyu jishi in full; Makeham's stratigraphy work in its own pages.",
    "Strand B of record: CORPUS-SEAT.md (Wikisource seat, hashed entire; ctext and Dingzhou NOT REACHED at their coordinates), PONTIFEX-WEIGHING.md (the Unihan Database, unicode.org UCD — kRSUnicode / kTotalStrokes, the ATTESTED dictionary seat, fetched by Source 3 and reused here with the copy printed byte-identical), ABC-ANALYSIS.md with chinese_abc_battery.py, the three abc_results JSONs and the 40 published streams; pypinyin 0.55.0 (the romanization seat, at its printed tier).",
    "Strand C of record: TABVLA.md, VESTIGATOR-REPORT.md, vestigator_checks.py (6/6 scripted checks PASS; C7 the plate), make_plates.py.",
    "House law: each word weighed in its own tongue, the purpose the bridge (2026-10-07); the three-tier provenance doctrine; the HYBRID law (founder's ruling, 2026-12-08 18:33 EST, Team V Assignment §IV); the Layer Law (2026-12-08 18:38 EST) seating Section X.",
]:
    para("•  " + t, size=10.5, space=1.2)

head("X. QUEUED SEATS — THE FORWARD BLOB LEDGER (CLOSING SECTION)")
para("Seated under the Founder's Layer Law (2026-12-08 18:38 EST): 'For each layer may lead to more blobs.' Every entry below is a text or corpus the strikes actually met, lying BEYOND this source's seat. QUEUED ONLY — none is audited here, none is absorbed into any frozen claim list or battery scope. The Five Classics enter as five separate corpus blobs (QC-1–QC-5), per the assignment's seat law; the Liji's double entry (QC-3, QC-10) is deliberate and printed as such. Strand A's ledger (full provenance in MAGVS-AUDIT.md §XIII):", style="I")
QC = ["QC-1 — The Shijing (Classic of Poetry) entire — 305 poems + six title-only pieces",
      "QC-2 — The Shujing (Classic of Documents / Shangshu) entire, incl. the Old Text chapters' authenticity problem",
      "QC-3 — The Liji (Record of Rites) as one of the Five Classics",
      "QC-4 — The Yijing (Classic of Changes) entire, incl. the Ten Wings stratum",
      "QC-5 — The Chunqiu (Spring and Autumn Annals) entire, with its three commentaries (Zuozhuan, Gongyang, Guliang)",
      "QC-6 — The Dingzhou Analects corpus entire — the full charred-strip manuscript as published (Wenwu, 1997), strip by strip",
      "QC-7 — The Kongzi Jiayu (School Sayings of Confucius)",
      "QC-8 — The Mengzi (Mencius) corpus entire — seven books",
      "QC-9 — The Xunzi corpus entire",
      "QC-10 — The Liji entire — as a corpus in its own right, beyond its Five-Classics seat (QC-3)",
      "QC-11 — The stone-classics inscription corpus — the Xiping stelae entire (46 stelae, c. 200,000 characters, seven texts) and the later stone-classics line (Zhengshi, Kaicheng)",
      "QC-12 — The P'yongyang Analects — the second Han bamboo Lunyu, from the tomb at Rakrang, P'yongyang, closed c. 50 BCE",
      "QC-13 — The Haihunhou Analects fragments — bamboo strips from the tomb of Liu He, Marquis of Haihun (d. 59 BCE), incl. the reported Zhidao chapter",
      "QC-14 — The Warring States sayings manuscripts — the Shanghai Museum Zhongni Said / Wangjiazui Kongzi Said materials and the Guodian Confucian texts",
      "QC-15 — The Kongcongzi (Collected Sayings of the Kong Family)",
      "QC-16 — He Yan's Lunyu jijie as a commentary corpus entire — the eight gathered commentators as a corpus"]
for q in QC: para("•  " + q, size=10.5, space=1.2)
para("Strand B's ledger (full provenance in ABC-ANALYSIS.md §V, where the entries are numbered Q1–Q11):", style="I")
QB4 = ["QB4-1 — The ctext.org seat of the Analects — queued for an authenticated road",
       "QB4-2 — The Dingzhou bamboo Analects (the Han-tomb bamboo-slip Analects) — NOT REACHED at its coordinate",
       "QB4-3 — The Five Classics set (Shijing, Shangshu, Liji, Zhouyi, Chunqiu) — named and scoped beside the Analects seat, not fetched as corpora",
       "QB4-4 — The Mengzi — met as a named Four Books seat, not fetched",
       "QB4-5 — The Xunzi — queued by name only, not met as a text in any fetch of Strand B",
       "QB4-6 — Daxue and Zhongyong (the other two of the Four Books) — met as named seats, not fetched",
       "QB4-7 — The commentarial seat — Lunyu Zhushu (He Yan's Jijie as its base with the later Shu) — linked at every pian page, never fetched",
       "QB4-8 — The Zheng Xuan commentary line (on the Zhang Hou Lun base) and He Yan's Jijie line as named commentarial seats",
       "QB4-9 — The Qi Lun / Gu Lun / Lu Lun seats (the lost Qi 22 pian, Gu 21 pian and Lu 20 pian Analects of the Han record) — queued by name, never reconstructed",
       "QB4-10 — The Unihan database (unicode.org UCD, Unihan.zip) — a seated instrument-blob",
       "QB4-11 — Lunyu Xushuo and Lunyu Quanlan (the seated index's preface page and its transclusion page) — furniture seats, neither seated as corpus"]
for q in QB4: para("•  " + q, size=10.5, space=1.2)
para("End of ledger — 27 queued blobs, QC-1–QC-16 and QB4-1–QB4-11. Queued only; no verdict in this instrument touches any of them.")

head("XI. COLOPHON")
para("Generated 2026-12-08 under the founder's orders of the same day — the roadmap (18:30 EST) seating this program, the HYBRID ruling (18:33 EST), the Layer Law (18:38 EST) — Strand C of Source 4 of the Asian Traditions Audit Program, from the strands as seated in this folder. Composition: set in the delivered Familia faces (family-66 master for the body; DejaVu Sans lettering and the Familia Japanese face on the plate); Chinese characters substituted in the body as pinyin + codepoint, marked in Section I. Exclusive authorship as the title block states. ARR/WP. Method of Science. Aim of Religion.")
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.", style="B", align="C", space=2)
para("93 — Live, Love, and let Love, Live.", style="B", align="C")

pdf.output(OUT_LOCAL); pdf.output(OUT_YOUR)
print(f"pages={pdf.page_no()} -> {OUT_LOCAL} ({os.path.getsize(OUT_LOCAL)} bytes)")
print(f"copy -> {OUT_YOUR} ({os.path.getsize(OUT_YOUR)} bytes)")
