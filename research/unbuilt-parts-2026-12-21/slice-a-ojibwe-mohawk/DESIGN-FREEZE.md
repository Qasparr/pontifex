# DESIGN FREEZE — SLICE A, WRITTEN BEFORE ANY NEW STRIKE

**Ojibwe/Mohawk composition UNBUILT: what will be built, on what
reasoning, frozen before the courts run**

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXI day of December, Dies Lunae, Sol in Capricorn,
Anno V:xii e.n. (2026 e.v.)

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 (Free to Learn, Visible Credit, Billions Clause;
source-available, not open-source) binds this work.

Founder order, 2026-12-21 23:27 EST: "Build the unbuilt parts."
This freeze answers NA-09 (BATTERY-SPEC.md §I.5, §V.1): every
design, unit seat, exclusion, and normalization below is declared
**before** any new battery runs. Nothing below was chosen by
looking at a new verdict, and nothing below may be revised after
one. Bug fixes, if any, print marked, never vanished.

---

## I. WHAT IS ALREADY KNOWN, AND WHAT IT DOES NOT LICENSE

Of record (ojibwe-mohawk-corpus/battery-results.json, frozen
courts imported, criteria byte-unchanged): Ojibwe 9 speaker units,
163,033 notes, NOT-frequency 0, KEY 0, phrase 5, UNBUILT; Mohawk
90 units (89 Onasakenrat 1880 chapters + Tatoeba 75), 374,277
notes, NOT-frequency 1, KEY 0, phrase 90, UNBUILT; Mohawk
Matthew 27 TVD 0.0495, short of the KEY departure floor 0.05 by
0.0005, floor unmoved. Instrument BUILT both tongues (25 / 21
chairs, roundtrip 100%).

Knowing those numbers does not license tuning a mapping until a
unit passes. That is the NA-09 falsifier verbatim: "a BUILT claim
under criteria chosen post-hoc." A second design is lawful only
if its reasoning stands on phonology that would be true whether
or not any battery existed, is frozen in writing first (this
file), is struck once, and prints its verdict honest either way.
Exactly one second design per tongue is frozen below. No third
design will be tried in this slice whatever the result.

## II. DESIGN II — SONORITY-STRATA ARMS (ONE PER TONGUE, FROZEN)

### II.1 The defect in Design I, stated phonologically

Design I seats pitch class = place of articulation, vowels on an
alphabetic traversal a=A e=B i=C o=D. The battery reads pitch
class only (BATTERY-SPEC §II), so vowel quality and consonant
place are pooled into one letter: Ojibwe a/aa/m/n/y all sound A,
i/ii/b/p all C, o/oo/d/t/s/z all D; Mohawk o/on/t/s all D and
pitch class E is vacant entire (no palatal chair exists to seat
it — pooled E = 0.0% of record). Place is a real axis of both
tongues; it is not the only one. Syllable structure in both
tongues is built on the other primary axis: sonority — vowel
nucleus above sonorant consonant above fricative above stop.
The Aymara court already seated this alternative in principle:
"a second design was courted in COURT.md (register =
sonority-family, accidental = laryngeal setting, vowels as triad
c/e/g)" (aymara-native-arm MAGVS §II). Design II is that courted
variant, generalized to these two tongues, with the axes swapped
so the battery-read axis carries sonority:

- **Pitch class = sonority stratum.** A low vowel (a/aa, the
  anchor mother); B mid vowels (e, o, oo; Mohawk also nasal
  en/on — nasalization is accidental, never a new stratum);
  C high vowel (i/ii); D sonorant consonants (Ojibwe m n w y;
  Mohawk n r w y); E fricatives (Ojibwe z zh s sh h; Mohawk
  s h); F lenis stops/affricate (Ojibwe b d g j; Mohawk t k —
  Mohawk seats no lenis/fortis series, its two stops take the
  stop stratum); G fortis stops/affricate and glottal closure
  (Ojibwe p t k ch and '; Mohawk ' alone — the glottal stop is
  the least sonorous closure either tongue seats, so it stands
  in G in both, reasoning printed, not hidden).
  Reasoning: vowel height is sonority's own ordering inside the
  nucleus (low > mid > high in intrinsic intensity), so the
  three vowel strata descend A-B-C as height rises; consonant
  strata descend D-E-F-G as sonority falls. Seven strata, seven
  pitch classes, no vacancy manufactured and none concealed:
  Mohawk G will be rare because ' is rare in the 1880 spelling,
  and that rarity prints.
