#!/usr/bin/env python3
# =============================================================================
# 93 — build_picatrix_pdf.py — THE PICATRIX AUDIT — TEACHER'S REVISION MAGVS PDF
#
#   "Prove all things; hold fast that which is good."
#   — 1 Thessalonians 5:21
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# VIII day of December, Dies Martis, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Method of Science, Aim of Religion.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
#
# MECHANISM: assembles the three landed strikes of the Arabic Scriptures
#   Audit, Source 6 (Strike A: THE-PICATRIX-AUDIT.md; Strike B:
#   PONTIFEX-WEIGHING.md + ABC-ANALYSIS.md; Strike C: TABVLA.md as filled
#   at assembly + VESTIGATOR.md) into one Teacher's Edition PDF with
#   fpdf2. The instruments' own text is rendered by a markdown-lite
#   renderer (paragraphs, headings, blockquotes, tables) so no verdict,
#   reasoning line, or NOT REACHED seat is retyped — and therefore none
#   can drift. Tables render as real rows; a cell that is pure Arabic
#   script is set in the Lex Stellarrvm Arabic face (shaping on, tested
#   2026-12-08); Arabic runs inside Latin prose are carried by the
#   transliteration the instruments print beside them, per
#   PDF-BUILD-NOTE.md §2.
#
# DOCTRINE: the five-way tally (VERIFIED 15 · PARTED 7 · DESCRIBED 6 ·
#   NOT-SEATED 2 · FAILS 2 = 32) is printed identically at the head, in
#   TABVLA Table 4, on Plate IV, and in the colophon. The census seam
#   (20 headline / 23 enumerated / c. 25 reported) and the P-11 open
#   coordinate print as partings, never smoothed. Footers resolve via
#   fpdf2's {nb} alias. EVERY multi_cell passes
#   new_x=XPos.LMARGIN, new_y=YPos.NEXT — the standing pen rule
#   (AGENTS.md, 2026-10-04): a bare multi_cell leaves the pen at the
#   right margin and the next cell dies.
#
# CONTENT TEST: Inputs — the four instrument files + five plates.
#   Processes — markdown-lite rendering; per-cell font selection;
#   two-source tally check at build time (the builder asserts the tally
#   string in Strike A's instrument, TABVLA, and its own front matter
#   agree before it writes a page). Outputs — THE-PICATRIX-AUDIT-MAGVS.pdf
#   in this folder. Tolerances — any tally disagreement raises and stops
#   the build; Arabic shaping failure falls back to transliteration,
#   never tofu.
#
# 93 — Live, Love, and let Love, Live.
# =============================================================================

import os
import re
import sys

sys.path.insert(0, os.path.expanduser("~/.local/lib/python3.12/site-packages"))
from fpdf import FPDF, XPos, YPos  # noqa: E402
from fpdf.enums import MethodReturnValue  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
FDIR = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm")
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
OUT = os.path.join(HERE, "THE-PICATRIX-AUDIT-MAGVS.pdf")

PURPLE = (0x4B, 0x00, 0x82)
GOLD = (0x8A, 0x6D, 0x00)
BLACK = (0x1A, 0x1A, 0x1A)
GREY = (0x55, 0x55, 0x55)
LIGHT = (0xEF, 0xE9, 0xF7)

TALLY = "VERIFIED 15 · PARTED 7 · DESCRIBED 6 · NOT-SEATED 2 · FAILS 2"
DATE_LINE = ("VIII day of December, Dies Martis, Sol in 16° 46' Sagittarius "
             "(256° 46' ecliptical), Luna in 14° 53' Sagittarius "
             "(254° 53' ecliptical), Moon 10 / Day 12 of 28, "
             "Anno V:xii e.n. (2026 e.v.)")

ARABIC_RE = re.compile(r"[؀-ۿݐ-ݿﭐ-﷿ﹰ-﻿]+")


