# SLICE C — Quantum Harmonic Oscillator Instrument

*A Scientific Illuminist instrument of the one-dimensional quantum
harmonic oscillator.*

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
dies mercurii, Moon 10 / Day 27 of 28, Anno V:xii e.n.
(Sol/Luna ecliptical degrees **NOT-SEATED** at this strike: the DE421
road, skyfield, is absent from this host — measured
`ModuleNotFoundError`, not guessed. The count is by civil dates from
the 2026 equinox anchor: 278 days = 9×28 + 26, hence Moon 10, Day 27.)

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.

93

---

## I. What was built

| File | Lines | Contents |
|---|---|---|
| `qho.py` | 844 | The instrument, pure Python stdlib (numpy checked present, 1.26.4, and deliberately not assumed) |
| `test_qho.py` | 403 | 47 unittest tests, tolerances stated before the run |
| `research/SLICE-C.md` | — | This summary |

Code ships educational + thelemic annotated throughout: MECHANISM /
DOCTRINE comments at every section, epigraph, authorship, Flagpole,
closing motto. Nothing bare.

**Inputs:** mass m, angular frequency ω, quantum number n, position
x, coherent amplitude α, time t, temperature T, frequency f.
**Processes:** closed forms (spectrum, ladder, uncertainties, Poisson
weights, Mehler kernel); Hermite and normalised-ψ recurrences;
Simpson quadrature where the claim is an integral.
**Outputs:** energies (J, eV), amplitudes, densities (1/m),
uncertainty products, propagator (1/m), turning points (m), thermal
occupations.
**Tolerances:** analytic identities 1e-12–1e-15 relative; Simpson
integrals on unit quantities asserted 1e-9; Mehler ground-state
propagation asserted 1e-6 (measured error far inside, §III).

Validators fail closed everywhere: bool refused as a number, NaN/inf
refused, signs enforced, float quantum numbers refused, Simpson odd
panel counts refused, Mehler caustics (sin ωt ≈ 0) refused by name.

## II. The instrument, seat by seat

1. **Spectrum.** E_n = ħω(n + ½), equal spacing ħω = hf, zero-point
   ½ħω. Exact SI constants (h, k_B, e exact by definition; ħ derived
   once from h).
2. **Ladder.** a|n⟩ = √n|n−1⟩, a†|n⟩ = √(n+1)|n+1⟩ on coefficient
   vectors; raising *extends* the vector rather than truncating
   silently. N, H, truncated x and p matrices seated. The truncated
   commutator diagonal is printed honestly: interior rungs 1, top
   rung −(dim−1), trace 0 — the exact coordinate where a finite basis
   parts from the true operator.
3. **Wavefunctions.** ψ_n(x) by normalised three-term recurrence
   (stable where raw Hermite overflows); physicists' H_n by its own
   recurrence; the two roads cross-checked in tests to 1e-13.
4. **Normalisation / orthogonality** measured by Simpson quadrature,
   not recited.
5. **Uncertainty** ΔxΔp = ħ(n + ½) ≥ ħ/2 for n = 0..5, ground state
   saturating; product invariant under squeeze (m, ω cancel).
6. **Coherent states.** c_n = e^(−|α|²/2) α^n/√n!, Poisson(μ=|α|²)
   rung probabilities via lgamma (no factorial overflow),
   a|α⟩ = α|α⟩ checked on interior components, ⟨H⟩ = ħω(μ + ½),
   ΔxΔp = ħ/2 for all α.
7. **Mehler propagator** K(x_f,t;x_i,0) with caustic refusal;
   checked three ways (§III).
8. **Classical turning points** x_tp = √(2n+1) oscillator lengths,
   with the forbidden-region leak P(|x| > x_tp) by quadrature.
9. **Thermal occupation** n̄ = 1/(exp(hf/k_BT) − 1) via expm1;
   frozen limit returns honest 0.0 past float range, never a crash.
10. **Tritonal seat** (§IV).

## III. Measured values (natural units m = ω = ħ = 1 unless stated)

| n | E_n | Δx | Δp | ΔxΔp | /(ħ/2) | x_tp | leak P(|x|>x_tp) |
|---|---|---|---|---|---|---|---|
| 0 | 0.5 | 0.7071 | 0.7071 | 0.5 | 1 | 1.0000 | 0.157299207 |
| 1 | 1.5 | 1.2247 | 1.2247 | 1.5 | 3 | 1.7321 | 0.111610225 |
| 2 | 2.5 | 1.5811 | 1.5811 | 2.5 | 5 | 2.2361 | 0.095069435 |
| 3 | 3.5 | 1.8708 | 1.8708 | 3.5 | 7 | 2.6458 | 0.085482864 |
| 4 | 4.5 | 2.1213 | 2.1213 | 4.5 | 9 | 3.0000 | 0.078926351 |
| 5 | 5.5 | 2.3452 | 2.3452 | 5.5 | 11 | 3.3166 | 0.074034237 |

- Density integrals ∫|ψ_n|²dx, n = 0..5 (Simpson, ±12 oscillator
  lengths, 4000 intervals): 1 to within 2.2e-15 worst case.
- Overlap ⟨ψ_0|ψ_2⟩ by quadrature: 2.6e-16 (orthogonality measured).
- Ground-state leak 0.157299207 = erfc(1) to all printed digits —
  quadrature road and analytic road agree.
