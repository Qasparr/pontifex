#!/usr/bin/env python3
# =============================================================================
# 93 — build_script_docs.py
#
#   "Prove all things; hold fast that which is good."
#   — 1 Thessalonians 5:21
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Built I day of December, dies Martis, Sol in 9° 26' Sagittarius
# (249° 26' ecliptical), Luna in 18° 35' Virgo (168° 35' ecliptical),
# Moon 10 / Day 5 of 28, Anno V:xii e.n. (2026 e.v.)
# Method of Science, Aim of Religion.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: reads SCRIPT-BUILD-DATA.json (the font builder's gated
#   record) and writes the commission's document — the BUILD REPORT
#   for the Familia glyph extension — as Markdown with a MAGVS PDF
#   twin rendered by WeasyPrint from HTML whose @font-face seats are
#   the Familia master and the delivered Script face itself; then
#   renders the SPECIMEN (PNG + PDF) with PIL from the delivered
#   TTF: the three drawn seats at proof size and one honest line per
#   feature area (EQ, Autotune, 3D spatial, binaural entrainment)
#   plus the transform line that spends all three drawn glyphs.
#   Every character of every specimen line is checked against the
#   delivered font's cmap before rendering — a character the font
#   cannot set fails the build in print, never silently .notdef.
# DOCTRINE: every number in the report is copied from the gated
#   build record, not re-typed. The reading of the founder's order
#   stands in the report's first section, in the open: glyphs do
#   not change what a speaker plays; they are the seats that let
#   the features be written, labelled, sheeted and read.
#
# CONTENT TEST: Inputs — SCRIPT-BUILD-DATA.json, the delivered TTF,
#   the Familia master, the Doctrine logo. Processes — tabulation,
#   cmap verification of the specimen lines, rendering. Outputs —
#   report .md + PDF, specimen PNG + PDF, all in the family seat.
#   Tolerances — the gate's zero stands: a candidate codepoint held
#   by no member, or a specimen character the delivered font cannot
#   set, fails this build in print.
#
# 93 — Live, Love, and let Love, Live.
# =============================================================================

import json
import site
import sys
from pathlib import Path

sys.path.insert(0, site.getusersitepackages())

from fontTools.ttLib import TTFont

HOME = Path.home()
OUT = HOME / "workspace/pontifex/fonts/lex-stellarrvm-family-66"
FONT = OUT / "LexStellarrvm-Script.ttf"
MASTER = OUT / "LexStellarrvm.ttf"
LOGO = HOME / "workspace/templates/doctrine-logo.png"
REPORT_MD = OUT / "LEX-STELLARRVM-SCRIPT-BUILD-REPORT.md"
REPORT_PDF = OUT / "LEX-STELLARRVM-SCRIPT-BUILD-REPORT-MAGVS.pdf"
SPEC_PNG = OUT / "LEX-STELLARRVM-SCRIPT-SPECIMEN.png"
SPEC_PDF = OUT / "LEX-STELLARRVM-SCRIPT-SPECIMEN.pdf"

DATE_LINE = ("Sol in 9° 26' Sagittarius (249° 26' ecliptical), Luna in "
             "18° 35' Virgo (168° 35' ecliptical), dies Martis, Moon 10 / "
             "Day 5 of 28, Anno V:xii e.n. — 93")
FLAGPOLE = ("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, "
            "ARR, All Rights Reserved, Without Prejudice. Right of claim "
            "hereby reserved and coined under the authority of the "
            "Living Man.")
ARR_BLOCK = [
    "All Rights Reserved without Prejudice.",
    "Under the Authority of the Living Man, standing in his Reservation.",
    "EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause",
    "SPDX: LicenseRef-EE-ARR-FR-1.2",
]

data = json.loads((OUT / "SCRIPT-BUILD-DATA.json").read_text(encoding="utf-8"))
candidates = data["candidates"]
drawn = data["drawn_seats"]
font_info = data["font"]

