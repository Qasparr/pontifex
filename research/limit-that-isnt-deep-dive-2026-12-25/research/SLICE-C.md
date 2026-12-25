# SLICE C — History/Context + Instrument Spec
## The Limit That Isn't — f(x, y) = x²y/(x⁴ + y²) at the Origin

**Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice).**
Date: XXV day of December, Dies Veneris, Sol in Capricorn,
Anno V:xii e.n. (2026 e.v.) · 93.
Classification: Enterprise • Educational • Research & Development ·
Method of Science, Aim of Religion.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved and
coined under the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause ·
SPDX: LicenseRef-EE-ARR-FR-1.2

---

## 1. Source, summarized — never reproduced

Source: PiFerret, Facebook post, 2026-12-24 23:51 EST,
https://facebook.com/61595600828120/posts/pfbid02ShJNTksmWTGcAGdXLAM2GtqxYzKfnzMNVbDNRQcqHnhT9ThHpAEP8VATpv5epNQml/
— credited in full per house announcement law (2026-12-25); no text,
frame, or artwork copied. In summary: the surface z = x²y/(x⁴ + y²)
has no limit at the origin although every straight-line approach
gives 0, because the parabola y = x² approaches at height 1/2.

This slice: (1) the history that made that sentence provable,
(2) a fail-closed instrument (`../limit_gate.py`, **27 tests, all
passing**, `python3 -m unittest discover -s tests -v`), (3) the
counted plate spec for the Twelve Tongues builder. No announcement,
no push — coordinator's seat.

**Inputs:** named path families with exact rational parameters;
history claims with sources. **Processes:** exact path-limit
arithmetic; epsilon-witness construction; source verification by web
search at each seat. **Outputs:** verdicts/refusals with
reasoning+proof+lift; this spec. **Tolerances:** none — exact
rational arithmetic; counts exact-integer.

## 2. The mathematics, seated once (all exact, all in the instrument)

- **Lines:** f(x, mx) = mx/(x² + m²) → 0 for every m; f(0, y) = 0.
  Every straight road reports 0.
- **Parabola family:** f(x, cx²) = c/(1 + c²) for every x ≠ 0 —
  constant along the path, not merely limiting. c = 1 gives **1/2**;
  c = −1 gives **−1/2** (the valley). Two paths, two values ⇒ joint
  limit **DNE**, proven.
- **Power paths y = cxᵏ:** limit 0 for every k ≠ 2 (k < 2: ratio
  ~ x²⁻ᵏ/c; k > 2: ratio ~ cxᵏ⁻²). k = 2 is the unique balancing
  seat, where y is of the same order as the denominator's x⁴ term
  squared-rooted. The trap is a scaling resonance, not a pathology
  zoo: exactly one exponent sees the ridge.
- **Bound:** |f| ≤ 1/2 everywhere (AM–GM: x⁴ + y² ≥ 2x²|y|),
  equality exactly on y = ±x². Bounded, line-continuous, and still
  no limit — three comforts, none sufficient.
- **Epsilon seat:** ε = 1/4 defeats L = 0 for every δ > 0: the point
  (t, t²) lies in every punctured δ-disk for small t and f = 1/2
  there. `epsilon_witness()` returns that point exactly for any
  offered δ. Path disagreement is the corollary; this is the
  definition failing in its own terms.
- **Weighted homogeneity:** f(tx, t²y) = f(x, y) — weights (1, 2),
  weighted degree 0. The function is constant along weighted rays,
  which is *why* the ridge reaches the origin at full height: zoom
  with the right weights and the picture never changes.

## 3. History — how the sentence became provable

### 3.1 Epsilon–delta: Bolzano, Cauchy, Weierstrass

