# Slice C — Lex v4 Coverage for the Twelve Tongues

Measured 2026-12-24. Method: fontTools 4.46.0 `getBestCmap()` per face;
"assigned" = codepoints with a Unicode name in the stated ranges
(Python `unicodedata`); PIL 10.2.0 render test at 32 px with
`layout_engine=ImageFont.Layout.RAQM`. Render proof:
`SLICE-C-render-test.png` (same directory), eyeballed whole.

## I. Which twelve — three rosters on record, all courted

The house record carries three distinct twelves; this slice measures the
union so the plate is safe under any of them. Roster change is the
founder's pen; nothing here re-seats a tongue.

1. **Current Familia twelve** (Familia Coverage Deep Dive, Court VI):
   Greek, Hebrew, Arabic, Latin, Japanese, Korean (carried) + English,
   Spanish, French, German, Russian, Mandarin (new).
2. **Prior family-66 twelve** (BR-01…66 manifests): the six carried +
   Ge'ez, Armenian, Coptic, Georgian, Glagolitic, Cyrillic-as-tongue.
3. **Twelve-tongues sweep twelve** (`pontifex/research/twelve-tongues/`):
   English, Latin, Hebrew, Aramaic, Arabic, Greek, Coptic, Armenian,
   Sanskrit, Ge'ez, Japanese, Chinese.

## II. Where Lex v4 actually lives (boundary, stated plain)

`~/workspace/pontifex/fonts/` does **not** hold the consolidated v4. It
holds the two source branches: `lex-stellarrvm/` (17 display faces,
union cmap 52,577) and `lex-stellarrvm-family-66/` (21 faces, union
35,800). Lex v4 itself — 31 faces, union cmap **54,286** — is seated at
`~/workspace/pontifex/research/unbuilt-parts-2026-12-21/slice-d-lex-v4/package/fonts/`
and shipped as `~/workspace/your_files/Lex-Stellarrvm-Familia-v4.zip`.
Cross-check this strike: every family-66 face's cmap is byte-identical
in coverage to its v4 namesake (21/21); in the display branch 14/17
match, the exceptions being Ethiopic (renamed Geez in v4, same 505
codepoints) and Japanese/Korean (the display branch holds the *full*
44,810-codepoint cmaps, which v4 seats as JapaneseFull/KoreanFull).
All counts below are the v4 package faces. **Plate builds must point at
the v4 package (or the zip), not at `pontifex/fonts/`** — pointing at
family-66 alone loses Syriac, Imperial Aramaic, Signs, Symbols, Sans,
Serif/Oblique and the full CJK cmaps.

## III. Coverage counts (assigned / best face / v4 union)

| Script (ranges) | Assigned | Best face | Best | Union |
|---|---:|---|---:|---:|
| Latin (0020–024F) | 527 | Latin (and 10 others) | 527 (100%) | 527 |
| Greek + Extended (0370–03FF, 1F00–1FFF) | 368 | Sans | 368 (100%) | 368 |
| Cyrillic (0400–052F) | 304 | Signs | 304 (100%) | 304 |
| Hebrew (0590–05FF) | 88 | Hebrew | 87 (98.9%) | 87 |
| Arabic (0600–06FF, 0750–077F, 08A0–08FF, FB50–FDFF, FE70–FEFF) | 1,172 | Arabic | 1,092 (93.2%) | 1,092 |
| Armenian (0530–058F) | 91 | Armenian | 91 (100%) | 91 |
| Georgian (10A0–10FF, 1C90–1CBF, 2D00–2D2F) | 174 | Georgian | 174 (100%) | 174 |
| Coptic (2C80–2CFF + 03E2–03EF) | 137 | Coptic | 137 (100%) | 137 |
| Ethiopic/Ge'ez (1200–137F, 1380–139F, 2D80–2DDF) | 463 | Geez | 463 (100%) | 463 |
| Glagolitic (2C00–2C5F) | 96 | Glagolitic | 94 (97.9%) | 94 |
| Imperial Aramaic (10840–1085F) | 31 | ImperialAramaic | 31 (100%) | 31 |
| Syriac (0700–074F) | 77 | Syriac | 77 (100%) | 77 |
| **Devanagari/Sanskrit (0900–097F, A8E0–A8FF)** | **160** | **Gurmukhi (incidental)** | **4 (2.5%)** | **4** |
| Hiragana (3040–309F) | 93 | Japanese | 93 (100%) | 93 |
| Katakana (30A0–30FF, 31F0–31FF) | 112 | Japanese | 112 (100%) | 112 |
| Hangul Syllables (AC00–D7AF) | 11,172 | Korean | 11,172 (100%) | 11,172 |
| Hangul Jamo (1100–11FF, 3130–318F) | 350 | JapaneseFull/KoreanFull | 350 (100%) | 350 |
| CJK Unified (4E00–9FFF) | 20,992 | JapaneseFull/KoreanFull | 20,976 (99.9%) | 20,976 |
| CJK Ext-A (3400–4DBF) | 6,592 | JapaneseFull/KoreanFull | 6,582 (99.8%) | 6,582 |

