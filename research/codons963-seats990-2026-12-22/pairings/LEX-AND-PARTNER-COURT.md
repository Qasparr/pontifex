# SLICE B — Lex + Partner Court: Founder Glagolitic Pairings Plate

Date: 2026-12-22. Read-only court; this file is the sole write. No push, no announce.
Trinity under court: 311 / 611 / 911 = Glagolitic hundreds (U+2C15 TVRIDO 300,
U+2C18 HERU 600, U+2C1C TSI 900) + U+2C0A INITIAL IZHE (10) + U+2C00 AZU (1).
Branches: BR-10 Greek, 20 Hebrew, 29 Arabic, 37 Latin, 44 Japanese, 50 Ge'ez,
55 Armenian, 59 Coptic, 62 Georgian, 64 Cyrillic, 66 Korean.

Verdict words: HOLDS = value and form both stand in that tongue's own system;
PARTS = value reachable but structure/kind differs (named at the coordinate);
FAILS = the claimed form does not stand.

## I. Lex faces coverage (measured, cmap-parsed)

Method: hand cmap parser (formats 4/12, glyph-id ≠ 0) run over
`~/workspace/goals/cross-gematria-777-gap-filling/hidden_files/lex-stellarrvm-fonts/*.ttf`
(17 faces) and, in-memory from the zip, `~/workspace/your_files/Lex-Stellarrvm-Familia-v4.zip`
(31 faces). Cmap presence only — outline quality and shaping are not measured here.

### Trinity codepoints

| Codepoint | Letter | hidden_files Glagolitic | v4 Glagolitic |
|---|---|---|---|
| U+2C00 | Ⰰ AZU (1) | present | present |
| U+2C0A | Ⰺ INITIAL IZHE (10) | present | present |
| U+2C15 | Ⱅ TVRIDO (300) | present | present |
| U+2C18 | Ⱈ HERU (600) | present | present |
| U+2C1C | Ⱌ TSI (900) | present | present |

Small-case partners U+2C30 / 2C3A / 2C45 / 2C48 / 2C4C likewise present in both.
**HOLDS** — the plate can be set entire in Lex Glagolitic, capitals or smalls.

### The CAUDATE CHRIVI gap (named, not vanished)

The Glagolitic face covers **94 of 96** codepoints in U+2C00–2C5F in both the
hidden_files build and v4 (identical cmap size, 141). The only two missing are
**U+2C2F Ⱟ CAUDATE CHRIVI** and its small **U+2C5F ⱟ**. Everything else in the
block — including PE, SHTA, SPIDERY HA, SHTAPIC, TROKUTASTI A, LATINATE
MYSLITE — is present. The gap does not touch the trinity; it is the face's
single hole and should print as a hole wherever full-block coverage is claimed.

### Partner scripts in Lex (v4 face named; hidden_files noted where it differs)

All partner glyphs needed for §II are present:

- Greek (v4 `LexStellarrvm-Greek.ttf`, cmap 3447): τ χ ϡ ι α all present.
  No dedicated Greek face in hidden_files; Sans/Serif/Oblique/Signs there carry
  all five including sampi ϡ/Ϡ. (Japanese/Korean faces carry τχια but **not** ϡ.)
- Hebrew (145): ש ת ר ק י א all present.
- Arabic (1122): ش خ ظ ي ا all present.
- Latin (v4 3447): C X I D M present.
- Japanese (v4 16732; hidden 44810): 三 六 九 百 十 一 all present.
- Ge'ez (v4 `Geez`, hidden `Ethiopic`, 505): ፫ ፮ ፱ ፻ ፲ ፩ all present.
- Armenian (104): Յ Ո Ջ Ժ Ա and smalls յ ո ջ ժ ա all present.
- Coptic (188): Ⲧ Ⲭ Ⳁ Ⲓ Ⲁ and smalls ⲧ ⲭ ⳁ ⲓ ⲁ all present.
- Georgian (186): ტ ქ შ ი ა all present.
- Cyrillic (v4 3447): Т Х Ц І А and smalls т х ц і а present. No dedicated
  Cyrillic face in hidden_files; Sans/Serif/Oblique/Signs carry them.
- Korean (v4 23174): 삼 육 구 백 십 일 all present.

**HOLDS across the board for glyph coverage**, with the one Glagolitic hole above.

## II. Partner numeral court — 311 / 611 / 911 in each tongue's own system

