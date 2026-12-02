# THE GAP-APPLICATION PASS — Worker A

## The Twelve Tables gap register (35 gaps) under the gate taxonomy

Workstream A of the founder-commissioned gate attestation for the 1611 Bible in the Twelve Tongues. Interpretation lock "filled": a gap is FILLED only when a tongue-native value is recomputed, sourced, tiered (ATTESTED / DERIVED / CONSTRUCTED), and supplied with inline reasoning. Otherwise the status is FENCED / DOOR / NOT-SEATED / PARTED / UNRESOLVED, with the exact missing evidence named. Dispositions are marked, never vanished; the register's original wording is preserved verbatim in every record in `gap_records.jsonl` (each record's `audit.auditor_notes` carries the register's seat, kind, and status strings whole).

This pass records and verifies. It edits nothing seated: not the register, not the engine, not the parity batteries, not any table, not the Dial.

---

## I. METHOD

1. **Read the register of record** (`research/twelve-tables/gap_register.json`, 35 entries in order; gap IDs GAP-01…GAP-35 assigned by register order) and treated every factual claim in it as a claim to be recomputed, not a premise.
2. **Recomputed from the living engine** (`pontifex/engine.py`, run from `~/workspace/pontifex`): bank enumerations by `len()` and key-list printout; sample prices through `weigh()` (whose value sits under key `'value'`) and through every manuscript door the register cites — `kana()`, `geez()`, `armenian(late=…)`, `coptic()`, `aramaic()`, `cyrillic()`, `hangul(hist=…)`.
3. **Ran the frozen parity batteries** where a claim is pinned by one: coptic, georgian, korean, armenian, cyrillic, glagolitic, kana, geez, aramaic, numerals. All passed (table in §II).
4. **Cross-checked the witnesses the register cites**: the 777 verified register (`777-verification-verified.csv` — 504 FILLED claims: VERIFIED 404 · PARTED 18 · NOT VERIFIABLE 82, reproduced by count from the CSV) for GAP-03/04/05; the branch-offset register (`branch_offsets.csv` + summary) for every branch entry; the Coptic Phase I audit §VII read verbatim for GAP-17/18/19.
5. **Attempted the fills** the register leaves open or carried (GAP-11, GAP-17, GAP-19, GAP-35, with GAP-21/22 verified by exhaustive scan), worked in full in §III.
6. **Tested branches lawfully**: for each gap, only the branches (BR-01…BR-66, C(12,2) tongue pairs from the handoff matrix) that can bear on it, each MATCH / PARTED / INAPPLICABLE with evidence. Where no cross-tongue witness can bear — most intra-bank gaps — the honest INAPPLICABLE is recorded with its reason; no relation was manufactured.

---

## II. THE VERIFICATION TABLE — every register claim recomputed

Verdicts: **AGREES** = recomputation reproduces the claim at its coordinate. **PARTED** = recomputation parts from the claim at the coordinate printed.