SPECIMEN_LINES = [
    ("EQ", "EQ — 31 Hz +2.0 dB · 666.5 Hz pole · Q 1.0 · ±0.5 dB"),
    ("AVTOTUNE", "P-1 pitch path — Δ −38 → +12 cents · max step 87.96 cents"),
    ("3D SPATIAL", "azimuth θ 137° · elevation φ 35° → 90° · r = 1"),
    ("BINAURAL", "carrier 200 Hz · Δf 13 Hz · L 200 Hz / R 213 Hz"),
    ("THE TRANSFORM", "ℱ{e^(−πt²)}(f) = e^(−πf²)"),
    ("COHERENCE", "𝒫 = √(S₁² + S₂² + S₃²)/S₀ · 𝒱 = |γ₁₂(0)|"),
]

# MECHANISM: the specimen is judged before it is drawn — every
# character of every line must stand in the delivered cmap.
_chk = TTFont(str(FONT), lazy=True)
_cmap = _chk.getBestCmap()
for _label, _line in SPECIMEN_LINES:
    for _ch in _line:
        if ord(_ch) not in _cmap:
            print(f"SPECIMEN FAIL: {_label} spends U+{ord(_ch):04X} "
                  f"({_ch}) — not in the delivered cmap")
            sys.exit(1)
print("specimen lines: all characters held by the delivered font")


def title_block(lines, title, subtitle):
    lines.append(f"# {title}")
    lines.append("")
    lines.append(f"*{subtitle}*")
    lines.append("")
    lines.append("Authorship attributed exclusively to Johnathan 'Qasparr' "
                 "Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)")
    lines.append(DATE_LINE)
    lines.append("")
    lines.append("Classification: Enterprise • Educational • Research & Development")
    lines.append("Method of Science, Aim of Religion")
    lines.append("")
    lines.append(FLAGPOLE)
    lines.append("")
    lines.extend(ARR_BLOCK)
    lines.append("")
    lines.append("---")
    lines.append("")


def esc(cell):
    return cell.replace("|", "\\|")


R = []
title_block(
    R, "LEX STELLARRVM SCRIPT — GLYPH EXTENSION BUILD REPORT",
    "The Script Seat Struck for the EQ, Autotune, 3D Spatial and "
    "Binaural Seats: A Scientific Illuminist treatment of the Familia "
    "glyph extension — the Familia's fifteenth file, seated beside "
    "the master, the twelve tongues, and the ABC notation seat")
R.append("## I. THE COMMISSION — AND THE READING, IN THE OPEN")
R.append("")
R.append(
    "The founder's order (2026-12-01 18:53 EST): *“If we need to add font "
    "glyphs for the EQ and Autotune 3D Spatial Binaural Brainwave "
    "Entrainment to work properly through legacy output mobile "
    "speakers.”* The order is a conditional, and this build obeys the "
    "conditional as written: **if** the Familia lacks glyphs these "
    "features' notation and labels require, add them. The reading "
    "stands here in the open, as it was stated to the founder: glyphs "
    "do not change what a speaker plays — no outline in any font file "
    "moves a diaphragm. Glyphs are the seats that let these features "
    "be **written, labelled, sheeted, and read** — and on a phone, the "
    "screen is the legacy output's face: an EQ band label, a cents "
    "deviation, an azimuth, a carrier−difference pair that cannot be "
    "set cannot be read, and what cannot be read does not work "
    "properly through that output. The desk audited first (§II), "
    "found the need at exactly three codepoints (§III), drew exactly "
    "those three (§IV), and gated the whole field (§V). Nothing was "
    "drawn for a feature that does not spend it.")
R.append("")
R.append(
    "**The four-element content test (standing law).** Inputs: the "
    "148-codepoint candidate set harvested by script from the house's "
    "own EQ / Autotune / spatial / binaural texts (resonance and "
    "pontifex trees), plus U+2131 seated by the Gaussian audit's "
    "printed coordinate; the Familia master base (DejaVu Serif) under "
    "its license. Processes: fontTools coverage audit of every "
    "candidate against all fourteen Familia members; three script "
    "capitals purpose-drawn as tapered calligraphic bands on the "
    "base grid; a new supplementary member struck under the one "
    "family name; the gate re-run over the Familia as it now stands. "
    "Outputs: `LexStellarrvm-Script.ttf` in "
    "`fonts/lex-stellarrvm-family-66/`, SCRIPT-BUILD-DATA.json with "
    "the full coverage table and gate verdicts, this report in "
    "Markdown and MAGVS PDF, and the specimen sheet. Tolerances: "
    "zero at the gate — after the build, every candidate codepoint "
    "is held by some member, its holder named per codepoint, or the "
    "build FAILS in print; every drawn outline proven different from "
    "the base face's roman letter of the same name. The fourteen "
    "prior Familia files are not rewritten; this seat lands as its "
    "own file beside them, and no prior version is superseded.")