The modern limit idea is credited to Bernard Bolzano (1817), who
introduced the basics of the epsilon–delta technique for continuous
functions; Cauchy's *Cours d'analyse* (1821) discussed variables,
infinitesimals, and limits, defining continuity via infinitesimal
change, with Grabiner's claim that his proofs used rigorous
epsilon–delta arguments; Weierstrass (1861) first gave the
epsilon–delta definition in the form written today and introduced
the lim notation; the arrow-under-lim typography is Hardy's
(*A Course of Pure Mathematics*, 1908). A secondary source dates
Cauchy's introduction of the symbols ε and δ to 1823, noting he
never specified δ as a function of ε, and that Bolzano's work was
not widely disseminated. Sources:
https://en.wikipedia.org/wiki/Limit_of_a_function ·
https://www.edgepedia.org/limit-of-a-function

The arc matters for this example: the definition that kills the
limit here is *static and quantified* — ∀ε ∃δ ∀points in the disk.
No motion, no "approach" intuition survives it, and that is exactly
why one parabola inside every disk is fatal while infinitely many
lines are not exculpatory. Quantifier order is the whole court.

### 3.2 The multivariable definition

The two-variable definition replaces |x − a| < δ with the punctured
disk 0 < √((x−a)² + (y−b)²) < δ, and in ℝⁿ with the norm ball
0 < |x − a| < δ (stated in this general form in current analysis
texts; e.g. https://www.socratopia.app/library/math-analysis-3-multivariable-en/chapter-4
and the OpenStax-lineage §14.2 at
https://math.libretexts.org/Courses/Misericordia_University/MTH_171-172%3A_Calculus_-_Early_Transcendentals_(Stewart)/14%3A_Partial_Derivatives/14.02%3A_Limits_and_Continuity).
One variable has two sides; the plane has a continuum of approaches,
and the definition demands one δ serving all of them at once.

**NOT-SEATED:** a single named inventor/date for the multivariable
epsilon–delta definition. Lift: a primary-source history (e.g. a
dated text first stating the disk definition) verified at its seat.
The desk prints no name here rather than a plausible one.

### 3.3 Classic textbook status of this example — verified seats

- **Stewart lineage, doubled variant:** "Example 5: Applying the
  Two-Path Test" with f(x, y) = 2x²y/(x⁴ + y²), Figure 14.12 —
  x-axis gives 0, parabola y = x² gives 1 — is quoted verbatim by a
  secondary solutions site:
  https://www.gauthmath.com/solution/1816676722850951/EXAMPLE-5-Applying-the-Two-Path-Test-Show-that-the-function-fx-y-frac-2x2yx4-y2-
  The factor 2 normalizes the ridge to height 1. **Edition/printing
  NOT-SEATED** (lift: title-page-verified copy); §14.2 "Limits and
  Continuity" seat is corroborated by the LibreTexts mirror above
  and lecture notes at https://math-213.vercel.app/Lectures/Lecture_11_14.2.html
  (which uses the same doubled variant as its "cautionary tale").
- **Undoubled variant (the source post's form, ridge 1/2):** the
  standard worked example in current open texts — e.g.
  https://teddyrookbook.com/math/calculus-3/multivariable-limits/
  ("Lines agree, but a parabola does not"; also graphs the doubled
  form's ridge 1 / valley −1),
  https://tutorialscenter.com/multivariable-calculus/limits-and-continuity-several-variables
  ("Worked example 3 (a trap)"),
  https://mathlessons.com/multivariable-calculus/limits-and-continuity-in-several-variables/
  and as the opening "monster" of an analysis chapter,
  https://www.socratopia.app/library/math-analysis-3-multivariable-en/chapter-4
- **Companion examples in the same seat, every text:** xy/(x²+y²)
  (lines already disagree: m/(1+m²)) taught first, then this
  function as the second, harder lesson (lines agree, curve
  disagrees), then x²y/(x²+y²) as the squeeze/polar existence proof
  (|f| ≤ r). The three form the canonical §14.2 triptych: disprove
  by lines, disprove despite lines, prove by uniform bound.

**OBJECTION (not a FAIL):** "this example was invented by [named
author]" — no source verified at this desk names an originator; it
is folk-canonical, older than its textbook seats. It prints as an
objection until a primary source seats it. Same for any claim that
a specific edition (Stewart 7th vs 8th vs 9th) first carried it.

### 3.4 Path-test pedagogy

The two-path test is taught, correctly, as a one-way instrument:
disagreement proves DNE; agreement proves nothing. Current texts
state the asymmetry explicitly — "Agreement along lines is evidence,
not proof" (teddyrookbook, above); "No finite list of paths can
prove a limit exists; only an inequality covering all points near
(a, b) can" (mathlessons, above); "Paths can only disprove"
(https://calculator-toolbox.com/apps/learn/calculus-stewart/multivariable-limits/).
The pedagogical sequence — axes, then lines y = mx, then the
denominator-guided guess y = x² ("try y = x² or x = y² when the
powers in the denominator differ") — is itself the lesson: the
denominator's exponents tell you which curve to test. That heuristic
is weighted homogeneity wearing work clothes (§3.6).

### 3.5 The polar-coordinate fallacy

In polar form f = r cos²θ sinθ / (r² cos⁴θ + sin²θ). For each
**fixed** θ, f → 0 as r → 0 — the line computation in polar
clothing, proving the same nothing. The fallacy is treating
"for each θ" as "uniformly in θ": θ may move with r, and along
y = x² one has θ ~ r, sin²θ ~ r², the apparent factor r cancels,
and f = 1/2 at every radius. A polar proof works only with a bound
|f| ≤ h(r), h(r) → 0, valid for all θ simultaneously; here
sup over θ at each small r is 1/2, so no such h exists. Verified
statements of the fallacy and the uniform-bound criterion:
https://www.socratopia.app/library/math-analysis-3-multivariable-en/chapter-4
("Common Misconception" seat) ·
https://learn.nydusfoundation.org/fa/learn/math/courses/u-calculus-3/limits-and-continuity-in-two-variables/print/
("Polar coordinates require a uniform angular bound").
Note the seductive half-truth in some study notes — "if θ survives,
the limit does not exist" (e.g.
https://fabric.so/p/proving-limits-exist-squeeze-theorem-and-polar-coordinates-math-163-section-142-study-notes-1JtdeJ3ukgykOCKhps0sat)
— **FAIL, proofed:** θ surviving in a *fixed-θ limit expression*
does prove DNE only when two fixed angles give two values; θ
surviving in the *unbounded factor* (our case) proves nothing by
itself — the proof is the moving-θ path. The slogan conflates the
two seats; the instrument keeps them separate
(`polar_fixed_angle_limit()` returns the fixed-θ value fenced with
`proves_joint_limit: False`).

### 3.6 Blow-up / weighted-homogeneity resolution

Substitute the chart y = x²u (the weighted blow-up chart for weights
(1, 2)): f = u/(1 + u²) exactly, for every x ≠ 0. The origin is
replaced by an exceptional divisor parametrized by u, and the
resolved function on it takes **every value in [−1/2, 1/2]** —
max 1/2 at u = 1 (the parabola), min −1/2 at u = −1, 0 at u = 0
(the x-axis) and as u → ±∞ (approaching the y-axis seat). One point
of the plane becomes a whole interval of heights; that interval
*is* the non-existence, made visible. Resolution does not create a
limit — it displays all path limits at once and explains the
line-blindness: every straight line y = mx has u = m/x → ±∞, so all
lines land on the same exceptional point at infinity, where the
resolved value is 0. Lines cannot distinguish what the chart
separates. Ordinary blow-up (y = xv, separating directions) is the
first step of singularity resolution generally — exceptional
divisor, strict/total transform, normal crossings
(https://dergipark.org.tr/tr/download/article-file/522550 ·
https://foolzone.com/play/hironaka-blow-up/part-1.html); weighted
blowing up is the modern refinement when ordinary blow-ups are too
coarse for the tangency (https://www.math.brown.edu/dabramov/PAPERS/Weighted-Log-slides.pdf).
This function is the calculus-class shadow of that theory: tangent
to the x-axis to second order, invisible to direction-separation,
fully resolved by one weighted chart.

### 3.7 Singularity-theory seat

The denominator's zero set x⁴ + y² = 0 is, over ℝ, just the origin;
over ℂ it factors as (y − ix²)(y + ix²) — two smooth branches
tangent to second order (the "touching" rung of the plane-curve
ladder: crossing y² − x², touching y² − x⁴, cusp y² − x³;
https://foolzone.com/play/hironaka-blow-up/part-1.html). The ridge
y = x² is the real trace of that tangency. Weighted-homogeneous
plane curve singularities and their resolution graphs are a studied
class (Hacettepe J. Math. Stat. 47(4), 2018, dergipark link above).
Seat verdict: this is not an exotic singularity — it is the simplest
weighted-homogeneous one, which is precisely why it fits in a
calculus textbook and why one chart resolves it.

### 3.8 Gâteaux vs Fréchet — the same gate, one floor up

Assign f(0,0) = 0. Every directional derivative exists:
D₍ₐ,ᵦ₎f(0) = a²/b if b ≠ 0, and 0 if b = 0. But the direction map
is not linear — D(1,0) = 0, D(0,1) = 0, yet D(1,1) = 1 — so there
is no Gâteaux derivative (which requires the directional map to be
a bounded linear operator), and since f is discontinuous at the
origin there is a fortiori no Fréchet derivative. Verified:
https://kamangir.school/uni-lectures/b06-differentiability/
("Counterexample 1", this exact function) ·
https://www.allisone.co.jp/note/mathematics/derivative/advanced/generalized-derivatives_en.html
(counterexample taxonomy; note the sharper cousin x³y/(x⁶+y²),
Gâteaux-differentiable with zero derivative yet discontinuous,
ridge on y = x³) · Fréchet ⇒ Gâteaux, converse false:
https://en.wikipedia.org/wiki/Fr%C3%A9chet_derivative
The pattern is identical to §3.4: direction-by-direction testimony
(lines / directional derivatives) versus uniform control (joint
limit / Fréchet). **NOT-SEATED:** coinage dates for "Gâteaux" and
"Fréchet" derivative at this desk (lift: primary-source check);
the implication structure above is verified, the chronology is not
printed.

## 4. Court — FAILs proofed inline, objections marked

| # | Claim | Verdict | Proof / lift |
|---|---|---|---|
| 1 | All straight lines give 0 ⇒ limit is 0 | **FAIL** | y = x² gives 1/2 at every x ≠ 0, inside every δ-disk (§2; `joint_limit_from_lines` refuses) |
| 2 | Fixed-θ polar limit 0 ⇒ joint limit 0 | **FAIL** | θ ~ r along y = x² keeps f = 1/2; no uniform-in-θ bound exists, sup_θ = 1/2 at each small r (§3.5) |
| 3 | "θ survives ⇒ DNE" as a general slogan | **FAIL** | Two fixed angles with two values proves DNE; an unbounded θ-factor alone proves nothing — the moving-θ path is the proof (§3.5) |
| 4 | f is continuous at origin (with f(0,0)=0) | **FAIL** | ε = 1/4, witness (t, t²), f = 1/2 in every δ-disk (`epsilon_witness`) |
| 5 | Directional derivatives all exist ⇒ Gâteaux/Fréchet | **FAIL** | D(1,1) = 1 ≠ D(1,0) + D(0,1) = 0; linearity fails, continuity already fails (§3.8; `gateaux_linearity_audit`) |
| 6 | Bounded + line-limits agree ⇒ limit exists | **FAIL** | |f| ≤ 1/2 (AM–GM) and all lines 0, yet DNE (§2) — boundedness is not convergence |
| 7 | A named author invented this example | **OBJECTION** | No primary source verified; folk-canonical. Lift: dated primary text |
| 8 | Stewart edition X first carried it | **OBJECTION** | §14.2 seat + doubled variant verified via secondary quote; edition NOT-SEATED. Lift: title-page-verified copy |
| 9 | Multivariable ε–δ has a single inventor/date | **NOT-SEATED** | Lift: primary-source history of the disk definition (§3.2) |

## 5. Instrument spec — `limit_gate.py` (the Path Gate)

Fail-closed, exact-rational, house code-annotation convention
(epigraph, Thelemic date 2026-12-25, 93, authorship, Scientific
Illuminism hypothesis→method→observation→result, MECHANISM/DOCTRINE
comments, closing motto; pattern seated by `physics_tree.py`).

**Inputs:** path dicts `{'kind': 'line'|'y_axis'|'power'|'blowup'|
'x_power', ...}` with int/Fraction parameters (floats refused —
a float changes the path before it is judged); δ > 0 for the
epsilon witness; direction vectors. **Outputs:** exact `Fraction`
path limits; verdict dicts; witness points; or `GateRefusal`
carrying reasoning/proof/lift. **Structural guarantee:** no code
path returns "limit exists" from path agreement — agreement raises
a refusal naming the uniform bound as its lift. The asymmetry is
compiled in, not commented in.

| Seat | Function | Returns / refuses |
|---|---|---|
| Function | `f(x, y)` | Exact value; refuses origin (0/0, with proof no value is forced) |
| Bound | `am_gm_bound()` | 1/2, attained on y = ±x² |
| Paths | `path_limit(path)` | Line/y-axis 0; power c/(1+c²) iff k = 2 else 0; blowup u/(1+u²); x_power 0; unknown kind / k ≤ 0 / float param refused |
| Verdict | `two_path_verdict(paths)` | DNE proven with witnesses if limits differ; **refuses** if all agree |
| Fallacy gates | `joint_limit_from_lines()`, `polar_fixed_angle_limit()` | Always refuse / fenced value with `proves_joint_limit: False` |
| Definition | `epsilon_witness(delta, epsilon=1/4)` | Exact point in the δ-disk with f = 1/2; bad ε/δ refused |
| Resolution | `weighted_invariance_check`, `blowup_chart_value(u)` | f(tx, t²y) = f(x, y); u/(1+u²) ∈ [−1/2, 1/2] |
| Derivative | `directional_derivative(a, b)`, `gateaux_linearity_audit()` | a²/b (b≠0); linearity FAIL proofed |
| Plate | `PLATE_COUNTS`, `assert_plate_counts()`, `calibration()` | Counted seats re-derived; printable numbers recomputed |

**Tests:** `../tests/test_limit_gate.py` — **27 tests, all passing**
(0.002 s). Coverage: exact ridge/valley heights; origin refusal
triple; float refusal; AM–GM bound on a rational grid; all path
families incl. off-balance exponents; bad-path refusals; DNE
verdict; agreement-refusal; polar fence; epsilon witness against
δ ∈ {1/2, 1/1000, 1e-9, 10}; weighted invariance; Gâteaux audit;
plate counts; calibration. Refusals are tested for their triple,
not merely for raising.

**House Arsenal seat (2026-12-14 vigilance):** the Path Gate is the
`gate_with_reasoning_and_proof` skill compiled into an instrument —
every refusal carries the triple, agreement-without-proof prints as
a refusal rather than a finding. Synergy: `assert_plate_counts()`
reuses the verify-built-is-wired pattern from `physics_tree.py`;
the epsilon-witness seat is a reusable template for any future
"limit/continuity" Deep Dive (offer δ, return defeating point).
No gain-of-function claim beyond that is made.

## 6. Plate visual spec — counted diagram, Twelve Tongues

Original house drawing by code; no source frame copied. Geometry
identical across all Twelve Tongues plates; only caption text seats
swap. Counts are data in `PLATE_COUNTS`, re-derived by
`assert_plate_counts()` — the builder may not re-decide them.

| Seat | Count | Reasoning (why this number, in this cell) |
|---|---:|---|
| Ring seats | **12** | Twelve Tongues ring, seats 1–12 |
| Anchor seat | **1** | Seat 13: the origin itself, plate centre — the point every road claims and none owns |
| Luminous points | **13** | 12 ring + 1 anchor, the house 13-ring; printed only because the code counts to it |
| Straight spokes | **12** | One per ring seat; every straight road testifies height 0 |
| Curved paths | **1** | The parabola y = x², height 1/2 — one curve outvotes twelve lines, because limits are not decided by vote |
| Height labels | **2** | "0" on the spokes, "1/2" on the curve — the two values whose disagreement is the theorem |
| Epsilon rings | **1** | One δ-disk ring; the curve pierces it at full height, the visual epsilon-witness |

**Geometry (normalized plate coordinates, origin top-left, y down):**

- Anchor (seat 13): centre (0.50, 0.50). Drawn as a hollow ring,
  not a filled disk — f is undefined there; the hole is honest.
  Annotation seat: "u/(1+u²) ∈ [−1/2, 1/2]" (the exceptional
  interval) in small type beneath, language-invariant symbols.
- Ring seats 1–12: radius 0.38 from centre, seat k at angle
  90° − 30°(k−1) (seat 1 at top, clockwise). Each seat a numbered
  node; tongue caption text sits outside the ring at its seat.
- Straight spokes: 12 straight segments, ring seat → anchor,
  flat (single weight, muted). Height label "0" placed once, on
  the seat-1 spoke midpoint — one label for twelve identical
  testimonies, counted in `height_labels`.
- Curved path: ONE parabola arc, drawn tangent to the horizontal
  through the anchor (tangent seat: between ring seats 3 and 4 on
  the right, i.e. the +x direction), curving away above the
  horizontal, entering the δ-ring and reaching the anchor's hollow
  centre without filling it. Drawn raised: heavier weight +
  height tag "1/2" at its midpoint, and a short vertical stem at
  the tag seat to read as elevation against the flat spokes.
  It must NOT align with any spoke — tangency to the horizontal
  *between* spokes is the visual statement that no straight road
  is this road. (Builder check: curve tangent angle at anchor
  equals the seat-3/4 bisector direction, 0° in plate coords
  after the y-down flip; assert in builder, count seats after.)
- Epsilon ring: circle radius 0.19 (half the ring radius) about
  the anchor, dashed, labelled "δ" — every smaller ring would
  serve the same proof; one is drawn, counted, and captioned as
  arbitrary ("for every δ").
- Equation seat: "z = x²y/(x⁴ + y²)" top centre, symbols only,
  identical on all twelve plates. Verdict seat: "limit DNE"
  rendered per tongue in the caption block, never as symbols.

**Text seats for the builder (per tongue):** T01 title, T02 verdict
line ("every straight road says 0 — the limit does not exist" in
the tongue), T03 spoke caption, T04 curve caption, T05 δ-ring
caption, T06 source credit line (PiFerret, 2026-12-24, full URL —
announcement law; credit by name with link). Symbols (equation,
0, 1/2, δ, u/(1+u²)) never translate. RTL tongues mirror caption
placement only, never geometry — the parabola's tangency side is
mathematics, not layout.

**Builder gates:** assert `PLATE_COUNTS` before drawing; count
drawn spokes = 12, curves = 1, labels = 2 after drawing; if a
tongue's caption cannot seat, report seat + tongue with
reasoning/proof/lift — do not shrink the diagram to fit text.

## 7. Open seats

- Stewart edition/printing of Example 5 — NOT-SEATED, lift in §4.
- Multivariable ε–δ inventor/date; Gâteaux/Fréchet coinage dates —
  NOT-SEATED, lifts in §3.2/§3.8.
- Any weighing/correspondence seat for this plate (13-ring, 1/2,
  DNE) is his pen; none asserted here.
- Final plate build, palette, per-tongue captions — coordinator /
  builder seat. This slice announces nothing and pushes nothing.

93 — Live, Love, and let Love, Live.
