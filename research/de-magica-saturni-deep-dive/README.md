# Staggered Lattice Instrument — De Magica Saturni

93

A Scientific Illuminist instrument: Saturn's 3×3 square, three staves
staggered at **20° / 60° / 90°**, their comb-filter frequency response,
and a non-convergence metric with its proof attached.

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXIII day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved and
coined under the authority of the Living Man.

## Files

- `staggered_lattice.py` — the instrument (stdlib only, Python 3.10+).
- `test_staggered_lattice.py` — 26 unittest cases, expectations derived
  independently of the implementation.

## Run

```sh
cd ~/workspace/pontifex/research/de-magica-saturni-deep-dive
python3 staggered_lattice.py          # human plate
python3 staggered_lattice.py --json   # machine plate
python3 -m unittest test_staggered_lattice -v
```

## Four-element content test

**Inputs** — candidate 3×3 square (default canonical Saturn
4 9 2 / 3 5 7 / 8 1 6); stave offsets in degrees (default 20/60/90);
comb sample rate, delay, gain, topology, probe frequencies;
non-convergence step count and epsilon.

**Processes** — (1) square validation: shape, integer type (booleans and
floats refused), permutation of 1..9, all eight line sums, centre,
opposite pairs, canonical identity kept as a separate seat from magic;
(2) stave phasors exp(jφ), one stave per square row, cells weighted by
value × phasor with a spatial stagger of φ/360 pitch; (3) comb response
feedforward `1 + g·z^-D` / feedback `1/(1 − g·z^-D)` on the unit
circle, analytic peaks/notches, and the staggered comb
`(1/N)·Σ exp(jφ_k)·H_k(f)`; (4) non-convergence: static circular
dispersion `1 − R` plus the dynamic RMS step distance, whose exact
floor is the chord formula `sqrt(mean((2·sin(φ_k/2))²))`.

**Outputs** — dataclass reports, a JSON-serialisable `summarize()` dict,
and the CLI plate.

**Tolerances** — square arithmetic exact; float tests at 1e-9…1e-12;
convergence epsilon 1e-9 against a measured floor of ≈1.0199.

## Assignments and their reasoning (tier-marked)

- **Offsets 20/60/90** — commissioned. Separations 40/70/30 are all
  distinct, so no two staves mirror each other; mean phase ≈56.895°,
  near but not on the middle stave.
- **Stave delays (4, 9, 2)** — *constructed*, not attested: the canonical
  square's top row, chosen because three distinct delays keep the staves
  from collapsing into one comb and the square itself supplies them.
  Overridable per call.
- **Phase-to-pitch stagger φ/360** — *constructed* house mapping making
  the stagger visible on the lattice; no historical source is claimed.
- **Non-convergence verdict** — a theorem, not a sampling impression:
  each stave moves a chord of length `2|sin(φ/2)|` every step, so the
  RMS step distance is constant ≈1.019904 for 20/60/90, the state cycles
  with period lcm(18, 6, 4) = 36 steps, and it rests only if every
  offset is a whole number of turns. Static agreement (dispersion 0) is
  reported separately from dynamic convergence — three staves agreed at
  20° still march forever.

## Measured seats (2026-12-23 run)

- Square: magic ✓, canonical ✓, constant 15, total 45, centre 5,
  opposite pairs sum to 10.
- Resultant R = 0.878647, dispersion 1−R = 0.121353, mean phase 56.8948°.
- Step floor 1.019904 RMS at every step; period 36; **NON-CONVERGENT**.
- Staggered comb at DC (g=0.5, fs=48 kHz): |H| = 1.317970 (+2.398 dB),
  phase +56.895° — exactly `(1+g)·mean phasor`, as the tests derive.
- Tests: **26/26 pass** (`python3 -m unittest test_staggered_lattice -v`).

93 — Live, Love, and let Love, Live.