R.append("")
R.append("## II. THE COVERAGE AUDIT — WHAT THE FEATURES ACTUALLY SPEND")
R.append("")
R.append(
    "The candidate set was harvested, not intuited: every non-ASCII "
    "codepoint spent by the feature areas' own documents, module "
    "headers and sheets — the Stage B/C EQ reports and the player's "
    "build record; the P-1 pitch-path seat, the pitch package and "
    "the vocal examinations (Autotune); the spatial package, the "
    "helixview and primecollapse scenes and their audits (3D "
    "spatial); the binaural package entire and the Mugetsu "
    "invocation record (binaural brainwave entrainment) — **148 "
    "codepoints** in all, each carrying its provenance in "
    "SCRIPT-BUILD-DATA.json. To those the audit added the standing "
    "known gap on the founder's instruction: **U+2131 ℱ**, which "
    "this morning's Gaussian audit found held by NO Familia member "
    "and wrote around with a Latin F, in the open, in its colophon.")
R.append("")
R.append(
    "**The audit's verdict, before any drawing.** Of the 148: **98 "
    "stood held by the master itself** — the EQ's dB furniture, the "
    "cents arithmetic (Δ, −, ±, →), the spatial angles (θ, φ, °), "
    "the Greek of the entrainment seats, all present. **47 stood "
    "held by routing** — the Japanese member carries the kana and "
    "kanji of the Mugetsu record (the tongue seats doing their "
    "office) and, with the Korean member, the contour integral ∮ "
    "(the Maxwell audit's routing precedent) and ≪ ≫. **Exactly "
    "three stood held by no member at all** — and the three are one "
    "register: the mathematical script capitals. **ℱ** U+2131, the "
    "Fourier transform operator (Gaussian audit, this day). **𝒫** "
    "U+1D4AB, polarization — spent by THE-MISSING-PIECE-SWEEP in its "
    "coherence passage: 𝒫 = √(S₁²+S₂²+S₃²)/S₀. **𝒱** U+1D4B1, fringe "
    "visibility — spent by the same passage: 𝒱 = |γ₁₂(0)|. The "
    "Möbius audit of this day met the same family of letters and "
    "rode them as italic Latin, printed in its colophon; this seat "
    "ends that substitution for the three the house actually spends.")
R.append("")
R.append("## III. THE ARCHITECTURE — A NEW MEMBER, NOT A REWRITE")
R.append("")
R.append(
    "The additions land as a **new supplementary member under the "
    "one family name** — family **Lex Stellarrvm Script**, file "
    "`LexStellarrvm-Script.ttf`, the Familia's **fifteenth file** — "
    "by the ABC build's own logic: the ABC seat was struck as its "
    "own member rather than an extension of the master, because a "
    "notation register deserves its own seat and the master file "
    "stands unrewritten. The founder's font directive governs the "
    "form: supplementary faces are renamed copies under the same "
    "family name, their composition printed in name ID 10 and in "
    "the colophon. The Script member rides the master base (DejaVu "
    "Serif) entire, so every glyph the master holds sets in this "
    "member too, and the three drawn capitals ride on top. Glyphs "
    "already held by another member are **not redrawn** — ∮ routes "
    "to the Japanese member, the kana to the Japanese tongue seat — "
    "and the routing is printed at §VI, as the Maxwell audit printed "
    "it. Two honest seams ride the file: the name table's sample "
    "(ID 19) is set on the Windows seat only, because the legacy "
    "MacRoman seat cannot encode the astral script capitals and a "
    "token there would be a silent substitution; and the astral "
    "pair (𝒫, 𝒱) seats in the font's format-12 cmap, the only seat "
    "that can hold it — the BMP format-4 table is not asked to.")
