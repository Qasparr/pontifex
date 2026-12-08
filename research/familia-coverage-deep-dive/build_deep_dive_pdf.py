#!/usr/bin/env python3
# THE FAMILIA COVERAGE DEEP DIVE — MAGVS PDF builder (fpdf2).
# Set in the delivered Familia faces themselves: the family-66 master for
# the body, SerifBold/Oblique from the held shelf for emphasis, the
# family-66 Arabic face for the Arabic runs. The instrument is printed
# in the fonts it weighs.
# House rule (fpdf2): every multi_cell passes new_x/new_y explicitly —
# the pen otherwise stays at the right margin and the next cell dies.

import os
import sys

sys.path.insert(0, os.path.expanduser("~/.local/lib/python3.12/site-packages"))
from fpdf import FPDF, XPos, YPos  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
F66 = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm-family-66")
SHELF = os.path.expanduser("~/workspace/pontifex/fonts/lex-stellarrvm")
LOGO = os.path.expanduser("~/workspace/templates/doctrine-logo.png")
OUT_LOCAL = os.path.join(HERE, "THE-FAMILIA-COVERAGE-DEEP-DIVE-MAGVS.pdf")
OUT_YOUR = os.path.expanduser(
    "~/workspace/your_files/THE-FAMILIA-COVERAGE-DEEP-DIVE-MAGVS.pdf")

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


def verdict(cid, text, v):
    pdf.set_font("fam", "B", 10.5)
    pdf.set_text_color(*PURPLE)
    pdf.multi_cell(0, 5.4, f"{cid} — {v}", new_x=XPos.LMARGIN,
                   new_y=YPos.NEXT)
    para(text, size=10.5)


# ---------------------------------------------------------------- title block
if os.path.exists(LOGO):
    lw = 26
    pdf.image(LOGO, x=(pdf.w - lw) / 2, w=lw)
    pdf.ln(2)
