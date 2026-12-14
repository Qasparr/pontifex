# Lex Stellarrvm Familia — Current-State Assessment

Assessment date: 2026-12-14. Scope: the Familia Coverage Deep Dive
(2026-12-08), its frozen claims and battery, the Familia Update v2 and
plates preserved beside it, the two built font shelves under
`pontifex/fonts/`, the family-66 build report, and the
`lex-stellarrvm` custom skill. A fresh cmap census of the two shelves
was run for the script blocks the deep dive did not tabulate
(Coptic/Ethiopic/etc.); its numbers are marked as such below.

**One-line finding (the deep dive's own, §VI):** the Familia's numbers
are honest, its phonology is disciplined, its spoken faces are built
and gated — and its coverage map is *a specification wearing the dress
of a shelf*. The 7-face system is designed entire and built almost
nowhere under its own filenames; what stands built is an older, different
partition (13 family-66 faces + ABC/Manus/Script over a 17-member held
shelf = 33 faces censused). Tally of record: 50 claims — VERIFIED 31 ·
PARTED 11 · DESCRIBED 3 · NOT-SEATED 3 · FAILS 2; battery 26/26 PASS.

Evidence root: `~/workspace/pontifex/research/familia-coverage-deep-dive/`
(`THE-FAMILIA-COVERAGE-DEEP-DIVE.md`, `CLAIMS-FROZEN.md`,
`familia_battery_output.txt`, `plates/`).

---

## 1. The exact 7 faces (Update v2 specification — NOT built as named)

Source: `plates/FAMILIA-UPDATE-V2.pdf` Table 1 + §5 step 2; weighed at
claim C1 (PARTED) in `CLAIMS-FROZEN.md`.

| # | Face | Planned file | Holds | Shaping |
|---|---|---|---|---|
| 1 | Text | `LexStellarrvm-Text` | Latin, Greek, Cyrillic, Hebrew, Arabic | Latin + RTL + Arabic joining |
| 2 | CJK | `LexStellarrvm-CJK` | Hiragana, Katakana, Kanji, Hangul | CJK + vertical + Hangul Jamo |
| 3 | Braille | `LexStellarrvm-Braille` | Braille Patterns + 8-dot | None — cell = pattern |
| 4 | Sign — HamNoSys | `LexStellarrvm-Sign-HamNoSys` | HamNoSys linear symbols | Linear, like text |
| 5 | Sign — SignWriting | `LexStellarrvm-SignWriting` (**renderer, not a font**) | SignWriting 2D glyphs | 2D stacking — NOT linear |
| 6 | Code — Mono | `LexStellarrvm-CodeMono` | Latin Mono + symbols + ligatures | Monospace, ligatures optional |
| 7 | Display / Plates | `LexStellarrvm-Display` | Plates, CLEOPATRA 5, Anchor symbols | Display, Purple/Gold/Green on Obsidian |

Update's own caption: *"Familia = 7 faces. Separate but in sync. No face
is forced to be another."* §5 is future-tense ("Add faces as new files");
**none of the seven filenames exists** in either shelf (verified by
directory listing, §6 below). Built state per face: Text/CJK offices are
covered in substance by the older script faces (§6); Braille glyphs exist
entire inside other faces but no Braille face is seated (C4); both Sign
faces are unbuilt, SignWriting coverage 0.0% in every built face (C3,
FAILS against Plate IX's "No Black Blocks" headline); Code Mono's
validity property is untestable, no face to test (C9, NOT-SEATED);
Display is exercised abundantly in artifacts (the plates themselves)
with no Display typeface file (C10, PARTED).

## 2. The Anchor rule

Three formulations, all of record, mutually consistent:

- **Tuning law:** *"Same tuning, not same doing"* — carried verbatim as
  the Update's opening rule, repeated in the plates' footers, verified
  identical across the upgrade (D1). Expansion: *"Familia is a family,
  not a single TTF… separate faces, separate but in sync, all tuned to
  the same Anchor"* (Update §1); *"Each face keeps its own shaping. All
  faces share: same Anchor metrics (x-height, cap height,
  ascender/descender), same Purple/Gold/Green palette for Display, same
  -ARRMOOR typography, same Wells labeling"* (Update §2). I.e. **anchor
  shared, tongue/face own**.
- **Spoken form (Plate VI header):** *"Each Keeps Its Own System · Same
  Tuning, Not Same Doing · Attested Still"*; counts are *"qualities vs
  phonemes kept separate"* (Plate VI footer; Court II's weighing
  standard).
- **Anchor's office (Plate V footer, S4 DESCRIBED):** *"Anchor is tuner,
  not a language. Historical claim UNBUILT both ways"*; plate self-labels
  *"BUILT As Construction."* Per-vowel corollaries on Plate V: "All
  tongues tune to A"; "Front contrast kept per tongue"; "O stays O, not
  forced to U"; "I stays I, not forced to E."
- **Branch form (Plate IV via S1, VERIFIED):** *"branch/triad is
  comparison, not merger"* — the family-66 manifests carry
  `glyph_duplication: false`; a branch references two tongue families
  and duplicates no glyphs (build report §I, §V).
- **Sign form (P14, VERIFIED):** sign's anchor is five parameters —
  handshape / location / movement / orientation / non-manual.

Disposition law riding with the Anchor (D3, VERIFIED): *"Do not
overwrite the current TTF… Old proofs must still render"*; *"No ATTESTED
face rewritten"*; the 220-triad layer is NEW and "does not rewrite the
old layer."

## 3. The 12 core tongues — two rosters, do not blur

**Upgrade roster (Update Table 2, Plate VI) — the current design seat:**
English, Spanish, Japanese, Korean, Latin, Greek, Hebrew, Arabic,
French, German, Russian, Mandarin. Vowel-quality counts as plated
(Court II verdicts in parentheses):

| Tongue | Count | Tongue | Count |
|---|---|---|---|
| Spanish | 5 pure (P1 ✓) | Korean | 7 + harmony (P5 ✓ count; P6 PARTED — harmony is Middle Korean) |
| Japanese | 5 / 10 with length (P2 ✓) | Greek | 7 classical (P7 ✓; modern 5 is the era coordinate) |
| Latin | 5 / 10 long-short (P3 ✓) | Hebrew | 7 Tiberian (P8 ✓) |
| Arabic | 3 / 6 with length, a i u (P4 ✓) | French | 11 + nasals separate (P9 ✓) |
| Russian | 5–6 + reduction (P10 ✓) | Mandarin | 6 + tones separate (P11 ✓) |
| English | 12 + diphthongs (P12 PARTED — 12 is RP; no dialect named) | German | 14 (P13 ✓) |

**Prior roster (family-66 build, the built seat):** Greek, Hebrew,
Arabic, Latin, Japanese, Ge'ez, Armenian, Coptic, Georgian, Cyrillic,
Glagolitic, Korean (build report §III).

**Delta (D2, PARTED):** six carry over (Greek, Hebrew, Arabic, Latin,
Japanese, Korean); six are new (English, Spanish, French, German,
Russian, Mandarin); six leave as tongues (Ge'ez, Armenian, Coptic,
Georgian, Glagolitic, Cyrillic-as-tongue — Cyrillic continues as
Russian's script seat inside Text). The seated BR-01…66 manifests pair
the **prior** twelve; the plates' 66 branches pair the **new** twelve.
The number carries; the pairings are a new set. Retired faces stand
built, gated, unstruck.

## 4. The 66 / 220 math

- C(12,2) = **66 branches** (A2 ✓); C(12,3) = **220 triads** (A3 ✓),
  seated as an explicit new layer over the branches.
- 66-tongue vowel distribution: **5=15, 6=6, 7=25, 8=11, 9=6, 10=3**;
  15+6+25+11+6+3 = 66 (A1 ✓); Plate IX line == Plate VII table
  cell-for-cell (A4 ✓). **Per-cell assignments NOT-SEATED (A9):** no
  exhibit or seated record enumerates which 66 tongues hold which
  counts — sums verify, cells cannot be weighed. The 66 are covered by
  Text + CJK, "not 66 separate fonts" (Update Table 2).
- Branch status census as seated (architecture's, printed as carried):
  BOUNDARY 30 · BUILT 12 · UNBUILT 24 (S1). Branches exist as 66
  manifest JSONs, `pontifex/fonts/lex-stellarrvm-family-66/branches/
  BR-01.json … BR-66.json` — manifests, not fonts; no hollow branch TTF
  exists or is claimed. No triad manifests were found beside them; the
  220 exist as design layer only.
- Braille: 2⁶ = 64 six-dot, 2⁸ = 256 eight-dot (A6 ✓). The Update
  checklist's "64 + 256" read additively = 320 > the block's 256
  codepoints (A7 PARTED) — the 64 are the first 64 *of* the 256.
- Code seat: 12 named in Update/Plate III (C, C++, Rust, Python,
  Kotlin, Java, JS/TS, Bash, Go, Assembly, SQL, Lua); Plate IX lists 11
  under a "CODE — 12" heading, C++ dropped (A8 PARTED).

## 5. Cleopatra vowels

Plate V (`plates/PLATE-V-SPOKEN-ANCHOR.png`), order as plated —
**A · U · E · O · I**, each "Mother vowel":

| Vowel | IPA | Seat | Plate gloss |
|---|---|---|---|
| A | /a/ | OPEN, low central | Anchor vowel; "All tongues tune to A" |
| U | /u/ | BACK, back rounded | Japanese /ɯ/ + Spanish /u/ both tune to U |
| E | /e/ | FRONT, front mid | Front contrast kept per tongue |
| O | /o/ | BACK MID, back mid rounded | O stays O, not forced to U |
| I | /i/ | FRONT HIGH | I stays I, not forced to E |

P15 VERIFIED as standard cardinal reference qualities. **CLEOPATRA 13 =
8 cardinals + 5 hybrids** (A5 ✓ arithmetic; construction tier per S4).
"CLEOPATRA 5 + 3" at Plate VII's 8-row is an internal cross-reference
(5+3=8), asserting nothing about the eleven tongues in that row (S3
DESCRIBED). The Divine Nine (Greek interlingua, seven + ΕΙ, ΟΥ) and
Plate VII's 9-row are separate seats, never merged (S2 ✓). Text-face
checklist requires diacritics "for CLEOPATRA 5 (ā, ē, ī, ō, ū, ə)"
(Update §4); Display face holds "CLEOPATRA 5, Anchor symbols" (Table 1).
Note: "mother vowels" is plated; any further office (e.g. code verbs)
is **not stated in the deep dive, Update, or plates examined here** —
NOT-SEATED in this evidence set.

## 6. Existing script fonts and coverage (built record)

Two shelves, 33 faces total. Live location per skill:
`https://github.com/Qasparr/pontifex/tree/master/fonts/` — use `fonts/`
directly; `Lex-Stellarrvm-font-family.zip` is deprecated
(`~/workspace/custom-skills/lex-stellarrvm/SKILL.md`). Skill's rule:
multi-script coverage rendering clean in Word, no black blocks;
preserve "Lex Stellarrvm" casing and double-letter symbolism verbatim.

**Shelf A — held family, 17 members, one family name**
(`~/workspace/pontifex/fonts/lex-stellarrvm/`, README of record):
Sans · Serif · SerifBold · Oblique · Arabic · Armenian · Coptic ·
Ethiopic · Georgian · Glagolitic · Hebrew · ImperialAramaic · Japanese ·
Korean · Signs · Symbols · Syriac. Supplementary script faces are
renamed copies under the one family name, composition printed in each
edition's colophon. Held Japanese/Korean are CFF-flavoured (OTTO) under
.ttf names, 44,810 cmap glyphs each (build report §II).

**Shelf B — family-66, 16 TTFs** (`~/workspace/pontifex/fonts/
lex-stellarrvm-family-66/`): master `LexStellarrvm.ttf` + 12 tongue
faces (Greek, Hebrew, Arabic, Latin, Japanese, Geez, Armenian, Coptic,
Georgian, Cyrillic, Glagolitic, Korean) + ABC, Manus, Script. Each is a
renamed openly-licensed base (DejaVu Serif; Noto Serif Hebrew, Noto
Naskh Arabic, Noto Sans Ethiopic/Armenian/Coptic/Georgian/Glagolitic;
Noto Sans JP/KR instantiated wght=400) — name table rewritten, outlines
untouched, base copyright/license preserved in-font and in `licenses/`
(build report §III). **Glyph gate 13/13 PASS**: every codepoint of each
seat's corrected native 777 spelling present in the delivered cmap
(§IV). ABC/Manus/Script carry their own build reports/specimens beside
them in the same directory.

**Best-face block coverage, census of all 33 faces** (battery output;
denominator = full block span, so <100% includes unassigned codepoints):

| Block | Best | In |
|---|---|---|
| Latin U+0000–024F | 89.4% | LexStellarrvm-Signs.ttf |
| Greek U+0370–03FF | 93.8% | LexStellarrvm-Sans.ttf |
| Cyrillic U+0400–04FF | 100% | LexStellarrvm-Sans.ttf |
| Hebrew U+0590–05FF | 77.7% | LexStellarrvm-Hebrew.ttf |
| Arabic U+0600–06FF | 98.8% | LexStellarrvm-Arabic.ttf |
| Hiragana U+3040–309F | 96.9% | LexStellarrvm-Japanese.ttf |
| Katakana U+30A0–30FF | 100% | LexStellarrvm-Japanese.ttf |
| CJK U+4E00–9FFF | 99.9% | LexStellarrvm-Japanese.ttf |
| Hangul U+AC00–D7AF | 99.9% | LexStellarrvm-Korean.ttf |
| Braille U+2800–28FF | 100% (256/256) | LexStellarrvm-ABC.ttf (also Sans/Serif/SerifBold and every DejaVu-based family-66 face) |
| SignWriting U+1D800–1DAFF | **0.0%** | none |

**Retired-roster script faces** (fresh cmap census 2026-12-14, both
shelves identical where duplicated; counts = codepoints present / block
span): Coptic 123/128 (U+2C80–2CFF) + Coptic Epact Numbers 28/32,
188 cmap glyphs, base Noto Sans Coptic; Ethiopic/Ge'ez 358/384
(U+1200–137F) + Supplement 26/32 + Extended 79/96, 505 glyphs, base
Noto Sans Ethiopic; Armenian 91/96, 104 glyphs; Georgian 88/96,
186 glyphs; Glagolitic 94/96, 141 glyphs. Shelf-A-only extras:
Syriac 77/80 (150 glyphs), Imperial Aramaic 31/32 (35 glyphs) — neither
among either twelve. The Sans member alone holds seven scripts in one
file (Greek, Hebrew, Arabic, Latin, Armenian, Georgian, Cyrillic) —
the standing counterexample at D4.

Printed Unicode ranges are nearly impeccable: 10/10 spoken/braille
ranges match official blocks (C7 ✓); SignWriting span U+1D800–U+1DAAF
covers all 672 assigned characters, tail to U+1DAFF unassigned (C6 ✓).

## 7. Limitations — printed at their coordinates

1. **7 faces unbuilt as named** (C1 PARTED). The v2 build list is
   exactly the distance between map and shelf; §5 steps are future-tense.
2. **Sign seat fails present-tense coverage** (C3 FAILS): 0.0%
   SignWriting, no HamNoSys face; Plate IX's "Every Language Developed
   Has A Face · No Black Blocks" is a target, not a state.
3. **HamNoSys has no Unicode encoding** (C5 FAILS): Update Table 2
   assigns it U+1D800–U+1DAAF, which is Sutton SignWriting's. A
   HamNoSys face needs a PUA/private encoding decision the Update does
   not make.
4. **"Why Not One TTF" parts as necessity** (D4): verifies entire only
   at SignWriting (genuinely 2D, needs a renderer); refuted as a
   universal by the house shelf (Sans = 7 scripts/one file; ABC =
   full Braille block in one TTF; Arabic joining + Latin coexist).
   The split stands as an engineering choice — per-script gating,
   attestation per face — honestly made.
5. **Indic rationale unseated** (C8 PARTED): Update §2 cites Indic
   reordering; no Indic language/face appears in the 7-face map.
6. **Roster fork** (D2): manifests pair the prior twelve, plates pair
   the new twelve; English/Spanish/French/German/Russian/Mandarin have
   no dedicated tongue faces (they ride Latin/Cyrillic/CJK coverage in
   substance), while Ge'ez/Coptic/etc. faces exist for tongues the new
   roster retired. Any circuit work must declare which twelve it pairs.
7. **66-cell enumeration missing** (A9 NOT-SEATED); **220 triads** have
   no manifests; branch census still carries 24 UNBUILT / 30 BOUNDARY.
8. **Phonology seats needing era/dialect tags:** Korean harmony is
   historical (P6); English 12 is RP, dialect unnamed (P12); Greek 7 /
   Hebrew 7 are classical/Tiberian seats, not modern counts (P7/P8).
9. **Distribution, not glyphs, is the open seat** (S5): the Arabic
   Lexend itself flags "Familia not present in runtime," substituted
   Lexend Deca. Faces live in the pontifex repo; runtimes elsewhere
   fall back.
10. **Gate standard is cmap presence, not rendering:** the deep dive
    rendered no face to image; "no black blocks" was weighed as
    coverage, not re-proven by shaping/render tests (§IX.6). Shaping
    claims (Arabic joining tables, bidi, vertical CJK, Hangul Jamo)
    are Update checklist requirements, untested in this record.
    Renamed-base construction also means outlines/metrics are the base
    faces' — shared Anchor metrics (x-height etc.) across the 7 faces
    are specified, not yet measured in any built v2 file.
11. **Skill is thin:** `lex-stellarrvm` SKILL.md seats only location,
    deprecation of the zip, and the no-black-blocks/casing rules (plus
    an unrelated date-format block); it carries no 7-face, Anchor, or
    roster law — those live in the Update/plates/deep dive only.

## 8. Evidence paths

- `~/workspace/pontifex/research/familia-coverage-deep-dive/THE-FAMILIA-COVERAGE-DEEP-DIVE.md` — courts, delta, tally, proof report.
- `~/workspace/pontifex/research/familia-coverage-deep-dive/CLAIMS-FROZEN.md` — A1–D4 claim-by-claim verdicts.
- `~/workspace/pontifex/research/familia-coverage-deep-dive/familia_battery_output.txt` — 26/26 battery, Unicode ranges, 33-face census.
- `~/workspace/pontifex/research/familia-coverage-deep-dive/plates/FAMILIA-UPDATE-V2.pdf` — 7 faces, Anchor/tuning law, coverage map, checklist, apply steps.
- `~/workspace/pontifex/research/familia-coverage-deep-dive/plates/PLATE-V-SPOKEN-ANCHOR.png` — Cleopatra 5 seats, 8+5=13, tuner-not-language.
- `~/workspace/pontifex/research/familia-coverage-deep-dive/plates/PLATE-VI-12-SPOKEN-TONGUES.png` — new 12 roster + counts, C(12,2)/C(12,3) footer.
- `~/workspace/pontifex/fonts/lex-stellarrvm/` (+ `README.md`) — 17-member held shelf.
- `~/workspace/pontifex/fonts/lex-stellarrvm-family-66/` — 16 TTFs, `branches/BR-01…66.json`, `BUILD-DATA.json`, `licenses/`.
- `~/workspace/pontifex/fonts/lex-stellarrvm-family-66/LEX-STELLARRVM-FAMILY-66-BUILD-REPORT.md` — prior 12, base credits, glyph gate 13/13, branch law.
- `~/workspace/custom-skills/lex-stellarrvm/SKILL.md` — live location, zip deprecated, no-black-blocks rule.