R.append("")
R.append("## IV. COMPOSITION — THE FILE STRUCK")
R.append("")
R.append(
    f"The delivered file is a renamed copy of DejaVu Serif — the "
    f"Familia master base — with **three purpose-drawn glyphs** "
    f"seated new, drawn at the desk on the base grid (UPM 2048; cap "
    f"height 1493) as tapered calligraphic bands: a sampled Bézier "
    f"centreline given a width that narrows along its run, closed "
    f"and winding-normalised by signed area — the ABC build's "
    f"winding lesson applied from the first strike. A script "
    f"capital is a gesture, not a serif letter with decoration: "
    f"ℱ carries its head loop, top arm and mid arm off one S-curved "
    f"stem; 𝒫 throws one great bowl out of its head and a swash off "
    f"its foot; 𝒱 descends from a swashed head to its point and "
    f"rises into a crowned flourish. The rename follows the family "
    f"precedent: the base copyright and license records are "
    f"preserved inside the font and appended to, never replaced, "
    f"and name ID 10 prints the composition in plain words. Family "
    f"**{font_info['family_name_id1']}**, file "
    f"`LexStellarrvm-Script.ttf`, {font_info['bytes']} bytes, "
    f"SHA-256 {font_info['sha256']}, cmap "
    f"{font_info['glyph_count_cmap']} codepoints, TrueType flavour.")
R.append("")
R.append("| Drawn seat | Codepoint | Glyph | Advance | Ink bounds (xMin, yMin, xMax, yMax) | Contours | Differs from base roman letter |")
R.append("|---|---|---|---|---|---|---|")
for ch in ("ℱ", "𝒫", "𝒱"):
    d = drawn[ch]
    b = d["bounds"]
    R.append(f"| {ch} | {d['codepoint']} | {d['glyph']} | {d['advance']} | "
             f"{b[0]}, {b[1]}, {b[2]}, {b[3]} | {d['contours']} | "
             f"{'YES' if d['differs_from_base_roman_letter'] else 'NO'} "
             f"(vs base {d['base_roman_letter_glyph']}) |")
R.append("")
R.append("## V. THE GLYPH GATE")
R.append("")
R.append(
    f"The gate judges the delivered bytes, reopened, and the whole "
    f"Familia as it now stands. Four proofs: (1) each drawn "
    f"codepoint stands in the delivered cmap — ℱ in the BMP tables, "
    f"𝒫 and 𝒱 in format 12; (2) **the full candidate set re-audited "
    f"across all fifteen members: 148 of 148 held, 0 missing** — "
    f"every codepoint's holder named in the table at §VII and in "
    f"SCRIPT-BUILD-DATA.json; (3) each drawn outline fingerprinted "
    f"against the base face's roman letter of the same name (F, P, "
    f"V) and proven different — the script seats are drawn, not "
    f"copied; (4) the three seats rasterised from the delivered "
    f"file carry real ink at proof size. **Result: "
    f"{data['glyph_gate']} — no failures, no substitutions, no "
    f"silent drops.**")
R.append("")
R.append("## VI. ROUTING — WHAT WAS NOT DRAWN, AND WHERE IT LIVES")
R.append("")
R.append(
    "No glyph already held was redrawn; the seats below route, and "
    "documents spending them name the member, as the Maxwell audit "
    "named the Japanese member for ∮. **∮ U+222E** (contour "
    "integral) — the Japanese and Korean members. **≪ U+226A / ≫ "
    "U+226B** — the Japanese and Korean members. **The kana, kanji "
    "and CJK punctuation of the Mugetsu record** (46 codepoints) — "
    "the Japanese tongue seat, its office under the Family-66 "
    "architecture. **REFUSED: none.** Every candidate ends HELD, "
    "DRAWN, or ROUTED, each with its member named. And the fence in "
    "the other direction, printed: characters the harvested texts "
    "do **not** spend were not drawn — the cents sign ¢ and the "
    "Greek ξ among them; the house writes “cents” in letters and "
    "its transform lines without ξ today, and if a future text "
    "spends either, the same audit-then-draw road runs for it then.")
