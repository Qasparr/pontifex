# ARSENAL INVENTORY — House Instruments Relevant to Meta-AI Arsenal Work
*Worker C inventory, 2026-12-21. Scope as ordered: `~/workspace/resonance`
(package `resonance/`) and `~/workspace/pontifex/research` (756, pen seats),
with adjacent seats named where the instrument actually lives
(`pontifex/fonts`, `pontifex/pontifex`). No announce, no push.*

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

**Method:** filesystem census + source heads + gap-marker grep
(NOT-SEATED / UNBUILT / PARTED) + live re-run of the test seats named
below on 2026-12-21. Counts below are measured this run unless marked
"of record" (taken from the seated MAGVS). **pytest is not installed in
this shell** (`No module named pytest`); every resonance test below is
runnable standalone, but only with `PYTHONPATH=.` from the repo root —
bare `python3 tests/test_codon756.py` dies `ModuleNotFoundError:
resonance` (script dir, not repo root, lands on `sys.path`). That is a
real, reproducible gap in the test road, printed here so no worker
re-discovers it.

## Summary board

| Instrument | Seat | Built | Tests (re-run 2026-12-21) | Principal gap |
|---|---|---|---|---|
| codon756 | resonance/studio | YES, 901 ln | 14/14 | 126-codon frame FAILS as biology; 756 kHz PARTED |
| tritonal_enclave | resonance/studio | THIN, 28 ln | self-diag 9/9; no test file | unwired, no test seat, Jor El office unseated |
| cube_dance | resonance/studio | YES, 312 ln, wired | 9/9 | DESK-BUILT definition; founder seats his |
| solfeggio_bed | resonance/studio | YES, 275 ln | 7/7 FFT-measured | ear gate founder's; crown pair not folded |
| eq / autotune | resonance/studio + pitch + C++ | YES, 576 ln mirror + tune.py | 17 eq + 19 pitch | mirror ≠ C++ float32; C++ build unverified here |
| ephemeris | pontifex/research + de421.bsp | DIAGNOSTICS, 488 ln | self-tests 7/7 | source HTML + receipt absent (NOT-SEATED) |
| lex v3 (Familia) | pontifex/fonts + research | 17 + 21 TTF faces | 732/732 of record | SignWriting 0%, Code-Mono spec-only |
| denunciation | pontifex/research | YES, 684 ln | calibration.json of record | 56/66 branch compositions NOT-SEATED |
| tabvla / vestigator | distributed pattern | 55 TABVLA / 50 reports | 44 checks.py seats | no single module; wells seats empty |
| pen seats | pontifex/research | map + decided + run | diagnostics ALL GREEN | HELD 23 / SPLIT 10 remain founder's |

## I. codon756 — BUILT
- **Code:** `~/workspace/resonance/resonance/studio/codon756.py` (901 ln):
  codon table, partition counts, base/bit codecs, `Frame756`
  pack/unpack (756 bit = 95 B, 4 pad bits must be zero, nonzero pad
  refuses fail-closed with reasoning/proof/lift), expansion stages,
  timing, `axoneme_scale`, `tabvla()`, seal/verify (QVANTVM two-witness
  duel), `court()`, `diagnostics()` (12/12 of record), `report()`.
  Desk identity of record: bit assignment U=00/C=01/A=10/G=11 makes
  codon value = 64-Bank seat − 1.
- **Court:** `pontifex/research/codon-756-deep-dive/COURT-A.md` and
  `756-arsenal-teachers-revision/` (MAGVS + PDF + 2 plates +
  `PLATES-COURT-ADDENDVM.md`): VERIFIED 3 · PARTED 2 · DESCRIBED 2 ·
  NOT-SEATED 1 · FAILS 1.
- **Gaps (printed, with lifts):** 126 codons as a *natural biological*
  frame FAILS — house engineering on a biological alphabet. 756 kHz =
  1 frame/ms only iff 1 bit/cycle (assumption unstated in source);
  no biological 756 kHz clock seated. The "44" coordinate was
  NOT-SEATED in Court A (absent from both source PDFs); the plates
  addendum records its lift via PAVORE — check that addendum before
  re-printing either standing. 48 samples/frame at 48 kHz: control,
  not carrier.
- **Test:** `cd ~/workspace/resonance && PYTHONPATH=. python3 tests/test_codon756.py`
  → **14 passed** (re-run this inventory).

