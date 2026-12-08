# CLAIMS FROZEN — LEX STELLARRVM FAMILIA COVERAGE DEEP DIVE

Frozen 2026-12-08, before weighing, from the founder's uploads of 2026-12-08
(plates III–VII, IX; Familia Update v2 PDF; Arabic Scriptures Lexend PDF).
Verdicts entered after the battery ran (familia_battery.py, 26/26 checks).
Five verdicts: VERIFIED · PARTED · DESCRIBED · NOT-SEATED · FAILS.

## Court I — Arithmetic (battery-decided)

- **A1** — The 66-tongue vowel distribution sums: 15+6+25+11+6+3 = 66
  (Plates VII, IX; Update Table 2). **VERIFIED** (battery A1).
- **A2** — 12 core tongues yield C(12,2) = 66 branches (Plates III, IV, VI).
  **VERIFIED** (battery A2).
- **A3** — 12 core tongues yield C(12,3) = 220 triads (Plates III, IV, VI).
  **VERIFIED** (battery A3).
- **A4** — Plate IX's spoken line (5=15, 6=6, 7=25, 8=11, 9=6, 10=3)
  agrees cell-for-cell with Plate VII's table. **VERIFIED** (battery A4).
- **A5** — CLEOPATRA 13 = 8 cardinals + 5 hybrids (Plate V). **VERIFIED**
  as arithmetic (8+5=13, battery A5); the construction tier is weighed
  at S4.
- **A6** — Braille: 64 / 256 patterns (Plates IV, IX). **VERIFIED**
  (2^6 = 64 six-dot patterns; 2^8 = 256 eight-dot patterns; battery A6).
- **A7** — The Update §4 checklist: the Braille face must contain "all 64
  6-dot patterns + 256 8-dot patterns," read as an additive glyph count.
  **PARTED** — 64+256 = 320 exceeds the block's 256 codepoints; the 64
  are the first 64 OF the 256 (battery A7). The plates' "64 / 256"
  subset phrasing is the correct form.
- **A8** — "CODE — 12": twelve code tongues named. **PARTED** at the
  Plate IX coordinate — Plate IX lists 11 items (C, Rust, Python, Kotlin,
  Java, JS/TS, Bash, Go, Assembly, SQL, Lua; C++ absent) under the 12
  heading; the Update Table 1 and Plate III's footer each name 12
  (battery A8a/A8b).
- **A9** — The distribution's per-cell assignments (which of the 66
  tongues hold 5, 6, 7, 8, 9, 10 vowel qualities). **NOT-SEATED** — no
  enumeration of the 66 tongues with their counts exists in the exhibits
  or the seated record; the sums verify (A1), the cells cannot be weighed.

## Court II — Phonology (standard references; the plates' own convention governs)

- **P1** — Spanish: 5 qualities, pure 5. **VERIFIED**.
- **P2** — Japanese: 5 qualities / 10 with length. **VERIFIED**.
- **P3** — Latin: 5 qualities / 10 long-short. **VERIFIED** (Classical seat).
- **P4** — Arabic: 3 qualities / 6 with length. **VERIFIED**.
- **P5** — Korean: 7. **VERIFIED** at the modern Seoul seat — post-merger
  inventory (ㅐ/ㅔ one phoneme); older descriptions count more, and the
  plate's count is the contemporary one.
- **P6** — Korean "+ harmony" (Plate VI: "Korean 7 + harmony").
  **PARTED** — vowel harmony is Middle Korean's system; modern Korean
  keeps remnants in ideophones and suffix allomorphy, not a living
  harmony. The count (P5) stands; the harmony tag is historical.
- **P7** — Greek: 7. **VERIFIED** at the classical seat — the house's own
  vowel canon (Α Ε Η Ι Ο Υ Ω, ATTESTED of record); the modern language's
  five is the era coordinate, printed, not a parting from the plate's seat.
- **P8** — Hebrew: 7. **VERIFIED** at the Tiberian seat (the seven
  vocalization qualities of the Tiberian system).
