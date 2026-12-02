# WORKER B — THE BRANCH ATTESTATION

Independent recomputation of the 66 branches against the full 777 lists, for the founder-commissioned gate attestation of the 1611 Bible in the Twelve Tongues. Work state only. Machine record: `branch_attestation.json` beside this report. Nothing seated was amended — not the corpus, not the simulation results, not the engine, not the Dial.

## Method, stated on its face

**Freeze and hash.** The frozen corpus snapshot `corpus_source_scan_results.json` hashes to SHA-256 `33ce812432ecb64a467042d7f9bc869f2ad5248a0f701fa2e16308a55b108d1b` — **verified**, byte-identical to the commissioned value, and identical to its source `66-seam-scan/scan_results.json` (152 entries; 137 entire consumed, 15 parted excluded by the scan's own fence). Engine `pontifex/engine.py` SHA-256: `1df171b6754f5b0d1623de22806ce38a47f441df014ee4694907a850032f930c`. Verified register `777-verification-verified.csv` SHA-256: `da59dcfb6c6510e21ccaf24cf49199903a23733fda31d7ec7bf96b39713982b7` (504 claims: VERIFIED 404 · PARTED 18 · NOT VERIFIABLE 82, plus 86 blank section rows).

**Recomputation road.** For each branch BR-01…BR-66 — the C(12,2)=66 unordered pairs over [Greek, Hebrew, Arabic, Latin, Japanese, Ge'ez, Armenian, Coptic, Georgian, Cyrillic, Glagolitic, Korean], pairing order checked against both the handoff branch_matrix and the simulation (no mismatches) — the canonical entry for every (tongue, concept) was re-selected from the frozen corpus's *entire* entries by the simulation's own stated rule (a priced bank beats a reader seat; for Latin the ordinal beats Agrippa; otherwise the first entry in corpus order), and every canonical word was **re-priced from the corpus's word, never from the simulation's printed prices**:

- Priced banks through the pontifex engine by the simulation's own restrike road — the Euler–Helix annex `strike()` (engine `weigh()`, with the kana door for Japanese, the hangul door for Korean, the geez door for Ge'ez where the corpus seats a door). As an independence check, raw engine `weigh()` was cross-run for every non-door bank and agreed with `strike()` in every case.
- Reader seats — Latin `roman_numerals (reader)`, Japanese `numeral reader`, Ge'ez `ethiopic numerals`, Korean `numeral reading` — are not engine systems; they were verified by **independent native numeral readings written for this pass** (a Roman-numeral parser, a kanji-numeral parser, a hangul-numeral parser, an Ethiopic-numeral parser), not by trusting the corpus's printed 777.
- Scope: every concept the corpus seats entire in *both* tongues of the pair (the simulation's own per-branch shared sets — the seven commission concepts {777, CIRCLE, EULER, HELIX, OZ, SHADOW, WAVE} plus, on three branches, the further concepts both tongues happen to seat: SPIRAL on BR-03; BROTHERHOOD, HARMONY, HUMANITY, TRIBE, UNITY, WAR on BR-13; KANA, SHION, YUZU on BR-31).

**Engine vs frozen corpus.** Every canonical re-pricing reproduced the frozen corpus's own printed value with no silent letters: **zero disagreements** between engine and corpus at every coordinate relied on. No disagreement had to be printed unresolved, because none occurred.

## Verdict criterion, stated on its face

- **AGREES** — every concept seated entire in both tongues prices equal under recomputation, and no not-seated coordinate stands on the branch.
- **PARTS** — at least one shared concept prices unequal under recomputation; each parting is printed with concept, both words, both recomputed prices, and Δ.
- **NOT-SEATED** — no parting, but at least one of the seven commission concepts carries no entire seated entry in one tongue of the pair; each such coordinate is named, with any scan-fence excluded parted entry printed at the coordinate.

A branch's verdict is by the worst standing on its face; all coordinates — agreements, partings, not-seated, and the full-corpus one-side-only concept list — are printed in the JSON regardless of verdict. No verdict blobs.

## Tallies

| Standing | Count |
|---|---|
| Branches attested | 66 |
| AGREES | 0 |
| PARTS | 66 |
| NOT-SEATED (as worst standing) | 0 |
| Branches bearing ≥1 not-seated coordinate | 65 (all but BR-01) |
| Pairwise agreements (recomputed) | 77 |
| Pairwise partings (recomputed) | 246 |
| Not-seated coordinates (seven-concept set) | 187 |
| Overturns of the simulation | **0** |

The simulation's own totals are identical: 77 pairwise agreements, 246 pairwise partings, tally PARTS 66. **The recomputation confirms the simulation branch by branch and in aggregate — every branch CONFIRMS, with every printed parting price reproduced exactly.** There are no overturns to print; both standings coincide at every coordinate.

## The spine

**The 777 bridge stands entire.** All twelve tongues' seated 777 words recompute to 777:

| Tongue | Word | Road | Recomputed |
|---|---|---|---|
| Greek | ψοζ | greek (Milesian) | 777 |
| Hebrew | תשעז | hebrew | 777 |
| Arabic | ذعز | arabic_abjad | 777 |
| Latin | DCCLXXVII | roman numeral reading (DCC+LXX+VII) | 777 |
| Japanese | 七百七十七 | kanji numeral reading (7×100+7×10+7) | 777 |
| Ge'ez | ፯፻፸፯ | ethiopic numeral reading (7×100+70+7) | 777 |
| Armenian | ՉՀԷ | armenian | 777 |
| Coptic | ⲯⲟⲍ | coptic | 777 |
| Georgian | ღოზ | georgian | 777 |
| Cyrillic | ѰОЗ | cyrillic | 777 |
| Glagolitic | ⰙⰐⰆ | glagolitic | 777 |
| Korean | 칠백칠십칠 | hangul numeral reading (7×100+7×10+7) | 777 |

No tongue's 777 word fails to recompute to 777; there is no headline coordinate on the spine. Consequently the concept 777 agrees on all 66 branches. The only other concept agreeing wherever it is shared is OZ (77 in Greek οζ, Hebrew עז, Arabic عز, Coptic ⲟⲍ — all six pairs among those four tongues agree). Three further agreements stand outside the seven: EULER at 215 on BR-07 (Greek Ὄιλερ / Coptic ⲟⲓⲗⲉⲣ), HELIX at 101 on BR-23 (Arabic حلزون / Japanese らせん), and on BR-31 the minted bridges KANA 27 (KANA / かな), SHION 65 (SHION / しおん), YUZU 93 (YUZU / ゆず).

## The parting coordinates that matter

Every non-spine, non-OZ shared concept parts on every branch that shares it — price transport closes only on the spine (and OZ), exactly as the map described. The largest recomputed Δs are all Armenian HELIX (պարույր = 18,701) against the small-bank tongues:

- Δ 18,678 — BR-56 (Armenian–Korean), HELIX: պարույր 18,701 vs 나선 23
- Δ 18,643 — BR-33 (Latin–Armenian), HELIX: HELIX 58 vs պարույր 18,701
- Δ 18,600 — BR-40 (Japanese–Armenian) and BR-25 (Arabic–Armenian), HELIX
- Δ 18,596 — BR-06 (Greek–Armenian), HELIX: ἕλιξ 105 vs պարույր 18,701
- Δ 13,949 — BR-33, SHADOW: VMBRA 56 vs ստվեր 14,005

The smallest partings: Δ 1 — BR-21 (Hebrew–Korean), WAVE: גל 33 vs 파도 32; Δ 2 — BR-45 (Japanese–Korean), EULER: オイラー 47 vs 오일러 49, and BR-31, SHADOW: VMBRA 56 vs かげ 58; Δ 4 — BR-02 (Greek–Arabic), HELIX: ἕλιξ 105 vs حلزون 101.

**TABVLA cross-reference.** No branch parting traces to any of the register's 18 PARTED claims: every parting's `tabvla_coordinate_or_null` is null, checked by matching weighed word and bank against all 18 claims (VI/27, the XXXIII hebrew_fallback claims, the XLVII arabic_abjad ة/أ-convention claims, LXIII/31 bis). Those claims' words do not appear among the branches' canonical words. The nearest kin coordinate is a scan-fence exclusion, not a register claim: Arabic EULER أويلر (CONSTRUCTED, silent أ) is fence-excluded, so EULER stands NOT-SEATED for Arabic on its five affected branches rather than parting.

**Not-seated geography.** OZ is seated only in Greek, Hebrew, Arabic, Coptic; EULER is not seated entire in Arabic (fence-excluded أويلر, silent أ), Cyrillic (fence-excluded ЭЙЛЕР, silent Э, Й), or Glagolitic (no entry at all); HELIX is not seated in Coptic or Glagolitic, and Cyrillic's СПИРАЛЬ is fence-excluded (silent Ь); SHADOW is not seated in Cyrillic (fence-excluded ТЕНЬ, silent Ь) or Glagolitic (fence-excluded ⱄⱑⱀⱐ, silent Ⱐ). Cyrillic and Glagolitic share only {777, CIRCLE, WAVE} with every other tongue. BR-01 (Greek–Hebrew) is the only branch with no not-seated coordinate. Fence-excluded alternates that do *not* unseat a concept (Arabic CIRCLE دائرة and WAVE موجة beside the entire محيط and موج; Coptic CIRCLE ⲕⲱϯ beside ⲕⲱⲧⲉ; the Latin agrippa SHADOW/WAVE beside the entire ordinal seats) are printed in the JSON header's fence register.

## Carrier verification (recomputed from the frozen data)

- **ABC — NONE, confirmed.** Of the twelve keyed 777 terms, only Latin's DCCLXXVII is Latin-scripted and so readable by the A–G field at all; it parts (see residue). The other eleven are NOT-CARRIED (not Latin-scripted). **No keyed term reduces to the A–G letter-value field entire** — carried count 0, constant none, matching the simulation's ABC samples 0 / constant null.
- **Braille — constant −569, confirmed.** DCCLXXVII transliterated to the seated braille patterns (⠙⠉⠉⠇⠭⠭⠧⠊⠊) prices **208** through the engine's braille bank, cross-checked against the BRAILLE table sum (208). Offset against the native 777: 208 − 777 = **−569**, constant across all **11 samples** — the eleven Latin branches (BR-03, BR-13, BR-22, BR-31…BR-38), the same word at every sample.
- **Sign — NOT-SEATED at non-Latin rows, confirmed, not upgraded.** No corpus entry carries a sign or ASL seat; no attested sign sequence is seated in the frozen corpus for any non-Latin tongue. The `asl_mirror.json` seat covers the Latin manual alphabet only. Attestation is unchanged; the Manus font seat's existence does not seat a sequence.

## Reverse-method residue (R0–R4), recomputed at the level the frozen data supports

The simulation's stable residue after reverse passes R0–R4 is Latin's 11 branches, and the recomputed Latin-branch set is **identical**: BR-03, BR-13, BR-22, BR-31, BR-32, BR-33, BR-34, BR-35, BR-36, BR-37, BR-38. The parting coordinate verifies letter by letter: DCCLXXVII in the Latin ordinal bank prices D=4, C=3, C=3, L=12, X=24, X=24, V=22, I=9, I=9 — sum **110**, not 777 (its native seat is the roman numeral reader, where it reads 777). Against the ABC (A–G) field, the letters the field cannot carry are **L, X, V, I** — DCCLXXVII parts at exactly L, X, V, I, as the map stated. The far-side seam check is the simulation's own computation over the frozen corpus (identical 66, parting 0); its inputs are the corpus entries verified above — standing: DESCRIBED, inputs verified.

## BR-64 (Cyrillic–Glagolitic) — the nearest branch

Under recomputation BR-64 stands **PARTS**, and its face is the smallest in the matrix: shared concepts {777, CIRCLE, WAVE}; agreement on 777 (ѰОЗ / ⰙⰐⰆ, both 777); partings only on price at CIRCLE (КРУГ 523 vs ⰽⱁⰾⱁ 250, Δ 273) and WAVE (ВОЛНА 153 vs ⰲⰾⱏⱀⰰ 3,124, Δ 2,971); not-seated coordinates at EULER, HELIX, OZ, SHADOW for both tongues (Cyrillic's EULER/HELIX/SHADOW fence-excluded parted entries printed at their coordinates in the JSON). Its "nearest" standing — rank transport closing **60/60 with 0 exits** in the simulation's rank block — is **DESCRIBED**: the rank-transport computation is the simulation's own triangle computation and the frozen corpus carries no independent rank register to re-derive it from; what this pass verifies is its inputs — every pairwise price feeding it recomputes exactly as printed. No re-derivation is faked.

## Failures, substitutions, departures

- **Failures: none.** Every canonical entry re-struck cleanly; no engine errors; no silent letters on any entire entry relied on.
- **Substitutions: none.** No word, bank, or door was substituted for a corpus seat anywhere in this pass.
- **Departures from the simulation's road: one, named.** The four reader seats (Latin, Japanese, Ge'ez, Korean 777 words) were verified by numeral parsers written for this pass rather than by the simulation's verify-by-reading rule (word must be the seated spelling and its read value 777). The departure is stricter, not looser: each word's value was computed from its letters/signs, and all four read exactly 777.
- **Overturns of the simulation: none.** All 66 branches CONFIRM; aggregate totals coincide exactly (77 agreements, 246 partings, PARTS 66).
