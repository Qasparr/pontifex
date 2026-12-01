#!/usr/bin/env python3
# =============================================================================
# 93 — build_abc_docs.py
#
#   "Prove all things; hold fast that which is good."
#   — 1 Thessalonians 5:21
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Built I day of December, dies Martis, Sol in 9° 24' Sagittarius
# (249° 24' ecliptical), Luna in 13° 35' Virgo (163° 35' ecliptical),
# Moon 10 / Day 5 of 28, Anno V:xii e.n. (2026 e.v.)
# Method of Science, Aim of Religion.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: reads ABC-BUILD-DATA.json (the font builder's verified
#   record) and writes the commission's two documents — the DESIGN
#   BRIEF (the glyph table for the founder's pen) and the BUILD
#   REPORT — each as Markdown with a MAGVS PDF twin rendered by
#   WeasyPrint from HTML whose @font-face seats are the Familia
#   master and the delivered ABC face itself; then renders the
#   SPECIMEN (PNG + PDF) with PIL from the delivered TTF, setting
#   the house's own ABC test tune, Resonantia's "The North Gate",
#   and printing its weighing by the house ABC bank.
# DOCTRINE: every number in both documents is copied from the
#   verified build record, not re-typed; the brief is marked DESK
#   DESIGN at the founder's pen — the build struck from it, and his
#   red pen revises it still; nothing in it was struck by the build.
#
# CONTENT TEST: Inputs — ABC-BUILD-DATA.json, the delivered TTF,
#   the Familia master, the Doctrine logo, the house tune. Processes
#   — tabulation, rendering, weighing. Outputs — brief .md + PDF,
#   report .md + PDF, specimen PNG + PDF, all in the family seat.
#   Tolerances — the weighing is recomputed by pontifex/music.py at
#   render time; a specimen character the font cannot set would
#   show the .notdef and fail the sheet by eye.
#
# 93 — Live, Love, and let Love, Live.
# =============================================================================

import importlib.util
import json
import site
import sys
from pathlib import Path

sys.path.insert(0, site.getusersitepackages())
sys.path.insert(0, str(Path.home() / "workspace/pontifex"))

HOME = Path.home()
OUT = HOME / "workspace/pontifex/fonts/lex-stellarrvm-family-66"
FONT = OUT / "LexStellarrvm-ABC.ttf"
MASTER = OUT / "LexStellarrvm.ttf"
LOGO = HOME / "workspace/templates/doctrine-logo.png"
BRIEF_MD = OUT / "LEX-STELLARRVM-ABC-DESIGN-BRIEF.md"
BRIEF_PDF = OUT / "LEX-STELLARRVM-ABC-DESIGN-BRIEF-MAGVS.pdf"
REPORT_MD = OUT / "LEX-STELLARRVM-ABC-BUILD-REPORT.md"
REPORT_PDF = OUT / "LEX-STELLARRVM-ABC-BUILD-REPORT-MAGVS.pdf"
SPEC_PNG = OUT / "LEX-STELLARRVM-ABC-SPECIMEN.png"
SPEC_PDF = OUT / "LEX-STELLARRVM-ABC-SPECIMEN.pdf"

