# LEX STELLARRVM FAMILY-66 — FONT BUILD REPORT

*The Seventy-Nine Families Struck and Gated:* A Scientific Illuminist treatment of the Family-66 font build — the master, the twelve tongue families, and the sixty-six branch pairings

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
Sol in 8° 39' Sagittarius (248° 39' ecliptical), Luna in 3° 47' Virgo (153° 47' ecliptical), dies lunae, Moon 10 / Day 4 of 28, Anno V:xii e.n. — 93

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

---

## I. THE COMMISSION AND THE ARCHITECTURE

The founder's order (2026-11-30 15:51 EST): *“Also generate the font files.”* The architecture of record — seated the same afternoon, corrected copy at `your_files/lex-stellarrvm-family-66-CORRECTED.json` (SHA-256 9eae1797d3182acf00645b6068dfb4cecf5b7c0ddb69ecbf56bf7c7a780e4a24) — rules **79 families**: one master, twelve tongue families, and sixty-six branch families formed as the C(12,2) = 66 unordered pairings of the twelve tongues. The architecture's own law governs the build: **a branch family is a pairing that references two tongue families; it does not duplicate glyphs.** This build therefore strikes thirteen TrueType files — the master and the twelve tongues — and seats the sixty-six branches as manifests (Section V). No hollow branch TTF exists, and none is claimed. [CONSTRUCTED — the architecture is the founder's coinage, seated under his Flagpole; the build's obedience to it is ATTESTED by the files themselves.]

**The four-element content test (standing law).** Inputs: the corrected architecture; the base faces named in Section III, each under its own open license. Processes: rename in the name table (outlines untouched), variable-to-static instancing for the two CJK seats, cmap glyph gate over the delivered bytes, branch manifesting. Outputs: 13 TTFs, 66 branch manifest JSONs, BUILD-DATA.json with a SHA-256 for every delivered file, license texts, and this report in Markdown and MAGVS PDF. Tolerances: zero at the gate — a spelling is held codepoint by codepoint or the seat FAILS in print; the legacy Mac name seat (MacRoman) cannot encode non-Latin sample strings, so for those seats its ID 19 carries the ASCII token “Lex Stellarrvm 777” while the Windows seat carries the true sample — stated here rather than smoothed over.

## II. INVENTORY — WHAT THE HOUSE ALREADY HELD

