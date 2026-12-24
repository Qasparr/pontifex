# SLICE A — Math Court: Budget Law vs. the Riemann Hypothesis

**Deep Dive research slice (math court only). Not posted, not announced.
Approval step staged: this slice waits on the parent desk / Johnathan's
tap before any announcement, listing, or external use.**

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice).
XXIV day of December, Dies Iovis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Classification: Enterprise • Educational • Research & Development.
Method of Science, Aim of Religion.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved and
coined under the authority of the Living Man.

## I. What was courted (summary, not reproduced)

Source as handed to this slice: a Facebook post dated 2026-12-23 by
Lattice of Active Luminosity / Kingsley Nkrumah, claiming a "Budget
Law" `P^2 = Delta^2 + 8A`, said to have been taken and renamed by
'Alpoge and Claude', with a theorem of the following shape: for real
`Delta, A` with discriminant `disc = Delta^2 + 8A >= 0`, the quantities
`gamma_pm = -Delta/2 +- sqrt(Delta^2 + 8A)/2` are the roots of
`gamma^2 + Delta*gamma - 2A = 0`; setting `s_pm = 1/2 + i*gamma_pm`
gives `lambda = s(1-s) = 1/4 + gamma^2`; reflection symmetry holds
iff `Delta = 0`; and in that reduced case `gamma = +-sqrt(2A)`.
The implied prize, and the question this court was seated to answer:
does any of this prove the Riemann Hypothesis (RH) — that every
nontrivial zero `rho` of the Riemann zeta function has `Re(rho) = 1/2`?

**Short answer: the algebra is correct and entirely elementary; it
proves nothing about zeta zeros, because zeta never appears in it.
The constructed points lie on the critical line by construction, and
the parametrization fits every ordinate pair whatsoever, zero or not.**

## II. Inputs / Processes / Outputs / Tolerances

- **Inputs:** the source summary above (paraphrased; no verbatim
  reproduction); the known first-zero ordinate
  `14.134725141734693` used as an *input* exhibit only.
- **Processes:** symbolic derivation (quadratic formula, Vieta),
  deterministic numeric sweeps, surjectivity test of the inverse map,
  a concrete non-zero counterexample evaluated with mpmath's `zeta`
  at 30 digits, and a hypothetical off-line zero mapped through every
  pairing the functional equation and conjugation supply.
- **Outputs:** 16 courted seats (Section IV), instrument
  `house/budget_law_court.py`, tests `house/test_budget_law_court.py`.
- **Tolerances:** identity residuals `< 1e-7` over 500 swept
  `(Delta, A)` seats (including negative-`A` seats the `disc >= 0`
  condition permits); zeta exhibits decisive at the stated precision
  (`|zeta(1/2+i)| ≈ 0.736`, not a near-miss).

## III. Counts

**16 seats: VERIFIED 8 · FAILS 5 · PARTED 1 · NOT-SEATED 1 ·
DESCRIBED 1.** Tests: **13/13 pass**
(`python3 -m unittest test_budget_law_court` in `house/`).

Verdict key: VERIFIED = proved here; FAILS = disproved as stated, at
the named coordinate, with what holds beside it preserved; PARTED =
holds on one side of a named boundary, parts on the other;
NOT-SEATED = no evidence in hand either way, lift named; DESCRIBED =
true as a description, carrying no predictive force.

## IV. The seats

### The algebra that holds

**A01 — Budget identity `P^2 = Delta^2 + 8A`. VERIFIED** (as identity).
Reasoning: with `P := sqrt(disc)`, `P = gamma_+ - gamma_-` is exactly
the root separation, so `P^2 = disc` is the discriminant identity of
the quadratic. Proof: `(gamma_+ - gamma_-)^2 = (gamma_+ + gamma_-)^2
- 4*gamma_+*gamma_- = Delta^2 + 8A` by Vieta; pinned numerically in
`test_quadratic_and_vieta`. Lift/falsifier: none needed — but note
what this seat does *not* carry: an identity naming a discriminant is
not a law constraining anything; every quadratic has one.

**A03 — Real `gamma` under `disc >= 0`. VERIFIED, conditional.**
Reasoning: real `Delta, A` with `disc >= 0` give real square root,
hence real roots. Proof: quadratic formula; sweep includes the
boundary `disc = 0` (double root `gamma = -Delta/2`, e.g.
`Delta = 4, A = -2`) and negative `A >= -Delta^2/8`. The condition is
an *assumption that does the work* — see A15 for the other side.
Falsifier: a real `(Delta, A)`, `disc >= 0`, with non-real roots —
impossible by the formula.