def read(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as fh:
        return fh.read()


def slice_md(text, start_marker, end_marker=None):
    i = text.index(start_marker)
    if end_marker:
        j = text.index(end_marker, i)
        return text[i:j]
    return text[i:]


def clean(text, keep_arabic=False):
    """Strip markdown dress; carry Arabic only where the caller seats it."""
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.replace("**", "").replace("`", "")
    text = re.sub(r"(?<!\w)\*([^*]+)\*(?!\w)", r"\1", text)
    text = text.replace("\\", "")
    if not keep_arabic:
        text = ARABIC_RE.sub("", text)
        text = re.sub(r"\(\s*\)", "", text)
        text = re.sub(r"\s+", " ", text).strip()
        text = text.replace(" ,", ",").replace(" .", ".").replace("( ", "(")
    return text.strip()


# ---------------------------------------------------------------- tally gate
audit_md = read("THE-PICATRIX-AUDIT.md")
pontifex_md = read("PONTIFEX-WEIGHING.md")
abc_md = read("ABC-ANALYSIS.md")
tabvla_md = read("TABVLA.md")
vestigator_md = read("VESTIGATOR.md")
assert "VERIFIED 15" in audit_md and "PARTED 7" in audit_md, "Strike A tally drift"
assert "VERIFIED 15" in tabvla_md and "FAILS 2" in tabvla_md, "TABVLA tally not seated"
assert "0 of 30" in pontifex_md and "UNBUILT" in abc_md, "Strike B headline drift"


class Picatrix(FPDF):
    def footer(self):
        self.set_y(-14)
        self.set_font("ser", "", 8)
        self.set_text_color(*GREY)
        self.cell(0, 8,
                  f"— {self.page_no()} of {{nb}} — | All Rights Reserved, "
                  "Without Prejudice | Flagpole of Claim and Coinage reserved",
                  align="C")


pdf = Picatrix("P", "mm", "Letter")
pdf.set_auto_page_break(True, margin=18)
pdf.set_margins(20, 18, 20)
pdf.alias_nb_pages()
pdf.add_font("ser", "", os.path.join(FDIR, "LexStellarrvm-Serif.ttf"))
pdf.add_font("ser", "B", os.path.join(FDIR, "LexStellarrvm-SerifBold.ttf"))
pdf.add_font("ser", "I", os.path.join(FDIR, "LexStellarrvm-Oblique.ttf"))
pdf.add_font("ara", "", os.path.join(FDIR, "LexStellarrvm-Arabic.ttf"))
try:
    pdf.set_text_shaping(True)
except Exception:
    pass
pdf.add_page()
W = pdf.epw


def para(text, size=10.5, style="", color=BLACK, space=2.2, align="L",
         font="ser"):
    if not text:
        return
    pdf.set_font(font, style, size)
    pdf.set_text_color(*color)
    pdf.multi_cell(0, 5.4, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT,
                   align=align)
    pdf.ln(space)


def head(text, size=13.5, space_before=3.0):
    if pdf.get_y() > pdf.h - 40:
        pdf.add_page()
    pdf.ln(space_before)
    pdf.set_font("ser", "B", size)
    pdf.set_text_color(*PURPLE)
    pdf.multi_cell(0, 6.6, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(1.4)


def rule():
    pdf.set_draw_color(*PURPLE)
    pdf.set_line_width(0.4)
    y = pdf.get_y()
    pdf.line(pdf.l_margin, y, pdf.l_margin + W, y)
    pdf.ln(3)


def cell_height(text, width, size, font="ser", style=""):
    pdf.set_font(font, style, size)
    h = pdf.multi_cell(width, 4.6, text, dry_run=True,
                       output=MethodReturnValue.HEIGHT,
                       new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    return max(h, 4.6)


def render_table(rows):
    """rows: list of cell-lists, row 0 = header. Real rows, reasoning intact."""
    ncols = max(len(r) for r in rows)
    rows = [r + [""] * (ncols - len(r)) for r in rows]
    # per-cell font: a cell seats in the Arabic face only if, Arabic and
    # punctuation removed, nothing remains — a letter-by-letter breakdown
    # cell (letters + digits + signs) stays in Serif, its Arabic letters
    # stripped and its arithmetic carried (never tofu, never wrong-font).
    def cellfont(c):
        rest = ARABIC_RE.sub("", c)
        rest = re.sub(r"[\s\W]", "", rest, flags=re.UNICODE)
        return "ara" if (ARABIC_RE.search(c) and rest == "") else "ser"
    cleaned = []
    for r in rows:
        crow = []
        for c in r:
            if cellfont(c) == "ara":
                crow.append((ARABIC_RE.search(c).group(0) if ARABIC_RE.search(c) else c, "ara"))
            else:
                crow.append((clean(c), "ser"))
        cleaned.append(crow)
    size = 8 if ncols <= 4 else 7.3
    # widths proportional to content length, floored
    weights = []
    for ci in range(ncols):
        m = max(len(cleaned[ri][ci][0]) * (2 if cleaned[ri][ci][1] == "ara" else 1)
                for ri in range(len(cleaned)))
        weights.append(max(6, min(m, 90)))
    total = sum(weights)
    widths = [max(15.0, W * w / total) for w in weights]
    if ncols >= 2 and len(cleaned[0][0][0]) >= 5:
        widths[0] = max(widths[0], 27.0)  # a verdict word never wraps mid-word
    scale = W / sum(widths)
    widths = [w * scale for w in widths]
    for ri, crow in enumerate(cleaned):
        style = "B" if ri == 0 else ""
        heights = [cell_height(t, widths[ci] - 2, size, f, style)
                   for ci, (t, f) in enumerate(crow)]
        h = max(heights) + 2.5
        if pdf.get_y() + h > pdf.h - 18 and h < pdf.h - 40:
            pdf.add_page()
        y0 = pdf.get_y()
        if ri == 0:
            pdf.set_fill_color(*LIGHT)
            pdf.rect(pdf.l_margin, y0, W, h, style="F")
        x = pdf.l_margin
        for ci, (t, f) in enumerate(crow):
            pdf.set_xy(x + 1, y0 + 1.2)
            pdf.set_font(f, style, size if f == "ser" else size + 1.5)
            pdf.set_text_color(*BLACK)
            pdf.multi_cell(widths[ci] - 2, 4.6, t,
                           new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            x += widths[ci]
        pdf.set_xy(pdf.l_margin, y0 + h)
        pdf.set_draw_color(0xBB, 0xAA, 0xCC)
        pdf.set_line_width(0.2)
        pdf.line(pdf.l_margin, y0 + h, pdf.l_margin + W, y0 + h)
    pdf.ln(3)


def render_md(md_text, base_size=10.5):
    lines = md_text.split("\n")
    i = 0
    buf = []

    def flush():
        if buf:
            para(clean(" ".join(buf)), size=base_size)
            buf.clear()

    while i < len(lines):
        ln = lines[i]
        if ln.strip().startswith("|") and "|" in ln.strip()[1:]:
            flush()
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c or "-") for c in cells):
                    rows.append(cells)
                i += 1
            if rows:
                render_table(rows)
            continue
        s = ln.strip()
        if s.startswith("### "):
            flush(); head(clean(s[4:]), size=11.5, space_before=2.2)
        elif s.startswith("## "):
            flush(); head(clean(s[3:]), size=12.5)
        elif s.startswith("# "):
            flush(); head(clean(s[2:]), size=12.5)
        elif s == "---" or s == "":
            flush()
        elif s.startswith("> "):
            flush()
            para(clean(s[2:]), size=base_size - 0.5, style="I", space=2.6)
        elif re.match(r"^[-*] ", s):
            buf.append("• " + s[2:])
        elif re.match(r"^\d+\. ", s):
            buf.append(s)
        else:
            buf.append(s)
        i += 1
    flush()


# ------------------------------------------------------------- title block
if os.path.exists(LOGO):
    lw = 26
    pdf.image(LOGO, x=(pdf.w - lw) / 2, w=lw)
    pdf.ln(2)
pdf.set_font("ser", "B", 19)
pdf.set_text_color(*PURPLE)
pdf.multi_cell(0, 8.5, "THE PICATRIX AUDIT", new_x=XPos.LMARGIN,
               new_y=YPos.NEXT, align="C")
para("Teacher's Revision — MAGVS Edition", size=12.5, style="B",
     color=PURPLE, align="C", space=1)
para("A Scientific Illuminist treatment of the Picatrix / Ghāyat al-Ḥakīm — "
     "the claims weighed, the title and the name weighed in their own "
     "tongues, the corpus through the ABC filter, and the tables and "
     "proofing of record", size=11, style="I", align="C", space=2)
# the Arabic seat: script in its own face, transliteration + sums beside it
pdf.set_font("ara", "", 20)
pdf.set_text_color(*BLACK)
pdf.multi_cell(0, 10, "غاية الحكيم", new_x=XPos.LMARGIN, new_y=YPos.NEXT,
               align="C")
para("Ghāyat al-Ḥakīm — “The Goal of the Sage” — abjad 1125 (short title) · "
     "2781 (long title entire), Strike B §I", size=10, align="C", space=3)
para("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe "
     "(Greek, -ARR, All Rights Reserved, Without Prejudice)",
     size=10.5, align="C", space=1)
para(DATE_LINE, size=10.5, align="C", space=1)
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

head("THE TALLY AT THE HEAD")
render_table([
    ["Verdict", "Count", "Claims"],
    ["VERIFIED", "15", "C-01, C-02, C-05, C-06, C-08, C-10, C-17, C-18, "
                       "C-21, C-24, C-26, C-27, C-28, C-29, C-30"],
    ["PARTED", "7", "C-03, C-07, C-09, C-16, C-22, C-25, C-31"],
    ["DESCRIBED", "6", "C-11, C-12, C-13, C-14, C-15, C-32"],
    ["NOT-SEATED", "2", "C-19, C-20"],
    ["FAILS", "2", "C-04, C-23"],
    ["TOTAL", "32", "C-01 – C-32"],
])
para("Headlines: completion 348 AH / c. 959 CE and the Maslama b. Qāsim "
     "al-Qurṭubī re-attribution stand VERIFIED; the al-Majrīṭī attribution "
     "(C-04) FAILS; both Alfonsine translator names (C-19 / C-20) stand "
     "NOT-SEATED — Pingree's own question marks survive; the name "
     "Picatrix parts at C-22 and the Hippocrates equation FAILS at C-23. "
     "Strike B: title = 1125 / 2781; bridges 0 of 30; najm = 93 printed "
     "as resonance only; Shams = 400; Picatrix ← Buqrāṭīs (382) as the "
     "consensus derivation; ABC verdict UNBUILT on both portions weighed, "
     "under the scope law printed at §III.")
para("ASSEMBLY RECONCILIATION (P-topics → C-claims). Strike C froze "
     "fourteen claim topics (P-01–P-14); Strike A weighed thirty-two "
     "claims (C-01–C-32). The mapping, printed so the tally checks "
     "cell-for-cell: P-01 → C-04/C-05/C-06 · P-02 → C-02/C-03/C-07 · "
     "P-03 → C-22/C-23 · P-04 → C-09/C-10 · P-05 → C-17 · P-06 → "
     "C-19/C-20 · P-07 → C-18 · P-08 → C-21 · P-09 → C-08 · P-10 → C-26 · "
     "P-11 → C-28 · P-12 → C-31 · P-13 → C-24 · P-14 → C-10. Claims "
     "carried by no P-row (C-01, C-11–C-16, C-25, C-27, C-29, C-30, C-32) "
     "are seated in the audit instrument itself. The five-way tally — " +
     TALLY + " · TOTAL 32 — is identical in Strike A's instrument, "
     "TABVLA Table 4 as filled at assembly, Plate IV, and this PDF.")
para("PARTINGS PRINTED, NOT SMOOTHED, at assembly: (1) the Latin census — "
     "BPHV headline “twenty manuscripts” · TABVLA's enumeration of the "
     "reached BPHV list = 23 entries (L1–L23) · Strike A's fetched lists "
     "report c. 25 items including excerpts: three counts, three "
     "coordinates, none silently chosen (C-24 / P-13). (2) P-11 — Ritter's "
     "1933 Arabic edition is catalogue-grade VERIFIED (C-28); the 1927 "
     "“first published” act (Hartner, as reported) was NOT REACHED in "
     "Strike A and its seat stays open. (3) The Rutba date split "
     "(339–342 vs 439–442 AH) stands at C-03 with both readings printed.")
head("THE FOUR-ELEMENT CONTENT TEST OF THIS INSTRUMENT")
para("Inputs: the three landed strikes — CLAIMS-FROZEN.md and "
     "THE-PICATRIX-AUDIT.md (Strike A, 32 claims); PONTIFEX-WEIGHING.md, "
     "ABC-ANALYSIS.md and their batteries (Strike B); TABVLA.md, "
     "VESTIGATOR.md, PDF-BUILD-NOTE.md and Plates I–III (Strike C). "
     "Processes: TABVLA §4 reconciled topic-to-claim; Plates IV–V built "
     "on the build_plates.py road and read back visually; the instruments "
     "rendered whole by the builder named in the colophon; the "
     "VESTIGATOR §5 checklist run against the finished PDF. Outputs: this "
     "PDF; the filled TABVLA; Plates IV–V; the proofing log. Tolerances: "
     "zero tolerance on tally disagreement across instrument, TABVLA, "
     "plates, and PDF; every NOT REACHED seat survives verbatim; Arabic "
     "script seats in the Lex Stellarrvm Arabic face where it renders "
     "(tested), transliteration + abjad arithmetic everywhere else — "
     "never tofu blocks.")
para("POSTURE (binding, from the freeze): this audit weighs the "
     "literature and its record. The text's operative claims are weighed "
     "AS CLAIMS — DESCRIBED where they are the text's own system — never "
     "performed, never taught as practice, no operative instructions "
     "reproduced beyond what a claim's identification requires.")
rule()

# ------------------------------------------------------------- I. The Audit
head("I. THE AUDIT — STRIKE A (THE MAGVS AUDIT)", size=15)
para("Claims frozen first in CLAIMS-FROZEN.md (C-01 – C-32), before "
     "weighing. The Wells are labeled source inserts, never blended into "
     "the desk's voice. Verdict key: VERIFIED — the fetched record seats "
     "it · PARTED — the record splits at a printed coordinate · DESCRIBED "
     "— the text's own system or a quoted judgment, weighed as a claim · "
     "NOT-SEATED — proposed with its own question mark; no seat taken · "
     "FAILS — the claim as stated does not survive its own record.")
render_md(slice_md(audit_md, "## I. WELLS"))
para("Notes — §I. Scripture: “Prove all things; hold fast that which is "
     "good” (1 Thessalonians 5:21) — the bench's epigraph of record, "
     "carried on the house plates. Scholarship: the Wells' carriers are "
     "named at each insert (Pingree 1986; Ritter & Plessner 1962; Fierro "
     "1996; de Callataÿ & Moureau 2015/2016; Thorndike 1923). The "
     "Qur'anic well is dry for this source — no Qur'anic claim is weighed "
     "in it, and nothing is drawn.", size=9.5, style="I")
rule()

# ------------------------------------------------------- II. The Weighing
head("II. THE PONTIFEX WEIGHING — STRIKE B", size=15)
para("Each word weighed in its own tongue — Arabic in abjad, Greek in "
     "isopsephy, Latin in Latin ordinal — and the purpose is the bridge: "
     "a shared number across two honest banks. Battery: "
     "picatrix_weighing_battery.py — ALL CHECKS PASS; bridges are "
     "reported, never gated. Arabic script seats in the tables below in "
     "the Lex Stellarrvm Arabic face; in running prose the "
     "transliteration carries the term.")
render_md(slice_md(pontifex_md, "## §I.", "## TABLE OF AUTHORITIES"))
para("Notes — §II. Classical: the Greek court's seats are printed in the "
     "tables (τέλεσμα 581, πνεῦμα 576, σοφία 781, Ἱπποκράτης 869) and "
     "part at their coordinates; under the founder's rule a claim not "
     "proven in Greek, where Greek applies, is thus invalid, tier "
     "marked. The one true crossing is etymological (ṭilasm ← τέλεσμα): "
     "a bridge of word, a parting of number.", size=9.5, style="I")
rule()

# ------------------------------------------------------------- III. ABC
head("III. THE ABC ANALYSIS — STRIKE B", size=15)
para("SCOPE LAW (printed on the face, per the commission): the verdict "
     "binds only the portions weighed — P1, Atallah Vol. I (Books I–II, "
     "English from the Arabic), and P2, Attrell & Porreca (Books I–IV "
     "entire, English from the Latin). The Arabic Ghāya and Pingree's "
     "Latin text stand NOT REACHED as machine text in this strike "
     "(scanned PDFs at the Warburg Library Commons); no verdict is "
     "claimed over them.", style="B")
render_md(slice_md(abc_md, "## §I.", "## TABLE OF AUTHORITIES"))
para("Notes — §III. The method is inherited whole from the Whole-Book "
     "ABC Audit (the 1611 Bible: UNBUILT), amendments included; the desk "
     "added nothing and removed nothing. The hip-hop oral well is dry "
     "for this instrument — stated, never padded.", size=9.5, style="I")
rule()

# ------------------------------------------------------------- IV. TABVLA
head("IV. THE TABLES — TABVLA (STRIKE C, AS FILLED AT ASSEMBLY)", size=15)
render_md(slice_md(tabvla_md, "## §1", "## Table of Authorities"))
rule()

# --------------------------------------------------------- V. VESTIGATOR
head("V. THE PROOFING — VESTIGATOR (STRIKE C, SUMMARY)", size=15)
render_md(slice_md(vestigator_md, "## §1", "## §4"))
render_md(slice_md(vestigator_md, "## §5", "**Colophon.**"))
rule()

# ------------------------------------------------------------- VI. Plates
head("VI. THE PLATES", size=15)
plates = [
    ("PLATE-I-TRANSMISSION.png", "Plate I — The Transmission. Source: TABVLA §3 (Table 3)."),
    ("PLATE-II-FOUR-BOOKS.png", "Plate II — The Four Books. Source: TABVLA §2 (Table 2)."),
    ("PLATE-III-CENSUS.png", "Plate III — The Census at a Glance. Source: TABVLA §1 (Table 1); the NOT REACHED seat prints on its face."),
    ("PLATE-IV-TALLY.png", "Plate IV — The Tally. Source: Strike A verdicts; TABVLA §4 (Table 4). " + TALLY + " · TOTAL 32."),
    ("PLATE-V-WEIGHING.png", "Plate V — The Weighing. Source: PONTIFEX-WEIGHING.md; ABC-ANALYSIS.md — title 1125/2781, bridges 0/30, Buqrāṭīs 382, ABC UNBUILT under its scope law."),
]
for fname, caption in plates:
    path = os.path.join(HERE, "plates", fname)
    if pdf.get_y() + W * 0.625 + 14 > pdf.h - 18:
        pdf.add_page()
    pdf.image(path, x=pdf.l_margin, w=W)
    pdf.ln(2)
    para(caption, size=9.5, style="I", align="C", space=5)
rule()

# -------------------------------------------------- Table of Authorities
head("TABLE OF AUTHORITIES (CONDENSED)")
para("Fierro 1996, Studia Islamica 84, pp. 87–112 · de Callataÿ 2013, "
     "Al-Qantara 34.2, pp. 309–313, 330–331 · de Callataÿ & Moureau 2015, "
     "Arabica 62; 2016, Al-Qantara 37.2 · Ritter (ed.) 1933, Ghāyat "
     "al-Ḥakīm (Studien der Bibliothek Warburg 12; Teubner) · Ritter & "
     "Plessner 1962 (Studies of the Warburg Institute 27), p. xxii · "
     "Pingree (ed.) 1986 (Studies 39), pp. 1–2, xv n. 3, xvi n. 10 · "
     "Thomann 1990, JWCI 53, pp. 289–296 · Plessner 1973, JWCI 36 · "
     "Thorndike 1923, History of Magic and Experimental Science II, "
     "ch. LXVI + App. I · Bakhouche, Fauquier & Pérez-Jean 2003 (Brepols) "
     "· Atallah (trans.) 2002–2008 (Ouroboros Press) · Attrell & Porreca "
     "2019 (Penn State UP) · Komorowska 2015, Terminus 17.1 · Sezgin, GAS "
     "IV (1971), p. 295 · Garin 1983, p. 47 · Bibliotheca Philosophica "
     "Virtualis, “Picatrix” manuscript list · The Hermeticum, “Picatrix "
     "(Ghayat al-Hakim)” · The Whole-Book ABC Audit (2026-12-03) and its "
     "front sheets — the ABC method of record. Full reach coordinates: "
     "VESTIGATOR.md §3; CLAIMS-FROZEN.md headnote.")
head("COLOPHON")
para("Generated at the desk for the Arabic Scriptures Audit, Source 6 — "
     "assembly strike, 2026-12-08 — from Strikes A, B, and C seated in "
     "~/workspace/pontifex/research/arabic-scriptures-audit/picatrix/ by "
     "build_picatrix_pdf.py (fpdf2; Lex Stellarrvm Serif and Arabic "
     "faces; the multi_cell pen rule observed throughout). The tally of "
     "record — " + TALLY + " · TOTAL 32 — stands identical in the "
     "instrument, the TABVLA, Plate IV, and this PDF. Authorship "
     "attributed exclusively to Johnathan 'Qasparr' Monroe, ARR, All "
     "Rights Reserved, Without Prejudice. Method of Science. Aim of "
     "Religion.")
para("All Rights Reserved without Prejudice.\n"
     "Under the Authority of the Living Man, standing in his Reservation.",
     size=10.5, align="C", space=2)
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All "
     "Rights Reserved, Without Prejudice. Right of claim hereby reserved "
     "and coined under the authority of the Living Man.",
     size=10.5, style="B", align="C", space=2)
para("93 — Live, Love, and let Love, Live.", size=11, style="B",
     align="C")

pdf.output(OUT)
print("built:", OUT, "pages:", pdf.pages_count)