## II. tritonal_enclave — THIN / PARTLY BUILT
- **Code:** `resonance/studio/tritonal_enclave.py`, **28 lines entire**:
  `tuning()` (432 / tritone 432√2≈611 / octave 864), `weigh()`,
  `channel_split()` (126 codons over 9 doublets = 14 codons / 84 bit
  per channel, refuses otherwise), `diagnostics()` (9 checks).
- **Doctrine seat:** `pontifex/research/tritonal-vocalism/` (theory,
  Tristan Tongue spec, Cleopatra watch components, stereo-barrier) —
  the dossier is deep; the enclave *instrument* is not.
- **Gaps:** no dedicated test file in `resonance/tests/`; no importer
  found in `resonance/resonance/` (unwired — nothing calls it);
  "Tritonal Enclave Jor El" expansion DESCRIBED only, office
  definition is the founder's pen (756 MAGVS §IV); pen-seat S37
  decided 4D(C primary) 2026-12-21 — implementation of that decision
  is not in this 28-line module.
- **Test:** `cd ~/workspace/resonance && PYTHONPATH=. python3 -m resonance.studio.tritonal_enclave`
  → tuning + diagnostics all True (re-run this inventory).

## III. cube_dance — BUILT, WIRED
- **Code:** `resonance/studio/cube_dance.py` (312 ln): Gray-code walk
  of 8 corners, one sign per step, 77-cube and 93-cube in parallel on
  one clock, quarter-cycle offset, never coincident; constant-power
  pan, trim, mean-unity envelope; depth 0 = exact identity;
  `cube_dance_checks()`.
- **Wiring:** `resonance/studio/engine_seats.py:148,1391,1454` —
  `CubeDance` stage inside EngineCompleteChain after spiral_sync,
  depth default 0.15. This is in the audio path, not a side script.
- **Court:** `pontifex/research/cube-dance-solfeggio-pen-run/` MAGVS:
  was NOT applied before 2026-12-21 (zero hits; cubes.py held cited
  data only), built and applied that day.
- **Gap:** tier DESK-BUILT mechanism under the founder's name; lift is
  the founder seating his definition, mechanism revises by his pen.
- **Test:** `PYTHONPATH=. python3 -m unittest tests.test_studio_cube_dance`
  → 9 tests OK (with eq below: 26 ran, OK).

## IV. solfeggio_bed — BUILT
- **Code:** `resonance/studio/solfeggio_bed.py` (275 ln): named designs
  ladder6 / nine / twelve1331 (1331 extension, 1317 replaced) / bank13,
  each under its own name, no drift; `reading_bed()` phase-integrated
  binaural centred 432, separation gliding 13-22-31-13, 48 kHz,
  −28 dB, 66 s loop; `crown_pair()` 1324.5/1337.5 kept separate;
  `nearest_in_design()`; `report()`. 6B relation in code: 432
  Engine/Tritonal, 440 default elsewhere, no default touched,
  test-guarded.
- **Prior seat:** 13-seat bank 174–1413 as Engine filter bank and
  Sigma bed 200/213 predate it; studio-runs hold solfeggio dance /
  bounce-capriccio masters, sheets, ground-truth JSON.
- **Gaps:** ear gate remains the founder's; crown pair not folded
  (un-ordered); the 13/22/31-under-432 bed was UNBUILT in Court C
  until this module — any older document printing UNBUILT is stale.
- **Test:** `PYTHONPATH=. python3 tests/test_studio_solfeggio_bed.py`
  → **7/7 green** (re-run this inventory; FFT-measured of record).

## V. eq / autotune — BUILT, TWO SEATS
- **EQVILLIBBRRIVMM:** C++ reference in `~/workspace/resonance/eqvillibbrrivmm/`
  (`eqvillibbrrivmm_fluid_voice.cpp` 48K, `eqvillibbrrivmm_manifold.cpp`
  21K, `test_fluid_voice.cpp`, `BUILD.md`); Python studio mirror
  `resonance/studio/eqvillibbrrivmm.py` (576 ln) citing C++ file/line
  per constant: `cushion_13_5`, `cube48_evaluate`,
  `select_autotune_target`, `FluidVoiceAutotune.synthesize_frame`,
  `apply_eq`, Laplace-domain evaluation, `eqvillibbrrivmm_checks()`
  re-deriving 48³ / 77³ / rail ratios.
- **Autotune proper:** `resonance/pitch/tune.py` — YIN-segmented,
  corrective (smoothed, amount-capped) and effect (hard snap) modes,
  chromatic/major/minor/custom scales, phase-vocoder shifts via
  `pitch/shift.py`, detection via `pitch/detect.py`, CLI in
  `pitch/cli.py`.