- **P9** — French: 11 + nasals. **VERIFIED** — eleven oral qualities with
  the nasal set kept separate, exactly the plate's stated convention;
  published analyses range 10–12 oral, and 11 stands inside them.
- **P10** — Russian: 5–6 + reduction. **VERIFIED** — the plate prints the
  standard description verbatim (five stressed phonemes, six counting
  /ɨ/, unstressed reduction).
- **P11** — Mandarin: 6 + tones. **VERIFIED** at the six-quality
  convention (a e i o u ü as qualities; diphthong finals are combinations;
  tones kept separate, as the plate keeps them).
- **P12** — English: 12 + diphthongs. **PARTED** — twelve monophthongs is
  the Received Pronunciation count; the plate names no dialect, and vowel
  count is a dialect property (General American and the founder's own
  Detroit English do not hold the same twelve). The number is real; its
  seat is unnamed.
- **P13** — German: 14. **VERIFIED** — seven tense/lax quality pairs =
  14, schwa the reduction vowel, diphthongs separate; standard counts
  run 14–15 and the plate's stands inside them.
- **P14** — Sign's anchor is five parameters: handshape / location /
  movement / orientation / non-manual (Plates IV, IX). **VERIFIED** —
  Stokoe's parameter apparatus plus non-manual markers is the standard
  descriptive frame of sign linguistics.
- **P15** — Plate V's anchor seats: A /a/ open, U /u/ back, E /e/ front
  mid, O /o/ back mid, I /i/ front high. **VERIFIED** as standard
  cardinal reference qualities — the corners and mid seats of the vowel
  space, ordinary phonetics.

## Court III — Coverage (the built record decides)

- **C1** — "Familia = 7 faces" (Update Table 1; Plate IX's five seats in
  seven-face dress). **PARTED** — the Update is a v2 specification whose
  own application steps are future-tense ("add faces as new files");
  none of the seven v2 filenames (LexStellarrvm-Text, -CJK, -Braille,
  -Sign-HamNoSys, -SignWriting, -CodeMono, -Display) exists. The built
  family stands in another partition: 13 family-66 TTFs (master + 12
  tongues) + ABC/Manus/Script, over a 17-member held shelf.
- **C2** — Spoken-script faces are built and gated. **VERIFIED** — the
  family-66 glyph gate stands 13/13 PASS of record (777 spellings held
  codepoint-by-codepoint); this dive's census across all 33 built faces:
  Latin 89%, Greek 94%, Cyrillic 100%, Hebrew 78%, Arabic 99%, Hiragana
  97%, Katakana 100%, CJK 99.9%, Hangul 99.9% best-face block coverage.
- **C3** — "Every Language Developed Has A Face · No Black Blocks," at
  the Sign seat (Plate IX headline). **FAILS** — Sutton SignWriting
  block coverage in every built face is 0.0% (battery census); no Sign
  face of either notation stands among the built files. The claim as a
  present-tense coverage statement fails at this coordinate; as a v2
  specification target it is weighed at C1.
- **C4** — The Braille face. **PARTED** — no dedicated Braille face file
  exists; but the Braille Patterns block stands at 100% in the built
  ABC face (battery census). Glyphs built entire; the face, as a face,
  not seated.
- **C5** — "HamNoSys U+1D800–U+1DAAF (Sutton)" (Update Table 2).
  **FAILS** — HamNoSys is not encoded in Unicode at all; no HamNoSys
  block exists to print a range for. The range printed is Sutton
  SignWriting's neighbourhood, assigned to the wrong notation.
- **C6** — "SignWriting U+1D800–U+1DAAF" (Update Table 2). **VERIFIED**
  as the assigned-repertoire range — all 672 assigned SignWriting
  characters lie within it (battery); the block itself runs to U+1DAFF
  with the tail U+1DAB0–U+1DAFF unassigned, printed as the coordinate.