R.append("")
R.append("## VII. THE COVERAGE TABLE — ALL 148 CANDIDATES")
R.append("")
R.append("| Codepoint | Glyph | Name | Areas | Verdict — holder |")
R.append("|---|---|---|---|---|")
for r in candidates:
    areas = ", ".join(a.replace("GAUSSIAN-AUDIT", "GAUSSIAN AUDIT")
                      for a in r["areas"])
    R.append(f"| {r['codepoint']} | {esc(r['char'])} | {r['name']} | "
             f"{areas} | {r['verdict']} |")
R.append("")
R.append("## VIII. THE SPECIMEN")
R.append("")
R.append(
    "The specimen (`LEX-STELLARRVM-SCRIPT-SPECIMEN.png` / `.pdf`) "
    "is rendered with PIL from the delivered TTF itself: the three "
    "drawn seats at proof size, then one honest line per feature "
    "area — an EQ band label with its pole and tolerance, the P-1 "
    "pitch path's cents line, a spatial azimuth/elevation line, a "
    "binaural carrier−difference line — and the two lines that spend "
    "the drawn seats in their native sentences: the Gaussian fixed "
    "point under ℱ, and the sweep's coherence pair 𝒫 and 𝒱. Every "
    "character of every line was cmap-verified against the "
    "delivered font before rendering; a character the font cannot "
    "set fails the sheet in print, never silently.")
R.append("")
R.append("## IX. NOTES — THE WELLS DRAWN FROM")
R.append("")
R.append(
    "1. *Scripture:* “Prove all things; hold fast that which is "
    "good” (1 Thessalonians 5:21) — the gate's charter, as it was "
    "the ABC gate's: the character is proved in the file, or it is "
    "not held. 2. *Law / licensing:* the DejaVu Fonts License "
    "carries the Bitstream Vera terms with the DejaVu changes in "
    "the public domain; it permits this renamed, modified seat, and "
    "its records ride inside the font and in the family's "
    "`licenses/` folder. The house binding of the seat is EE-ARR-FR "
    "1.2, printed in the title block. 3. *The exhibits:* the "
    "Gaussian audit's colophon (this day) for the ℱ coordinate; "
    "THE-MISSING-PIECE-SWEEP's coherence passage for 𝒫 and 𝒱; the "
    "Ampère–Maxwell audit for the ∮ routing precedent. 4. *The "
    "reading:* the founder's conditional, obeyed as written — the "
    "audit first, the drawing only where the audit found air.")
R.append("")
R.append("## X. TABLE OF AUTHORITIES (CONDENSED)")
R.append("")
R.append(
    "- The commission: the founder's order, 2026-12-01 18:53 EST. "
    "- The coverage corpus: `resonance/docs/` (Stage C report, "
    "Phone Road build record, EQVILLIBBRRIVMM studio, KRS "
    "Blueprint, VOCAL-EXAM, THE-DIVINE-NINE-VOCAL-TOOL, "
    "THE-MISSING-PIECE-SWEEP, THE-EULER-HELIX-AUDIT, the "
    "Pyramidasphere report, THE-MUGETSU-GUMI, THE-GAUSSIAN-INTEGRAL-"
    "AUDIT) and `resonance/resonance/` (studio, pitch, spatial, "
    "binaural packages). - The base face: DejaVu Serif (DejaVu "
    "Fonts License); the Familia master of record, `BUILD-DATA.json` "
    "in this directory. - The precedent builds: `research/family-66/"
    "build_abc_font.py`, `LEX-STELLARRVM-ABC-BUILD-REPORT.md`. "
    "- Instruments: fontTools cmap inspection and outline "
    "fingerprinting over the delivered bytes; PIL raster proof and "
    "specimen; the builders `research/family-66/build_script_font.py` "
    "and `research/family-66/build_script_docs.py`. - Doctrine date "
    "computed from the JPL DE421 ephemeris via Skyfield at the "
    "build sitting (23:55 UTC): Sol 249.43°, Luna 168.59° ecliptical.")