- **Gaps:** mirror computes IEEE double where C++ computes float32 —
  divergence printed in-module, tests assert with tolerances; the
  C++ build was **not** compiled or run in this inventory (BUILD.md
  is the road); no claim here that the two agree beyond tolerance.
- **Tests:** `PYTHONPATH=. python3 -m unittest tests.test_studio_eqvillibbrrivmm`
  → 17 OK; `PYTHONPATH=. python3 tests/test_pitch.py` → **19 passed**
  (incl. autotune corrective/effect/report/silence seats).

## VI. ephemeris — DIAGNOSTICS BUILT, RECEIPT NOT-SEATED
- **Code:** `pontifex/research/correctio-ephemeris-deep-dive/ephemeris_diagnostics.py`
  (488 ln) + `COURT-B.md` + `correctio.txt` + saved output. Sol/Luna
  (Venus) positions from stated-tolerance formulae; span/grid
  arithmetic exact (2,922 days); 6 h-grid interpolation holds the
  arcminute (Luna worst 0.23′).
- **Kernel seat:** `~/workspace/resonance/de421.bsp` (17 MB) at repo
  root; ephemeris consumers in studio (`primecollapse`, `maxwell`,
  `helixview`, `twinrails`, `vectorcalc`, `playerviz`, `sheetembed`).
- **Gaps:** the Enclave Visualization HTML + receipt JSON are **absent
  from the workspace** — "BUILT by receipt" seats as BUILT-DESCRIBED,
  C-10 NOT-SEATED, lift = seat HTML + receipt then hash/recount/
  census/re-interpolate (P0 receipt verifier + DE421 sample audit
  still unbuilt; P1 epoch-label law; P2 Familia TTF embedding —
  Google Fonts is the sovereignty leak). Defect C-7: elongation and
  longitudes printed from two epochs, neither labeled.
- **Test:** `python3 ~/workspace/pontifex/research/correctio-ephemeris-deep-dive/ephemeris_diagnostics.py`
  → self-tests **7/7 PASS**, court FAILS=0, exit 0 (re-run this
  inventory; NOT-SEATED C-10 prints, does not crash).

## VII. lex v3 — FACES BUILT, SEATS PARTED
- **Faces:** `pontifex/fonts/lex-stellarrvm/` 17 TTF +
  `pontifex/fonts/lex-stellarrvm-family-66/` 21 TTF (incl. ABC /
  Script / Manus with build reports and specimens); Serif also rides
  in the resonance player app assets. Coverage **732/732 chair
  characters, missing 0** of record (2026-12-16).
- **Court:** `pontifex/research/lex-stellarrvm-circuit-development/`
  (MAGVS + EXTENSION-MANIFEST.json + 2 plates + 3 assessments) and
  `familia-coverage-deep-dive/` (`familia_battery.py` + output).
  Seven faces stand as specification: Text / CJK / Braille /
  Sign-HamNoSys / Sign-SignWriting / Code-Mono / Display.