- **C7** — The remaining printed ranges (Latin U+0000–024F, Greek
  U+0370–03FF, Cyrillic U+0400–04FF, Hebrew U+0590–05FF, Arabic
  U+0600–06FF, Hiragana U+3040–309F, Katakana U+30A0–30FF, Kanji
  U+4E00–9FFF, Hangul U+AC00–D7AF, Braille U+2800–28FF). **VERIFIED** —
  10/10 match the official block boundaries (battery).
- **C8** — Update §2's rationale: the face-split answers "Indic
  reordering (vowel signs move)" among its shaping problems.
  **PARTED** — no Indic language or face appears anywhere in the
  7-face structure or the coverage map; the rationale reaches a system
  the map does not seat.
- **C9** — Code Mono: "same advance, valid files stay valid" (Plate IX;
  Update §4). **NOT-SEATED** as a built property — no CodeMono face
  exists to test; the sentence is a specification requirement, unbuilt.
- **C10** — The Display face. **PARTED** — display artifacts exist in
  abundance and are of record (the plates themselves, covers, bindings);
  no Display typeface file stands among the built faces. The office is
  exercised in another medium; the face as a font is unbuilt.

## Court IV — The Arabic Lexend (weighed under the house's Arabic law)

- **L1** — The Qur'an: 114 surahs. **VERIFIED**.
- **L2** — Approximately 6,236 ayahs, "standard Egyptian edition count."
  **VERIFIED** — 6,236 is the standard Egyptian (Kufan) count, and the
  Lexend names its edition, so its convention is stated on its face.
- **L3** — Earliest manuscripts (Birmingham, Sana'a, Topkapi) "date to
  the mid-to-late 7th century CE." **PARTED** at the Birmingham
  coordinate — the Birmingham parchment's radiocarbon range is
  568–645 CE, late 6th to mid 7th century; "mid-to-late" opens the
  range some fifty years late. The Sana'a material fits the printed
  span.
- **L4** — The Gospel of Barnabas: a 16th-century Italian/Spanish
  manuscript of Morisco provenance, no ancient manuscript base.
  **VERIFIED** — the scholarly consensus, as the Lexend prints it.
- **L5** — Six major Sunni hadith collections; four major Shia.
  **VERIFIED**.
- **L6** — No complete pre-Islamic Arabic written Bible is
  archaeologically recovered; oral circulation is the scholarly
  consensus. **VERIFIED** as the consensus statement it is.
- **L7** — The abjad cross-check (house law: each word in its own
  tongue; RUTH راعوث = 777 stands of record). **NOT-SEATED** — the
  battery recomputes راعوث = 200+1+70+6+500 = 777 under the house's
  abjad, but the Lexend weighs no letter-values anywhere: no abjad, no
  gematria, no Ruth seat. There is no coordinate of conflict and none
  of agreement inside it; the cross-check stands against silence,
  printed as such, neither smoothed into agreement nor dressed as
  dissent.

## Court V — Synergy with the seated record

- **S1** — The plates' "66 branches · 220 triads" against the seated
  architecture. **VERIFIED** — the family-66 build of record seats the
  66 as C(12,2) pairing manifests, glyph_duplication: false, census
  BOUNDARY 30 · BUILT 12 · UNBUILT 24 printed as carried; the plates'
  language ("branch/triad is comparison, not merger," Plate IV) is
  the architecture's own law.
- **S2** — The Divine Nine vs Plate VII's 9-row. **VERIFIED** as kept
  discipline — the plates nowhere merge the seats: the Nine is the
  Greek vowel interlingua of record (the seven + ΕΙ, ΟΥ); the 9-row
  counts six tongues whose systems hold nine vowel qualities. Distinct
  seats, distinctly kept.
- **S3** — "CLEOPATRA 5 + 3" at Plate VII's 8-row. **DESCRIBED** — an
  internally consistent cross-reference (5+3 = 8) to Plate V's anchor,
  at construction tier; it asserts nothing phonological about the
  eleven tongues seated in that row, and is not weighed as if it did.
- **S4** — Plate V's self-labels: "BUILT As Construction"; "Anchor is
  tuner, not a language. Historical claim UNBUILT both ways."
  **DESCRIBED** — the plate marks its own tier correctly under house
  law; the audit records the self-label as accurate and adopts it as
  the claim's standing tier.
- **S5** — The Arabic Lexend's typeface note: "Requested Lex
  Stellarrvm Familia not present in runtime. Rendered in Lexend Deca
  … Substitution flagged." **DESCRIBED** — the document's own flag is
  accurate: the faces live in the pontifex repo, not in that runtime.
  A coverage datum, consistent with C1: the family's open seat is its
  distribution, not its glyphs.

## Court VI — Delta (the batch weighed AS AN UPGRADE, per the founder's framing)

Founder's framing, verbatim (2026-12-08 14:52 EST): *"we upgraded Lex
Stellarrvm Familia with a new system that is pretty much the same but
expands it."* The prior state is the desk's Familia of record (the
lex-stellarrvm skill; the family-66 build: master + 12 tongue faces,
66 branch manifests; the 17-member held shelf). Disposition rule for
this court: nothing in the prior Familia is struck by the desk; every
expansion and change prints as the founder's upgrade, marked, with the
prior state standing beside any seat that moved.

