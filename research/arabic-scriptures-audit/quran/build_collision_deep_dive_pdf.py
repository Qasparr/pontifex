#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "A collision fully explained is a successful deep dive,
# not a failed one." — the office of the instrument this builds.
#
# BUILD_COLLISION_DEEP_DIVE_PDF.PY — the Teacher's Revision MAGVS
# PDF of THE ABC COLLISION — DEEP DIVE (the conditional extension
# of the Arabic Scriptures Audit, Source 1, fired on Strand B's
# COLLISION 2 finding). Set in the Lex Stellarrvm Familia faces:
# the family-66 master for the body, SerifBold/Oblique from the
# held shelf for emphasis, the family-66 Arabic face (with text
# shaping) for the Arabic spans.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 16° 37' Sagittarius (256° 37' ecliptical), Luna in 13° 01'
# Sagittarius (253° 01' ecliptical), dies Martis, Moon 10 / Day 12
# of 28, Anno V:xii e.n. — computed from DE421 by the house
# mechanism (doctrine_date.py) for 2026-12-08.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: fpdf2. House rule: every multi_cell passes
# new_x=XPos.LMARGIN, new_y=YPos.NEXT explicitly — the pen
# otherwise stays at the right margin and the next cell dies with
# "not enough horizontal space". The footer carries the resolving
# page count via {nb}. Arabic spans are set on their own lines in
# the Familia Arabic face; where shaping is unavailable the run
# still prints the span ( limitation noted in the instrument).
# =====================================================================

import os
import sys

sys.path.insert(0, os.path.expanduser("~/.local/lib/python3.12/site-packages"))
from fpdf import FPDF, XPos, YPos  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
F66 = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm-family-66")
SHELF = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm")
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
PLATE = os.path.join(HERE, "PLATE-ABC-COLLISION.png")
OUT_LOCAL = os.path.join(HERE, "THE-ABC-COLLISION-DEEP-DIVE-MAGVS.pdf")
OUT_YOUR = os.path.expanduser(
    "~/workspace/your_files/THE-ABC-COLLISION-DEEP-DIVE-MAGVS.pdf")

PURPLE = (0x4B, 0x00, 0x82)
GOLD = (0x8A, 0x6D, 0x00)
BLACK = (0x1A, 0x1A, 0x1A)
GREY = (0x55, 0x55, 0x55)


class Dive(FPDF):
    def footer(self):
        self.set_y(-14)
        self.set_font("fam", "", 8)
        self.set_text_color(*GREY)
        self.cell(0, 8,
                  f"— {self.page_no()} of {{nb}} — | All Rights Reserved, "
                  "Without Prejudice | Flagpole of Claim and Coinage reserved",
                  align="C")


pdf = Dive("P", "mm", "Letter")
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


def para(text, size=10.5, style="", color=BLACK, space=2.2, align="L"):
    pdf.set_font("fam", style, size)
    pdf.set_text_color(*color)
    pdf.multi_cell(0, 5.4, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT,
                   align=align)
    pdf.ln(space)


def arabic(text, size=12, space=2.2, align="R"):
    pdf.set_font("ara", "", size)
    pdf.set_text_color(*BLACK)
    pdf.multi_cell(0, 6.4, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT,
                   align=align)
    pdf.ln(space)