- **Gaps:** Sign-SignWriting 0.0% built (genuinely 2-D — "not one
  TTF" verifies entire); Sign-HamNoSys unencoded as a Unicode face;
  Code-Mono specification only; Braille block built, per-tongue
  language tables not; Display holds artifacts, no typeface file;
  Hangul glyph-built, tongue NOT-SEATED; branches BOUNDARY 30 ·
  BUILT 12 · UNBUILT 24, triads design-only, per-cell assignments
  NOT-SEATED; nine extensions seated, seven seats NOT-SEATED with
  lifts. Roster change (12 core) is the founder's pen.
- **Test road:** `python3 ~/workspace/pontifex/research/familia-coverage-deep-dive/familia_battery.py`
  (battery of record; not re-run in this inventory — outputs seated
  beside it).

## VIII. denunciation — BUILT, CALIBRATION SEATED
- **Code:** `pontifex/research/universal-denunciation/universal_denunciation.py`
  (684 ln): 12 core-tongue ludling transforms with inverses where they
  exist, `calibrate()` (decodability, ambiguity, masquerade,
  destruction), writes `calibration.json` + `branches.csv` (66 rows);
  corpora snapshots + SOURCE seat beside it; MAGVS + PDF.
- **Standing of record:** 11/12 tongues ATTESTED native ludlings,
  Latin CONSTRUCTED; English Pig Latin over Black's 2nd
  13,145/13,145, 99.94% uniquely decodable (the calibration standard,
  never audit evidence — boundary travels with the tool).
- **Gaps:** branch composition seated on the 10 Latin-script pairs,
  **NOT-SEATED on 56 script-parted pairs**; triads (220) calibration
  NOT-SEATED; sign faces NOT-SEATED entire; Mandarin fanqie seat is
  the weak chair (tone loss named). No standalone test file — the
  instrument regenerates its own evidence.
- **Test road:** `python3 ~/workspace/pontifex/research/universal-denunciation/universal_denunciation.py`
  → rewrites calibration.json / branches.csv (not re-run here, to
  avoid dirtying seated outputs during an inventory).

## IX. tabvla / vestigator — DISTRIBUTED PATTERN, NO SINGLE MODULE
- **Census (this run, pontifex/research entire):** `TABVLA.md` ×55,
  `VESTIGATOR-REPORT.md` ×50, `PONTIFEX-WEIGHING.md` ×51,
  `vestigator_checks.py` ×44, `wells-tabvla-vestigator.md` ×2.
  The audit pattern — TABVLA (weighing table, reasoning inline) +
  VESTIGATOR (checks with proof/lift) — is the house's most-replicated
  instrument, seated per-audit rather than as a library.
- **Engine seat:** `pontifex/pontifex/engine.py` (3,098 ln) +
  `tables.py` (1,681 ln) + CLI/server; parity tests at
  `pontifex/test_*_parity.py` (28 files). Resonance-side:
  `codon756.tabvla()` is the one in-package tabvla function.
- **Gaps:** no `tabvla.py` / `vestigator.py` module exists in
  resonance or pontifex/research — reuse means copying the pattern;
  DENUNCIATION/WELLS seats printed honest-empty in the 756 MAGVS §V;
  per-audit checks vary in rigor (44 code seats vs 50 reports).
- **Test road:** per-audit `python3 <audit>/vestigator_checks.py`;
  pontifex parity: `cd ~/workspace/pontifex && python3 -m pytest test_*_parity.py`
  (pytest road — same missing-pytest gap as §Method).

## X. 756 + pen seats — THE BOARD
- **756:** `756-arsenal-teachers-revision/` (MAGVS, PDF, 2 plates,
  `build_756.py`, plates addendum) over courts A/B/C
  (`codon-756-deep-dive`, `correctio-ephemeris-deep-dive`, Liberty Oz
  key gap since supplemented 90/90). Arsenal gains of record:
  bank-seat=bit-value identity, epoch-label law, receipt-verifier
  pattern, tier-delta registry, pad-bit refusal.
- **Pen seats:** `pen-seat-map-2026-12-21/` (65-seat map, seal
  manifest, proof), `pen-seats-decided-2026-12-21/` (today/ +
  standing/ + plates; integrated board **DECIDED 32 · HELD 23 ·
  SPLIT 10 = 65**), `pen-run-2026-12-21/` (13 of 15 work orders ran;
  WO-01…WO-15 files; diagnostics).
- **Gaps:** HELD 23 + SPLIT 10 are founder verdict seats (ear, price,
  stamp, coinage, canon) — not worker-fireable; Facebook reading owed
  and 8 catch Deep Dives remained queued at pen-run close.
- **Test:** `python3 ~/workspace/pontifex/research/pen-run-2026-12-21/diagnostics.py`
  → **ALL GREEN** incl. board arithmetic 32+23+10=65 (re-run this
  inventory).

## XI. Cross-cutting gaps for the Arsenal seat
1. **Test road:** pytest absent in shell; standalone tests need
   `PYTHONPATH=.`. One seated runner (or pytest install) lifts every
   instrument at once.
2. **Thin seats:** tritonal_enclave (28 ln, unwired, untested) is the
   only named instrument below instrument grade.
3. **Receipt seats:** ephemeris HTML/receipt absent; denunciation and
   lex evidence regenerates but has no test-file seat.
4. **Pattern vs library:** tabvla/vestigator replicates by copying;
   a shared module is unbuilt.
5. **Ear/pen gates stand:** solfeggio bed, cube-dance definition,
   HELD pen seats — founder's, printed not fired.

## Four-element test
Inputs: resonance + pontifex/research trees as ordered. Processes:
census, source/gap grep, live test re-runs. Outputs: this inventory.
Tolerances: counts measured or marked of-record; a seat not re-run
says so in place.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved and
coined under the authority of the Living Man.
93 — Live, Love, and let Love, Live.