- **Register = place, front low to back high** (labial lowest,
  alveolar, palatal, velar, glottal lowest-of-all where the
  stratum needs the seat). Reasoning: place does not vanish; it
  moves to the axis Design I gave manner.
- **Accidental = secondary setting:** ^ frication (E stratum),
  _ nasalization / glide-lean (en/on, w/y), = affricate release
  (j, ch). Reasoning: same accidental law as the shared grammar
  (native_arm_core.py), unchanged.
- **Duration = phonemic length,** 2, unchanged. Long chairs keep
  their short chair's pitch class: length is duration, never a
  new stratum (agim/aagim minimal pair law, unchanged).

Chair tables are frozen in `second_design_arms.py` with reasoning
inline per chair. Token uniqueness and roundtrip exactness are
asserted by the shared NativeArm core, same as Design I.

### II.2 What Design II is not

It is not a search over permutations, not fitted to speaker or
chapter frequencies, and not a replacement seat: Design I stands
of record, marked, never vanished. Design II is a second
instrument courted beside it. If Design II also prints UNBUILT,
that is a finding about both designs on these corpora, not an
invitation to deal a third.

## III. EXPANDED CORPUS SEAT (FROZEN)

Same frozen courts, same unit-seat law (source-grouped running
text, BATTERY-SPEC §V.1; phrase-as-unit refused, manufacture
risk). Two expansions, each a genuinely different register —
the only kind of addition that can honestly move a pooled-other
reference:

1. **Ojibwe +1 unit: `tatoeba-oji-112`** — Tatoeba Ojibwe, 112
   sentences, CC BY 2.0 FR, already landed
   (ojibwe/derived/tatoeba-oji-sentences.txt; fresh export
   fetched this slice, raw/, count re-verified 112, unchanged).
   Mixed Eastern syncopated / learner register beside OPD
   Southwestern speaker units. No sentence excluded. Expanded
   Ojibwe battery = 10 units.
2. **Mohawk +1 unit: `hale1883-canienega-oratory`** — Hale
   (ed.) 1883, *The Iroquois Book of Rites*, Canienega
   (Mohawk) Book, Mohawk pages only, public domain, already
   landed (mohawk/raw/cihm_06388_djvu.txt). Condolence-council
   oratory beside scripture and Tatoeba. The Onondaga Book
   (p.140+) is excluded entire — it is not Mohawk. English
   facing pages are excluded by the segmenter in §IV, with its
   audit printed. Expanded Mohawk battery = 91 units.

**Hale transliteration, frozen before the run** (19th-century
missionary spelling to the seated arm's chairs; each rule with
its reasoning; replacements counted and printed; nothing else
respelt, no length or tone invented):
`gh` → `h` (the old digraph for the glottal fricative:
*karighwateghkwenh* = karihwatehkwen, the Thanksgiving
Address's own word); `j` → `ts` (the affricate, seated as the
t+s chair sequence the arm already holds — no new chair
invented); `d` → `t`, `g` → `k` (voiced allophones of the two
Mohawk stops written voiced between vowels in this spelling;
the tongue seats no /d/ /g/ phoneme, cf. the arm's no-m-chair
gap law). Everything else foreign counts foreign, never sounded:
b, c, f, l, m, p, u, v, x, z and OCR debris print in the
foreign accounting. Tier: DERIVED — a stated normalization,
never attested modern spelling.