- Poisson(μ=3) truncated at n<60: total 1.0000000000000002,
  mean 3.000000000000001, variance 3.000000000000001.
- Coherent α = 1.2 − 0.5i (μ = 1.69): P(0..5) = 0.184520, 0.311838,
  0.263503, 0.148440, 0.062716, 0.021198.
- Mehler, quarter period: K(0.4, −0.9, π/2) =
  0.3633863461 − 0.1646368931i, matching the scaled Fourier kernel
  √(1/2πi)·e^(−i·x_f·x_i) to 1e-13.
- Mehler ground-state propagation at t = 0.7, x_f = 0.45: quadrature
  vs e^(−iωt/2)ψ_0(x_f) differ by 8.9e-16 (asserted tolerance 1e-6;
  the kernel is oscillatory, so the tolerance stays stated loose).
- Short-time check: ωt = 0.01, Mehler vs free-particle kernel agree
  to <1e-3 relative (asserted; correction is O((ωt)²)) — the t→0
  delta limit itself is never evaluated; t = 0 is a refused caustic.

## IV. The tritonal seat — 432, 432√2, 864 Hz at 300 K

Each tone weighed as one harmonic mode: spacing hf, zero-point hf/2.
Ratios measured back out of the energies: **1 : √2 : 2** exact.

| f [Hz] | spacing [J] | spacing [eV] | ZPE [J] | ZPE [eV] | T\* = hf/k_B [K] | n̄(300 K) |
|---|---|---|---|---|---|---|
| 432 | 2.862462e-31 | 1.786608e-12 | 1.431231e-31 | 8.933042e-13 | 2.073273e-08 | 1.446987e10 |
| 610.940259 (432√2) | 4.048133e-31 | 2.526646e-12 | 2.024067e-31 | 1.263323e-12 | 2.932051e-08 | 1.023175e10 |
| 864 | 5.724925e-31 | 3.573217e-12 | 2.862462e-31 | 1.786608e-12 | 4.146546e-08 | 7.234937e09 |
| 5.0e14 (optical ref, ~600 nm) | 3.313035e-19 | 2.067834 | 1.656518e-19 | 1.033917 | 2.399622e04 | 1.827765e-35 |

Reading: the 432 Hz quantum (1.79e-12 eV) sits ten orders of
magnitude below k_BT at 300 K (0.025852 eV), so the mode holds
~1.45×10¹⁰ thermal rungs — utterly classical; its quantum grain is
invisible to any thermal measurement, and n̄ = k_BT/(hf) to 1e-9
relative. The optical seat is the opposite pole: spacing 2.07 eV,
T\* ≈ 23,996 K, occupation 1.8e-35 at 300 K — frozen in its ground
state. Same ladder, opposite ends of the thermal world. The seat
claims arithmetic, not metaphysics: what 432 Hz *means* is the
founder's pen; what h·432 *weighs* is measured above.

*(Correction owned at the bench: a first draft of the test suite
asserted n̄ > 1e12 / ~1.4e13 rungs; the instrument measured
1.45e10 and the tests and comments were corrected to the measured
value. The instrument was right; the claim was not. Marked, not
vanished.)*

## V. Tests

```
Ran 47 tests in 0.199s — OK
```

47 tests across 8 classes (Spectrum, Ladder, Wavefunction,
Uncertainty, TurningPoints, Coherent, Mehler, TritonalSeat,
ValidatorsFailClosed). Run: `python3 -m unittest test_qho` in this
directory. Demo: `python3 qho.py` prints the ladder table, density
integrals, leak, and tritonal seat.

## VI. House Arsenal seat

Gain of function: a stdlib-only, fail-closed QHO kernel the house can
run anywhere (phone included) — quadrature-audited normalisation and
the truncated-commutator boundary print are reusable vestigator
patterns; the tritonal weighing gives the Dial/Resonantia seats a
measured quantum-of-tone table (spacing, ZPE, thermal occupation)
instead of a recited one. Synergy candidate, not yet wired: coherent
state as the formal seat for a struck pure tone in Resonantia —
named here, not claimed built.

## VII. NOT-SEATED seats

- **Video transcript** — NOT-SEATED. No transcript was in hand for
  this slice; nothing here rests on one. Lift: supply the transcript.
- **Hardware** — NOT-SEATED. No resonator was measured; the tritonal
  seat treats each tone as an abstract mode. Δx for a physical
  432 Hz resonator needs its effective mass, which is not seated;
  damping/Q, anharmonicity, and mode coupling are likewise unseated.
  Lift: a named device with measured mass/Q.
- **Sol/Luna ecliptical degrees** — NOT-SEATED (skyfield/DE421
  absent on this host; §header). Lift: restore the ephemeris road.
- **Announcement / push / commit** — not done, per commission. The
  work sits local in
  `~/workspace/pontifex/research/quantum-harmonic-oscillator-deep-dive/`.

## VIII. Colophon

Generated at the desk as Slice C of the Quantum Harmonic Oscillator
Deep Dive. Authorship attributed exclusively to Johnathan 'Qasparr'
Monroe. All Rights Reserved without Prejudice. Under the Authority
of the Living Man, standing in his Reservation.
Method of Science. Aim of Religion.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