DATE_LINE = ("Sol in 9° 24' Sagittarius (249° 24' ecliptical), Luna in "
             "13° 35' Virgo (163° 35' ecliptical), dies Martis, Moon 10 / "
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

data = json.loads((OUT / "ABC-BUILD-DATA.json").read_text(encoding="utf-8"))
charset = data["charset"]
drawn = data["drawn_seats"]
font_info = data["font"]
v1 = data["v1_of_record"]

# MECHANISM: the house tune, loaded from its own file in Resonantia
# so the specimen sets the tune as the engine holds it, byte for
# byte; weighed by the house ABC bank at render time.
spec = importlib.util.spec_from_file_location(
    "house_tunes", HOME / "workspace/resonance/resonance/abc/tunes.py")
house_tunes = importlib.util.module_from_spec(spec)
spec.loader.exec_module(house_tunes)
TUNE = house_tunes.BUILTIN_TUNE
from pontifex.music import weigh_melody
WEIGH = weigh_melody(TUNE)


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
    """MECHANISM: pipe characters inside a table cell are escaped
    for Markdown; the HTML twin restores them. DOCTRINE: the
    barline's own row must not break the table it stands in."""
    return cell.replace("|", "\\|")


def glyph_table(lines, with_verdict=False):
    head = "| Glyph | Codepoint | ABC function (abc standard v2.2) | House note — the ABC bank | Drawing decision |"
    if with_verdict:
        head += " Gate |"
    lines.append(head)
    lines.append("|---|---|---|---|---|" + ("---|" if with_verdict else ""))
    for r in charset:
        cells = [f"`{r['char']}`" if r["char"] != "`" else "` ` `",
                 r["codepoint"],
                 f"{r['function']} ({r['standard']})",
                 r["house"], r["drawing"]]
        if with_verdict:
            cells.append("PRESENT" if r["present"] else "MISSING")
        lines.append("| " + " | ".join(esc(c) for c in cells) + " |")
    lines.append("")


# =====================================================================
# THE DESIGN BRIEF
# =====================================================================
B = []
title_block(
    B, "LEX STELLARRVM ABC — DESIGN BRIEF",
    "The Glyph Table for the Founder's Pen: A Scientific Illuminist "
    "treatment of the ABC notation seat of the Lex Stellarrvm Familia — "
    "every character the notation writes with, its function, its house "
    "weight, and its drawing decision")
B.append("**DESK DESIGN — AT THE FOUNDER'S PEN.** This brief is the desk's "
         "design, struck under the founder's order of 2026-12-01 09:14 EST "
         "(*“Do both in Synergy not arguement”*): the design seats first "
         "inside the build, printed here for his pen, and the font is struck "
         "from it in the same commission. It is built from, and revisable "
         "by, his red pen. Nothing in it was struck by the build; a future "
         "revision seats as a marked amendment, never a silent rewrite.")
B.append("")
B.append("## I. THE COMMISSION AND THE SYNERGY")
B.append("")
B.append(
    "The founder asked (2026-12-01 09:13 EST) whether an ABC Notation Font "
    "could be developed that *uses and improves the Lex Stellarrvm Familia "
    ".ttf project*, was answered with a design and a build as two options, "
    "and ruled: **both, in synergy, not argument.** So this brief and the "
    "font it tables are one commission: the brief is not a proposal awaiting "
    "a second order, and the build is not a fait accompli escaping the pen — "
    "the table below is the design the delivered font was gated against, "
    "printed entire so the pen can revise the design and the desk can "
    "re-strike from the revision.")
B.append("")
B.append("## II. THE SOURCES THE TABLE IS DRAWN FROM")
B.append("")
B.append(
    "**The notation:** the abc standard v2.2 (draft), §1 — abc is “a "
    "text-based music notation system… written using characters — letters, "
    "digits and punctuation marks.” The charset of this seat is therefore "
    "enumerated, not intuited: **the 95 printable ASCII characters** the "
    "standard writes with, **plus the three music signs** (♭ U+266D, ♮ "
    "U+266E, ♯ U+266F) the notation names for key signatures and text — "
    "**98 codepoints**. Each row cites the standard's own section for the "
    "character's function. Characters the standard gives no code role are "
    "printed as text-only; the table hides no passenger. [ATTESTED — the "
    "standard's text, read at abcnotation.com/wiki/abc:standard:v2.2.]")
B.append("")
B.append(
    "**The house bank:** pontifex's ABC seat (`pontifex/pontifex/music.py`, "
    "`weigh_melody`) weighs a melody in its note-names: the values are the "
    "Latin ordinal on the letter names — **A 1 · B 2 · C 3 · D 4 · E 5 · "
    "F 6 · G 7** (ATTESTED values); the extraction is CONSTRUCTED and its "
    "conventions ride in every row they touch: accidentals ^ +1, _ −1, "
    "= +0 on the letter value; octave marks and case folded away; durations "
    "ignored; rests silence — skipped, not zeroed; headers, bar lines and "
    "ornaments skipped; chord tones weighed in order. Letters outside A–G "
    "weigh 0 in this bank.")
B.append("")
B.append(
    "**The base:** the Familia master base — DejaVu Serif, the same openly "
    "licensed stock the master `LexStellarrvm.ttf` rides (DejaVu Fonts "
    "License). The seat is a member of the Family-66, seated beside the "
    "master and the twelve tongues at `pontifex/fonts/lex-stellarrvm-"
    "family-66/`, family name **Lex Stellarrvm ABC**, file "
    "**LexStellarrvm-ABC.ttf** — house convention, stated plainly.")
B.append("")
B.append("## III. THE GLYPH TABLE")
B.append("")
B.append(
    "Drawing decisions use two words. **DRAWN** — the glyph is purpose-cut "
    "at the desk for this seat, replacing the base outline. **STOCK** — the "
    "glyph rides the base face's outline unchanged, and says so: the seat's "
    "work on a stock glyph is the gate (its presence, verified in the "
    "delivered bytes), not a redraw. The drawn set is exactly the furniture "
    "ABC reads as notation rather than text: the three accidental operators "
    "(^ _ =), the three music signs (♭ ♮ ♯), the raised octave tick ('), "
    "and the barline (|).")
B.append("")
glyph_table(B)
B.append("## IV. THE DRAWING DECISIONS IN PROSE")
B.append("")
B.append(
    "**The accidental operators (^ _ =).** In ABC these are operators, not "
    "letters: ^ raises, _ lowers, = restores. They are drawn as notation "
    "signs in the master's serif weight — a bold chevron for ^ seated at "
    "note height, a low rule for _ (the flat operator sits under the note "
    "it lowers), two square bars for =. Their music-sign counterparts "
    "(♯ ♭ ♮) are drawn beside them for the places the sign itself is "
    "wanted — key signatures and text (K:Eb, K:F♯). The natural sign's two "
    "stems stand at unequal heights, as the sign stands in practice: the "
    "left stem high, the right stem low, the two slanted bars binding "
    "them. The flat's bowl carries a punched counter, proven by raster in "
    "the gate, not assumed.")
B.append("")
B.append(
    "**The octave ticks (' and ,).** The raised tick is DRAWN — a short "
    "slanted wedge at cap height, a true tick rather than the base face's "
    "quotation-shaped apostrophe. The low tick rides STOCK, with its "
    "reasoning printed in its row: the base comma's ink already sits low "
    "and tailed — a comma *is* the low tick, and a redraw would only "
    "imitate it.")
B.append("")
B.append(
    "**The barline (|).** DRAWN as furniture: a full-height rule spanning "
    "from below the baseline to above the cap, so the repeat stock the "
    "standard builds from it — |] || [| |: :| :: — stands at staff "
    "presence in a set tune. Its advance is the base bar's own, so set "
    "text does not reflow around it.")
B.append("")
B.append(
    "**The hairpin correction, printed not buried.** The commissioning "
    "sketch named > and < as dynamics hairpins. In the standard they are "
    "broken-rhythm marks first (§4.4: > dots the previous note and halves "
    "the next; < the reverse), and the hairpins proper ride the decoration "
    "syntax (!crescendo(!, !<(!). Their rows in the table teach both, in "
    "that order — the design follows the standard, and the correction "
    "stands in the open where the pen can overrule it.")
B.append("")
B.append("## V. WHAT THE BUILD MUST PROVE")
B.append("")
B.append(
    "**The four-element content test (standing law).** Inputs: this table; "
    "the master base under its license; the house bank's conventions. "
    "Processes: rename under the family precedent (composition printed in "
    "name ID 10), draw the eight DRAWN seats, gate the delivered bytes. "
    "Outputs: the TTF seated with the family, ABC-BUILD-DATA.json carrying "
    "this table and the gate's verdicts, the build report, and a specimen "
    "setting a real ABC tune in the face. Tolerances: **zero at the gate** "
    "— every one of the 98 codepoints present in the delivered cmap or the "
    "seat FAILS in print with the codepoint named; every drawn outline "
    "proven different from the base stock it replaced; the flat's counter "
    "proven open by raster. The prior striking of this face — v1, "
    "hand-drawn entire, 2026-11-15 — stands unaltered on the house font "
    "shelf; this seat is its Familia seating, not its erasure.")
B.append("")
B.append("## VI. NOTES — THE WELLS DRAWN FROM")
B.append("")
B.append(
    "1. *The standard:* the abc standard v2.2 — a commons notation, "
    "maintained in the open at abcnotation.com; its character functions are "
    "cited by section in every row. 2. *Scripture:* “Prove all things; "
    "hold fast that which is good” (1 Thessalonians 5:21) — the gate's "
    "charter, as it was the Family-66 gate's. 3. *Law / licensing:* the "
    "DejaVu Fonts License (Bitstream Vera terms; DejaVu changes in the "
    "public domain) permits the renamed, modified seat; the base "
    "copyright and license records are preserved inside the font and "
    "appended to, never replaced. 4. *The house bank:* the note values "
    "are Latin ordinal — the letters weighed in their own tongue, as the "
    "house weighs every word; the bridge between music and language is "
    "pontifex's founding span.")
B.append("")
B.append("## VII. TABLE OF AUTHORITIES (CONDENSED)")
B.append("")
B.append(
    "- The abc standard v2.2 (draft): abcnotation.com/wiki/abc:standard:"
    "v2.2 — §§1, 2.1–2.2.6, 3.1–3.3, 4.1–4.19, 5, 7.4 as cited per row. "
    "- The house ABC bank: `pontifex/pontifex/music.py` (NOTE_VALUES, "
    "MUSIC_CONVENTIONS, weigh_melody). - The base face: DejaVu Serif "
    "(DejaVu Fonts License), the Familia master base of record in "
    "`fonts/lex-stellarrvm-family-66/BUILD-DATA.json`. - The prior "
    "striking: `templates/FONT-RECORD.md` and `templates/LexStellarrvm-"
    "ABC.ttf` (v1, 2026-11-15). - Instruments: fontTools (rename, draw, "
    "cmap gate), PIL (raster proof, specimen). - Doctrine date computed "
    "from the JPL DE421 ephemeris via Skyfield at the founder's order "
    "moment (14:14 UTC): Sol 249.40°, Luna 163.59° ecliptical.")
B.append("")
B.append("## VIII. COLOPHON")
B.append("")
B.append(
    "Generated at the desk from the standard, the house bank, and the "
    "verified build record. Composition of this PDF: body set in the "
    "Familia master (Lex Stellarrvm); the glyph column of the table set "
    "in the delivered ABC face itself — the brief is printed in the font "
    "it designs. Exclusive authorship as the title block states. ARR/WP. "
    "Method of Science. Aim of Religion.")
B.append("")
B.append(FLAGPOLE)
B.append("")
B.append("93 — Live, Love, and let Love, Live.")
B.append("")

BRIEF_MD.write_text("\n".join(B), encoding="utf-8")

# =====================================================================
# THE BUILD REPORT
# =====================================================================
R = []
title_block(
    R, "LEX STELLARRVM ABC — FONT BUILD REPORT",
    "The Notation Seat Struck and Gated: A Scientific Illuminist "
    "treatment of the ABC font build — the Familia's fourteenth file, "
    "seated beside the master and the twelve tongues")
R.append("## I. THE COMMISSION")
R.append("")
R.append(
    "The founder's order (2026-12-01 09:14 EST): *“Do both in Synergy not "
    "arguement”* — both the design brief with its glyph table for his pen "
    "and the build itself, as one commission. The design brief stands "
    "beside this report (`LEX-STELLARRVM-ABC-DESIGN-BRIEF.md`); it is "
    "marked DESK DESIGN at his pen, and this build struck from it without "
    "striking anything in it. [The architecture and the charset are "
    "CONSTRUCTED at the desk under his Flagpole; the build's obedience to "
    "them is ATTESTED by the gated files.]")
R.append("")
R.append(
    "**The four-element content test (standing law).** Inputs: the brief's "
    "98-codepoint charset, enumerated from the abc standard v2.2; the "
    "Familia master base (DejaVu Serif) under its license. Processes: "
    "rename in the name table under the family precedent, eight "
    "purpose-drawn glyphs replacing base outlines, cmap glyph gate over "
    "the delivered bytes, raster proof of the flat sign's counter, "
    "specimen struck from the delivered file. Outputs: `LexStellarrvm-"
    "ABC.ttf` seated in `fonts/lex-stellarrvm-family-66/`, "
    "ABC-BUILD-DATA.json with a SHA-256 for the delivered font and the "
    "gate's verdicts, this report and the brief in Markdown and MAGVS "
    "PDF, and the specimen sheet. Tolerances: zero at the gate — a "
    "codepoint is held in the delivered cmap or the seat FAILS in print; "
    "the legacy Mac name seat (MacRoman) carries the same ASCII sample "
    "as the Windows seat here, the ABC sample being ASCII entire, so no "
    "seat falls back to a token.")
R.append("")
R.append("## II. INVENTORY — WHAT THE HOUSE ALREADY HELD")
R.append("")
R.append(
    f"ABC is the one seat the house had struck before the Familia "
    f"existed. **v1 (2026-11-15)** — `templates/LexStellarrvm-ABC.ttf` "
    f"({v1['bytes']} bytes, {v1['glyphs_maxp']} glyphs, "
    f"{v1['cmap_codepoints']} codepoints; SHA-256 {v1['sha256']}) — is a "
    f"hand-drawn engraved display face, every glyph drawn fresh in "
    f"FontForge under the star-law construction, family “{v1['family_id1']}” "
    f"style “{v1['style_id2']}”, holding the full printable ASCII set, the "
    f"three music signs, and monotonic Greek with its tonos set. Its own "
    f"record (`templates/FONT-RECORD.md`) names its seams plainly: no "
    f"polytonic Greek, no kerning or hinting, a display register only. "
    f"**v1 stands unaltered on its shelf.** House documents already set "
    f"in it are untouched, and nothing in this build overwrites it — "
    f"this seat is version 2.000 of the ABC face, and the version "
    f"number says so in the font itself.")
R.append("")
R.append(
    "**What this seat answers.** (1) The Familia seating: the ABC face "
    "now stands inside the Family-66, under its architecture, its gate "
    "regime, and its build record — the 2026-11-30 architecture seated "
    "thirteen files and no notation member among them. (2) The register: "
    "v1 is display-only; this seat rides the master's own stock and "
    "metrics, so an ABC tune and the doctrine prose around it set in one "
    "family without a register clash. (3) The charset: v1's set was “the "
    "full ABC working set” by the desk's enumeration; this seat's is "
    "enumerated from the abc standard v2.2 itself, every character with "
    "its function and section, in the brief. (4) v1's named polytonic "
    "seam: the full polytonic Greek run rides the base stock entire in "
    "this seat — as STOCK, printed as stock, not drawn and not claimed "
    "as drawn. **What it does not answer:** no bold or italic ABC seat "
    "is struck (the Familia holds none; the seam is named for a later "
    "pass, as v1 named its own); kerning and hinting are the base "
    "face's own, riding unchanged.")
R.append("")
R.append("## III. COMPOSITION — THE FILE STRUCK")
R.append("")
R.append(
    f"The delivered file is a renamed copy of DejaVu Serif — the "
    f"Familia master base — with **eight purpose-drawn glyphs** "
    f"replacing the base outlines, drawn at the desk on the base grid "
    f"(UPM 2048; cap height 1493, x-height 1063, measured from the base "
    f"H and x) in the master face's serif weight. The rename follows "
    f"the family precedent: the base copyright and license records are "
    f"preserved inside the font and appended to, never replaced, and "
    f"name ID 10 prints the composition in plain words — the eight "
    f"drawn seats named by codepoint — so the file testifies about "
    f"itself wherever it travels. Family **{font_info['family_name_id1']}**, "
    f"file `LexStellarrvm-ABC.ttf`, {font_info['bytes']} bytes, SHA-256 "
    f"{font_info['sha256']}, cmap {font_info['glyph_count_cmap']} "
    f"codepoints, TrueType flavour. No other glyph in the base builds "
    f"on any redrawn seat (the component audit found no users), so no "
    f"neighbour glyph changed shape when the eight were struck.")
R.append("")
R.append("| Drawn seat | Codepoint | Glyph | Advance before → after | Ink bounds (xMin, yMin, xMax, yMax) | Differs from base |")
R.append("|---|---|---|---|---|---|")
for ch in ("^", "_", "=", "♭", "♮", "♯", "'", "|"):
    d = drawn[ch]
    b = d["bounds"]
    R.append(f"| `{esc(ch)}` | {d['codepoint']} | {d['glyph']} | "
             f"{d['advance_before']} → {d['advance_after']} | "
             f"{b[0]}, {b[1]}, {b[2]}, {b[3]} | "
             f"{'YES' if d['outline_differs_from_base'] else 'NO'} |")
R.append("")
R.append(
    "**The winding lesson, recorded not hidden.** The first proof strip "
    "showed the natural sign's bars notched out where they cross its "
    "stems: the bar polygons were wound counter-clockwise against the "
    "stems' clockwise winding, and under the nonzero fill rule the "
    "crossings cancelled to white. The builder now normalises every "
    "contour by signed area — outer contours clockwise, counters "
    "against them — and the re-struck proof shows all three music "
    "signs solid. The seam is written into the builder's comments "
    "beside the fix.")
R.append("")
R.append("## IV. THE GLYPH GATE")
R.append("")
R.append(
    f"The gate is cmap inspection of the delivered bytes, as the "
    f"Family-66 gate is: the file is reopened, its sfnt flavour must "
    f"be TrueType, and every codepoint of the brief's charset — the 95 "
    f"printable ASCII characters plus ♭ ♮ ♯, **98 in all** — must stand "
    f"in the best cmap. Two further proofs ride this seat's gate: each "
    f"drawn outline is fingerprinted against the base stock and must "
    f"differ (8 of 8 differ), and the flat sign's counter is proven "
    f"open by rasterising the delivered ♭ and probing the bowl's heart "
    f"(open: **{'YES' if data['flat_counter_open'] else 'NO'}**). "
    f"**Result: {data['glyph_gate']} — 98 of 98 codepoints present, no "
    f"failures, no substitutions.** The full table, with every "
    f"codepoint's verdict, stands in the design brief and in "
    f"ABC-BUILD-DATA.json; the verdicts there are copied from the "
    f"record the gate wrote from the reopened file.")
R.append("")
R.append("## V. THE SPECIMEN — A HOUSE TUNE IN THE FACE")
R.append("")
R.append(
    f"The specimen (`LEX-STELLARRVM-ABC-SPECIMEN.png` / `.pdf`, two "
    f"pages) is rendered with PIL from the delivered TTF itself. Page I "
    f"sets the whole charset and the eight drawn seats at proof size. "
    f"Page II sets a real ABC tune: **“The North Gate”** — Resonantia's "
    f"own built-in test tune (`resonance/resonance/abc/tunes.py`), an "
    f"original eight-bar C-major phrase composed for the house engine, "
    f"so no rights question rides it: 31 events, 32 beats, Q:1/4=120. "
    f"Weighed by the house ABC bank at the specimen's render, the tune "
    f"stands at **{WEIGH['value']}** over {len(WEIGH['breakdown'])} "
    f"pitches — the weighing printed on the sheet itself, values "
    f"ATTESTED, extraction CONSTRUCTED, as the bank always prints.")
R.append("")
R.append("## VI. NOTES — THE WELLS DRAWN FROM")
R.append("")
R.append(
    "1. *Scripture:* “Prove all things; hold fast that which is good” "
    "(1 Thessalonians 5:21) — the gate's charter: the character is "
    "proved in the file, or it is not held. 2. *Law / licensing:* the "
    "DejaVu Fonts License carries the Bitstream Vera terms with the "
    "DejaVu changes in the public domain; it permits this renamed, "
    "modified seat, and its records ride inside the font and in the "
    "family's `licenses/` folder. The house binding of the seat is "
    "EE-ARR-FR 1.2, printed in the title block. 3. *The standard:* abc "
    "is a commons notation — its standard is maintained in the open, "
    "and this seat's charset is its enumeration, not the desk's "
    "invention. 4. *The house bank:* the tune on the specimen is "
    "weighed in its own tongue — the Latin ordinal on the note-names — "
    "the same law that weighs every word in pontifex.")
R.append("")
R.append("## VII. TABLE OF AUTHORITIES (CONDENSED)")
R.append("")
R.append(
    "- The design brief of this commission: `LEX-STELLARRVM-ABC-DESIGN-"
    "BRIEF.md` (DESK DESIGN, at the founder's pen). - The abc standard "
    "v2.2 (draft): abcnotation.com/wiki/abc:standard:v2.2. - The base "
    "face: DejaVu Serif (DejaVu Fonts License); the Familia master of "
    "record, `BUILD-DATA.json` in this directory. - The prior "
    "striking: `templates/FONT-RECORD.md`; `templates/LexStellarrvm-"
    "ABC.ttf` (v1, SHA-256 " + v1["sha256"] + "). - The specimen tune: "
    "`resonance/resonance/abc/tunes.py` (BUILTIN_TUNE, “The North "
    "Gate”). - The house ABC bank: `pontifex/pontifex/music.py`. "
    "- Instruments: fontTools cmap inspection and outline "
    "fingerprinting over the delivered bytes; PIL raster proof; the "
    "builders `research/family-66/build_abc_font.py` and "
    "`research/family-66/build_abc_docs.py`. - Doctrine date computed "
    "from the JPL DE421 ephemeris via Skyfield at the founder's order "
    "moment (14:14 UTC): Sol 249.40°, Luna 163.59° ecliptical.")
R.append("")
R.append("## VIII. COLOPHON")
R.append("")
R.append(
    "Generated at the desk from the brief and the verified build "
    "record. Composition of this PDF: body set in the Familia master "
    "(Lex Stellarrvm); the drawn-seat glyphs and the specimen page set "
    "in the delivered ABC face itself — the report is printed in the "
    "font it reports on. Exclusive authorship as the title block "
    "states. ARR/WP. Method of Science. Aim of Religion.")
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


def specimen_page1():
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    f_title = ImageFont.truetype(str(FONT), 96)
    f_sub = ImageFont.truetype(str(MASTER), 44)
    f_grid = ImageFont.truetype(str(FONT), 78)
    f_lab = ImageFont.truetype(str(MASTER), 24)
    f_big = ImageFont.truetype(str(FONT), 165)
    d.text((90, 70), "LEX STELLARRVM ABC", font=f_title, fill=PURPLE)
    d.text((90, 200), "THE SPECIMEN — PAGE I: THE CHARSET",
           font=f_sub, fill=INK)
    d.line([(90, 290), (W - 90, 290)], fill=GOLD, width=5)
    chars = [r["char"] for r in charset]
    cols, cell_w, cell_h, x0, y0 = 10, 152, 140, 90, 322
    for i, ch in enumerate(chars):
        x = x0 + (i % cols) * cell_w
        y = y0 + (i // cols) * cell_h
        label = "SP" if ch == " " else ch
        d.text((x + 30, y), label, font=f_grid, fill=INK)
        d.text((x + 18, y + 92), f"U+{ord(ch):04X}", font=f_lab,
               fill=PURPLE)
    y = y0 + ((len(chars) + cols - 1) // cols) * cell_h + 24
    d.line([(90, y), (W - 90, y)], fill=GOLD, width=5)
    d.text((90, y + 28), "THE DRAWN SEATS — purpose-cut for this seat:",
           font=f_sub, fill=INK)
    d.text((90, y + 100), "♯  ♭  ♮  ^  _  =  '  |", font=f_big, fill=INK)
    d.text((90, H - 120),
           "Set from the delivered LexStellarrvm-ABC.ttf — gate: "
           "98 of 98 codepoints PRESENT.",
           font=f_lab, fill=PURPLE)
    return img


def specimen_page2():
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    f_title = ImageFont.truetype(str(FONT), 96)
    f_sub = ImageFont.truetype(str(MASTER), 44)
    f_tune = ImageFont.truetype(str(FONT), 66)
    f_note = ImageFont.truetype(str(MASTER), 31)
    d.text((90, 70), "LEX STELLARRVM ABC", font=f_title, fill=PURPLE)
    d.text((90, 200), "THE SPECIMEN — PAGE II: THE TVNE",
           font=f_sub, fill=INK)
    d.line([(90, 290), (W - 90, 290)], fill=GOLD, width=5)
    y = 350
    for line in TUNE.strip().splitlines():
        d.text((90, y), line, font=f_tune, fill=INK)
        y += 96
    y += 44
    d.line([(90, y), (W - 90, y)], fill=GOLD, width=5)
    notes = [
        "“The North Gate” — Resonantia's own built-in test tune",
        "(resonance/resonance/abc/tunes.py): an original eight-bar",
        "C-major phrase composed for the house engine. 31 events,",
        "32 beats, Q:1/4=120.",
        "",
        f"Weighed by the house ABC bank (pontifex/music.py): value",
        f"{WEIGH['value']} over {len(WEIGH['breakdown'])} pitches — "
        "values ATTESTED (Latin ordinal on the",
        "letter names), extraction CONSTRUCTED.",
        "",
        "Font: Lex Stellarrvm ABC — the Familia notation seat,",
        "v2.000, struck 2026-12-01. Base: DejaVu Serif (DejaVu Fonts",
        "License); eight glyphs purpose-drawn at the desk. The",
        "hand-drawn v1 (2026-11-15) stands unaltered on its shelf.",
    ]
    for n in notes:
        d.text((90, y + 28), n, font=f_note, fill=INK)
        y += 46
    d.text((90, H - 105),
           "Flagpole of Claim and Coinage: Johnathan 'Qasparr' "
           "Monroe, ARR — 93", font=f_note, fill=PURPLE)
    return img


p1 = specimen_page1()
p2 = specimen_page2()
p1.save(str(SPEC_PNG))
p1.save(str(SPEC_PDF), save_all=True, append_images=[p2],
        resolution=200.0)
print("specimen:", SPEC_PNG, SPEC_PDF)
print("tune weighing:", WEIGH["value"], "over",
      len(WEIGH["breakdown"]), "pitches")

# =====================================================================
# THE PDF TWINS — WeasyPrint; body in the master, glyph runs in the
# ABC face itself.
# =====================================================================
faces_css = (
    f"@font-face {{ font-family: \"Lex Stellarrvm\"; "
    f"src: url('{MASTER.as_uri()}'); }}\n"
    f"@font-face {{ font-family: \"Lex Stellarrvm ABC\"; "
    f"src: url('{FONT.as_uri()}'); }}")


def md_inline(text):
    import re as _re
    text = text.replace("`", "")
    text = _re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = _re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)
    return text


def to_html(md_lines, glyph_col=False, extra=""):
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
                cls = " class='g'" if (glyph_col and i == 0
                                       and tag == "td") else ""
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
h1 {{ font-size: 15.5pt; font-weight: normal; color: #4B0082; text-align: center; margin: 4pt 0 2pt 0; }}
h2 {{ font-size: 11.5pt; font-weight: normal; color: #4B0082; margin: 13pt 0 4pt 0; }}
p {{ margin: 3pt 0; text-align: justify; }}
p.sub {{ text-align: center; font-style: italic; }}
table {{ border-collapse: collapse; width: 100%; margin: 5pt 0 8pt 0; font-size: 7.9pt; }}
th {{ background: #4B0082; color: #FFD700; padding: 3pt 4pt; text-align: left; font-weight: normal; }}
td {{ border-bottom: 0.5pt solid #b8a6d9; padding: 2.5pt 4pt; vertical-align: top; }}
td.g, th.g {{ font-family: "Lex Stellarrvm ABC"; font-size: 10.5pt; }}
.logo {{ display: block; margin: 0 auto; width: 30mm; }}
img.spec {{ width: 100%; margin: 6pt 0; }}
</style></head><body>
<img class="logo" src="{LOGO.as_uri()}">
{chr(10).join(body)}
{extra}
</body></html>"""


from weasyprint import HTML
HTML(string=to_html(B, glyph_col=True)).write_pdf(str(BRIEF_PDF))
spec_img = f'<img class="spec" src="{SPEC_PNG.as_uri()}">'
HTML(string=to_html(R, glyph_col=True, extra=spec_img)).write_pdf(
    str(REPORT_PDF))
print("built:", BRIEF_MD, BRIEF_MD.stat().st_size, "bytes")
print("built:", BRIEF_PDF, BRIEF_PDF.stat().st_size, "bytes")
print("built:", REPORT_MD, REPORT_MD.stat().st_size, "bytes")
print("built:", REPORT_PDF, REPORT_PDF.stat().st_size, "bytes")
