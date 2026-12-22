# BATTERY SPEC — FROZEN COURTS RECOVERED

**Native-arms composition battery: exact criteria, Ojibwe/Mohawk arm
seats, the Aymara strike of record, and how to run the battery on a
new phrase corpus — criteria unchanged**

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Recovered at the desk 2026-12-21, from the folders of record below.

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 (Free to Learn, Visible Credit, Billions Clause;
source-available, not open-source) binds this work.

**Standing warning, printed first:** this file recovers the frozen
criteria; it does not move them. No threshold, segment count, gram
length, reference pool, or conjunction term below may be adjusted
for Ojibwe, for Mohawk, or for any new corpus. A corpus that cannot
be courted under these criteria prints NOT-SEATED with reasoning,
proof, and lift — it does not get friendlier courts.

---

## I. THE FROZEN CRITERIA, VERBATIM

### I.1 The original freeze (Aymara audit battery, 2026-12-14)

Source of record:
`~/workspace/pontifex/research/south-america-traditions-audit/aymara/aymara_abc_battery.py`,
header, verbatim:

> Courts: TVD vs pooled-other (floor 0.10), key (modal>=20%,
> segment agreement>=2/3, tonal>=50%, TVD>=0.05), phrase (8-note
> gram >=3x), controls seed 777. BUILT iff NOT-freq+KEY+phrase
> in one unit; catch fires Deep Dive unasked.

The same courts in prose, `.../aymara/ABC-ANALYSIS.md` §I, verbatim:

> Machinery in house form: TVD floor 0.10 against pooled-other
> frequency, key test (modal ≥20%, segment agreement ≥2/3, tonal
> concentration ≥50%, TVD ≥0.05), musical phrase (8-note gram ≥3×),
> controls seed 777. BUILT iff NOT-frequency + KEY + phrase in one
> unit.

### I.2 The native-arm re-strike freeze (Aymara, 2026-12-16)

Source: `~/workspace/pontifex/research/aymara-native-arm/battery_native.py`,
header, verbatim:

> MECHANISM: identical courts to aymara_abc_battery.py (TVD vs
> pooled-other floor 0.10; key modal >=20%, segment agreement
> >=2/3, tonal >=50%, TVD >=0.05; phrase 8-note gram >=3x; BUILT
> iff NOT-frequency+KEY+phrase in one unit), applied to the native
> arm's pitch-class stream A-G.
> DOCTRINE: criteria frozen before the run (COURT.md NA-10); a
> BUILT here fires Deep Dive, never self-promotion; UNBUILT here
> parts instrument from composition, never vanishes either.

### I.3 The North America freeze (Ojibwe/Mohawk leg, 2026-12-16)

Source:
`~/workspace/pontifex/research/native-arms-north-america/battery_native.py`,
header, verbatim:

> MECHANISM: identical courts to the Aymara native battery and the
> leg audits -- NOT-frequency TVD>=0.10 vs pooled-other; KEY modal
> >=20%, segment agreement >=2/3 (4 segments), tonal concentration
> >=50%, TVD>=0.05; phrase 8-note gram >=3x; BUILT iff conjunction
> in one unit -- applied to each native arm's pitch-class stream.
> Criteria frozen before the run; no threshold moves for any tongue.
> DOCTRINE: instrument BUILT is not composition BUILT. A BUILT here
> fires Deep Dive, never self-promotion; UNBUILT parts instrument
> from composition, neither vanishes. Ojibwe/Mohawk composition
> court NOT-SEATED (word seats only): reasoning/proof/lift printed
> in the JSON seat, gate with proof or it prints CLAIM.

### I.4 The circuit freeze (integration, 2026-12-16)

Source:
`~/workspace/pontifex/research/native-arms-circuit/THE-NATIVE-ARMS-CIRCUIT-MAGVS.md`
§I, verbatim in the operative clause:

> composition stands only where the frozen conjunction (NOT-
> frequency TVD ≥ 0.10, KEY, 8-gram phrase ≥ 3, in one unit) fires —
> and where it fires scoped, the catch law holds it for Deep Dive
> before any claim stands.

And §III, on the two seats this corpus lifts:

> North America UNBUILT 9 with Ojibwe/Mohawk NOT-SEATED (word seats
> only — a battery on word lists would manufacture a verdict)

### I.5 Citation discrepancy, marked not vanished

The Aymara native battery header and MAGVS §IV cite the freeze as
"COURT.md NA-10". In `~/workspace/pontifex/research/aymara-native-arm/COURT.md`
§VII as seated, **NA-09** is the battery claim ("Battery verdicts
reported, not pre-promoted. TVD, key, phrase, NOT-frequency courts
run as seated in ABC-ANALYSIS, with any criterion adaptation …
frozen in writing **before** the run, not fitted after") and
**NA-10** is corpus discipline. The thresholds themselves are
identical in every seat; only the claim number cited for them
parts. This spec prints the parting and changes neither number
nor threshold. NA-09's falsifier stands as law for any new run,
verbatim: *"a BUILT claim under criteria chosen post-hoc, or a
conjunction promoted without Deep Dive."*

### I.6 Cross-leg identity check

The identical threshold line was recovered in every leg battery —
Asia, Europe, Oceania, South America, North America, Arabic
Scriptures (Africa's `run_battery.py` seats the same courts in its
JSON of record):

```python
key = share >= 0.20 and agree >= 2 / 3 and tonal >= 0.50 and d >= 0.05
phrase, not_freq = top[1] >= 3, d >= 0.10
```

No leg moved a threshold. That identity is the freeze's proof.

---

## II. THE THREE COURTS, EXACTLY AS COMPUTED

The battery courts a **pitch-class stream**: one letter A–G per
seated chair, in text order. Register, accidental, and duration are
sounded by the arm but **not** read by the battery; the stream is
`arm.pitch_class(chair)` — the first alphabetic character of the
chair's ABC token, uppercased (`native_arm_core.py: pitch_class`).
Foreign glyphs are counted and reported, never sounded, and never
enter the stream. Word and phrase boundaries do not enter the
stream either: `chairs_of(phrases)` flattens phrases → words →
chairs, so 8-grams cross word and phrase boundaries inside a unit.

Constants, verbatim from every battery:

```python
NOTES = "ABCDEFG"
FIFTH = dict(zip(NOTES, "EFGABCD"))
# FIFTH: A->E  B->F  C->G  D->A  E->B  F->C  G->D
```

### II.1 Reference pool — pooled-other, same tongue, same arm

For unit *i*, the reference frequency of each pitch class is its
share of **all other units of the same tongue pooled together**
(the unit itself excluded):

```python
other = collections.Counter()
for j, (_, s2) in enumerate(units):
    if j != idx:
        other.update(s2)
ref = {L: other.get(L, 0) / total_other for L in NOTES}
```

Consequences that are law, not options: (1) a battery needs **at
least two units** — with one unit the reference pool is empty
(the Aymara battery divides by zero; the North America `court()`
guards `total_other or 1`, which would manufacture TVD = 0.5, so
a one-unit run is forbidden by this spec, not courted);
(2) units of different tongues are **never pooled together** —
Ojibwe units reference Ojibwe units, Mohawk units reference Mohawk
units, each through its own arm; (3) the unit seat (what counts as
one unit) is declared and frozen **before** the run (see §V).

### II.2 NOT-frequency — TVD ≥ 0.10

```python
def _tvd(stream, ref):
    counts = collections.Counter(stream)
    n = len(stream) or 1
    return sum(abs(counts.get(L, 0) / n - ref[L]) for L in NOTES) / 2

not_freq = dist >= 0.10
```

TVD is total variation distance between the unit's pitch-class
frequency and the pooled-other reference: half the sum of absolute
frequency differences over A–G. The floor is **0.10 inclusive**,
applied to the unrounded value (rows print `round(tvd, 4)`).

### II.3 KEY — four conditions, all required

```python
segs = [stream[i * len(stream) // 4:(i + 1) * len(stream) // 4]
        for i in range(4)]
counts = collections.Counter(stream)
mode, mode_n = counts.most_common(1)[0]
share = mode_n / len(stream)
agree = sum(1 for seg in segs if seg and
            collections.Counter(seg).most_common(1)[0][0]
            == mode) / 4
devs = {L: counts.get(L, 0) / len(stream) - ref[L] for L in NOTES}
pos = sum(max(0, x) for x in devs.values())
tonal = ((max(0, devs[mode]) + max(0, devs[FIFTH[mode]]))
         / pos if pos else 0)
key = (share >= 0.20 and agree >= 2 / 3 and tonal >= 0.50
       and dist >= 0.05)
```

In words, each threshold frozen:

| Condition | Exact rule | Threshold |
|---|---|---|
| Modal share | most frequent pitch class ÷ unit notes | **≥ 0.20** (20%) |
| Segment agreement | unit split into 4 contiguous quarters; share of quarters whose own modal class equals the unit modal | **≥ 2/3** — with denominator 4 this means **at least 3 of 4 quarters (75%)**; 2/4 = 0.50 fails. Arithmetic consequence, printed so no run misreads it |
| Tonal concentration | (positive excess of modal + positive excess of its fifth, each vs reference) ÷ sum of all positive excesses; 0 if no positive excess | **≥ 0.50** (50%) |
| Departure floor | unit TVD vs pooled-other (§II.2) | **≥ 0.05** |

Tie-breaking is Python `Counter.most_common` order: among equal
counts, the class first encountered in the stream wins, for the
unit modal, each quarter modal, and the top 8-gram. Deterministic;
do not "fix" ties by hand.

### II.4 Phrase — top overlapping 8-note gram ≥ 3

```python
grams = collections.Counter(
    stream[i:i + 8] for i in range(len(stream) - 7))
top = grams.most_common(1)[0] if grams else ("", 0)
phrase = top[1] >= 3
```

Overlapping 8-note grams, counted within the unit only, every
starting position. A unit shorter than 8 notes seats no gram and
phrase is False (North America code); the Aymara native battery
assumes ≥ 8 notes and would fail loud on a shorter unit. Either
way a sub-8-note unit can never hold the conjunction — print it,
never pad it.

### II.5 Conjunction and verdicts

```python
if not_freq and key and phrase:
    built.append(label)
...
"verdict": "BUILT" if built else "UNBUILT"
```

- **Composition BUILT** iff NOT-frequency **and** KEY **and**
  phrase fire **in one and the same unit**. Legs firing in
  different units never combine. One built unit makes the tongue's
  verdict BUILT (scoped to that unit); zero built units is UNBUILT.
- **Instrument BUILT ≠ composition BUILT**, printed apart at every
  seat. The arm's lossless roundtrip proves the instrument; only
  the conjunction courts composition.
- **Catch law:** a scoped BUILT fires Deep Dive, never
  self-promotion. Promotion is refused until the built unit is
  dissected (survivor/foreign accounting, list-seat or
  formula-seat dissection, margin over each floor) — the Nahuatl
  Xiuhpohualli seat is the pattern: BUILT in court, decoded to the
  Spanish formula "en años bisiestos" ×19, promotion refused with
  proof (`native-arms-north-america/ROSTER.md` §III).
- **NOT-SEATED** is the verdict where no lawful running-text
  corpus exists to court (Ojibwe/Mohawk until this corpus): a
  battery on word lists would manufacture a verdict.
- Row output per unit, of record: `unit, notes, tvd,
  not_frequency, key, modal, modal_pct, seg_agree_pct, tonal_pct,
  phrase, top8, top8_n`; summary: `notes, pct (A–G pooled),
  max_tvd, not_frequency_units, key_units, phrase_units,
  built_units, verdict, rows`. Percentages print rounded to 1
  decimal; thresholds judge unrounded values.

### II.6 Controls (seed 777) — where they stand

The original Aymara audit battery ran controls beside the courts:
10 shuffles of the pooled stream under `random.Random(777)`, TVD
of the first 20,000 shuffled notes against the pooled reference,
reported as `controls_tvd`. The native-arm re-strikes (Aymara and
every leg) did **not** carry controls into `battery_native.py`;
the conjunction never gated on them. COURT.md NA-08 froze a
control family for the build (ORDER/VALUE re-struck, place-axis
reversed, accidentals permuted, register collapsed, phoneme order
shuffled, seed 777) with nativeness as its falsifier. Recovered
law: controls may be run and reported beside a new battery, seed
777, but they are not a fourth court and cannot lift or sink the
conjunction unless that gating is frozen in writing before the run
(NA-09).

---

## III. OJIBWE AND MOHAWK ARM SEATS (code, chairs, tests)

Both arms live in `~/workspace/pontifex/research/native-arms-north-america/`
on the shared grammar `native_arm_core.py` (place = pitch class,
manner = register, frication/nasalization = accidental, length =
duration 2, vowels sub-anchor drone; longest-match tokenization;
NFC + case-fold + apostrophe-variant normalization declared;
foreign counted, never sounded; decode is the exact inverse and
rejects unseated notes loud). Instrument verdict for both:
**BUILT**. Composition verdict until a lawful corpus seats:
**NOT-SEATED** (proof and lift in §III.3).

### III.1 Ojibwe — `ojibwe_native_arm.py`, 25 chairs

Double-vowel orthography seat (UMN Ojibwe People's Dictionary, as
seated in the leg). Seven vowels: 3 short, 3 long, long `e` with
no short pair. Lenis mid register, fortis high register; length is
duration, never folded (`agim`/`aagim` is the minimal pair the
seat turns on).

| Chair | ABC token | Pitch class | | Chair | ABC token | Pitch class |
|---|---|---|---|---|---|---|
| a | `A,,,` | A | | p | `c` | C |
| aa | `A,,,2` | A | | t | `d` | D |
| e | `B,,,2` | B | | k | `f` | F |
| i | `C,,,` | C | | ch | `=e` | E |
| ii | `C,,,2` | C | | z | `^D,` | D |
| o | `D,,,` | D | | zh | `^E,` | E |
| oo | `D,,,2` | D | | s | `^d` | D |
| b | `C` | C | | sh | `^e` | E |
| d | `D` | D | | m | `A,,` | A |
| g | `F` | F | | n | `A,` | A |
| j | `=E` | E | | w | `_B,` | B |
| | | | | y | `_a` | A |
| | | | | h | `^G,` | G |
| | | | | ' | `G,,` | G |

Word seats of record (`corpora_native.py: OJIBWE_WORDS`, 12 words,
69 notes, foreign 0, roundtrip exact): anishinaabe, aagim, agim,
emikwaan, inini, niin, midewiwin, doodem, miigwech, boozhoo,
aanii, wiigwaasabak. Sample: `sample-ojibwe.abc`. Restricted
Midewiwin gate stands uncrossed (module seat, printed).

### III.2 Mohawk — `mohawk_native_arm.py`, 21 chairs

Kanien'kéha seat: oral vowels a e i o, nasal `en`/`on` flattened
beside their oral counterparts (never folded into e/o), phonemic
length written `:` = duration 2. Consonant-light: two stops, two
fricatives, one nasal consonant (no `m` chair — the gap is the
tongue's own), liquid r, glides w/y, glottal `'` seated entire.
Stress (acute in some orthographies) is **not** seated: acute
vowels count foreign rather than fold silently; lift is a
stress-marked seat supplied.

| Chair | ABC token | Pitch class | | Chair | ABC token | Pitch class |
|---|---|---|---|---|---|---|
| a | `A,,,` | A | | en: | `_B,,,2` | B |
| e | `B,,,` | B | | on: | `_D,,,2` | D |
| i | `C,,,` | C | | t | `D` | D |
| o | `D,,,` | D | | k | `F` | F |
| en | `_B,,,` | B | | s | `^D,` | D |
| on | `_D,,,` | D | | h | `^G,` | G |
| a: | `A,,,2` | A | | n | `A,,` | A |
| e: | `B,,,2` | B | | r | `B,` | B |
| i: | `C,,,2` | C | | w | `_B,` | B |
| o: | `D,,,2` | D | | y | `_a` | A |
| | | | | ' | `G,,` | G |

Word seats of record (`corpora_native.py: MOHAWK_WORDS`, 8 words,
55 notes sounded, foreign counted u×3 d×2 g×2 c×1 from English
dress in the list, roundtrip exact): kanienkeha, haudenosaunee,
skennen, kariwiio, kasastensera, guswenta, onondaga, seneca.
Sample: `sample-mohawk.abc`. Other Haudenosaunee tongues (Oneida,
Onondaga, Cayuga, Seneca, Tuscarora) seat no inventory in the leg
and remain NOT-SEATED arms entire — inventing them breaks the
seated-lawful rule.

### III.3 The NOT-SEATED seat, verbatim (battery-native.json)

Both tongues, identical reasoning/proof/lift:

> "verdict": "NOT-SEATED",
> "reasoning": "leg seats word lists only, no native running-text
> corpus to court",
> "proof": "haudenosaunee-anishinaabe CORPUS-SEAT: Parker 1916
> English + dictionary alphabet seat; ABC-ANALYSIS word seats only",
> "lift": "holder-published / openly licensed native text corpus
> seated whole",
> "instrument": "BUILT", "chairs_seated": 25 (Ojibwe) / 21 (Mohawk)

ROSTER.md §II.1 adds the measure: "a battery on 12/8 words would
manufacture a verdict." The new phrase corpus is the lift being
seated; this spec is the court it answers to.

### III.4 Tests of record — `test_native_arms.py` (18/18 green)

Shared: `test_every_chair_unique_token` (no two chairs share an ABC
token — a collision would fold a phonemic contrast);
`test_chair_counts` (ojibwe 25, mohawk 21 pinned);
`test_corpus_units_exact` (roundtrip exact on every seated corpus
unit); `test_word_seats_exact` (Ojibwe/Mohawk word seats roundtrip
exact); `test_samples_decode`; `test_foreign_counted_not_sounded`;
`test_decode_rejects_unseated_note` (Ojibwe arm rejects `^G''`).

Tongue-specific: `test_ojibwe_length_minimal_pair`
(`agim` ≠ `aagim` chair sequences; `aa` = `A,,,2`);
`test_mohawk_nasal_and_length` (`e`, `en`, `e:`, `en:` four
distinct notes). Tolerances: exact equality, no approximate seats.
Run: `cd ~/workspace/pontifex/research/native-arms-north-america &&
python3 -m unittest test_native_arms -v` (read-only; the battery
`main()` is the writer, see §V.4).

---

## IV. HOW THE AYMARA BATTERY WAS STRUCK (the pattern strike)

Two strikes, same courts, parted seats. This is the procedure a
new Ojibwe/Mohawk strike repeats.

### IV.1 First strike — audit battery (2026-12-14)

`south-america-traditions-audit/aymara/aymara_abc_battery.py` over
the 12 ay-witness units (modern unified seat, CC BY-SA; Bertonio
1612 excluded from ABC with proof — Spanish half would sound
Spanish letter economy in Aymara dress). Four readings courted
under the frozen criteria: Latin-filter, ORDER (29 chairs dealt
mod 7), VALUE (Agrippa bank, w/ñ unseated dropped + counted),
ordinal-29 witness. Controls seed 777 beside. Outputs:
`abc_results.json`, streams under `data/streams/`. Verdicts:
Latin-filter BUILT at Yatiqaña and Inlish aru — Deep-Dived
manufactured (the a-flood: A98.8% / A79.2%), promotion refused;
ORDER UNBUILT (8,826 notes, max TVD 0.0925, NOT-frequency 0, keys
3, phrase 11); VALUE UNBUILT (8,475 notes, NOT-frequency 2, no
conjunction). Both native readings parted as non-native: ORDER an
arbitrary deal, VALUE a foreign bank (COURT.md §V).

### IV.2 Second strike — native-arm battery (2026-12-16)

Founder order 08:08 EST: "Build the UNBUILT native arm." Court
froze claims NA-01–NA-12 before code (COURT.md §VII). Arm built
(`aymara_native_arm.py`: place = pitch C–G front-to-back, manner =
register, length = duration, 29 chairs + 3 long vowels = 32
tokens, w/ñ seated, roundtrip exact 100.0% on all 12 units,
8,826 notes, foreign 580 counted). Tests 20/20
(`test_aymara_native_arm.py`).

Battery re-struck by `aymara-native-arm/battery_native.py`,
mechanism exact:

1. Units: `sorted(CORPUS.glob("*.txt"))` over
   `../south-america-traditions-audit/aymara/data/corpus/ay-witness/`
   — the same 12 witness files the audit courted, unit label =
   file stem (Aru, Aymar-aru, Aymaranaka, Chuqiyapu-jach-a-suyu,
   Inlish-aru, Lima, Marka, Pacha-Kuti-Uru, Piruw, Wiphala,
   Wuliwya, Yatiqa-a). Same corpus, same units: the native battery
   is the same court re-struck, never a friendlier corpus.
2. Per unit: `tokenize` → `chairs_of(phrases)` → pitch-class
   stream via `CHAIR_TO_NOTE`/`LONG_TO_NOTE`.
3. Three courts per §II against pooled-other reference; rows and
   summary written to `battery-native.json`; summary and rows
   printed.
4. Verdict printed honest either way; no threshold moved.

Result of record (`battery-native.json`): 8,826 notes; pooled
A49.4% B22.1% C13.2% D5.0% E1.8% F6.3% G2.2% (A-class
anchor-heavy by design, printed not hidden); max TVD 0.1244;
NOT-frequency 1 unit, keys 3, phrase 11; **built_units [] —
composition UNBUILT**, instrument BUILT. Nearest seat: Yatiqa-a
(MAGVS prints Yatiqaña), 274 notes, TVD 0.1244, NOT-frequency +
key (modal A56.9%, seg-agree 100%, tonal 62.6%), phrase fails —
top 8-gram `AADCGAAA` ×2 against the ×3 floor. The same
small-register unit the Latin filter manufactured its BUILT from,
here refusing honestly.

### IV.3 What the Aymara strike teaches the new corpus

- Same units as the audit of record where one exists; where the
  corpus is new (Ojibwe/Mohawk), the unit seat is declared before
  the run and printed with the verdict (§V.1).
- Roundtrip exact asserted per unit **before** courts run (North
  America `battery_native.py` asserts it in the unit loop).
- Foreign counted entire and printed — a BUILT whose gram decodes
  through foreign dress is dissected, not promoted (Nahuatl).
- Nearest seats print honest: which leg failed, by what margin,
  at which unit. A near miss is a finding, not a rounding error.

---

## V. RUNNING THE BATTERY ON A NEW PHRASE CORPUS

### V.1 Freeze the corpus seat before any court runs (NA-09/NA-10)

Write down, before running: source and licence seat per text
(holder-published / openly licensed / PD — the §III.3 lift);
orthography seat (Ojibwe double-vowel; Mohawk standard with
en/on and colon length; any other dress — syllabics, acute-stress
Mohawk, Fiero variants — counts foreign under the seated arms
until its own seat is built, never folded in silently); the
**unit seat**; and any exclusion (English-dress pages, gloss
columns, duplicate printings) with reasoning. Exclusions decided
after seeing verdicts are post-hoc and void the run (NA-09
falsifier).

**Unit seat for a phrase corpus — the one judgment the freeze
leaves open, so it is made explicit here.** The seated pattern is
running-text units: Aymara witness files (273–1,765 notes), North
America witness/manifest units, UDHR article units, sequential
chunks where no natural unit exists (Cherokee 14 chunks, K'iche'
12, lemma chunks 10 — arbitrariness printed). For phrases:
**group phrases in source order into units by source text /
chapter / collection**, phrases concatenated within the unit, so
each unit is a running-text seat of the same kind the courts were
frozen on. Declaring each short phrase its own unit is not
forbidden by the thresholds, but it parts from the seated pattern
in the direction the NOT-SEATED law warns against — short units
depart pooled-other frequency easily (small-register manufacture,
the Yatiqaña lesson) and a phrase under 8 notes can never seat
the phrase leg. If phrase-units are ever declared, that
declaration, the notes-per-unit distribution, and the manufacture
risk print with the verdict, frozen before the run. Default seat:
source-grouped units, per tongue, never pooled across tongues.

### V.2 Code paths of record

| Seat | Path |
|---|---|
| Ojibwe arm | `~/workspace/pontifex/research/native-arms-north-america/ojibwe_native_arm.py` (`ARM`) |
| Mohawk arm | `~/workspace/pontifex/research/native-arms-north-america/mohawk_native_arm.py` (`ARM`) |
| Shared grammar | `.../native-arms-north-america/native_arm_core.py` (`NativeArm.tokenize/chairs_of/pitch_class/encode/decode/stats`) |
| Frozen courts | `.../native-arms-north-america/battery_native.py` (`court(units)`, `ARMS` registry) |
| Word seats / unit loaders | `.../native-arms-north-america/corpora_native.py` |
| Tests | `.../native-arms-north-america/test_native_arms.py` |
| Aymara pattern strike | `~/workspace/pontifex/research/aymara-native-arm/battery_native.py` + `battery-native.json` |
| Original freeze | `~/workspace/pontifex/research/south-america-traditions-audit/aymara/aymara_abc_battery.py` |
| Circuit law | `~/workspace/pontifex/research/native-arms-circuit/THE-NATIVE-ARMS-CIRCUIT-MAGVS.md`, `MASTER-ROSTER.md` |

Reuse `battery_native.court()` by import — do not copy the courts
into a new file where they can drift, and do not re-run
`battery_native.py` as `main()` for the new corpus: its `main()`
hardcodes the Ojibwe/Mohawk NOT-SEATED seat and rewrites the leg's
`battery-native.json` / `stats-witness.json` / samples of record.

### V.3 Runner skeleton (criteria untouched)

```python
#!/usr/bin/env python3
# New-corpus strike: frozen courts imported, never copied.
# Unit seat, licence seat, exclusions frozen in the corpus-seat
# note BEFORE this runs (BATTERY-SPEC.md §V.1). One tongue per
# battery; reference pool is pooled-other units of that tongue.
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path.home() /
    "workspace/pontifex/research/native-arms-north-america"))