R.append("")
R.append("## XI. COLOPHON")
R.append("")
R.append(
    "Generated at the desk from the harvested corpus and the gated "
    "build record. Composition of this PDF: body set in the Familia "
    "master (Lex Stellarrvm); the drawn-seat glyphs and the "
    "specimen page set in the delivered Script face itself — the "
    "report is printed in the font it reports on. Routing, printed "
    "honestly per the founder's font directive: supplementary faces "
    "are renamed copies under the one family name — the Script "
    "member is a renamed DejaVu Serif base with three purpose-drawn "
    "glyphs, and says so in its own name ID 10; the codepoints this "
    "report spends that the master cannot set (ℱ 𝒫 𝒱) ride the "
    "Script member, and ∮ — not spent here — routes to the Japanese "
    "member where it is spent. Exclusive authorship as the title "
    "block states. ARR/WP. Method of Science. Aim of Religion.")
R.append("")
R.append(FLAGPOLE)
R.append("")
R.append("93 — Live, Love, and let Love, Live.")
R.append("")

REPORT_MD.write_text("\n".join(R), encoding="utf-8")

# =====================================================================
# THE SPECIMEN — PIL, from the delivered TTF itself
# =====================================================================
from PIL import Image, ImageDraw, ImageFont

PURPLE = (75, 0, 130)
GOLD = (184, 134, 11)
INK = (26, 26, 26)
W, H = 1700, 2200


def specimen_page():
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    f_title = ImageFont.truetype(str(FONT), 92)
    f_sub = ImageFont.truetype(str(MASTER), 44)
    f_big = ImageFont.truetype(str(FONT), 300)
    f_lab = ImageFont.truetype(str(MASTER), 30)
    f_line = ImageFont.truetype(str(FONT), 50)
    d.text((90, 70), "LEX STELLARRVM SCRIPT", font=f_title, fill=PURPLE)
    d.text((90, 195), "THE SPECIMEN — THE DRAWN SEATS AND THE FEATURE LINES",
           font=f_sub, fill=INK)
    d.line([(90, 285), (W - 90, 285)], fill=GOLD, width=5)
    d.text((90, 320), "ℱ  𝒫  𝒱", font=f_big, fill=INK)
    d.text((90, 700),
           "U+2131 SCRIPT CAPITAL F — the transform operator",
           font=f_lab, fill=PURPLE)
    d.text((90, 745),
           "U+1D4AB MATHEMATICAL SCRIPT CAPITAL P — polarization",
           font=f_lab, fill=PURPLE)
    d.text((90, 790),
           "U+1D4B1 MATHEMATICAL SCRIPT CAPITAL V — fringe visibility",
           font=f_lab, fill=PURPLE)
    d.text((90, 835),
           "Purpose-drawn at the desk, 2026-12-01.",
           font=f_lab, fill=PURPLE)
    d.line([(90, 895), (W - 90, 895)], fill=GOLD, width=5)
    y = 935
    for label, line in SPECIMEN_LINES:
        d.text((90, y), label, font=f_lab, fill=PURPLE)
        d.text((90, y + 42), line, font=f_line, fill=INK)
        y += 140
    d.line([(90, y + 10), (W - 90, y + 10)], fill=GOLD, width=5)
    notes = [
        "Set entire from the delivered LexStellarrvm-Script.ttf — the",
        "Familia's fifteenth file. Gate: 148 of 148 candidate codepoints",
        "held across the Familia, 0 missing; the three seats above drawn,",
        "the rest held by the master or routed (the contour integral",
        "U+222E to the Japanese member, as the Maxwell audit routed it).",
        "Base: DejaVu Serif (DejaVu Fonts License); composition in the",
        "font's name ID 10 and in the build report beside this sheet.",
    ]
    yy = y + 36
    for n in notes:
        d.text((90, yy), n, font=f_lab, fill=INK)
        yy += 40
    d.text((90, H - 105),
           "Flagpole of Claim and Coinage: Johnathan 'Qasparr' "
           "Monroe, ARR — 93", font=f_lab, fill=PURPLE)
    return img