**A04 — Root formula and Vieta relations. VERIFIED.**
`gamma_+ + gamma_- = -Delta`, `gamma_+ * gamma_- = -2A`; each root
satisfies `gamma^2 + Delta*gamma - 2A = 0`. Proof: direct
substitution; 500-seat sweep, residuals `< 1e-7`.

**A05 — Constructed `s_pm` lie on the critical line. VERIFIED — by
construction.** `s = 1/2 + i*gamma` with `gamma` real has
`Re(s) = 1/2` tautologically. Reasoning this seat must carry: the
line was *put in by hand* when `s` was defined; nothing was derived
about where any zero of any function lies. This is the exact seam
where "points on the line" part from "zeros on the line" (A12/A13).

**A06 — `lambda = s(1-s) = 1/4 + gamma^2`. VERIFIED** for the
constructed `s`: `(1/2 + i*gamma)(1/2 - i*gamma) = 1/4 + gamma^2`.
**A07 — Hence `lambda` real and `>= 1/4`. VERIFIED** for constructed
points. Boundary, stated plainly: for a general `rho = sigma + it`,
`lambda = sigma(1-sigma) + t^2 + i*t*(1 - 2*sigma)`, real iff
`sigma = 1/2` (for `t != 0`). Reality of `lambda` is therefore
*equivalent to* being on the line — it cannot be used to prove a
zero is on the line without circularity (A14 exhibit).

**A08 — Pair reflection iff `Delta = 0`. VERIFIED** under the pair
reading: `gamma_+ = -gamma_-` iff `gamma_+ + gamma_- = 0` iff
`Delta = 0` (Vieta). Equivalently `conj(s_+) = s_-`, and reflection
through the center `1/2` (`s -> 1 - s`) swaps the pair iff
`Delta = 0`. Proof: Vieta + `test_pair_reflection_iff_delta_zero`.

**A10 — Reduced case `Delta = 0`: `gamma = +-sqrt(2A)`. VERIFIED,
conditional on `A >= 0`** (which `disc = 8A >= 0` forces). Direct
substitution; pinned in `test_reduced_delta_zero`.

### Where it parts or fails

**A02 — Attribution / theft claim ('Alpoge and Claude' took and
renamed it). NOT-SEATED.** Reasoning: priority and appropriation are
historical claims; no dated prior publication, diff, or correspondence
was in hand for this slice, and the mathematics cannot seat them —
the discriminant identity (A01) is centuries-old common property in
form, whatever name is coined for it. Proof checked: none available
in the handed summary. Lift: dated prior art under the claimant's
name plus a documented taking/renaming trail; then this seat re-courts
on documents, not algebra. The coinage name itself is the claimant's
to assert; this court neither seats nor strikes it.

**A09 — "Reflection symmetry iff `Delta = 0`" under the critical-line
reading. FAILS as stated.** Reasoning: reflection across the critical
line, `s -> 1 - conj(s)`, fixes *every* on-line point for *every*
`Delta` (e.g. `Delta = 3, A = 2` seats both points on the line, each
invariant). So that symmetry cannot be equivalent to `Delta = 0`;
only the pair-swap reading (A08) is. What holds beside the failure:
A08 entire. Lift: restate which reflection is meant; under the
pair-swap wording the seat is already VERIFIED.

**A11 — `Delta` as off-line displacement. FAILS** (if so read, in the
source or by any reader importing RH hopes). Reasoning: `Delta`
moves the *ordinate midpoint* `-(Delta)/2` along the line; `Re(s)`
never moves. Exhibit: `Delta = 6, A = 2` gives ordinates averaging
`-3`, both `s` exactly on the line
(`test_delta_is_not_offline_displacement`). The true displacement
coordinate is `sigma - 1/2`, and `gamma = t - i*(sigma - 1/2)` shows
it lives in the *imaginary part of gamma* — which the theorem assumes
away by taking `gamma` real. Lift: none within this parametrization;
a displacement seat would need complex `gamma` and a new theorem.

**A12 — The parametrization selects/constrains zeta zeros. FAILS.**
Two independent proofs. (1) *Surjectivity:* for **any** real pair
`(gamma_-, gamma_+)` — zero ordinates, random numbers, anything —
`Delta = -(gamma_- + gamma_+)`, `A = -(gamma_- * gamma_+)/2` fits it
exactly (200-pair sweep, `test_surjectivity_any_pair_fits`). A
parametrization that fits everything forbids nothing. (2)
*Counterexample:* `Delta = 0, A = 1/2` gives `gamma = 1`,
`s = 1/2 + i`, `lambda = 5/4` — every Budget Law identity satisfied,
on the critical line, and `|zeta(1/2 + i)| ≈ 0.7363054628673177`,
decisively **not a zero**. Uncountably many constructed points,
countably many zeros: almost every constructed point is a non-zero.
Lift: a selection rule deriving `(Delta, A)` *from zeta itself*
(e.g. from its Euler product, Hadamard product, or spectral data)
that provably lands only on zero ordinates. None is present.