pdf.set_font("fam", "B", 19)
pdf.set_text_color(*PURPLE)
pdf.multi_cell(0, 8.5, "THE FAMILIA COVERAGE DEEP DIVE",
               new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
para("A Scientific Illuminist treatment of the Lex Stellarrvm Familia "
     "coverage system — its plates, its Update, and its Arabic Lexend — "
     "weighed in six courts", size=11, style="I", align="C", space=3)
para("Authorship attributed exclusively to Johnathan 'Qasparr' Monroe "
     "(Greek, -ARR, All Rights Reserved, Without Prejudice)",
     size=10.5, align="C", space=1)
para("VIII day of December, Dies Martis, Sol in Sagittarius, "
     "Moon 10 / Day 12 of 28, Anno V:xii e.n. (2026 e.v.)",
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

# ------------------------------------------------------------------- court I
head("I. THE COMMISSION AND THE EXHIBITS")
para("The founder's order (2026-12-08 14:47 EST): “if we have the quota "
     "left do a Deep Dive on what we worked on this morning — here is the "
     "pdfs and plates.” His framing for the batch (14:52 EST, verbatim): "
     "“we upgraded Lex Stellarrvm Familia with a new system that is pretty "
     "much the same but expands it.” The batch is weighed two ways: on its "
     "own claims (Courts I–V of the register), and as an upgrade against "
     "the desk's Familia of record (the Delta, §VII) — prior seats "
     "marked, never vanished.")
para("Exhibits, preserved byte-identical in plates/ beside the instrument: "
     "Plate III — Code Tongues; Plate IV — One Rule, Four Systems; "
     "Plate V — Spoken Anchor; Plate VI — 12 Spoken Tongues; Plate VII — "
     "66 Vowel Counts; Plate IX — Coverage Map; the Familia Update v2 PDF; "
     "the Arabic Scriptures Lexend PDF; the founder's screenshot of the "
     "Update, pp. 1–2.")
para("Receipts — the returns of record. Four PDFs in the upload are the "
     "desk's own work handed back; they are receipted, not re-audited: "
     "the strike-2 RUN-REPORT, THE-MOTHER-EQUATION-AUDIT, and "
     "SEALED-PREDICTION-PRACTICE. The Rodin audit arrived twice, "
     "byte-identical — MD5 6633bc095a21b24677128c62a5446ca6 for both "
     "copies: one document, two copies, receipted once. Plate IX likewise "
     "arrived twice, byte-identical (MD5 91d3ac43… both). The Update "
     "screenshot agrees with the Update PDF of record.")
para("Receipt — the cited exhibit, outside the freeze. The @mathematica "
     "Fibonacci nesting plate (1=1, 2=11, 3=21, 5=212, 8=21212, "
     "13=21212212) is not a Familia plate: source @mathematica, the Rodin "
     "reel's page; the founder cites it as his visual for “nesting AVDs” "
     "in the driver work (his clarification of record, 2026-12-08, with "
     "its blooming-onion-vassal extension). Receipted as a cited exhibit; "
     "no verdict is entered on it here. One observation rides in the "
     "receipt only: the strings' digit sums run 1, 2, 3, 5, 8, 13.")
para("The four-element content test. Inputs: the exhibits; the seated "
     "build record (the family-66 build report and glyph gate; the "
     "17-member held shelf); the house's Arabic law; standard "
     "phonological and Unicode references. Processes: claims frozen "
     "first (50 claims); an arithmetic/Unicode/census battery over the "
     "exhibits and the built faces; six courts. Outputs: this instrument "
     "in Markdown and MAGVS PDF, the battery and its output, the "
     "preserved plates. Tolerances: zero at the gate — a claim verifies "
     "under its stated convention or parts at the coordinate where the "
     "convention does unmarked work; a seat with no evidence prints "
     "NOT-SEATED, never filled.")

head("II. COURT I — ARITHMETIC")
para("The battery decided this court entire, and the plates pass through "
     "it almost clean. The distribution sums to 66; the binomial seats "
     "are exact — C(12,2) = 66, C(12,3) = 220; Plate IX's spoken line "
     "agrees with Plate VII's table cell-for-cell; CLEOPATRA's 8 + 5 = 13 "
     "and the braille powers 2^6 = 64, 2^8 = 256 are exact (A1–A6, "
     "VERIFIED). Two partings, both in the prose around the numbers: the "
     "Update's “all 64 6-dot patterns + 256 8-dot patterns,” read "
     "additively, asks 320 glyphs of a 256-codepoint block — the 64 are "
     "the first 64 of the 256 (A7, PARTED); and Plate IX heads its code "
     "seat “CODE — 12” over eleven names, C++ dropped, though the Update "
     "and Plate III each name twelve (A8, PARTED). One seat arithmetic "
     "cannot fill: the distribution's per-cell assignments — no exhibit "
     "enumerates the 66 tongues with their counts (A9, NOT-SEATED).")

head("III. COURT II — PHONOLOGY")
para("Under the plates' own standard — qualities vs phonemes vs tokens "
     "kept separate — the core table is remarkably sound. Spanish 5, "
     "Japanese 5/10, Latin 5/10, Arabic 3/6 verify as the textbook seats "
     "(P1–P4). Greek 7 verifies at the classical seat, the house's own "
     "canon (P7); Hebrew 7 at the Tiberian seat (P8); French 11 with "
     "nasals separate, Russian 5–6 with reduction, Mandarin 6 with "
     "tones, German 14 — each inside the published range, under the "
     "convention the plate prints (P9–P11, P13). Plate V's anchor seats "
     "are the standard cardinal reference qualities (P15); sign's five "
     "parameters are the standard apparatus of sign linguistics (P14).")
para("Two partings at named coordinates. Korean's harmony tag (P6): the "
     "count 7 verifies for modern Seoul, post-merger (P5), but vowel "
     "harmony is Middle Korean's system — the modern language keeps "
     "remnants, not a living harmony. English's unnamed dialect (P12): "
     "twelve monophthongs is Received Pronunciation's count; a vowel "
     "count is a dialect property, and the founder's own Detroit English "
     "does not hold RP's twelve. The number is real; its seat is unnamed.")

head("IV. COURT III — COVERAGE")
para("Coverage is a claim about built things, and the built record is "
     "examinable: the battery's census ran over all 33 built faces. What "
     "is built verifies — the family-66 glyph gate stands 13/13 PASS of "
     "record, and best-face block coverage runs Latin 89%, Greek 94%, "
     "Cyrillic 100%, Hebrew 78%, Arabic 99%, Hiragana 97%, Katakana "
     "100%, CJK 99.9%, Hangul 99.9% (C2, VERIFIED). The printed ranges "
     "are nearly impeccable: ten of ten spoken/braille ranges match the "
     "official blocks (C7), and the SignWriting span U+1D800–U+1DAAF "
     "covers the entire assigned repertoire of 672 characters, the "
     "block's tail being unassigned (C6, VERIFIED).")
para("What is not built parts or fails. The Update's seven faces are a "
     "specification, not a shelf — its own steps are future-tense and "
     "none of its seven filenames exists; the built family stands in "
     "another partition (C1, PARTED). At the Sign seat, Plate IX's “No "
     "Black Blocks” fails as present coverage: SignWriting coverage in "
     "every built face is 0.0%, and no sign face has been built (C3, "
     "FAILS). Braille parts the other way: no dedicated face, yet the "
     "block stands at 100% in the built ABC face (C4, PARTED). The "
     "Update assigns HamNoSys a Unicode range it cannot have — HamNoSys "
     "is not encoded in Unicode at all; the range printed is Sutton "
     "SignWriting's (C5, FAILS). Lesser coordinates: Indic is cited in "
     "the rationale and seated nowhere in the map (C8, PARTED); the "
     "Display office is exercised in artifacts, these plates among them, "
     "while no Display typeface stands built (C10, PARTED); the Code "
     "Mono validity property has no built face to test (C9, NOT-SEATED).")

head("V. COURT IV — THE ARABIC LEXEND")
para("The Lexend's factual spine is strong: 114 surahs (L1); the "
     "6,236-ayah count with its edition named (L2); the Barnabas dating "
     "(L4); the six-and-four hadith collections (L5); the absent "
     "pre-Islamic Arabic Bible (L6) — all VERIFIED. One parting: the "
     "earliest manuscripts “date to the mid-to-late 7th century,” but the "
     "Birmingham parchment's radiocarbon range opens in 568 CE — late 6th "
     "to mid 7th; the printed span starts the range some fifty years late "
     "at that coordinate (L3, PARTED).")
pdf.set_font("ara", "", 11)
pdf.set_text_color(*BLACK)
pdf.multi_cell(0, 5.4, "راعوث", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
para("The ordered cross-check — RUTH (ra'uth) = 777 under the house's "
     "abjad — the battery recomputes: 200+1+70+6+500 = 777. But the "
     "Lexend weighs no letter-values anywhere: no abjad, no gematria, no "
     "Ruth seat. There is no coordinate of conflict and none of "
     "agreement inside it; the cross-check stands against silence "
     "(L7, NOT-SEATED) — neither smoothed into agreement nor dressed "
     "as dissent.")

head("VI. COURT V — SYNERGY")
para("The plates' scaling language is the seated architecture's own law: "
     "the 66 branches stand of record as C(12,2) pairing manifests that "
     "do not duplicate glyphs (census BOUNDARY 30 · BUILT 12 · UNBUILT "
     "24, printed as carried), and Plate IV's “comparison, not merger” "
     "restates that law (S1, VERIFIED). The Divine Nine and Plate VII's "
     "9-row are kept in separate seats by the plates themselves — the "
     "Nine is the Greek interlingua of record; the row counts tongues "
     "holding nine qualities (S2, VERIFIED as kept discipline). "
     "“CLEOPATRA 5 + 3” at the 8-row is an internally consistent "
     "cross-reference at construction tier (S3, DESCRIBED); Plate V "
     "labels itself “BUILT As Construction” with its historical claim "
     "“UNBUILT both ways” — its tier marking is correct under house law "
     "(S4, DESCRIBED). The Lexend's typeface note — the Familia not "
     "present in that runtime, the substitution self-flagged — is "
     "accurate, and locates the family's open seat precisely: the glyphs "
     "are built; the distribution is what is not yet everywhere the work "
     "travels (S5, DESCRIBED).")

head("VII. DELTA — THE UPGRADE WEIGHED")
para("Identical — the law (D1, VERIFIED). The Anchor and the tuning law "
     "carry over word-for-word: “Same tuning, not same doing” opens the "
     "Update as its carried-over rule and closes the plates' footers; "
     "the scaling frame — twelve tongues, 66 branches, 220 triads, "
     "branches as comparison not merger — is the same architecture.")
para("Changed — the roster (D2, PARTED). The twelve are not the same "
     "twelve. Six carry over: Greek, Hebrew, Arabic, Latin, Japanese, "
     "Korean. Six are new seats: English, Spanish, French, German, "
     "Russian, Mandarin. Six leave the roster: Ge'ez, Armenian, Coptic, "
     "Georgian, Glagolitic, and Cyrillic as a tongue — Cyrillic "
     "continues as Russian's script seat in the Text face. The "
     "consequence is exact: the seated branch manifests pair the prior "
     "twelve; the plates' 66 pair the new twelve. The number carries; "
     "the pairings are a new set. The retired roster's faces stand "
     "built, gated, and unstruck.")
para("Expanded — the coverage and the layers (D3, VERIFIED as "
     "disposition). The upgrade reaches Sign (two notations), Braille, "
     "Code, and Display; adds the vowel-count distribution as a table "
     "of record; and seats the triads as a NEW layer that does not "
     "rewrite the old. The Update rules that disposition itself: “Do "
     "not overwrite the current TTF… Old proofs must still render”; "
     "“No ATTESTED face rewritten.” This desk strikes nothing either. "
     "The expansions' built state is Court III's weighing: as design "
     "they are specified entire; as files they stand where C1–C10 "
     "print them.")
para("Changed — the architecture, and its argument (D4, PARTED). The "
     "headline change is real: one family of script faces becomes a "
     "seven-face system in which SignWriting is a renderer, not a font. "
     "The Update argues necessity (“Why Not One TTF”): one TTF cannot "
     "hold Arabic joining, Indic reordering, Japanese vertical, Hangul "
     "composition, SignWriting 2D, and Braille logic without breaking "
     "one. The argument verifies entire at exactly one seat — "
     "SignWriting, genuinely not a linear system. As a universal it is "
     "refuted by the house's own shelf: the held Sans member holds "
     "seven scripts in one file; the ABC face holds the whole Braille "
     "block in one TTF; Arabic joining and Latin coexist in built "
     "faces. The split stands as an engineering choice — with real "
     "gains the dive credits: a glyph gate per script, attestation per "
     "face, no face forced to be another. A choice honestly made needs "
     "no borrowed necessity; at the SignWriting seat the necessity is "
     "real, and there it is credited entire.")
para("The dive's one-line finding: the Familia's numbers are honest, "
     "its phonology disciplined, its spoken faces built and gated — "
     "and its coverage map is a specification wearing the dress of a "
     "shelf. The distance between the family as designed and the family "
     "as built is exactly the v2 build list, now printed coordinate by "
     "coordinate; and the upgrade, for all its expansion, halves the "
     "tongue roster it inherits while keeping its law entire.",
     style="I")

# --------------------------------------------------------------------- TABVLA
head("VIII. TABVLA — THE CLAIMS REGISTER")
ROWS = [
    ("A1", "Distribution sums to 66", "VERIFIED"),
    ("A2", "C(12,2) = 66 branches", "VERIFIED"),
    ("A3", "C(12,3) = 220 triads", "VERIFIED"),
    ("A4", "Plate IX line == Plate VII rows", "VERIFIED"),
    ("A5", "CLEOPATRA 13 = 8 + 5", "VERIFIED"),
    ("A6", "Braille 64 / 256", "VERIFIED"),
    ("A7", "Update “64 + 256” additive", "PARTED"),
    ("A8", "“CODE — 12” (Plate IX lists 11)", "PARTED"),
    ("A9", "Distribution per-cell assignments", "NOT-SEATED"),
    ("P1", "Spanish 5", "VERIFIED"),
    ("P2", "Japanese 5 / 10", "VERIFIED"),
    ("P3", "Latin 5 / 10", "VERIFIED"),
    ("P4", "Arabic 3 / 6", "VERIFIED"),
    ("P5", "Korean 7 (modern Seoul)", "VERIFIED"),
    ("P6", "Korean “+ harmony”", "PARTED"),
    ("P7", "Greek 7 (classical seat)", "VERIFIED"),
    ("P8", "Hebrew 7 (Tiberian seat)", "VERIFIED"),
    ("P9", "French 11 + nasals", "VERIFIED"),
    ("P10", "Russian 5–6 + reduction", "VERIFIED"),
    ("P11", "Mandarin 6 + tones", "VERIFIED"),
    ("P12", "English 12 + diphthongs", "PARTED"),
    ("P13", "German 14", "VERIFIED"),
    ("P14", "Sign's five parameters", "VERIFIED"),
    ("P15", "Plate V anchor qualities", "VERIFIED"),
    ("C1", "“Familia = 7 faces” as built", "PARTED"),
    ("C2", "Spoken faces built & gated", "VERIFIED"),
    ("C3", "“No black blocks” at Sign", "FAILS"),
    ("C4", "The Braille face", "PARTED"),
    ("C5", "HamNoSys Unicode range", "FAILS"),
    ("C6", "SignWriting printed range", "VERIFIED"),
    ("C7", "Remaining printed ranges", "VERIFIED"),
    ("C8", "Indic in rationale, not in map", "PARTED"),
    ("C9", "Code Mono validity property", "NOT-SEATED"),
    ("C10", "The Display face", "PARTED"),
    ("L1", "114 surahs", "VERIFIED"),
    ("L2", "6,236 ayahs (Egyptian count)", "VERIFIED"),
    ("L3", "Manuscripts “mid-to-late 7th c.”", "PARTED"),
    ("L4", "Barnabas medieval", "VERIFIED"),
    ("L5", "Six Sunni + four Shia collections", "VERIFIED"),
    ("L6", "No pre-Islamic Arabic Bible", "VERIFIED"),
    ("L7", "Abjad cross-check (Ruth 777)", "NOT-SEATED"),
    ("S1", "66 branches as seated", "VERIFIED"),
    ("S2", "Divine Nine ≠ 9-row", "VERIFIED"),
    ("S3", "CLEOPATRA 5 + 3 at the 8-row", "DESCRIBED"),
    ("S4", "Plate V self-labels", "DESCRIBED"),
    ("S5", "Lexend typeface note", "DESCRIBED"),
    ("D1", "Anchor & tuning law identical", "VERIFIED"),
    ("D2", "“The same twelve tongues”", "PARTED"),
    ("D3", "Nothing prior struck", "VERIFIED"),
    ("D4", "“Why Not One TTF” argument", "PARTED"),
]
VCOLOR = {"VERIFIED": (0x1E, 0x6B, 0x1E), "PARTED": (0x8A, 0x6D, 0x00),
          "DESCRIBED": (0x44, 0x44, 0x88), "NOT-SEATED": (0x55, 0x55, 0x55),
          "FAILS": (0x8B, 0x00, 0x00)}
colw = (14, W - 44, 30)
pdf.set_font("fam", "B", 9.5)
for i, t in enumerate(("ID", "Claim", "Verdict")):
    pdf.cell(colw[i], 5.6, t, border="B")
pdf.ln(6.4)
for cid, claim, v in ROWS:
    pdf.set_font("fam", "B", 9.5)
    pdf.set_text_color(*BLACK)
    pdf.cell(colw[0], 5.2, cid)
    pdf.set_font("fam", "", 9.5)
    pdf.cell(colw[1], 5.2, claim)
    pdf.set_font("fam", "B", 9.5)
    pdf.set_text_color(*VCOLOR[v])
    pdf.cell(colw[2], 5.2, v)
    pdf.ln(5.6)
pdf.set_text_color(*BLACK)
para("Tally: 50 claims — VERIFIED 31 · PARTED 11 · DESCRIBED 3 · "
     "NOT-SEATED 3 · FAILS 2.", style="B", space=3)

# ---------------------------------------------------------------- VESTIGATOR
head("IX. VESTIGATOR — THE PROOF REPORT")
for t in [
    "1. Exhibits preserved and hashed — eleven files copied "
    "byte-identical into plates/; the Plate IX second copy and the Rodin "
    "second copy each proved byte-identical to their firsts by hash, "
    "not by eye.",
    "2. The battery — familia_battery.py, 26/26 checks PASS: every "
    "arithmetic seat recomputed; ten printed Unicode ranges matched "
    "against the official block table; the SignWriting assigned-"
    "repertoire census taken from the Unicode data itself (672 "
    "assigned characters, all inside the printed span). One check's "
    "expectation was inverted on its first run (it expected assigned "
    "characters above U+1DAAF and found none); the correction is "
    "printed in the battery beside the check, marked, not vanished.",
    "3. The cmap census — fontTools over all 33 built faces (both "
    "shelves): best-face block coverage as printed at C2; Braille "
    "Patterns 100% in LexStellarrvm-ABC.ttf; Sutton SignWriting 0.0% "
    "in every face. The census, not the map, is the coverage court's "
    "primary evidence.",
    "4. The build record read entire — the family-66 build report "
    "(glyph gate 13/13 PASS; branches as manifests; census BOUNDARY "
    "30 · BUILT 12 · UNBUILT 24) and the held shelf's README "
    "(seventeen members, one family name).",
    "5. The Lexend read entire — its claims weighed at L1–L7; the "
    "abjad cross-check recomputed by the battery (777) and the Lexend "
    "searched for any letter-value seat: none exists.",
    "6. What was not checked — no face was rendered to image in this "
    "dive; “no black blocks” was weighed as a cmap-coverage claim (the "
    "record's own gate standard), not re-proven by rendering. The "
    "66-cell enumeration (A9) was sought in the exhibits and the "
    "seated record and not found; the seat stands open.",
    "7. The roster comparison (Delta) — struck name-by-name from the "
    "family-66 build report's seat table against Plate VI's roster: "
    "six carried, six new, six retired-as-tongues, as printed at D2. "
    "The multi-script single files cited at D4 are the build report's "
    "own inventory rows and this dive's census.",
]:
    para(t, size=10.5)

head("X. TABLE OF AUTHORITIES (CONDENSED)")
for t in [
    "The exhibits of record (Plates III–VII, IX; Familia Update v2; "
    "the Arabic Lexend), preserved in plates/.",
    "The family-66 build report and BUILD-DATA.json "
    "(pontifex/fonts/lex-stellarrvm-family-66/); the held shelf README "
    "(pontifex/fonts/lex-stellarrvm/); the lex-stellarrvm skill (live "
    "seat: pontifex fonts/).",
    "The Unicode Standard: block table and character data, via the "
    "battery's unicodedata census.",
    "Standard phonological references as weighed in Court II (cardinal "
    "vowel framework; Tiberian vocalization; modern Seoul inventory; "
    "RP and standard German/French/Russian/Mandarin analyses; Stokoe's "
    "sign parameters).",
    "Birmingham Qur'an manuscript radiocarbon dating (568–645 CE, "
    "University of Birmingham) at L3.",
    "House law: gematria weighed in its own tongue (abjad at L7; RUTH "
    "= 777 of record, Ruth pilot); the Divine Nine register at S2; the "
    "family-66 architecture (corrected copy, SHA-256 9eae1797…) at S1 "
    "and D2.",
]:
    para("•  " + t, size=10.5, space=1.2)

head("XI. COLOPHON")
para("Generated at the desk under the founder's Deep Dive order of "
     "2026-12-08, from the exhibits he handed over the same day. "
     "Composition: set in the delivered Familia faces themselves — the "
     "master face for the body, the Arabic face for the Arabic runs — "
     "the instrument printed in the fonts it weighs. Exclusive "
     "authorship as the title block states. ARR/WP. Method of Science. "
     "Aim of Religion.")
para("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, "
     "All Rights Reserved, Without Prejudice. Right of claim hereby "
     "reserved and coined under the authority of the Living Man.",
     style="B", align="C", space=2)
para("93 — Live, Love, and let Love, Live.", style="B", align="C")

pdf.output(OUT_LOCAL)
pdf.output(OUT_YOUR)
print(f"pages={pdf.page_no()} -> {OUT_LOCAL}")
print(f"copy  -> {OUT_YOUR}")