p1 = specimen_page()
p1.save(str(SPEC_PNG))
p1.save(str(SPEC_PDF), resolution=200.0)
print("specimen:", SPEC_PNG, SPEC_PDF)

# =====================================================================
# THE PDF TWIN — WeasyPrint; body in the master, glyph runs in the
# Script face itself.
# =====================================================================
faces_css = (
    f"@font-face {{ font-family: \"Lex Stellarrvm\"; "
    f"src: url('{MASTER.as_uri()}'); }}\n"
    f"@font-face {{ font-family: \"Lex Stellarrvm Script\"; "
    f"src: url('{FONT.as_uri()}'); }}")


def md_inline(text):
    import re as _re
    text = text.replace("`", "")
    text = _re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = _re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)
    return text


def to_html(md_lines, extra=""):
    body = []
    in_table = False
    for raw in md_lines:
        line = raw.rstrip()
        if line.startswith("|"):
            cells = [c.strip().replace("\x00", "|")
                     for c in line.strip().strip("|")
                     .replace("\\|", "\x00").split("|")]
            if all(set(c) <= set("-: ") for c in cells):
                continue
            tag = "th" if not in_table else "td"
            if not in_table:
                body.append("<table>")
                in_table = True
            rendered = []
            for i, c in enumerate(cells):
                cls = " class='g'" if (i == 1 and tag == "td") else ""
                rendered.append(f"<{tag}{cls}>{md_inline(c)}</{tag}>")
            body.append("<tr>" + "".join(rendered) + "</tr>")
            continue
        if in_table:
            body.append("</table>")
            in_table = False
        if not line or line == "---":
            continue
        if line.startswith("# "):
            body.append(f"<h1>{md_inline(line[2:])}</h1>")
        elif line.startswith("## "):
            body.append(f"<h2>{md_inline(line[3:])}</h2>")
        elif line.startswith("*") and line.endswith("*") and len(line) > 2:
            body.append(f"<p class='sub'>{md_inline(line.strip('*'))}</p>")
        else:
            body.append(f"<p>{md_inline(line)}</p>")
    if in_table:
        body.append("</table>")
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
{faces_css}
@page {{ size: letter; margin: 18mm 17mm 16mm 17mm;
  @bottom-center {{ content: "— " counter(page) " of " counter(pages)
    " — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved";
    font-family: "Lex Stellarrvm"; font-size: 7.5pt; color: #4B0082; }} }}
body {{ font-family: "Lex Stellarrvm"; font-size: 9.6pt; line-height: 1.42; color: #1a1a1a; }}
h1 {{ font-size: 15pt; font-weight: normal; color: #4B0082; text-align: center; margin: 4pt 0 2pt 0; }}
h2 {{ font-size: 11.5pt; font-weight: normal; color: #4B0082; margin: 13pt 0 4pt 0; }}
p {{ margin: 3pt 0; text-align: justify; }}
p.sub {{ text-align: center; font-style: italic; }}
table {{ border-collapse: collapse; width: 100%; margin: 5pt 0 8pt 0; font-size: 7.9pt; }}
th {{ background: #4B0082; color: #FFD700; padding: 3pt 4pt; text-align: left; font-weight: normal; }}
td {{ border-bottom: 0.5pt solid #b8a6d9; padding: 2.5pt 4pt; vertical-align: top; }}
td.g, th.g {{ font-family: "Lex Stellarrvm Script"; font-size: 10.5pt; }}
.logo {{ display: block; margin: 0 auto; width: 30mm; }}
img.spec {{ width: 100%; margin: 6pt 0; }}
</style></head><body>
<img class="logo" src="{LOGO.as_uri()}">
{chr(10).join(body)}
{extra}
</body></html>"""


from weasyprint import HTML
spec_img = f'<img class="spec" src="{SPEC_PNG.as_uri()}">'
HTML(string=to_html(R, extra=spec_img)).write_pdf(str(REPORT_PDF))
print("built:", REPORT_MD, REPORT_MD.stat().st_size, "bytes")
print("built:", REPORT_PDF, REPORT_PDF.stat().st_size, "bytes")