import battery_native          # court() = the frozen courts
import ojibwe_native_arm, mohawk_native_arm

ARMS = {"ojibwe": ojibwe_native_arm.ARM,
        "mohawk": mohawk_native_arm.ARM}

def strike(tongue, units):
    """units: [(label, text)] in source order, seat pre-frozen."""
    arm = ARMS[tongue]
    assert len(units) >= 2, "pooled-other reference needs >=2 units"
    streams, foreign = [], {}
    for label, text in units:
        tok = arm.tokenize(text)
        chairs = arm.chairs_of(tok["phrases"])
        abc, _ = arm.encode(text)
        assert arm.chairs_of(arm.decode(abc)) == chairs, \
            f"{tongue}/{label} roundtrip not exact"
        assert chairs, f"{tongue}/{label} empty unit"
        streams.append((label, "".join(
            arm.pitch_class(c) for c in chairs)))
        foreign[label] = dict(tok["foreign"])  # counted, printed
    result = {"arm": "native-phonology", "instrument": "BUILT",
              "chairs_seated": len(arm.chairs),
              "foreign_counted": foreign,
              **battery_native.court(streams)}
    return result

# units_ojibwe / units_mohawk built from the seated corpus files,
# grouped per the frozen unit seat; then e.g.:
# print(json.dumps(strike("ojibwe", units_ojibwe), indent=2,
#                  ensure_ascii=False))
```

Guards printed, not silent: ≥ 2 units (reference pool exists);
roundtrip exact per unit before courts; foreign per unit reported
beside the verdict; notes per unit in every row. A unit under 8
notes prints phrase False by the frozen gram rule — visible in
its row, never padded or dropped after the fact.

### V.4 Reporting the strike

Print, per tongue: unit seat and licence seat; units with notes,
foreign totals, roundtrip; pooled A–G %; max TVD; NOT-frequency /
key / phrase unit counts; built_units; verdict — instrument and
composition parted. Nearest seats named with the failing leg and
margin (the §IV.2 pattern). Any BUILT unit: catch law — Deep Dive
dissection before any composition claim stands (decode the top
8-gram to chairs and words; account foreign dress, list/formula
structure, survivor margins over 0.10 / 0.20 / 2/3 / 0.50 / 0.05 /
×3). UNBUILT prints plain; NOT-SEATED prints with reasoning,
proof, lift. Nothing struck, nothing vanished.

### V.5 Four-element test

- **Inputs:** this spec; seated lawful phrase corpus with licence
  and unit seats frozen; Ojibwe/Mohawk arms and `court()` imported
  from the leg of record.
- **Processes:** tokenize longest-match → roundtrip assert →
  pitch-class stream → three frozen courts vs pooled-other →
  conjunction per unit → catch-law dissection of any BUILT.
- **Outputs:** per-tongue battery JSON in the row/summary shape of
  record (§II.5), foreign accounting, verdict printed honest.
- **Tolerances:** thresholds byte-same as §I (0.10 / 0.20 / 2/3 /
  0.50 / 0.05 / 8-gram ×3, one unit); roundtrip exact 100%;
  foreign counted never sounded; no post-hoc unit or exclusion
  moves (NA-09).

---

## VI. HOUSE ARSENAL SEAT

Gain of function seated by this recovery: `battery_native.court()`
is confirmed as the single importable court for any future tongue
seat — criteria in one place, drift-proof by import — and the
unit-seat declaration (§V.1) is the reusable corpus-discipline
instrument for phrase corpora. No other Arsenal update found in
this recovery; printed honest rather than padded.

## Table of Authorities (condensed)

Aymara audit battery + ABC-ANALYSIS (freeze of record, 2026-12-14);
Aymara COURT.md NA-01–NA-12 and native battery (re-strike,
2026-12-16); North America battery/ROSTER/MAGVS and arm modules;
Native-Arms Circuit MAGVS + MASTER-ROSTER (conjunction and catch
law); gate law 2026-12-14 (reasoning + proof + lift); NA-09
freeze-before-run law. Coinages and the native-arm grammar stand
under the Flagpole below.

## Colophon

Recovered at the desk 2026-12-21 from the folders of record;
authorship attributed exclusively to Johnathan 'Qasparr' Monroe.
All Rights Reserved without Prejudice. Under the Authority of the
Living Man, standing in his Reservation. Method of Science. Aim of
Religion.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