| # | Register claim | Recomputation | Verdict |
|---|---|---|---|
| GAP-01 | ϛ and στ both carry 6; pair priced before singles | `weigh('ϛ','greek')` = 6, breakdown [(ϛ,6)]; `weigh('στ','greek')` = 6, breakdown [(στ,6)]; greek_checks #11: στ == ΣΤ == 6 | AGREES |
| GAP-02 | Greek bank 29 keys; 24 letters + ϛ ϟ ϡ all priced | `len(GREEK)` = 29; key list printed entire (24 letters + ϛ ϟ ϡ + στ digraph key + ς variant key) | AGREES (composition printed in the record: the register's phrasing accounts for 27 letter seats; the remaining 2 keys are στ and ς) |
| GAP-03 | Finals at face value ך 20, ם 40, ן 50, ף 80, ץ 90; seat maximum 400; two TABVLA gadol partings | Finals recomputed at exactly those values; `max(HEBREW.values())` = 400, no key above; TABVLA S007 מאדים 655 claimed / 95 recomputed (Δ +560), S164 אדם קדמון 895 / 245 (Δ +650) reproduced from the verified CSV | AGREES |
| GAP-04 | ة unpriced; Arabic bank 28 letters; six ة partings of exactly ة-as-ه | `len(ARABIC_ABJAD)` = 28; ة not a key; `weigh('ة')` = 0, empty breakdown; six XLVII partings reproduced, each Δ exactly 5 | AGREES |
| GAP-05 | ء unpriced; الأحمر 280 vs 279 | `weigh('الأحمر','arabic_abjad')` = 279 = ا(1)+ل(30)+ح(8)+م(40)+ر(200), hamza carrier silent; TABVLA S143 pair (279 VERIFIED / 280 PARTED, Δ 1) reproduced | AGREES |
| GAP-06 | W absent from Agrippa (25 letters); W silent (NOWAR) | `len(AGRIPPA)` = 25; W not a key; `weigh('NOWAR','agrippa')` = 171 = N(40)+O(50)+A(1)+R(80), W silent. Contrast printed: W = 23 in latin_ordinal | AGREES |
| GAP-07 | VV refused as a numeral, seated as the hybrid in numerals.py/doubles.py, not in the letter banks | numerals_checks: refused set exactly {LL, DD}, hybrid set exactly {VV}; test_numerals_parity.py **23/23 PASS** | AGREES |
| GAP-08 | Kana bank 170 keys, both syllabaries entire incl. ゐゑ ヰヱ ヶ ヵ | `len(KANA)` = 170 (85 + 85 mirror, kana_checks #7); ゐ 45, ゑ 46, ヰ 45, ヱ 46, ヶ 9, ヵ 6 all recomputed; test_kana_parity.py **20/20 PASS** | AGREES |
| GAP-09 | ー unpriced at weigh(); operator read by kana() | `weigh('ラーメン','kana')` = 121, ー absent from breakdown; `kana('ラーメン')` = 122 with (ー,1) in breakdown; edges んー = 48, lone ー = 0 | AGREES |
| GAP-10 | Ge'ez bank 227 keys; the derived rows (12 named bases and their forms, **117 signs**) unseated | `len(GEEZ)` = 227 (182 + 20 + 25, geez_checks #2); all 12 named bases absent from the bank. **The count: live enumeration of the main Ethiopic block (U+1200–U+137F) finds 99 unseated letter-signs (Lo), and 131 unseated assigned characters of all categories (99 Lo + 20 No + 9 Po + 3 Mn). No enumeration run returns 117.** | **PARTED at the count coordinate** (117 vs 99 Lo / 131 all-categories); the fence itself AGREES |
| GAP-11 | Η/Ω no Ge'ez seat; no audit-proposed construction exists; no table cell bites | 'η'/'ω' not keys of GEEZ; full search of the research tree, Ge'ez audits, goal files, plate builders, delegated-answers instrument — the seat is mentioned only where the register carries it, always as unbuilt (see §III.1) | AGREES (as a carried-open statement) |
| GAP-12 | ዐ-cell hole at the ΕΙ column; eighth slot encoded for 25 of 26 bases | ΕΙ column seats 25 (geez_checks #2); the slot glyph chr(ord('ዐ')+7) = ዗ (U+12D7) is a key of neither GEEZ nor HALEHAME (geez_checks #8); ዐ = 70 | AGREES |
| GAP-13 | Օ 10000 / Ֆ 20000 only at armenian(late=True) | Default door: `armenian('Օ')` = 0, `armenian('օր')` = 5000; late door: Օ = 10000, Ֆ = 20000, օր = 15000; ARMENIAN_LATE exact in both cases; classical bank 36 keys unblended; test_armenian_parity.py **29/29 PASS** | AGREES |
| GAP-14 | Overline factor ×10,000 at the armenian() door | `armenian('Ա\u0305')` = 10,000; `armenian('Ջ\u0305')` = 9,000,000; synergy sweep recomputed (armenian_checks #11): ×10,000 → 0 collisions, ×1,000 → exactly 9 | AGREES |
| GAP-15 | Shirakatsi recorded, not seated (R3) | The Armenian Phase I audit carries the notation in its record (12-letter multiplicative system, 7th c.) and R3 resolves it recorded-not-seated; no engine bank seats it | AGREES |
| GAP-16 | Coptic: 27 valued signs + 7 unvalued Demotic letters | `len(COPTIC)` = 27; ϣ Ϧ Ϩ ϩ ϧ ϫ Ϭ ϯ all absent; ϥ (fai) = 90 seated. Branch witness: greek-coptic offsets compute 27 AGREE + exactly 7 FENCED rows | AGREES (enumeration note: eight Demotic glyphs are unseated live; the audit's "seven unvalued" is its own reckoning of the letters beyond fai — the fence is identical; printed in the record, not smoothed) |
| GAP-17 | Synergy fill (×1000) contradicts the frozen battery: ⲁ̿ and ⲁ͵ weigh 1 | `coptic('ⲁ\u033f')` = 1 (double_overline_marks counted, none priced); `coptic('ⲁ\u0375')` = 1 (numeral_sign_marks counted, none priced); candidate law would price both at 1000; test_coptic_parity.py **25/25 PASS**, coptic_checks #4/9 print the refusal as doctrine | AGREES (the contradiction stands exactly as the register prints it — see §III.2) |
| GAP-18 | Stauros at 1000: one witness, unseated | ⳥, ⳦, ⳨ all absent from COPTIC; audit §VII Q2 names the single-witness condition, unmet | AGREES |
| GAP-19 | Q3 Epact / Q4 COPT-TRANS-v1 are questions about future instruments, not this bank | Audit §VII read verbatim: Q3 — "a bank of its own on a future road, or a footnote to this one? His pen."; Q4 — COPT-TRANS-v1 "remains the sweep's constructed layer, untouched by this seat" (see §III.3) | AGREES |
| GAP-20 | Syriac raised point counted, not priced; additive writing covers 500 (ܬܩ = 500) | `aramaic('ܬ\u0307')` = 400 with raised_point_marks = 1, priced 0; `weigh('ܬܩ','aramaic')` = 500; test_aramaic_parity.py **29/29 PASS** | AGREES |
| GAP-21 | Other Aramaic scripts surveyed-not-audited; seat prints Imperial + Syriac only | Exhaustive scan: all keys of all 13 engine banks tested against Palmyrene (U+10860–1087F), Nabataean (U+10880–108AF), Mandaic (U+0840–085F) ranges — **zero hits**; ARAMAIC = 44 keys (Imperial 22 + Syriac 22) | AGREES |
| GAP-22 | Imperial number signs exhibited, unseated | U+10858–U+1085F (8 signs, NUMBER ONE … NUMBER TEN THOUSAND) tested against ARAMAIC and every other bank — **in no bank** | AGREES |
| GAP-23 | Georgian Mtavruli fold filled in code (cedfb67); parity 34/34 | საქართველო = **1022** in Mkhedruli and **1022** in Mtavruli dress (breakdown in the record); Asomtavruli Ⴀ = 0 (unfolded, per D2); georgian_checks **11/11**; test_georgian_parity.py **34/34 PASS** | AGREES |
| GAP-24 | No Georgian multiplier mark priced; no witness carries one | Engine doors inventory contains no georgian() door; no mark is priced anywhere in the Georgian seat | AGREES |
| GAP-25 | Depth caveat prints on the bank's fence | The caveat rides verbatim in the engine's SYSTEMS['georgian'] provenance text ("no primary manuscript was re-read") | AGREES |
| GAP-26 | Doubled 400 (ჳ, უ) both seated; five obsolete letters in the classical bank | `weigh('ჳ')` = `weigh('უ')` = 400; obsolete five priced: ჱ 8, ჲ 60, ჳ 400, ჴ 7000, ჵ 10000; 38 keys, 37 distinct values | AGREES |
| GAP-27 | Higher encircling signs counted, not priced; ҂ priced ×1000 | `cyrillic('А\u20dd')` = 1, higher_marks = 1, priced 0; `cyrillic('҂А')` = 1000; test_cyrillic_parity.py **31/31 PASS** | AGREES |
| GAP-28 | Titlo (U+0483) a mark, never a multiplier | `cyrillic('А\u0483')` = 1, titlo_marks = 1, priced 0 | AGREES |
| GAP-29 | Western pair refused whole | Ч = 90 only in the canonical bank (western 60 nowhere); Ҁ absent entirely | AGREES |
| GAP-30 | Cyrillic bank 33 keys; modern letters Б Ж Ш Щ Ъ Ы Ь Э Ю Я Й unvalued | `len(CYRILLIC)` = 33 (27 canonical seats + variant forms at 400/800/900); each of the 11 named letters absent, weighs 0 | AGREES |
| GAP-31 | Glagolitic thousands seated, flagged (Ⱍ 1000 – Ⱔ 9000) | Ⱍ 1000, Ⱎ 2000, Ⱏ 3000, Ⱑ 4000, Ⱓ 5000, Ⱔ 9000 all recomputed; the questioned-range warning rides the bank's provenance verbatim; test_glagolitic_parity.py **32/32 PASS** | AGREES, with one compression printed: the range is **not continuous** — 6000/7000/8000 have no single letters (composite spellings refused), which the register's "1000 – 9000" phrasing does not state |
| GAP-32 | Glagolitic bank 34 keys; Ⱊ Ⱐ Ⱒ carry no value | `len(GLAGOLITIC)` = 34; all three holes absent | AGREES |
| GAP-33 | Doubled 10: Ⰹ and Ⰺ both seated | Ⰹ = Ⰺ = 10 recomputed; 34 keys, 33 distinct values — the single collision at 10 | AGREES |
| GAP-34 | Hangul modern grid 67 seats (19 + 21 + 27), all priced; 1446 opt-in at hist door | Strata enumerated live: 19 / 21 / 27 = 67; annex 17 / 11 / 17 = 45, hist-only; `hangul('한')` = 24; test_korean_parity.py **18/18 PASS** (frozen exhibits 한글 52, 한국 40, 아이 22) | AGREES |
| GAP-35 | ㆍ absent from the modern grid; obsolete jamo live "if anywhere, behind the hist door"; no construction prices them at the raw bank | Raw bank: U+119E in no modern stratum. Modern door: `hangul('ㆍ')` value 0, **unseated = 1**. Hist door: `hangul('ㆍ', hist=True)` = **1** (1446 vowel seat 1); ㆁ = 3, ㅿ = 17, ㆆ = 13 (see §III.4) | AGREES and SHARPENED: the hedge resolves — they live behind the hist door, at printed seats |

**Parity batteries run this pass (all PASS, none failed):** coptic 25/25 · georgian 34/34 · korean 18/18 · armenian 29/29 · cyrillic 31/31 · glagolitic 32/32 · kana 20/20 · geez 27/27 · aramaic 29/29 · numerals 23/23. Engine self-check batteries cited: greek_checks, kana_checks, geez_checks (#2, #8), armenian_checks (#7–#12), georgian_checks (11/11).

**Net: 34 of 35 register entries AGREE at every recomputed coordinate. One number parts (GAP-10's "117 signs"), and one phrasing compresses a broken range (GAP-31). Both are printed at their coordinates above and in their records; nothing was smoothed.**

---

## III. THE FOUR ATTEMPTED FILLS, WORKED IN FULL

### III.1 GAP-11 — Ge'ez: Η/Ω have no Ge'ez seat → **UNRESOLVED**

*Attempt.* Search the house instruments for any audit-proposed construction pricing Greek letters in the Ethiopic grid: the pontifex research tree entire, THE-GEEZ-TABLES Phases I and II–III, the goal files, the complete-plates builders, the delegated-answers instrument. Also test the need: does any Twelve Tables cell price a Greek letter through the Ge'ez bank?

*Observation.* Every occurrence of the Η/Ω seat in the record is the register's own carrying of it — in `gap_register.json`, in the build script that generated the register, in the Ge'ez plate builder, and in the delegated-answers instrument — and every occurrence states the same thing: no audit-proposed construction exists. The delegated-answers instrument goes further and tags the commissioning of such a construction **UNCHARTED** (extending the founder's mints is the founder's act). Engine check concurs: 'η' and 'ω' are not keys of GEEZ. On the need test, the register's claim stands on the record: no cell prices a Greek letter through the Ge'ez bank, so the opening blocks nothing.

*Result.* There is nothing to fill with. A value invented at this desk would be an uncalibrated construction inside a calibrated mint — precisely what the falsifiability rule unseats. **Disposition: UNRESOLVED**, tier null (no value proposed).

*Killing coordinate (exact).* An audit-proposed construction pricing Greek letters in the Ethiopic grid, with a source to calibrate it. It would live in a Ge'ez audit instrument or on the instrument's pen list. A single produced construction kills this disposition; until one exists, the seat cannot be filled and must not be invented.

### III.2 GAP-17 — Coptic Q1: the thousands devices (U+033F / U+0375) → **PARTED**

*Attempt.* The register reports a synergy fill: price both devices at ×1000 — the Cyrillic door prices its sourced thousands sign ҂ at ×1000, and the devices here are sourced at ×1000 by Unicode §7.3 as the Coptic audit's W1 reports it (ⲁ̿ and ⲁ͵ each write 1,000). Price the test strings both ways and test the fill against the frozen parity battery.

*Observation.* Both ways, recomputed this pass:

| String | At the frozen battery's law | At the candidate law (×1000) |
|---|---|---|
| ⲁ + U+033F (ⲁ̿) | `coptic()` = **1**, double_overline_marks = 1, priced 0 | 1000 |
| ⲁ + U+0375 (ⲁ͵) | `coptic()` = **1**, numeral_sign_marks = 1, priced 0 | 1000 |

Delta 999 per string, at exactly two coordinates (U+033F, U+0375). The battery is not ambiguous about which side it pins: test_coptic_parity.py passes **25/25** this pass, and its coptic_checks checks 4/9 print the refusal as the seat's doctrine — "coptic() counts the marks and prices NONE — ⲁ̿ and ⲁ͵ weigh 1"; the devices are "devices of notation, not letter values". The branch the synergy argument leans on also parts under test: BR-58 (Coptic–Cyrillic) — the Cyrillic door does price ҂ (`cyrillic('҂А')` = 1000, recomputed), the Coptic door prices none; a branch that parts cannot carry a fill across.

*Result.* The candidate was computed, tested, and **parts** from the frozen witness. **Disposition: PARTED** — chosen over UNRESOLVED with this rationale: UNRESOLVED would report that no candidate was ever computed, which is false; a concrete fill exists, was priced both ways, and stands parted from the seat's frozen battery at two named coordinates. A fill that contradicts the frozen battery cannot be seated by this pass (the pass verifies; it does not amend).

*Killing coordinate (exact).* The frozen battery: `test_coptic_parity.py` / coptic_checks checks 4/9. What would resolve it: **the founder's pen amending the battery and the door** (as his pen fixed the Armenian overline factor at R2 — the precedent is a ruling, not a desk fill), **or a second primary witness outweighing the battery's doctrine**. Neither exists in the record. The tables price bare Coptic letters only, so no cell is blocked by the parting.

### III.3 GAP-19 — Coptic Q3 (Epact Numbers) / Q4 (COPT-TRANS-v1) → **DOOR**

*Attempt.* Test the register's reading — "both are questions about FUTURE instruments (a bank of its own; a transliteration layer), not gaps in this bank" — against the audit itself, §VII, read verbatim this pass.

*Observation.* The audit's own words: Q3 — "The Epact Numbers. A digit system descended from these letters: **a bank of its own on a future road, or a footnote to this one? His pen.**" Q4 — "The sweep's transliteration layer. **COPT-TRANS-v1 and its open forks** (the H→ϩ decision against the phonetic alternatives; the V readings) **remain the sweep's constructed layer, untouched by this seat** — the seat weighs Coptic text as written and rules no transliteration. His pen, as before." Neither question names a missing value in this bank, and the bank is entire at its 27 seats (verified at GAP-16). The tables' Coptic door is this build's stated scheme, not COPT-TRANS-v1.

*Result.* The register's reading is **justified on the audit's text**. **Disposition: DOOR** — the house disposition for a seat that opens onto a future instrument. There is nothing here to fill (no value is missing), nothing to fence (no boundary is asserted), and nothing unresolved within this bank (both questions are addressed to instruments that do not yet exist). Tier null: no value is proposed for either question. The killing coordinate, if either door is ever to be walked through, is a separate commission: a Phase I audit for an Epact bank, or the seating of COPT-TRANS-v1 as an instrument — each a founder's-pen question, as the audit leaves them.

### III.4 GAP-35 — Korean: ㆍ (U+119E) and the obsolete jamo → **DOOR**

*Attempt.* Inspect the hangul bank and the hist door: does `hangul(hist=True)` price ㆍ or any obsolete jamo? Recompute examples.

*Observation.* Recomputed sign by sign this pass:

| Sign | Raw bank / modern door | Hist door `hangul(hist=True)` |
|---|---|---|
| ㆍ arae-a (conjoining U+119E) | not a key of HANGUL or the modern vowel stratum; `hangul('ㆍ')` = 0 with **unseated = 1** | **1** — U+119E sits in HANGUL_1446_VOWEL at vowel seat 1; `hangul('ㆍ', hist=True)` = 1, breakdown [(ㆍ,1)] |
| ㆁ (U+3181) | modern door: unseated | **3** |
| ㅿ (U+317F) | modern door: unseated | **17** |
| ㆆ (U+3186) | modern door: unseated | **13** |

The modern door does not silently zero these signs: it counts them as `unseated`, so their refusal is auditable, exactly as the mint's founding law (the modern grid, on purpose) requires.

*Result.* The register carried this open with a hedge — the obsolete jamo "live, if anywhere, behind the hist door", and "no audit-proposed construction prices the obsolete jamo at the raw bank". Recomputation confirms the second clause exactly (raw bank: none) and **resolves the hedge**: they live behind the hist door, at the seats printed above. **Disposition: DOOR** — priced only behind the hist door, the same shape as the Armenian late annex (GAP-13) and the 1446 grid itself (GAP-34). Not FILLED (the raw bank and the tables' door seat none of them; no table cell needs them — the door composes modern syllables), and not UNRESOLVED (the carried question — is there a priced seat anywhere? — now has a recomputed answer). Tier CONSTRUCTED: the annex seats are the mint's stated construction on the 1446 grid.

*Killing coordinate for any stronger disposition.* A founder's ruling moving the annex seats into the modern bank — which would contradict the mint's founding law and the frozen Korean battery (18/18, modern-grid exhibits) — or an audit seating the obsolete jamo at the raw bank. Neither exists; the DOOR stands.

*(The GAP-21/22 verification ordered alongside the fills is worked at those records: an exhaustive script-range scan of all 13 engine banks returns zero Palmyrene/Nabataean/Mandaic keys, and all eight Imperial number signs U+10858–U+1085F stand in no bank — exhibited, unseated, exactly as the register records.)*

---

## IV. TALLIES

**FILLED — 9** (by tier: **ATTESTED 7** — GAP-01, GAP-02, GAP-14, GAP-23, GAP-26, GAP-31, GAP-33 · **CONSTRUCTED 2** — GAP-07, GAP-08 · DERIVED 0)

- GAP-01 Greek stigma (ϛ and στ both 6, recomputed) · GAP-02 Greek completeness (29 keys enumerated) · GAP-07 VV hybrid (seated in numerals.py, parity-verified; tier recorded CONSTRUCTED with the instrument's own FOUNDER tier named in the record) · GAP-08 kana bank entire (170 keys enumerated; seam questions ruled not load-bearing for the tables' door) · GAP-14 Armenian overline factor ×10,000 (recomputed with its synergy sweep) · GAP-23 Georgian Mtavruli fold (1022 in both dresses) · GAP-26 Georgian doubled 400 + obsolete five (enumerated, sample-priced) · GAP-31 Glagolitic thousands (seated as sourced, doubt flag carried in the fill) · GAP-33 Glagolitic doubled 10 (both holders at 10).

**FENCED — 12**: GAP-03 (gadol seats, fenced by the synergy ruling) · GAP-06 (W in Agrippa, the tradition's boundary) · GAP-10 (Ge'ez derived rows, the mint's fence) · GAP-12 (ዐ ΕΙ-cell hole, the mint's printed hole) · GAP-15 (Shirakatsi, the founder's R3) · GAP-16 (Coptic Demotic letters, the tradition's boundary) · GAP-21 (other Aramaic scripts, outside the audit's scope) · GAP-25 (Georgian depth caveat) · GAP-28 (titlo, a mark never a multiplier) · GAP-29 (Cyrillic western pair, refused whole) · GAP-30 (Cyrillic non-numeral letters, the numeral alphabet's own shape) · GAP-32 (Glagolitic sequence holes).

**DOOR — 5**: GAP-09 (ー, priced only at the kana() operator door) · GAP-13 (Օ/Ֆ, priced only at armenian(late=True)) · GAP-19 (Epact bank / COPT-TRANS-v1, future instruments) · GAP-34 (the 1446 grid, opt-in at hangul(hist=True)) · GAP-35 (ㆍ and the obsolete jamo, priced only behind the hist door).

**NOT-SEATED — 7**: GAP-04 (ة) · GAP-05 (ء) · GAP-18 (Satzinger's stauros) · GAP-20 (Syriac raised point's price) · GAP-22 (Imperial number signs) · GAP-24 (Georgian multiplier mark) · GAP-27 (Cyrillic higher signs' price).

**PARTED — 1**: GAP-17 (the Coptic thousands candidate parts from the frozen battery at U+033F and U+0375).

**UNRESOLVED — 1**: GAP-11 (Ge'ez Η/Ω — no construction exists anywhere in the record).

Total: 9 + 12 + 5 + 7 + 1 + 1 = **35**. Every gap in the register received a disposition; none was invented, deleted, merged, or padded.

On the law-rulings (GAP-01, 03, 07, 08, 13, 14, 20, 27, 28, 34): each was dispositioned individually in its record, never in bulk — FILLED where the ruling supplies a recomputed native value or a verified seat (01, 07, 08, 14), DOOR where the ruling prices only behind an explicit door (13, 34), FENCED where the ruling forbids the desk to fill (03, 28), NOT-SEATED where the ruling's answer is that no price seat exists (20, 27). The rationale in each record defends its own choice.

---

## V. FAILURES AND SUBSTITUTIONS, AT THEIR COORDINATES

Nothing in this pass failed silently; the complete list of non-agreements and judgment calls:

1. **GAP-10 — a register count overturned.** The register's "117 signs" for the unseated Ge'ez derived rows does not reproduce under any enumeration run: 99 unseated letter-signs (Lo) in the main Ethiopic block; 131 unseated assigned characters of all categories. Printed PARTED in §II and in the record. The fence the count describes is unaffected (all 12 named bases verified absent; bank verified at 227).
2. **GAP-31 — a register phrasing compressed.** "Ⱍ 1000 – Ⱔ 9000" names the endpoints of a broken range: 6000, 7000, 8000 have no single letters (composite spellings refused by the seat). Printed in §II and in the record; the seats themselves all recompute.
3. **GAP-16 — an enumeration note.** The register names six Demotic glyphs "and kin"; live enumeration shows eight unseated Demotic glyphs (ϣ Ϧ Ϩ ϩ ϧ ϫ Ϭ ϯ), the audit's "seven unvalued" being its own reckoning beyond fai (ϥ = 90, seated). The fence is identical under either count; the discrepancy is printed in the record.
4. **GAP-02 — a composition note.** "24 letters + ϛ ϟ ϡ" accounts for 27 of the 29 keys; the remaining two are the στ digraph key and the ς variant key. Printed in the record so the headline count is auditable.
5. **GAP-07 — a tier substitution, declared.** The gate schema allows ATTESTED / DERIVED / CONSTRUCTED; the VV instrument's own tier word is FOUNDER, which the schema has no slot for. CONSTRUCTED was recorded as the nearest lawful tier, with the founder-ruling provenance stated in the record's reasoning rather than smoothed into ATTESTED.
6. **GAP-17 — a status choice, defended.** PARTED chosen over UNRESOLVED, rationale printed in §III.2: a candidate exists, was priced both ways, and parts from the frozen battery; UNRESOLVED would have misreported the state of the work.
7. **No parity battery failed.** All ten batteries run passed in full (counts in §II). No bank count other than GAP-10's sign-count differed from the register: Greek 29, kana 170, Ge'ez 227, Cyrillic 33, Glagolitic 34, hangul 67 (19/21/27), Arabic 28, Agrippa 25 — all reproduced exactly. No engine behaviour differed from the register's description: finals at face value, ة/ء unpriced, W silent, the Georgian case fold and its limits, the Armenian late annex door, the Cyrillic ҂ ×1000 priced and higher signs counted-not-priced, the Ge'ez ዐ hybrid hole, the Glagolitic thousands seated-flagged and the doubled 10 — each recomputed at its coordinate in §II.

---

## VI. DELIVERABLES

- `gap_records.jsonl` (this directory) — 35 records, one per gap, in register order, following the handoff's `gap_record_schema`; nulls used wherever a field has no lawful content, with the reason in the record's reasoning/auditor_notes.
- This report — method, verification table, the four attempted fills in full, tallies, and every failure or substitution at its coordinate.