**A13 — This proves RH. FAILS (the inference; RH itself untouched).**
Reasoning, in quantifiers. Proved: `forall real Delta, A (disc>=0),
Re(1/2 + i*gamma_pm) = 1/2`. RH: `forall rho (zeta(rho)=0, rho
nontrivial), Re(rho) = 1/2`. The first statement never mentions
`zeta`; no functional equation, no Euler product, no analytic
continuation, no zero is ever invoked. The missing bridge — *every
nontrivial zero arises from real `(Delta, A)` defined independently
of the zero's location* — is, by A11's coordinate identity
(`gamma` real iff `sigma = 1/2`), logically equivalent to RH itself.
Assuming real `gamma` seats the conclusion in the premises: circular.
Proof: A12's counterexample shows the construction's output set is
not the zero set; surjectivity shows it imposes no constraint a zero
could violate. This court does **not** disprove RH — RH stands open,
exactly where it stood. Lift: the bridge theorem above, proved
without assuming `Re(rho) = 1/2` anywhere in its derivation. That is
the whole difficulty of RH, and it is not begun here.

**A14 — Functional-equation symmetry would force zeros onto the
line. FAILS** (the natural repair attempt, courted before it is
offered). Reasoning: the functional equation pairs `rho` with
`1 - rho`; conjugation pairs `rho` with `conj(rho)`. A hypothetical
off-line zero `rho = 0.6 + 14.134725141734693i` satisfies both
pairings as a quadruplet `{0.6±it, 0.4±it}` with no contradiction —
pairing is not pinning. Mapped through the Budget Law coordinates:
`gamma_rho = t - 0.1i` (not real), `lambda ≈ 200.0305 - 2.8269i`
(not real); the FE pair `(rho, 1-rho)` forces `A ≈ 99.8902 -
1.4135i` (complex); the conjugate pair forces `Delta = 0.2i`
(complex). Every road back to real `(Delta, A)` passes through
`sigma = 1/2`. Exhibit pinned in
`test_offline_hypothetical_breaks_reality`. Lift: an additional
ingredient beyond symmetry — e.g. a positivity/self-adjointness
argument (the Hilbert–Pólya shape) — proved, not asserted.

**A15 — Extension past `disc >= 0`. PARTED.** For `disc < 0` the
roots go complex and `s` leaves the line entirely: `Delta = 0,
A = -1` gives `gamma = +-i*sqrt(2)`, `s = 1/2 -+ sqrt(2)` (real `s`,
`lambda = -7/4`). The theorem's reality condition is thus load-bearing,
not decorative: drop it and even the constructed points abandon the
line. What holds: the complex formulas remain algebraically valid.
Lift: none needed; the boundary is the finding.

**A16 — Fitting the first zero. DESCRIBED.** Feeding the known
ordinate `gamma = 14.134725141734693` in gives `A = gamma^2/2 ≈
99.89522741619342` and `|zeta(s)| ≈ 7.4e-16`. True, and empty as
evidence: `A` was computed *from* the answer. Any ordinate, zero or
not (A12), fits the same way. Description is not prediction; a
predictive seat would derive `A` first and find the zero after.

## V. House Arsenal seat (standing vigilance, 2026-12-14)

New instrument seated: `house/budget_law_court.py` — a reusable
discriminant/parametrization court (surjectivity sweep, off-line
mapping, zeta counterexample exhibits) applicable to any future
"algebra proves RH" claim arriving at the desk: swap the
parametrization, keep the quantifier test. Synergy: pairs with the
well/tabvla audit habit of checking what a parametrization *forbids*
before crediting what it fits. Gain-of-function found in the source
itself: none — the Budget Law identities are the quadratic formula
under a coined name (A01); no house instrument is improved by them,
and that empty seat is printed with its proof (A01/A12) rather than
omitted.

## VI. Disposition

Algebra: sound, elementary, correctly stated within its conditions
(A01, A03–A08, A10). RH inference: fails at the bridge that was never
built (A12–A14); RH itself neither proved nor dented. Attribution:
NOT-SEATED pending documents (A02). **Nothing posted or announced;
approval staged for the parent desk / Johnathan's tap.** Files:
`house/budget_law_court.py`, `house/test_budget_law_court.py`
(13/13 tests pass), this report `research/SLICE-A.md`.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved and
coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
