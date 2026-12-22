# Lex Stellarrvm Familia v4 — the consolidation release

93

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXI day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
Scientific Illuminism — Method of Science, Aim of Religion

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause

## What v4 is, and why it was owed

Tonight's unbuilt-parts work (Ojibwe/Mohawk Design II, Prince English,
standing instruments) was censused character by character: **150 distinct
codepoints used, 148 covered** by the v3 family-66 union; the only gaps
are TAB (U+0009) and LF (U+000A), controls rather than glyphs. All 53
non-ASCII codepoints are covered. **No new glyph was owed, and none was
fabricated.**

The genuine upgrade is consolidation. The shipped v3 zip held only the
17-face display branch and omitted the five v3 script seats its own audit
names (Cherokee, CanadianAboriginal, Tifinagh, EgyptianHieroglyphs,
Gurmukhi), plus ABC, Script, Manus, Greek, Latin, Cyrillic and Ge'ez.
The family-66 branch in turn lacked Serif, SerifBold, Oblique, Sans,
Signs, Symbols, Syriac, ImperialAramaic and the full CJK cmaps. v4 seats
both branches in one package.

## The seats

- **31 faces** in `fonts/` — 21 family-66 core + 10 display-only
  (Serif, SerifBold, Oblique, Sans, Signs, Symbols, Syriac,
  ImperialAramaic, JapaneseFull, KoreanFull).
- **Union cmap: 54,286 codepoints** (family-66 core 35,800; shipped v3
  zip 52,577).
- Display faces whose cmap the core already holds entire (Arabic,
  Armenian, Coptic, Ethiopic, Georgian, Glagolitic, Hebrew) are marked,
  not duplicated.
- Every face carries unified **Version 4.000** metadata; glyph outlines
  and cmaps are unchanged from their seated source faces; base
  copyright/license preserved in name IDs 0/13/14. Licenses ride in this
  package (`OFL-1.1.txt`, `DejaVu-LICENSE-as-in-font.txt`).

## Broken / improved / discovered glyphs (founder's add, 2026-12-21)

- **Broken: 0.** Every face's cmap was regression-checked against its
  source face — identical, codepoint for codepoint — and 27 script seats
  render-checked with measured ink (`render-report.json`, 27/27 PASS).
- **Improved: no outline altered.** Improvement is seat and coverage
  only, listed as discovered.
- **Discovered vs the shipped v3 zip: 1,709 codepoints** newly drawable
  in one package. **Discovered vs the family-66 core: 18,486.** Both
  lists are printed explicitly, codepoint by codepoint with ranges, in
  `LEX-V4-AUDIT.json` under `glyph_regression`.

## Contents

- `fonts/` — the 31 TTFs
- `LEX-V4-AUDIT.json` — faces, hashes, cmap counts, regression lists
- `census.json` — tonight's character census with gap provenance
- `render-report.json` — attested-seat render regression
- `PLATE-I-LEX-V4-SPECIMEN.png` — specimen plate
- `OFL-1.1.txt`, `DejaVu-LICENSE-as-in-font.txt` — base licenses

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved and
coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