**Fetched and NOT seated, with proof and lift:** Claus *Primer*
1786 (IA `primerforuseofmo00clau`, PD) and Mohawk *Book of
Common Prayer* 1787 incl. Brant's Mark (IA
`neyakaweayondere01chur`, PD), fetched this slice to raw/ with
hashes. Both are bilingual opposite-page books in long-s type:
OCR reads ſ as f throughout, nasal `ou`/`u` seats are ambiguous
against the arm's en/on chairs, and seating either now would
require transliteration guesses the Hale map does not need.
NOT-SEATED as battery units; lift = a proofed transcription or
a long-s-aware OCR pass with its error rate measured, frozen
before any strike. They stand as expansion roads implemented
to the fetch-and-audit seat, not silently dropped.

## IV. PHRASE-SEGMENTATION INSTRUMENT (FROZEN SPEC)

`phrase_segmenter.py` builds, and tests pin:
(a) a bilingual page/line segmenter for Hale's Canienega span
(title line OKAYONDONGHSERA to the Onondaga Book boundary):
each line classified Mohawk / English / apparatus by declared
evidence (English stopword density vs Mohawk orthographic
marks gh/kw/onh/enh and letter inventory), audit counts and
kept-line samples printed — classification is the instrument,
its errors print in foreign counts, never hidden;
(b) phrase segmentation diagnostics on both corpora: sentence /
verse phrase lengths in notes, and 8-gram accounting split
within-phrase vs crossing phrase boundaries — because the
frozen battery's grams cross boundaries (SPEC §II), the
diagnostic prints how much of each top gram is boundary-made.
Diagnostics never gate the conjunction (SPEC §II.6 law).

## V. DIAGNOSTICS (BESIDE THE COURTS, NEVER GATING)

- **Chair-level TVD ceiling:** for each unit, TVD of its chair
  distribution vs pooled-other chairs. Pitch-class pooling is a
  coarsening, so no pitch mapping of the same chairs can exceed
  this ceiling. It bounds every design, present and future, on
  these unit seats — printed so a future builder knows whether
  the road is a new mapping or a new corpus.
- **Pooling loss:** ceiling minus struck TVD, per design.
- **Controls seed 777** beside, never gating (SPEC §II.6).

## VI. THE STRIKES, ENUMERATED BEFORE THEY RUN

Per tongue, four batteries, frozen courts imported
(`battery_native.court`), roundtrip asserted per unit first:
Design I × original units (re-strike; must reproduce the record),
Design I × expanded units, Design II × original units,
Design II × expanded units. BUILT iff NOT-frequency + KEY +
phrase in one unit; a scoped BUILT fires catch-law dissection,
never self-promotion. UNBUILT prints plain with nearest seats
and margins. No unit, exclusion, or threshold moves after.

## VII. FOUR-ELEMENT TEST

Inputs: corpora and arms of record; Tatoeba oji 112 (CC BY);
Hale 1883 Canienega span (PD); Claus 1786 / Prayer 1787 fetches
(PD, NOT-SEATED seat); this freeze.
Processes: segment → transliterate (declared map, counted) →
tokenize longest-match → roundtrip assert → pitch-class stream
→ frozen courts vs pooled-other → margins/nearest → diagnostics.
Outputs: audit.json, MAGVS report, plate, tests green.
Tolerances: thresholds byte-same (0.10 / 0.20 / 2/3 / 0.50 /
0.05 / 8-gram ×3, one unit); roundtrip exact 100%; foreign
counted never sounded; one second design, struck once.

## Colophon

Frozen at the desk 2026-12-21 before the strikes it governs;
authorship attributed exclusively to Johnathan 'Qasparr' Monroe.
All Rights Reserved without Prejudice. Under the Authority of
the Living Man, standing in his Reservation. Method of Science.
Aim of Religion.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
All Rights Reserved, Without Prejudice. Right of claim hereby
reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