Before this build, the house shelf held the 17-member Lex Stellarrvm family at `pontifex/fonts/lex-stellarrvm/` — one family name, script members as renamed faces. The inventory below records, for each held member, which of the twelve corrected native 777 spellings its cmap already held entire. The held shelf carried nine of the twelve tongues in dedicated members (Arabic, Armenian, Coptic, Ethiopic for Ge'ez, Georgian, Glagolitic, Hebrew, Japanese, Korean); Greek, Latin, and Cyrillic rode the Serif/Sans/Signs members, there being no dedicated tongue member for them; the held Japanese and Korean members are CFF-flavoured (OTTO) files under .ttf names, where this build delivers TrueType-flavoured statics; Syriac and Imperial Aramaic held none of the twelve spellings, not being among the twelve tongues.

| Held member | Flavour | Cmap glyphs | Corrected 777 spellings held entire |
|---|---|---|---|
| LexStellarrvm-Arabic.ttf | TrueType | 1122 | Arabic |
| LexStellarrvm-Armenian.ttf | TrueType | 104 | Armenian |
| LexStellarrvm-Coptic.ttf | TrueType | 188 | Coptic |
| LexStellarrvm-Ethiopic.ttf | TrueType | 505 | Ge'ez |
| LexStellarrvm-Georgian.ttf | TrueType | 186 | Georgian |
| LexStellarrvm-Glagolitic.ttf | TrueType | 141 | Glagolitic |
| LexStellarrvm-Hebrew.ttf | TrueType | 145 | Hebrew |
| LexStellarrvm-ImperialAramaic.ttf | TrueType | 35 | — |
| LexStellarrvm-Japanese.ttf | OTTO (CFF) | 44810 | Greek, Latin, Japanese, Korean |
| LexStellarrvm-Korean.ttf | OTTO (CFF) | 44810 | Greek, Latin, Japanese, Korean |
| LexStellarrvm-Oblique.ttf | TrueType | 2683 | Greek, Latin, Armenian, Georgian |
| LexStellarrvm-Sans.ttf | TrueType | 5918 | Greek, Hebrew, Arabic, Latin, Armenian, Georgian, Cyrillic |
| LexStellarrvm-Serif.ttf | TrueType | 3447 | Greek, Latin, Armenian, Georgian, Cyrillic |
| LexStellarrvm-SerifBold.ttf | TrueType | 3443 | Greek, Latin, Armenian, Georgian, Cyrillic |
| LexStellarrvm-Signs.ttf | TrueType | 2840 | Greek, Latin, Cyrillic |
| LexStellarrvm-Symbols.ttf | TrueType | 840 | Latin |
| LexStellarrvm-Syriac.ttf | TrueType | 150 | — |

## III. COMPOSITION — THE THIRTEEN FILES STRUCK

Each delivered file is a renamed copy of one openly-licensed base face: the rename rewrites the name table only, and the base face's copyright and license records are preserved inside the font and appended to, never replaced. The composition and the base credit are also printed in each font's own description record (name ID 10), so the file testifies about itself wherever it travels. The two CJK bases are variable fonts; they were instantiated at wght=400 before renaming, so the delivered files are static TrueType. License texts ride beside the fonts in `licenses/` (OFL-1.1.txt; DejaVu-LICENSE-as-in-font.txt, extracted verbatim from the base face's own license record).

| Seat | Delivered family | File | Base face (credit) | Base license | Cmap glyphs | Bytes |
|---|---|---|---|---|---|---|
| Master | Lex Stellarrvm | LexStellarrvm.ttf | DejaVu Serif | DejaVu Fonts License (Bitstream Vera terms; DejaVu changes in the public domain) | 3447 | 382008 |
| Greek | Lex Stellarrvm Greek | LexStellarrvm-Greek.ttf | DejaVu Serif | DejaVu Fonts License (Bitstream Vera terms; DejaVu changes in the public domain) | 3447 | 382088 |
| Hebrew | Lex Stellarrvm Hebrew | LexStellarrvm-Hebrew.ttf | Noto Serif Hebrew | SIL Open Font License 1.1 (OFL-1.1) | 145 | 32884 |
| Arabic | Lex Stellarrvm Arabic | LexStellarrvm-Arabic.ttf | Noto Naskh Arabic | SIL Open Font License 1.1 (OFL-1.1) | 1122 | 177456 |
| Latin | Lex Stellarrvm Latin | LexStellarrvm-Latin.ttf | DejaVu Serif | DejaVu Fonts License (Bitstream Vera terms; DejaVu changes in the public domain) | 3447 | 382092 |
| Japanese | Lex Stellarrvm Japanese | LexStellarrvm-Japanese.ttf | Noto Sans JP (variable) | SIL Open Font License 1.1 (OFL-1.1) | 16732 | 5768564 |
| Ge'ez | Lex Stellarrvm Ge'ez | LexStellarrvm-Geez.ttf | Noto Sans Ethiopic | SIL Open Font License 1.1 (OFL-1.1) | 505 | 344860 |
| Armenian | Lex Stellarrvm Armenian | LexStellarrvm-Armenian.ttf | Noto Serif Armenian | SIL Open Font License 1.1 (OFL-1.1) | 104 | 32928 |
| Coptic | Lex Stellarrvm Coptic | LexStellarrvm-Coptic.ttf | Noto Sans Coptic | SIL Open Font License 1.1 (OFL-1.1) | 188 | 46756 |
| Georgian | Lex Stellarrvm Georgian | LexStellarrvm-Georgian.ttf | Noto Sans Georgian | SIL Open Font License 1.1 (OFL-1.1) | 186 | 54720 |
| Cyrillic | Lex Stellarrvm Cyrillic | LexStellarrvm-Cyrillic.ttf | DejaVu Serif | DejaVu Fonts License (Bitstream Vera terms; DejaVu changes in the public domain) | 3447 | 382136 |
| Glagolitic | Lex Stellarrvm Glagolitic | LexStellarrvm-Glagolitic.ttf | Noto Sans Glagolitic | SIL Open Font License 1.1 (OFL-1.1) | 141 | 41604 |
| Korean | Lex Stellarrvm Korean | LexStellarrvm-Korean.ttf | Noto Sans KR (variable) | SIL Open Font License 1.1 (OFL-1.1) | 23174 | 6226520 |

## IV. THE GLYPH GATE

The gate is cmap inspection of the delivered bytes: the file is reopened, its sfnt flavour must be TrueType (`\x00\x01\x00\x00`), and every codepoint of the seat's corrected native 777 spelling — the corrected architecture's spellings: Armenian ՉՀԷ, Georgian ღოზ, Glagolitic ⰙⰐⰆ, not the as-filed originals — must stand in the best cmap. The Japanese seat is gated twice: on the kanji spelling and on the architecture's kana reading. **Result: thirteen seats, thirteen PASS, no failures, no substitutions.** A seat that had failed would stand in this same table as FAIL with its missing codepoints named; the table has no such row because the instruments found none.

| Seat | Corrected 777 spelling | Codepoints | Verdict |
|---|---|---|---|
| Master | DCCLXXVII | U+0044 U+0043 U+0043 U+004C U+0058 U+0058 U+0056 U+0049 U+0049 | PASS |
| Greek | ψοζ | U+03C8 U+03BF U+03B6 | PASS |
| Hebrew | תשעז | U+05EA U+05E9 U+05E2 U+05D6 | PASS |
| Arabic | ذعز | U+0630 U+0639 U+0632 | PASS |
| Latin | DCCLXXVII | U+0044 U+0043 U+0043 U+004C U+0058 U+0058 U+0056 U+0049 U+0049 | PASS |
| Japanese | 七百七十七 | U+4E03 U+767E U+4E03 U+5341 U+4E03 | PASS |
| Japanese (kana reading) | ななひゃくななじゅうなな | U+306A U+306A U+3072 U+3083 U+304F U+306A U+306A U+3058 U+3085 U+3046 U+306A U+306A | PASS |
| Ge'ez | ፯፻፸፯ | U+136F U+137B U+1378 U+136F | PASS |
| Armenian | ՉՀԷ | U+0549 U+0540 U+0537 | PASS |
| Coptic | ⲯⲟⲍ | U+2CAF U+2C9F U+2C8D | PASS |
| Georgian | ღოზ | U+10E6 U+10DD U+10D6 | PASS |
| Cyrillic | ѰОЗ | U+0470 U+041E U+0417 | PASS |
| Glagolitic | ⰙⰐⰆ | U+2C19 U+2C10 U+2C06 | PASS |
| Korean | 칠백칠십칠 | U+CE60 U+BC31 U+CE60 U+C2ED U+CE60 | PASS |

SHA-256 hashes for every delivered TTF and every branch manifest stand in `BUILD-DATA.json` beside the fonts; the gate's verdicts above are copied from that record, which the builder wrote from the reopened files, not from the fonts in memory.

## V. THE SIXTY-SIX BRANCHES — MANIFESTS, NOT FONTS

Under the architecture's pairing rule, each branch is seated as one manifest JSON in `branches/` (BR-01.json … BR-66.json). Every manifest names its branch family, its two tongues, the two delivered tongue families and their TTF paths, the two corrected 777 spellings taken from the tongue seats of the architecture (so the corrected seat governs even where a branch record's older breakdown string still shows an as-filed form), the five required outputs (offset_map, shared_values, partings, gap_applications, null_results), the branch's status as the architecture carries it, and the pairing rule itself, with `glyph_duplication: false` stated in the file. Status census as seated: BOUNDARY 30 · BUILT 12 · UNBUILT 24 — the census is the architecture's, printed as carried, not improved by this build.

## VI. NOTES — THE WELLS DRAWN FROM

1. *Scripture:* “Prove all things; hold fast that which is good” (1 Thessalonians 5:21) — the gate's charter: the spelling is proved in the file, or it is not held. 2. *Law / licensing:* the SIL Open Font License 1.1 permits renamed and modified redistribution on its conditions — copyright and license retained, no Reserved Font Name used as the name of a modified version; the DejaVu license carries the Bitstream Vera terms with the DejaVu changes in the public domain. Both are honoured in the metadata and in `licenses/`. 3. *Classical / the tongues themselves:* each 777 spelling is the number written in the tongue's own numeral letters — Greek isopsephy (ψ 700 + ο 70 + ζ 7), Hebrew additive letters, Arabic abjad, Ethiopic numeral glyphs, and so through the twelve — weighed in the corrected architecture before a single font was struck, and gated in the fonts after.

## VII. TABLE OF AUTHORITIES (CONDENSED)

- The corrected architecture of record: `your_files/lex-stellarrvm-family-66-CORRECTED.json`, SHA-256 9eae1797d3182acf00645b6068dfb4cecf5b7c0ddb69ecbf56bf7c7a780e4a24 (original as-received exhibit: `pontifex/research/found-exhibits/lex-stellarrvm-family-66-as-received.json`). - Base faces: DejaVu Serif (DejaVu Fonts License); Noto Serif Hebrew, Noto Naskh Arabic, Noto Sans Ethiopic, Noto Serif Armenian, Noto Sans Coptic, Noto Sans Georgian, Noto Sans Glagolitic (SIL OFL 1.1); Noto Sans JP / Noto Sans KR variable TTFs, google/fonts repository (SIL OFL 1.1), instantiated at wght=400. - Instruments: fontTools cmap inspection over the delivered bytes; the builder `research/family-66/build_family66.py`; this report's builder `research/family-66/build_family66_report.py`. - Doctrine date computed from the JPL DE421 ephemeris via Skyfield at the founder's order moment (20:51 UTC): Sol 248.66°, Luna 153.79° ecliptical.

## VIII. COLOPHON

Generated at the desk from the architecture of record and the verified build record. Composition of this PDF: set in the delivered Family-66 faces themselves — the master for the body, script runs falling back through the delivered tongue faces in stack order (the master itself carrying the Greek, Latin, Cyrillic, Armenian, and Georgian runs, the tongue faces carrying Hebrew, Arabic, Japanese, Ge'ez, Coptic, Glagolitic, and Korean) — so the report is printed in the fonts it reports on. Exclusive authorship as the title block states. ARR/WP. Method of Science. Aim of Religion.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