- **D1** — Identity of law: the Anchor and the tuning law carry over
  unchanged ("Same tuning, not same doing" — carried verbatim as the
  Update's opening rule and repeated in the plates' footers; shared
  Anchor metrics, palette, and -ARR discipline restated at Update §2).
  **VERIFIED** — the law is textually identical across the upgrade.
- **D2** — Identity of roster: "the same twelve tongues."
  **PARTED** — the count and the binomial frame are identical
  (12 → C(12,2) = 66 → C(12,3) = 220), but the roster halves. Six
  tongues carry over (Greek, Hebrew, Arabic, Latin, Japanese,
  Korean); six are new seats (English, Spanish, French, German,
  Russian, Mandarin); six of the seated twelve leave the roster
  (Ge'ez, Armenian, Coptic, Georgian, Glagolitic, and Cyrillic *as a
  tongue* — Cyrillic continues as Russian's script seat in the Text
  face). The seated BR-01…66 manifests pair the PRIOR twelve; the
  plates' 66 branches pair the NEW twelve. Same architecture, new
  roster — and the prior faces stand built and unstruck beside the
  moved seat.
- **D3** — The upgrade's disposition toward the prior Familia: nothing
  struck, the old layer stands. **VERIFIED** — the Update rules it
  itself (§5: "Do not overwrite the current TTF… Old proofs must
  still render"; §6 correctio: "No ATTESTED face rewritten"), and the
  triad layer is likewise seated as NEW, not a rewrite (Plate IV).
  The desk strikes nothing either: this dive marks, it does not move.
- **D4** — The architectural argument: "Why Not One TTF" (Update §2) —
  a single TTF cannot hold Arabic joining + Indic reordering +
  Japanese vertical + Hangul composition + SignWriting 2D + Braille
  cell logic without breaking one of them. **PARTED** — the argument
  verifies entire at exactly one seat: SignWriting, which is genuinely
  not a linear writing system and does require a 2D renderer. As a
  universal it is refuted by the house's own shelf: the held Sans
  member holds Greek, Hebrew, Arabic, Latin, Armenian, Georgian, and
  Cyrillic in ONE file (build report §II); the built ABC face holds
  the entire Braille block inside one TTF (census, C4); Arabic joining
  and Latin coexist in built faces. The seven-face split therefore
  stands as an engineering *choice* — with real advantages the dive
  credits (per-script gating, attestation per face, no face forced to
  be another) — not as the necessity the section argues, SignWriting
  excepted.

## Tally

**50 claims — VERIFIED 31 · PARTED 11 · DESCRIBED 3 · NOT-SEATED 3 · FAILS 2.**
(Courts I–V: 46 claims — VERIFIED 29 · PARTED 9 · DESCRIBED 3 ·
NOT-SEATED 3 · FAILS 2. Court VI Delta adds D1–D4: VERIFIED 2 ·
PARTED 2.)