Notes on the non-100% seats:

- **Hebrew** missing only U+05EF (yod triangle, a recent addition).
  Cantillation/niqqud are in the Hebrew face; Sans holds only 54/88
  (no points) — never set pointed Hebrew in Sans.
- **Arabic** core block 253/256 (missing U+0605, U+061C, U+061D — marks,
  not letters). The 80 union gaps sit in 08A0–08FF African/regional
  letters and presentation forms; ordinary Arabic (incl. Qur'anic
  marks in 0600–06FF) is entire.
- **Glagolitic** missing the caudate chrivi pair U+2C2F/U+2C5F — the
  known hole from the 963×990 pairing court; plate text must avoid it.
- **CJK** missing only U+9FF0–U+9FFF (16 newest ideographs).
- **Greek dedicated face** holds 354/368; the 14 absent are the Coptic
  letters U+03E2–U+03EF inside the Greek block — seated in the Coptic
  face instead. Polytonic Greek (θέλημα, ἀγάπη) is entire in the Greek
  face. Sans alone holds all 368 in one face.
- **Cyrillic dedicated face** holds 214/304 (modern + common historic);
  the full Russian alphabet incl. Ё/ё is 66/66. Signs holds all 304.
  Church Slavonic / extended historic Cyrillic needs Signs (or Sans,
  294/304).
- **Latin** is 527/527 in eleven faces. Six faces share one identical
  3,447-codepoint cmap: ABC, Cyrillic, Greek, Latin, Serif, and the
  base LexStellarrvm — they differ in name/outline seat, not coverage.
  Any of them sets English/Spanish/French/German/Latin entire
  (ñ, ¿, ¡, œ, ç, ß, ÄÖÜ all verified in exemplars, §V).

## IV. The one hard gap: Sanskrit / Devanagari

**No Lex v4 face can set Sanskrit.** Union coverage is 4/160 assigned
Devanagari codepoints (incidental in the Gurmukhi face); the exemplar
संस्कृतम् शान्तिः is 0/16 in the union and renders as nine .notdef
boxes in the PIL test (bottom row of the render proof). This is a
coverage fact, not a shaping problem — there are no glyphs to shape.

- Reasoning: the sweep twelve seats Sanskrit; a twelve-tongues plate
  drawn from that roster has one tongue with no face.
