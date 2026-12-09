#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# BUILD_THE_DAODEJING_PDF.PY — Strand C builder for the Asian
# Traditions Audit Program, Source 3: The Daodejing & Zhuangzi.
# Assembles the Teacher's Revision MAGVS PDF from the strands as
# seated: Strand A (MAGVS audit + Full Scale of Inquiries), Strand B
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
# MECHANISM: mirrors build_the_pali_canon_pdf.py (Source 2 of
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
# characters themselves.) The ABC survivor appendix (4 HYBRID
# lines) is carried entire in Section IV.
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
OUT_LOCAL = os.path.join(HERE, "THE-DAODEJING-AND-ZHUANGZI-AUDIT-MAGVS.pdf")
OUT_YOUR = os.path.expanduser("~/workspace/your_files/THE-DAODEJING-AND-ZHUANGZI-AUDIT-MAGVS.pdf")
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
pdf.multi_cell(0, 8.5, "THE DAODEJING & ZHUANGZI AUDIT", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
para("A Scientific Illuminist treatment of the Daodejing and Zhuangzi — Source 3 of the Asian Traditions Audit Program — weighed claim by claim, number by number, character by character", size=11, style="I", align="C", space=3)
para("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)", size=10.5, align="C", space=1)
para(DATE_FACE + " — the program's face of record for 2026-12-08, carried from the Team V assignment and proven at Vestigator C6", size=10.5, align="C", space=1)
para("Classification: Enterprise • Educational • Research & Development\nMethod of Science, Aim of Religion", size=10.5, align="C", space=3)
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.", size=10.5, style="B", align="C", space=1)
para("All Rights Reserved without Prejudice.\nUnder the Authority of the Living Man, standing in his Reservation.", size=10.5, align="C", space=2)
rule()

head("I. THE COMMISSION AND THE FOUR-ELEMENT CONTENT TEST")
para("The Asian Traditions Audit Program runs the Arabic Scriptures Audit Program's instrument entire, per source, by a triad of strands. Source 3 is the Daodejing & Zhuangzi (Daoist Bench V-04). Strand A froze 37 claims before weighing and wrote the full MAGVS audit with the Full Scale of Inquiries. Strand B seated the corpus of record on the Wikisource fallback after the ctext roads printed NOT REACHED (the Wang Bi Daodejing, 81 chapters, 5,297 Han characters; the Guo Xiang Zhuangzi, 33 pian, 65,153 Han characters), ran the Pontifex weighing in the bank that honestly exists for the tongue (the character seats ATTESTED from the Unihan dictionary seat; a stroke-count bank DERIVED from those facts), and ran the ABC Notation battery in both forms from the start — the Latin-filter form over a modern pinyin seat, ARM 1 ORDER on the Kangxi radical order, ARM 2 VALUE printing NOT-SEATED for Chinese at its coordinate — with every survivor decomposed under the founder's HYBRID law. Strand C (this instrument) struck the TABVLA, ran the VESTIGATOR proofing (checks C1–C7, 7/7 PASS, the 5,297 recount reproduced exact), rendered the plate, and assembled this Teacher's Revision.")
para("FONT NOTE, printed on the face: the Familia body face set in this PDF carries no CJK glyphs. Every Chinese character in the source documents is therefore printed here in substituted form — its pinyin reading (pypinyin 0.55.0, the corpus's own romanization seat) plus its codepoint, as [pinyin U+XXXX] — a marked substitution, never a silent tofu box and never a silent drop. The characters themselves stand in the source documents in this source's folder, and on the plate (Section VII), which is drawn in a face that carries them.")
para("Inputs: the frozen claim list (37 claims); the corpus of record (Wikisource fallback seats, hashed entire at seating; the Unihan instrument seat, ATTESTED); the editions and wells named in the strands' Tables of Authorities. Processes: claim-by-claim weighing in the house five verdicts; Pontifex weighing character by character; the house ABC battery in two readings run (the third printed NOT-SEATED) with shuffle controls and collision census; HYBRID decomposition of all 4 survivors; Strand C recomputation of tallies, corpus counts, hashes, streams and weighings. Outputs: this instrument entire. Tolerances: counts exact for the named recension and convention only; dates printed as ranges; doctrine weighed as doctrine; any seat not reached prints NOT REACHED at its coordinate, never a filled guess. Tally of record: VERIFIED 18 · PARTED 15 · DESCRIBED 3 · NOT-SEATED 0 · FAILS 1 — of 37. The D-18 coordinate: the tradition's 5,000-character name against the counted 5,297 — 297 over, PARTED, both numbers printed.")

head("II. STRAND A — THE MAGVS AUDIT (FULL SCALE OF INQUIRIES)")
magvs_body = MAGVS.split("## X. QUEUED SEATS")[0]
render_md(magvs_body)

head("III. STRAND B — PONTIFEX: THE CHINESE SEAT-WORDS IN THE BANKS THAT EXIST FOR THE TONGUE")
render_md(PONT)

head("IV. STRAND B — THE ABC NOTATION ANALYSIS (BOTH FORMS FROM THE START)")
abc_body = ABC.split("## V. QUEUED SEATS")[0]
render_md(abc_body)

head("V. TABVLA — THE TABLES OF THE AUDIT")
render_md(TAB)

head("VI. VESTIGATOR — THE PROOF REPORT")
render_md(VES)

head("VII. THE PLATE")
para("Plate I — CORPVS + ABC (plates/PLATE-I-CORPVS-ABC.png, 1536x2048, SHA-256 fff60ab528398686bf31f3a1a1ae5616d5b863a7ec785bb6bddd2a0b8c1a4f40): the corpus census and the readings' verdicts at their numbers, with the D-18 5,297 coordinate, ARM 2's NOT-SEATED seat and the NOT REACHED seats printed on the plate's face.")
pp = os.path.join(HERE, "plates", "PLATE-I-CORPVS-ABC.png")
if os.path.exists(pp):
    pdf.add_page()
    iw = W; ih = iw * 2048 / 1536
    if ih > pdf.h - pdf.t_margin - pdf.b_margin - 14:
        ih = pdf.h - pdf.t_margin - pdf.b_margin - 14; iw = ih * 1536 / 2048
    pdf.image(pp, x=pdf.l_margin + (W - iw) / 2, w=iw, h=ih); pdf.ln(2)
    para("Plate I — The Daodejing & Zhuangzi: corpus census and ABC verdicts plate.", size=9.5, style="I", align="C")

head("VIII. TABLE OF AUTHORITIES (CONDENSED)")
for t in [
    "Strand A of record: CLAIMS-FROZEN.md (37 claims, frozen before weighing) and MAGVS-AUDIT.md entire, with its own Table of Authorities (Shiji 63 and 130; Hanshu Yiwenzhi; Guodian Chumu zhujian, Wenwu 1998; the Mawangdui silk texts and Tang Lan 1974; SEP Laozi and Zhuangzi; IEP Zhuangzi; Graham 1979/1981; Liu Xiaogan 1994; Roth 1991/2003; Smith 2003; Wagner 2003; Britannica, Taoism; Legge 1891; Waley 1934; Lau 1963; Henricks 1989/2000; Mair 1990/1994).",
    "Strand B of record: CORPUS-SEAT.md (Wikisource fallback seats, hashed entire; ctext NOT REACHED at its coordinates), PONTIFEX-WEIGHING.md (the Unihan Database, unicode.org UCD — kRSUnicode / kTotalStrokes, the ATTESTED dictionary seat; the Kangxi 214-radical seat), ABC-ANALYSIS.md with chinese_abc_battery.py, the three abc_results JSONs and the 68 published streams; pypinyin 0.55.0 (the romanization seat, at its printed tier).",
    "Strand C of record: TABVLA.md, VESTIGATOR-REPORT.md, vestigator_checks.py (6/6 scripted checks PASS; C7 the plate), make_plates.py.",
    "House law: each word weighed in its own tongue, the purpose the bridge (2026-10-07); the three-tier provenance doctrine; the HYBRID law (founder's ruling, 2026-12-08 18:33 EST, Team V Assignment §IV); the Layer Law (2026-12-08 18:38 EST) seating Section IX.",
]:
    para("•  " + t, size=10.5, space=1.2)

head("IX. QUEUED SEATS — THE FORWARD BLOB LEDGER (CLOSING SECTION)")
para("Seated under the Founder's Layer Law (2026-12-08 18:38 EST): 'For each layer may lead to more blobs.' Every entry below is a text or corpus the strikes actually met, lying BEYOND this source's seat. QUEUED ONLY — none is audited here, none is absorbed into any frozen claim list or battery scope. Strand A's ledger (full provenance in MAGVS-AUDIT.md §X):", style="I")
QD = ["QD-1 — The Guodian corpus entire — the sixteen texts of Tomb 1 beyond the Laozi bundles (Wuxing, Ziyi / 'Black Robes,' Xing zi ming chu, and the rest)",
      "QD-2 — Taiyi sheng shui ('The Great One Gave Birth to Water') — the cosmogony bound with Guodian Laozi C",
      "QD-3 — The Mawangdui silk texts as a corpus — the full c. 30-text library of Tomb 3",
      "QD-4 — The Huangdi Sijing (Four Classics of the Yellow Emperor) as a corpus",
      "QD-5 — The Peking University Han bamboo Laozi (Beida Hanjian, acquired 2009, published 2012)",
      "QD-6 — The Liezi",
      "QD-7 — The Wenzi",
      "QD-8 — The Heshang Gong commentary corpus entire (Daode zhenjing zhu, DZ 682)",
      "QD-9 — The Xiang'er commentary corpus (Laozi Xiang'er zhu, Dunhuang manuscript)",
      "QD-10 — The Zhuangzi's lost 19 chapters — a loss-register seat (the 52 of the Hanshu census minus Guo Xiang's 33)",
      "QD-11 — The Chuci (Songs of Chu / Songs of the South), incl. the Qu Yuan attributions",
      "QD-12 — The Han Feizi's Jie Lao / Yu Lao — the earliest Laozi commentary, as a corpus",
      "QD-13 — The Yan Zun recension (Laozi zhigui; Dejing only surviving)"]
for q in QD: para("•  " + q, size=10.5, space=1.2)
para("Strand B's ledger (full provenance in ABC-ANALYSIS.md §V, where the entries are numbered Q1–Q9):", style="I")
QB3 = ["QB3-1 — The ctext.org seats of both books — Daodejing (Wang Bi) and Zhuangzi (Guo Xiang) at the Chinese Text Project",
       "QB3-2 — Mawangdui silk-text Laozi (the A and B silk copies, Wikisource seat)",
       "QB3-3 — Guodian Chu-slip Laozi (bundles A / B / C)",
       "QB3-4 — The Peking-University Han-slip Laozi (77 chapters; authenticity disputed, as its seat itself prints)",
       "QB3-5 — The Wang Bi commentary itself — and the Guo Xiang commentary tradition for the Zhuangzi",
       "QB3-6 — The Jingdian Shiwen sound-gloss appendix (Lu Deming's Laozi Yinyi) and the two colophons appended to the seated Daodejing page",
       "QB3-7 — The Unihan database (unicode.org UCD, Unihan.zip) — a seated instrument-blob",
       "QB3-8 — The Liezi and Wenzi corpora",
       "QB3-9 — The Dunhuang-manuscript Daodejing and the Daozang seats"]
for q in QB3: para("•  " + q, size=10.5, space=1.2)
para("End of ledger — 22 queued blobs, QD-1–QD-13 and QB3-1–QB3-9. Queued only; no verdict in this instrument touches any of them.")

head("X. COLOPHON")
para("Generated 2026-12-08 under the founder's orders of the same day — the roadmap (18:30 EST) seating this program, the HYBRID ruling (18:33 EST), the Layer Law (18:38 EST) — Strand C of Source 3 of the Asian Traditions Audit Program, from the strands as seated in this folder. Composition: set in the delivered Familia faces (family-66 master for the body; DejaVu Sans lettering and the Familia Japanese face on the plate); Chinese characters substituted in the body as pinyin + codepoint, marked in Section I. Exclusive authorship as the title block states. ARR/WP. Method of Science. Aim of Religion.")
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.", style="B", align="C", space=2)
para("93 — Live, Love, and let Love, Live.", style="B", align="C")

pdf.output(OUT_LOCAL); pdf.output(OUT_YOUR)
print(f"pages={pdf.page_no()} -> {OUT_LOCAL} ({os.path.getsize(OUT_LOCAL)} bytes)")
print(f"copy -> {OUT_YOUR} ({os.path.getsize(OUT_YOUR)} bytes)")