| BR | Tongue | 311 | 611 | 911 | Verdict |
|---|---|---|---|---|---|
| 10 | Greek | τιαʹ | χιαʹ | ϡιαʹ | HOLDS |
| 20 | Hebrew | שיא | תריא | תתקיא | HOLDS (composite hundreds) |
| 29 | Arabic (abjad, Mashriqi) | شيا | خيا | ظيا | HOLDS, Mashriqi only |
| 37 | Latin (Roman) | CCCXI | DCXI | CMXI | PARTS in kind |
| 44 | Japanese (kanji) | 三百十一 | 六百十一 | 九百十一 | PARTS in structure |
| 50 | Ge'ez | ፫፻፲፩ | ፮፻፲፩ | ፱፻፲፩ | PARTS in structure |
| 55 | Armenian | ՅԺԱ | ՈԺԱ | ՋԺԱ | HOLDS |
| 59 | Coptic | ⲦⲒⲀ | ⲬⲒⲀ | ⳀⲒⲀ | HOLDS |
| 62 | Georgian | ტია | ქია | შია | HOLDS |
| 64 | Cyrillic | ТІА | ХІА | ЦІА | HOLDS (titlo in use) |
| 66 | Korean | 삼백십일 | 육백십일 | 구백십일 | PARTS — no letter-numerals |

Reasoning, seat by seat:

- **BR-10 Greek — HOLDS.** Ionian alphabetic numerals: τ=300, χ=600, ϡ (sampi)=900,
  ι=10, α=1. Forms τιαʹ / χιαʹ / ϡιαʹ with the keraia. Sampi is a numeral-only
  survival, exactly parallel to the plate's use.