def head(text, size=13):
    pdf.ln(2.5)
    pdf.set_font("fam", "B", size)
    pdf.set_text_color(*PURPLE)
    pdf.multi_cell(0, 6.4, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(1.2)


def rule():
    pdf.set_draw_color(*PURPLE)
    pdf.set_line_width(0.4)
    y = pdf.get_y()
    pdf.line(pdf.l_margin, y, pdf.l_margin + W, y)
    pdf.ln(3)


def row(cells, widths, bold=False, size=9.5):
    # MECHANISM: measure every cell's wrapped height first (dry
    # run), break the page BEFORE the row if it does not fit whole,
    # then draw — a row never straddles a page break.
    from fpdf.enums import MethodReturnValue
    pdf.set_font("fam", "B" if bold else "", size)
    pdf.set_text_color(*BLACK)
    heights = [pdf.multi_cell(wdt, 4.8, txt, dry_run=True,
                              output=MethodReturnValue.HEIGHT)
               for txt, wdt in zip(cells, widths)]
    rh = max(heights) if heights else 4.8
    if pdf.get_y() + rh > pdf.page_break_trigger:
        pdf.add_page()
    x0 = pdf.l_margin
    y0 = pdf.get_y()
    for txt, wdt in zip(cells, widths):
        pdf.set_xy(x0, y0)
        pdf.multi_cell(wdt, 4.8, txt, new_x=XPos.RIGHT, new_y=YPos.TOP)
        x0 += wdt
    pdf.set_xy(pdf.l_margin, y0 + rh + 1.2)


# ---------------------------------------------------------------- title block
if os.path.exists(LOGO):
    lw = 26
    pdf.image(LOGO, x=(pdf.w - lw) / 2, w=lw)
    pdf.ln(2)
pdf.set_font("fam", "B", 19)
pdf.set_text_color(*PURPLE)
pdf.multi_cell(0, 8.5, "THE ABC COLLISION — DEEP DIVE",
               new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
para("A Scientific Illuminist treatment of the collision finding of the "
     "Quran ABC audit — Strand B's two COLLISION specimens, independently "
     "verified, weighed against the chance baseline, and explained by "
     "the rhyme that made them", size=11, style="I", align="C", space=3)
para("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe "
     "(Greek, -ARR, All Rights Reserved, Without Prejudice)",
     size=10.5, align="C", space=1)
para("Sol in 16° 37' Sagittarius (256° 37' ecliptical), Luna in 13° 01' "
     "Sagittarius (253° 01' ecliptical), dies Martis, Moon 10 / Day 12 "
     "of 28, Anno V:xii e.n. (2026 e.v.)",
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

# ------------------------------------------------------------------- I
head("I. THE COMMISSION — A CONDITIONAL ORDER, FIRED")
para("The founder's standing conditional order (2026-12-08 15:42 EST): "
     "“If the ABC catches anything useful in the notations please do a "
     "Deep Dive and Full MAGVS of the same to whatever is found.” The "
     "threshold was named with the order: a catch counts if a "
     "collision/recurrence pattern meets the Song of Solomon standard — "
     "even one clean collision is a catch, printed as collision.")
para("Strand B of this audit program (PONTIFEX-AND-ABC.md) returned an "
     "overall ABC verdict of UNBUILT, but its candidate accounting found "
     "COLLISION 2 among its 62 residual candidates. The trigger fires on "
     "the collision finding. This instrument is the Deep Dive and full "
     "MAGVS of the finding itself — not a re-run of the whole audit. "
     "Strand B's UNBUILT verdict stands untouched at its seat.")
para("The Deep Dive's office, stated before its work: the finding stays "
     "a COLLISION in print unless the evidence itself promotes it. A "
     "collision fully explained is a successful deep dive, not a "
     "failed one.")

# ------------------------------------------------------------------- II
head("II. CLAIMS FROZEN FIRST")
claims = [
    ("DD-1", "Specimen 1 reproduces exactly as Strand B printed it: "
             "GAAEAFAEAF (10 notes) occurs exactly twice in Surah 91, at "
             "the 91:4→5 and 91:5→6 boundary spans."),
    ("DD-2", "Specimen 2 reproduces exactly: EACFAEAE (8 notes) occurs "
             "exactly five times in Surah 18 — four the verbatim formula "
             "“the life of this world” (18:28, 45, 46, 104), the fifth "
             "unrelated text at 18:77."),
    ("DD-3", "Specimen 1 exceeds the chance baseline under the corpus's "
             "own letter economy: under letter independence at the Quran "
             "entire's note frequencies, P(this string twice in a unit "
             "of Surah 91's length) is far below 1%."),
    ("DD-4", "The rhyme mechanism explains Specimen 1: the -hā fāṣila "
             "and the wa-l- frame fix most of the string's notes by "
             "construction, and a rhyme-preserving permutation control "
             "manufactures such collisions at a substantial rate."),
    ("DD-5", "Specimen 2 exceeds its chance baseline in the same sense "
             "as DD-3."),
    ("DD-6", "The boundary specimen reproduces: Surah 55's 23-note "
             "refrain candidate (3 occurrences) survives sieves (i)–(iii) "
             "and falls at sieve (iv), word-carried, coverages ≥ 0.50."),
    ("DD-7", "The collision finding promotes from COLLISION to "
             "composition."),
    ("DD-8", "The Song of Solomon precedent specimen and the Quran "
             "specimens are the same phenomenon in two corpora."),
    ("DD-9", "Strand B's test coordinates for Surahs 55 and 91 "
             "re-derive from the published streams exactly."),
]
for cid, txt in claims:
    para(f"{cid}. {txt}", space=1.4)

# ------------------------------------------------------------------- III
head("III. THE VERIFICATION — BOTH SPECIMENS REPRODUCED")
para("The Deep Dive battery (deep_dive_battery.py) imports Strand B's "
     "battery as a module — its normalization, its abjad-cyclic mapping "
     "law (tier CONSTRUCTED, as printed at B §III.3), its corpus loader "
     "(Tanzil Uthmani v1.1, SHA-256 verified in-run), its sieve "
     "machinery. Reasoning: a verification that re-implemented the law "
     "could pass by agreeing with its own copy; importing the law of "
     "record makes the reproduction a check on the finding. The engine "
     "first re-proved itself on the inherited seat: Ruth in Arabic "
     "abjad = 777, PASS.")
para("Specimen 1 — Surah 91, GAAEAFAEAF: 2 occurrences. Offset 54, "
     "ayah 91:4 (decomposition CGGAAEA | FAEAFA); offset 69, ayah 91:5 "
     "(BGAAEA | FAEAFE). The Arabic spans:")
arabic("يَغْشَىٰهَا وَٱلسَّمَآءِ — 91:4")
arabic("بَنَىٰهَا وَٱلْأَرْضِ — 91:5")
para("Specimen 2 — Surah 18, EACFAEAE: 5 occurrences at offsets 1879 "
     "(18:28), 2906 (18:45), 3012 (18:46), 6211 (18:104) — each the "
     "verbatim formula — and offset 4905 (18:77), unrelated text:")
arabic("ٱلْحَيَوٰةِ ٱلدُّنْيَا — 18:28, 45, 46, 104")
arabic("عَلَيْهِ أَجْرًا قَالَ — 18:77")
para("The desk's first classification attempt mis-seated the formula's "
     "normalized form twice (against the stream's actual normalized "
     "pair, dagger alif and the ة→ه fold both biting); the fault was "
     "the desk's tuple, not the finding's, and it prints here because "
     "calibration failures print beside their corrections. Both "
     "specimens REPRODUCE, exactly, at full size. The full run log "
     "stands at deep_dive_output.txt.")

# ------------------------------------------------------------------- IV
head("IV. THE FIRST COURT — THE PROJECTION'S MECHANICS")
para("The filter is a projection: 28 Arabic letters dealt onto 7 seats, "
     "four letters per seat. The collision index of the corpus's "
     "economy, q = Σ f² over the seven note frequencies, is 0.1786 "
     "(reference-Arabic 0.1722; uniform would read 0.1429): two "
     "independent letters of this corpus agree in seat with probability "
     "≈ 0.18 at every note, because the economy is top-heavy — A alone "
     "carries 27.0% of all notes. Agreement compounds as q^L, which is "
     "why length is the whole game in the chance court. The mapping law "
     "is a desk construction, tier CONSTRUCTED; the collisions are "
     "collisions under that law, printed as such.")

# ------------------------------------------------------------------- V
head("V. THE SECOND COURT — THE RHYME (SPECIMEN 1)")
para("Surah 91's fāṣila is total: all 15 ayahs end in a word closing on "
     "-hā (…AEA in projection). The colliding spans are ayah-boundary "
     "spans — final word of one ayah plus first word of the next. "
     "Anatomy of the shared string:")
row(["Note", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10"],
    [26, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15], bold=True)
row(["String", "G", "A", "A", "E", "A", "F", "A", "E", "A", "F"],
    [26, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15], bold=True)
row(["Seat", "coin.", "rhyme", "rhyme", "rhyme", "rhyme", "art.",
     "art.", "art.", "coin.", "coin."],
    [26, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15])
para("Positions 2–8 are identical by construction: the -āhā rhyme tail "
     "(A A E A) followed by wa-l-, the conjunction + definite article "
     "opening both following ayahs (F A E). Seven of ten notes are "
     "fixed before any coincidence is asked for. The three positions "
     "where the letters differ — sh/n at 1, s/a at 9, m/r at 10 — each "
     "pair falls on one seat under the abjad-cyclic law.")
para("The rhyme court's instrument: a rhyme-preserving permutation "
     "control — Surah 91's fifteen ayah-final rhyme words held seated, "
     "the ayah-initial words shuffled across the 14 boundaries, 10,000 "
     "trials, seed 777. Result: 1,445 of 10,000 shuffles (14.4%) "
     "produced a repeated boundary-spanning 10-gram. With the rhyme "
     "held and all else broken, a collision of the specimen's length "
     "and kind arises roughly one time in seven. The rhyme is not a "
     "story told about the collision; it is a weighed manufacturer "
     "of it.")
para("Context coordinate: Surah 91's KEY HOLDS at 91.4% concentration "
     "(mode A, ayah-agreement 80.0%); its TVD 0.1118 clears the "
     "distribution floor while its chi-square (19.34, p = 0.0036) "
     "falls short of the Bonferroni bar at 264 notes. The collision "
     "lives in the surah because the surah is concentrated; the three "
     "facts are one fact at three coordinates.")

# ------------------------------------------------------------------- VI
head("VI. THE THIRD COURT — CHANCE")
para("Baselines computed three ways, partings printed: (a) "
     "corpus-empirical — the Quran entire's own note distribution "
     "(332,330 notes: A 27.0 · B 7.1 · C 10.1 · D 7.1 · E 19.3 · "
     "F 19.8 · G 9.7 percent); (b) reference-Arabic — the published "
     "general-Arabic table through the same law; (c) unit-local — the "
     "specimen's own surah, the most generous baseline. Under letter "
     "independence, p(s) = Π f(note); λ = W·p(s) over W windows; the "
     "companion rate for ANY collision of length L is C(W,2)·q^L.")
para("Specimen 1 (Surah 91: N = 264, W = 255, observed 2):",
     style="B", space=1)
row(["Economy", "p(string)", "λ = W·p", "P(≥ 2)"],
    [42, 42, 42, 46], bold=True)
row(["corpus-empirical", "2.007e-07", "5.12e-05", "1.3e-09"],
    [42, 42, 42, 46])
row(["reference-Arabic", "1.044e-07", "2.66e-05", "3.5e-10"],
    [42, 42, 42, 46])
row(["unit-local", "3.998e-07", "1.02e-04", "5.2e-09"],
    [42, 42, 42, 46])
para("Expected colliding pairs at L=10 in the surah: 0.001 (corpus) / "
     "0.007 (unit-local). Against every independence baseline the "
     "specimen exceeds, by orders of magnitude — and independence is "
     "the wrong model for a rhymed text, which is DD-3's parting "
     "coordinate: the rhyme-conditioned rate is 14.4% (§V), and "
     "corpus-wide the expected colliding pairs at L=10 total 46.0. "
     "Specimen 1 exceeds the named baseline and sits comfortably "
     "inside the rhyme-conditioned and corpus-wide baselines. Both "
     "halves print; neither is dressed as the other.")
para("Specimen 2 (Surah 18: N = 6,592, W = 6,585, observed 5): the "
     "naive P(≥ 5) = 1.8e-11 is beside the point — four occurrences "
     "are the same two words repeated verbatim, and no letter-economy "
     "baseline prices a formula's recurrence. The collision proper is "
     "the one stray at 18:77: λ = 0.0185 expected stray landings of "
     "that string across the surah, P(≥ 1) ≈ 1.8% — uncommon in this "
     "surah alone. But at L=8 the expected colliding pairs inside "
     "Surah 18 alone total 22.5, and corpus-wide 1,442.5. At 8 notes "
     "in a corpus of 332,330, collisions are not events; they are "
     "weather.")
para("The boundary, weighed at Surah 55: it passes tests 3′ (TVD "
     "0.1114) and 1′ (KEY HOLDS, 64.4%) — two of three, the corpus's "
     "strongest joint coordinate — and its candidate, re-derived "
     "entire through Strand B's machinery, is the 23-note string "
     "AAAAGCBAAAEAFBDFAADDBAG, 3 occurrences (55:60, 70, 76), falling "
     "at sieve (iv) with shared-vocabulary coverages [0.783, 0.957, "
     "0.957]. A composition candidate must recur through substantially "
     "different vocabularies; a recurrence carried by the same words "
     "is the text repeating itself. Surah 55's candidate is "
     "word-carried (a refrain); Surah 18's fifth occurrence is "
     "economy-carried (a stray); Surah 91's pair is rhyme-carried "
     "(a frame). Three carriers, one disposition.")

# ------------------------------------------------------------------- VII
head("VII. THE FOURTH COURT — THE PRECEDENT, WEIGHED BESIDE")
row(["Coordinate", "Song of Solomon", "Surah 91", "Surah 18"],
    [30, 52, 45, 45], bold=True)
row(["Specimen", "EADEEEEEEFE", "GAAEAFAEAF", "EACFAEAE"],
    [30, 52, 45, 45])
row(["Length / occ.", "11 notes, 3 occ.", "10 notes, 2 occ.",
     "8 notes, 5 occ."], [30, 52, 45, 45])
row(["Mechanism", "E/A-dense core", "-hā frame + 3 coin.",
     "formula + 1 stray"], [30, 52, 45, 45])
row(["Disposition", "COLLISION", "COLLISION", "COLLISION"],
    [30, 52, 45, 45], bold=True)
para("The phenomenon is one: a many-to-one projection over a top-heavy "
     "letter economy manufactures string-agreement between unrelated "
     "texts, concentrating exactly where the text itself concentrates. "
     "The mechanisms differ as the texts differ; the class, the "
     "accounting, and the disposition are the precedent's own — “the "
     "audit accounts it, and does not anoint it.”")

# ------------------------------------------------------------------- plate
pdf.add_page()
head("PLATE — THE COLLISION SPECIMENS AT FULL SIZE")
if os.path.exists(PLATE):
    pdf.image(PLATE, x=pdf.l_margin, w=W)
    pdf.ln(3)
para("PLATE-ABC-COLLISION.png (PIL; purple/gold/green on obsidian), "
     "seated beside this PDF in the audit folder. The plate carries "
     "Latin and note-letter content only: PIL does not shape Arabic "
     "script, so no Arabic glyph is attempted there — the limitation "
     "prints here rather than hiding behind tofu. The Arabic spans in "
     "this PDF are set in the Familia Arabic face with text shaping.",
     size=9.5, color=GREY)

# ------------------------------------------------------------------- VIII
head("VIII. VERDICTS — THE FIVE VERDICTS OVER THE FROZEN CLAIMS")
verdicts = [
    ("DD-1", "VERIFIED", "2 occurrences reproduced, offsets 54/69, "
                         "spans as printed (§III)."),
    ("DD-2", "VERIFIED", "5 occurrences reproduced; 4 formula verbatim "
                         "+ 1 unrelated at 18:77 (§III)."),
    ("DD-3", "VERIFIED", "P(≥2) = 1.3e-09 under the corpus economy — "
                         "exceeds the named baseline; the baseline's "
                         "own limit prints at §VI as a parting "
                         "coordinate, not a rescue."),
    ("DD-4", "VERIFIED", "Fāṣila in 15/15 ayahs; frame fixes 7 of 10 "
                         "notes; rhyme-held control collides at "
                         "14.4% (§V)."),
    ("DD-5", "PARTED", "Uncommon at the single-surah coordinate "
                       "(P ≈ 1.8%); guaranteed weather at the corpus "
                       "coordinate (22.5 pairs in-surah at L=8; "
                       "1,442.5 corpus-wide); four of five occurrences "
                       "are verbatim prose, which no chance baseline "
                       "prices (§VI)."),
    ("DD-6", "VERIFIED", "Candidate re-derived entire; sieve (iv) "
                         "coverages [0.783, 0.957, 0.957] — "
                         "word-carried (§VI)."),
    ("DD-7", "FAILS", "No specimen promotes. Every occurrence is "
                      "carried — by rhyme, by formula, or by the "
                      "economy's stray rate. The finding stands "
                      "COLLISION."),
    ("DD-8", "DESCRIBED", "The parallel holds at every comparable "
                          "coordinate (§VII); the mechanism-difference "
                          "describes the two texts."),
    ("DD-9", "VERIFIED", "Both surahs' coordinates re-derived from the "
                         "published streams, exact."),
]
for cid, v, ground in verdicts:
    para(f"{cid} — {v}. {ground}", space=1.4)
para("Tally: VERIFIED 6 · PARTED 1 · DESCRIBED 1 · FAILS 1 · "
     "NOT-SEATED 0. The FAILS sits on DD-7, the promotion claim — "
     "which is the Deep Dive succeeding at its office. Strand B's "
     "UNBUILT verdict is untouched.", style="B")

# ------------------------------------------------------------------- IX
head("IX. TABVLA — SPECIMENS × TESTS × BASELINES")
row(["Specimen", "Unit", "L", "Occ.", "Carrier", "Disposition"],
    [34, 30, 10, 12, 48, 38], bold=True)
row(["GAAEAFAEAF", "Surah 91", "10", "2", "-hā frame + 3 coinc.",
     "COLLISION"], [34, 30, 10, 12, 48, 38])
row(["EACFAEAE", "Surah 18", "8", "5", "formula ×4 + stray",
     "COLLISION"], [34, 30, 10, 12, 48, 38])
row(["AAAAGC… (23)", "Surah 55", "23", "3", "refrain's own words",
     "PROSE — boundary"], [34, 30, 10, 12, 48, 38])
row(["EADEEEEEEFE", "Song of Sol.", "11", "3", "E/A-dense core",
     "COLLISION"], [34, 30, 10, 12, 48, 38])

# ------------------------------------------------------------------- X
head("X. VESTIGATOR — THE REPRODUCTION CHECKS, NAMED")
for t in [
    "V-1 (corpus integrity): the Tanzil XML re-verified by SHA-256 "
    "inside this run; 114 surahs / 6,236 ayahs re-counted. PASS.",
    "V-2 (engine seat): Ruth = 777 re-computed under the imported "
    "abjad table before any specimen was touched. PASS.",
    "V-3 (Specimen 1): independent string search of Surah 91's stream "
    "— exactly 2 occurrences, offsets 54/69, spans matching Strand "
    "B's printed sources word for word. PASS.",
    "V-4 (Specimen 2): exactly 5 occurrences in Surah 18; word-level "
    "classification separates 4 verbatim from the 1 unrelated at "
    "18:77. PASS — after two desk-side classification faults, each "
    "caught against the stream and corrected.",
    "V-5 (boundary candidate): sieves re-run on Surah 55 — maximal "
    "repeats 52 (Strand B printed 52); one candidate survives "
    "(i)–(iii); its (iv) coverages print [0.783, 0.957, 0.957]. PASS.",
    "V-6 (test coordinates): tests 3′/1′ re-derived for Surahs 55 "
    "and 91 — every printed number reproduced exactly, including "
    "91's chi-square parting (p = 0.0036 vs the 0.00044 bar). PASS.",
    "V-7 (plate): PLATE-ABC-COLLISION.png rendered and read back by "
    "eye before seating; specimens, anatomy strip, baselines, and "
    "verdict legible. PASS.",
]:
    para(t, space=1.4)

# ------------------------------------------------------------------- XI
head("XI. FULL SCALE OF INQUIRIES")
para("Who. The founder, whose conditional order commissioned this "
     "Deep Dive; Strand B, whose accounting found the collisions; the "
     "precedent, whose instrument governs. The specimens' author is "
     "the text's own — its rhyme and diction, not a hidden composer "
     "the filter could certify.")
para("What. Two collision specimens, verified and weighed; one "
     "boundary candidate, re-derived; one promotion claim, refused on "
     "the evidence. The finding: COLLISION 2, explained entire.")
para("Where. Surah 91 at offsets 54/69; Surah 18 at offsets "
     "1879/2906/3012/4905/6211; Surah 55 at ayahs 60/70/76. Files in "
     "the Quran audit folder beside Strand B's seats.")
para("When. 2026-12-08, the day of the finding and of the order that "
     "fired on it.")
para("Why. Because the founder's threshold named a clean collision a "
     "catch, and a catch is owed a weighing, not an anointing.")
para("How. Import of the law of record; independent string search; "
     "three-economy chance baselines with the arithmetic shown; a "
     "rhyme-preserving permutation control (10,000 trials, seed 777); "
     "sieve re-derivation at the boundary. Open where open: whether "
     "the hijai-cyclic alternative law seats collisions of its own is "
     "NOT RUN (as in Strand B) and stands open; the permutation "
     "control prices Surah 91's frame only.")

# ------------------------------------------------------------------- XII
head("XII. THE FOUR-ELEMENT TEST")
para("Inputs. The founder's conditional order and threshold "
     "(2026-12-08 15:42 EST); Strand B's instrument, battery, output, "
     "and published streams; the Tanzil Uthmani v1.1 corpus (SHA-256 "
     "verified in-run); the Whole-Book ABC Audit's Song of Solomon "
     "specimen.")
para("Processes. Import (not re-implementation) of Strand B's "
     "normalization, mapping law, loader, and sieves; engine "
     "self-test; independent occurrence search and classification; "
     "chance baselines under three letter economies; note-by-note "
     "rhyme anatomy; a 10,000-trial rhyme-preserving permutation "
     "control; boundary re-derivation through sieves (i)–(iv).")
para("Outputs. The instrument (THE-ABC-COLLISION-DEEP-DIVE.md); "
     "deep_dive_battery.py; deep_dive_output.txt; "
     "PLATE-ABC-COLLISION.png; this MAGVS PDF and its copy in "
     "~/workspace/your_files/.")
para("Tolerances. Reproduction is exact or the failure prints at its "
     "coordinate — met. Baselines are stated before their verdicts "
     "and computed under the economy the commission named. The "
     "finding's label changes only if the evidence promotes it — it "
     "did not, and COLLISION stands.")

head("TABLE OF AUTHORITIES")
para("PONTIFEX AND ABC — THE QURAN (Strand B, 2026-12-08) — the "
     "finding under audit. The Whole-Book ABC Audit (house instrument "
     "of record, 2026-12-02/03) — the method and the Song of Solomon "
     "specimen. Tanzil Project, Quran Text (Uthmani, Version 1.1), "
     "CC-BY 3.0 — the corpus. Wikipedia, Arabic letter frequency — "
     "the reference economy. The birthday problem of classical "
     "probability — the colliding-pair arithmetic of §VI, cited as "
     "method.")

head("COLOPHON")
para("Generated by deep_dive_battery.py and the desk's weighing of "
     "its output — the conditional extension of the Arabic Scriptures "
     "Audit Program, Source 1, fired by the founder's standing order "
     "of 2026-12-08 on Strand B's COLLISION 2 finding. Not pushed or "
     "announced by this desk; the coordinator does both.")
para("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe "
     "(Greek, -ARR, All Rights Reserved, Without Prejudice). The "
     "corpus is the tradition's; the collisions are the projection's; "
     "the verdicts are the data's. Method of Science. Aim of "
     "Religion.", align="C", space=1)
para("All Rights Reserved without Prejudice.\n"
     "Under the Authority of the Living Man, standing in his Reservation.",
     align="C", space=2)
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, "
     "All Rights Reserved, Without Prejudice. Right of claim hereby "
     "reserved and coined under the authority of the Living Man.",
     style="B", align="C", space=2)
para("93 — Live, Love, and let Love, Live.", align="C")

pdf.output(OUT_LOCAL)
pdf.output(OUT_YOUR)
print(f"wrote {OUT_LOCAL} ({pdf.page_no()} pages)")
print(f"wrote {OUT_YOUR}")

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