- Proof: cmap census above; render proof bottom row.
- Lift (any one, founder's pen): (a) seat a Devanagari face into Lex
  (new face, v4.1 — sourcing/licence is its own court); (b) set the
  Sanskrit seat in transliteration (IAST Latin — ṃ ṛ ś ṭ are inside
  the 527/527 Latin coverage, verify per-string before plating);
  (c) plate from the current Familia twelve, where Sanskrit is not a
  seat and no gap arises. Desk recommendation: (c) for this plate,
  (a) queued as its own build — never borrow a system Devanagari font
  silently onto a Lex plate.

Mandarin is the soft version of the same seat: there is no Han face by
name. Japanese (dedicated) covers only 4,548/6,763 GB2312 han;
Korean 3,819/6,763. **JapaneseFull/KoreanFull cover 6,763/6,763
GB2312 han** (identical 44,810 cmaps) — Mandarin, simplified or
traditional, must be set in a Full face. Glyph *forms* in those faces
are Japanese/Korean-source outlines; coverage is entire, but a
Mandarin seat set in JapaneseFull may show shinjitai-variant forms for
some characters. Named here so the plate does not claim a Mandarin
face it does not hold; lift is a dedicated Han seat, same court as (a).

## V. Exemplar verification (native strings, non-space chars)

All entire in the union except Sanskrit: English 14/14, Spanish 16/16,
French 15/15, German 16/16, Latin 13/13, Russian 11/11, Greek 13/13,
Hebrew 11/11, Arabic 15/15, Japanese 11/11, Korean 5/5,
Mandarin-simplified 8/8, Mandarin-traditional 8/8, Ge'ez 6/6,
Armenian 10/10, Coptic 14/14, Georgian 7/7, Glagolitic 11/11,
Imperial Aramaic 2/2, Syriac 7/7, **Sanskrit 0/16**.

## VI. Shaping needs (RTL / complex) and PIL feasibility

**PIL on this host is shaping-capable.** Pillow 10.2.0 reports
`raqm=True, harfbuzz=True, fribidi=True`. With
`layout_engine=ImageFont.Layout.RAQM`, HarfBuzz shaping + FriBidi bidi
run inside PIL — no `arabic_reshaper`/`python-bidi` needed (neither is
installed; do not add them, reshaping pre-shaped text double-shapes).
Without RAQM, PIL's basic engine sets Arabic/Syriac as disconnected
isolated forms in logical order — visibly wrong. RAQM is mandatory for
the RTL seats, harmless for the rest: use it for every string.

Per-script shaping verdicts, each rendered and eyeballed in the proof:

| Seat | Direction / complexity | Face GSUB | PIL+RAQM verdict |
|---|---|---|---|
| Arabic | RTL, joining, ligatures | init/medi/fina/isol via fina/init/medi, liga, rlig, ccmp | **PASS** — العربية السلام joined, correct order with `direction="rtl"` |
| Hebrew | RTL, points stack | ccmp, dlig | **PASS** — עברית עז שלום correct order; set pointed text in Hebrew face only |
| Syriac (Aramaic) | RTL, joining | init/medi/fina, fin2/fin3, med2, stch, rlig | **PASS** — ܐܪܡܝܐ joined |
| Imperial Aramaic | RTL, non-joining | none (35 cp, no GPOS) | **PASS** — 𐡏𐡆 set; pass `direction="rtl"` for order |
| Greek polytonic | LTR, stacked diacritics | ccmp, liga, locl | **PASS** — θέλημα ἀγάπη breathings/accents seated |
| Latin extended | LTR | ccmp, liga, locl | **PASS** — Español/Français/Straße entire |
| Cyrillic | LTR | ccmp, liga, locl | **PASS** |
| Armenian / Georgian / Coptic / Ge'ez / Glagolitic | LTR, simple | liga / ccmp / ccmp / calt / none | **PASS** — all inked, correct forms |
| Japanese kana+kanji | LTR (vertical avail. via vert/vrt2) | vert, vrt2, ruby, jp78/83/90 | **PASS** horizontal; vertical setting possible via RAQM + `features=["vert"]` if the plate wants it |
| Korean hangul | LTR, syllable blocks precomposed | ljmo/vjmo/tjmo for jamo composition | **PASS** — precomposed syllables need no shaping |
| Mandarin han | LTR | as JapaneseFull | **PASS** in Full face (see §IV form caveat) |
| Sanskrit Devanagari | LTR complex (conjuncts, reordering) | — no glyphs — | **FAIL by absence** — .notdef boxes; shaping never reached |

Recipe for the plate builder:

```python
from PIL import ImageFont
font = ImageFont.truetype(face_path, size, layout_engine=ImageFont.Layout.RAQM)
draw.text((x, y), s, font=font, direction="rtl")   # Arabic/Hebrew/Syriac/Imperial Aramaic
draw.text((x, y), s, font=font)                    # everything else
# measure with the same kwargs: draw.textlength(s, font=font, direction=...)
```

Caveats: (1) PIL does no font fallback — one string, one face; mixed
script lines must be segmented by hand and each run measured/placed
separately (bidi across runs is then the builder's job — keep each
tongue in its own cell/line, as a twelve-seat plate naturally does).
(2) `direction` accepts "rtl"/"ltr"/"ttb"; language tagging
(`language="ar"`) is available if locl forms are ever needed.
(3) Check every plate string against its face cmap before rendering —
a missing codepoint is a silent .notdef box, not an error (the
Sanskrit row proves it). A 10-line cmap guard in the builder closes
this; counts in §III say where it will bite (chrivi, U+05EF, 08xx).

## VII. Face per script (plate assignment)

| Tongue | Script | Face | Why |
|---|---|---|---|
| English / Spanish / French / German / Latin | Latin | LexStellarrvm-Latin (or Serif for display) | 527/527; identical cmap to base/ABC/Serif — pick by outline, not coverage |
| Russian | Cyrillic | LexStellarrvm-Cyrillic | modern entire (66/66); Signs only if historic letters enter |
| Greek | Greek | LexStellarrvm-Greek | polytonic entire; Sans if Coptic-in-Greek-block letters needed in one run |
| Hebrew | Hebrew | LexStellarrvm-Hebrew | 87/88 incl. points; never Sans for pointed text |
| Arabic | Arabic | LexStellarrvm-Arabic | 253/256 core, full joining GSUB |
| Japanese | Kana + Kanji | LexStellarrvm-Japanese | kana 205/205, 12,747 CJK — ample for plate words |
| Korean | Hangul | LexStellarrvm-Korean | 11,172/11,172 syllables |
| Mandarin | Han | LexStellarrvm-JapaneseFull (or KoreanFull) | only Full faces cover GB2312 entire; form-variant caveat §IV |
| Ge'ez | Ethiopic | LexStellarrvm-Geez | 463/463 |
| Armenian | Armenian | LexStellarrvm-Armenian | 91/91 |
| Coptic | Coptic | LexStellarrvm-Coptic | 137/137 |
| Georgian | Georgian | LexStellarrvm-Georgian | 174/174 |
| Glagolitic | Glagolitic | LexStellarrvm-Glagolitic | 94/96 — avoid caudate chrivi |
| Aramaic | Imperial Aramaic / Syriac | LexStellarrvm-ImperialAramaic / -Syriac | both 100% of block; Syriac joins, Imperial does not |
| Sanskrit | Devanagari | **none — NOT-SEATED** | 4/160 union; see §IV lifts |

## VIII. Staged approval step (not raised)

Per instruction, no approval card was raised by this slice. Staged for
the parent to fire while the founder is present to tap: **announce /
plate-build go-ahead for the twelve-tongues plate** — decision seats
riding with it: (1) which twelve (§I — desk recommends current Familia
twelve, the only roster with no coverage gap); (2) Sanskrit disposition
if the sweep twelve is chosen (§IV lifts a/b/c); (3) Mandarin set in
JapaneseFull with the form caveat named on the plate, or held for a
dedicated Han seat. Everything else in this slice is measured and
needs no ruling: 11 of 12 current-Familia tongues set entire in named
faces, Mandarin entire via Full, PIL+RAQM shaping passes every seat
that has glyphs.