- **BR-20 Hebrew — HOLDS, with the composite named.** ש=300, י=10, א=1 → שיא=311.
  The alphabet stops at ת=400, so 600 is built תר (400+200) → **תריא=611** (the
  task's check confirms), and 900 is תתק (400+400+100) → תתקיא=911. These are the
  standard canonical composites, not ad-hoc sums; geresh punctuation (שי״א) in
  real use. No single Hebrew letter carries 600 or 900 — that is the parting
  coordinate if the plate claims one-glyph hundreds everywhere.
- **BR-29 Arabic — HOLDS in the Mashriqi abjad, PARTS by region.** ش=300, خ=600,
  ظ=900, ي=10, ا=1 → شيا / خيا / ظيا (logical order, read right-to-left).
  In the Maghrebi abjad order the values differ (ش=1000 there), so the pairing
  is eastern-order only and must be labeled so.
- **BR-37 Latin — PARTS in kind.** CCCXI=311, DCXI=611, CMXI=911 are correct
  Roman numerals, but Roman is not an alphabetic/gematria system: C=100 repeats,
  D=500 enters, and CM is subtractive. Value holds; the one-letter-per-rank
  alphabetic claim does not. (Archaic additive DCCCCXI exists for 911.)
- **BR-44 Japanese — PARTS in structure.** 三百十一 (sanbyaku jūichi),
  六百十一 (roppyaku jūichi), 九百十一 (kyūhyaku jūichi): multiplicative-additive
  kanji — no single glyph for 300/600/900, the hundreds are counted (三×百).
  Value exact, alphabetic form absent.
- **BR-50 Ge'ez — PARTS in structure.** Ethiopic numerals have units, tens, ፻=100
  and ፼=10000 but no individual hundreds signs: ፫፻፲፩ = 3×100+10+1 = 311,
  ፮፻፲፩=611, ፱፻፲፩=911. Same counted-hundreds structure as Japanese. (Note for
  the plate: U+1372 is ፲=10; the hundreds sign is U+137B ፻ — do not confuse.)
- **BR-55 Armenian — HOLDS.** Classical letter-numerals run the alphabet in
  order: Յ=300, Ո=600, Ջ=900, Ժ=10, Ա=1 → ՅԺԱ / ՈԺԱ / ՋԺԱ (smalls յժա etc.
  carry the same values). Correction to any draft that seats ճ/ք here: ճ=100,
  ք=9000 — the hundreds are Յ/Ո/Ջ.
- **BR-59 Coptic — HOLDS.** Greek-model system: Ⲧ=300, Ⲭ=600, Ⳁ (sampi)=900,
  Ⲓ=10, Ⲁ=1 → ⲦⲒⲀ / ⲬⲒⲀ / ⳀⲒⲀ, supralinear stroke in manuscript use.
  Coptic sampi Ⳁ U+2CC0 is the direct sibling of Greek ϡ.
- **BR-62 Georgian — HOLDS.** Classical letter values in traditional order
  (including obsolete letters, which is why თ=9): ტ=300, ქ=600, შ=900, ი=10,
  ა=1 → ტია / ქია / შია.
- **BR-64 Cyrillic — HOLDS.** Greek-inherited values: Т=300, Х=600, Ц=900,
  І=10, А=1 → ТІА / ХІА / ЦІА under titlo. Two cautions: the 10 is І (U+0406),
  not И=8; and some traditions seat Ѧ at 900 as a variant — Ц is the standard.
- **BR-66 Korean — PARTS, honestly.** Hangul has no letter-numeral values at
  all. The numbers are Sino-Korean words in hangul: 삼백십일 (sam-baek-sip-il),
  육백십일 (yuk-baek-sip-il), 구백십일 (gu-baek-sip-il) — counted hundreds like
  Japanese, their parent system. Romanization (sambaeksibil etc.) is
  transcription, not a numeral system, and must not print as one. Hanja
  三百十一 is available but that is the Japanese/Chinese seat borrowed.

## III. Glagolitic hundreds — attested system or decomposition?

**Attested system. HOLDS.** The Glagolitic numeral ladder assigns values by the
alphabet's own order — units, tens, hundreds — and the house table already
seats it sourced: `~/workspace/pontifex/research/caucasus-north/glagolitic-table.csv`
gives TVRIDO=300, HERU=600, TSI=900, INITIAL IZHE=10, AZU=1, all SOURCED, with
PE (U+2C1A) marked HOLE (no numeral value — a foreign-sound letter skipped by
the count, which is precisely why SHTA lands on 800 and TSI on 900 rather than
the count shifting). The Unicode encoding proposal (n2610) prints the same
ladder: tvrido 300, heru 600, shta 800, ci/tsi 900, chrivi 1000. So 600=HERU
and 900=TSI are not a decomposition invented for the plate; they are the
tradition's own seats, and ⰕⰊⰀ / ⰘⰊⰀ / ⰜⰊⰀ = 311 / 611 / 911 by the
system's additive rule.

Three honest flags at the coordinate:

1. **The 10-seat's holder is disputed in the sources.** IZHE (U+2C09) and
   INITIAL IZHE (U+2C0A) are positional variants of one letter; the house table
   seats both at 10 and I (U+2C0B) at 20, while the Unicode proposal prints a
   variant column (izhe/initial-izhe 10-or-20, I 20-or-10) and warns that some
   modern authors' values are unreliable. The plate's 2C0A=10 stands with the
   house table and the mainstream ladder, but it is a *chosen* holder, and
   INITIAL IZHE is by name the word-initial shape — medially, after a hundreds
   letter, plain IZHE Ⰹ is the unmarked form. Print the choice; do not print
   it as undisputed.
2. **Attestation is systemic, not token-level.** No manuscript token of
   311/611/911 was produced or claimed in this court; what is attested is the
   ladder and the additive rule. The three sums are well-formed constructions
   inside an attested system — tier: derived, not attested tokens.
3. **Above 999 the ladder itself is questioned** (house table flags chrivi
   1000, sha 2000, yeru 3000 as QUESTIONED). The trinity sits at ≤911, inside
   the firm range; nothing here depends on the questioned thousands.

## IV. Summary for the plate

- Lex can set the whole plate: trinity codepoints present cap+small in both
  builds; every partner glyph present in its v4 face. Single hole: CAUDATE
  CHRIVI U+2C2F/2C5F, the Glagolitic face's only missing pair (94/96).
- One-glyph-hundreds alphabetic agreement HOLDS for Greek, Armenian, Coptic,
  Georgian, Cyrillic, and (Mashriqi) Arabic — six partners in exact structural
  parallel with Glagolitic.
- Hebrew holds by canonical composite (תר / תתק); Latin, Japanese, Ge'ez, and
  Korean reach the values by other structures (Roman repetition/subtraction;
  counted hundreds; counted hundreds; Sino-Korean words with no letter values).
  These four-plus-one PART at structure/kind, not at value — the plate should
  label the parting rather than flatten it.
- Glagolitic 300/600/900 is the attested alphabetic ladder (house table +
  Unicode proposal agree), PE's hole being the mechanism that seats TSI at
  900. The 10-seat holder (INITIAL IZHE) is the one chosen/disputed seat and
  is flagged as such.

Sources: house `glagolitic-table.csv` and `slavonic-parting.csv`
(pontifex/research/caucasus-north); Unicode WG2 n2610 Glagolitic proposal
(http://unicode.org/wg2/docs/n2610.pdf); alphabetic numeral tables
(https://en.wikipedia.org/wiki/Alphabetic_numeral_system); Armenian numerals
table via search; Georgian letter-values chart
(https://georgianalphabet.com/assets/downloads/georgian-alphabet-chart.pdf);
Ge'ez numeral rules (https://ethiopiancalendar.app/tools/geez-numbers);
Cyrillic/Coptic/Greek comparative table (https://2sh.me/gothic-numerals-over-999).
Font coverage measured directly by cmap parse, 2026-12-22.
