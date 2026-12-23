# SLICE A — Nabla Operators: Claim Court

**Object:** Facebook reel https://www.facebook.com/reel/1917258202870031/ by Mathemetica, dated 2026-12-20 in the commission.
**Evidence boundary:** Caption summary supplied in the commission; video transcript only “I”. Therefore the *mathematics in the caption summary* is courted below, while any more specific claim made only in the video is **NOT-SEATED** — neither verified nor refuted here. No wording below is presented as a verbatim transcript.
**Date of court:** 2026-12-23.

## Verdict key

- **VERIFIED** — holds as stated, within explicitly named regularity/domain coordinates.
- **PARTED** — holds on one side of a named coordinate (dimension, convention, regularity) and fails or reverses on the other.
- **DESCRIBED** — a sound pedagogical description/count, not a theorem with that exact boundary.
- **NOT-SEATED** — evidence in hand does not seat the claim.
- **FAILS** — false as stated, with a counterexample/falsifier.

## Frozen claims (from caption summary, not transcript)

| ID | Frozen claim | Verdict |
|---|---|---|
| A0 | Specific claims in the video beyond the caption summary | **NOT-SEATED** |
| A1 | Four operators, one symbol: nabla ∇ gives gradient, divergence, curl, Laplacian | **DESCRIBED / PARTED** |
| A2 | Gradient points uphill, is perpendicular to contours, and its length is the slope | **VERIFIED** (with regularity + nonzero coordinates) |
| A3 | Divergence is net outward flux per area | **PARTED** — 2D yes; 3D per volume |
| A4 | A paddle wheel spins at half (∇×v)·k̂ | **VERIFIED** (ideal infinitesimal wheel, axle k̂, v a velocity) |
| A5 | Laplacian compares a point with its neighbours; positive = pit, negative = hill | **PARTED** — neighbour sign verified under ∇²=∇·∇; reversed under geometer sign; “pit/hill” ≠ guaranteed local extremum |

**Counts:** 6 seats total (A0–A5): VERIFIED 2, PARTED 2, DESCRIBED/PARTED 1, NOT-SEATED 1, FAILS 0 as whole claims. Sub-claim failures are recorded inside A1, A3, A5 rather than hidden by the headline verdict.

---

## A0 — Video-specific claims

**Verdict: NOT-SEATED.**
**Reasoning/proof:** The commission states the transcript is only “I” and the caption summary is the evidence. A caption summary cannot seat exact video wording, examples, sign conventions, or dimension choices.
**Falsifier / lift:** A full transcript, frames with legible formulae, or the creator’s text would seat A0 and could move A1/A3/A5 (e.g. if the reel explicitly says “in 2D” for divergence, or defines Δ with the opposite sign).

## A1 — “Four operators, one symbol nabla”

**Verdict: DESCRIBED / PARTED.**
**Coordinates:** ∇ = (∂x, ∂y, ∂z) in Cartesian coordinates. Three *first-order* applications: ∇f (gradient, scalar→vector), ∇·F (divergence, vector→scalar), ∇×F (curl, vector→vector, intrinsically 3D in this cross-product form). The Laplacian ∇²f = ∇·(∇f) is a *second-order composition* of two of them, not a fourth independent first-order use. Sources state the three-operation structure and then build the Laplacian as divergence-of-gradient [1][2][3].
**Where it parts:** As a teaching count (“four famous operators written with ∇”) it is accurate. As a claim that ∇ has exactly four uses, it fails: directional derivative û·∇, tensor gradient ∇v (Jacobian), ∇×∇×F, advection (v·∇), etc. also use the symbol.
**Falsifier:** Exhibit (v·∇)v in Navier–Stokes — a ∇-operator outside the four. Conversely, a stated scope “the four in this reel” would make the count exact by scope.
**Reasoning for the assignment:** The caption’s four are the canonical vector-calculus quartet; the parting is order/composition, not usefulness.

## A2 — Gradient: uphill, perpendicular to contours, length = slope

**Verdict: VERIFIED**, coordinates: f differentiable at the point; for a *direction* and a smooth contour tangent, ∇f ≠ 0; slope means rate of change per unit horizontal/input distance in the steepest direction, i.e. max over unit u of D_u f.
**Proof:** D_u f = ∇f·u = ‖∇f‖cosθ. Maximum at θ=0 gives direction ∇f and value ‖∇f‖; θ=90° gives 0, i.e. no first-order change along the contour, so ∇f ⊥ contour tangent (equivalently ∇f·T=0 from differentiating f(x(t),y(t))=const) [4][5].
**Check:** f=x²+y² at (1,0): ∇f=(2,0), length 2; contour x²+y²=1 has vertical tangent there; uphill is +x. At (0,0), ∇f=0: length/slope 0 still holds, “points uphill” has no direction — the nonzero coordinate matters.
**Parting edges (not failures of the seated claim):** (i) “Slope” is not rise/run angle tan⁻¹‖∇f‖ unless that conversion is stated; ‖∇f‖ itself is the steepest rate. (ii) In curvilinear coordinates / on a manifold, components acquire metric factors; the geometric statement survives with the metric gradient. (iii) Non-differentiable f (e.g. f=|x|) has no gradient at the crease.
**Falsifier:** A differentiable f and unit u with D_u f > ‖∇f‖, or a regular contour point with ∇f·T ≠ 0, would kill it. Cauchy–Schwarz forbids the first.

## A3 — Divergence: “net outward flux per area”

**Verdict: PARTED by dimension.** This is the sharpest coordinate in the slice.
**2D side — VERIFIED:** For F=(P,Q) in the plane, ∇·F = ∂xP+∂yQ = lim (net outward flux through boundary)/(enclosed **area**). MIT’s control-volume derivation: 2D outflow/depth = divergence × d(area) [6]; plane-field treatments state outward flux per unit area explicitly [7].
**3D side — FAILS as stated:** For F in space, ∇·F = lim_{V→0} (1/V)∮ F·n̂ dA — net outward flux per unit **volume**, not per area [8][9]. MIT: 3D outflow = divergence × d(volume) [6]. Dimensional analysis is the quick proof: flux [F]·L² divided by area gives [F], but divergence has units [F]/L; divided by volume gives [F]/L. For velocity, divergence is 1/time either way only because the 2D flux is per unit depth.
**Check:** F=(x,y,z): ∇·F=3. Flux through a small sphere radius r is 3·(4/3πr³); flux/volume→3, flux/area→r→0. “Per area” would report 0 at the point — wrong.
**Likely caption coordinate:** If the reel’s picture is a 2D box, “per area” is correct and should be printed with “in 2D; per volume in 3D.” If the reel presents 3D fields, the phrase needs correction.
**Falsifier / lift:** Seated evidence the reel scopes itself to 2D lifts the 3D objection for that reel (the general statement remains parted).

## A4 — Curl and the paddle wheel: spin = ½(∇×v)·k̂

**Verdict: VERIFIED**, coordinates: v is a velocity field; wheel is infinitesimal/ideal, axle along k̂ (here the z-axis), spin is angular velocity about that axle (signed, right-hand rule); field differentiable at the point.
**Proof:** (∇×v)·n̂ = lim (circulation around small loop ⊥ n̂)/(loop area) [9]. A rim of radius r has circulation Γ≈(∇×v)·n̂·πr²; mean tangential speed Γ/(2πr); angular velocity = that divided by r = ½(∇×v)·n̂ [10]. Calibration: rigid rotation v=ω(−y,x,0) has ∇×v=(0,0,2ω), and a wheel in it turns at ω = half the curl [10][11]. Independent symbolic check in this court: curl_z of ω(−y,x) = 2ω.
**Coordinates that matter:** (i) The half is not optional and not a convention — dropping it doubles the spin. Vorticity is defined as the full ∇×v, hence “vorticity = twice local angular velocity.” (ii) Only the component along the axle spins that wheel; axle ⊥ ∇×v gives zero spin, axle ∥ ∇×v gives maximal ½‖∇×v‖. The caption’s ·k̂ is therefore exactly the right projection for a flat (xy-plane) wheel. (iii) Curved streamlines ≠ curl: potential vortex v=(−y,x)/(x²+y²) has ∇×v=0 away from origin (wheel does not spin), while straight shear v=(y,0) has curl_z=−1 (wheel spins clockwise) [11]. Any reel wording equating “swirly-looking” with curl would part here; the caption summary does not make that claim.
**Falsifier:** Rigid rotation is the killing test: any formula giving wheel spin ≠ ω for v=ω(−y,x) fails.

## A5 — Laplacian: neighbour comparison; positive pit, negative hill

**Verdict: PARTED — by sign convention, and by “pit/hill” strength.**
**Analyst/physics convention ∇²f = ∇·∇f = f_xx+f_yy+f_zz — neighbour sign VERIFIED:** ∇²f(p) measures neighbourhood-average minus centre, scaled: average over small sphere radius R minus f(p) ≈ R²/(2n)·∇²f(p) in n dimensions [12]. Hence ∇²f>0 ⇒ centre below neighbour average (pit-like), ∇²f<0 ⇒ centre above average (hill-like), ∇²f=0 ⇒ balanced/harmonic to second order [13][14]. Checks: f=x²+y² ⇒ ∇²f=4>0 (pit); f=−(x²+y²) ⇒ −4<0 (hill).
**Geometer/Hodge convention Δ = −∇·∇ — sign REVERSED:** There is no single standard sign; Δ=−Σ∂² makes the Laplacian nonnegative (eigenvalues ≥0), while Δ=+Σ∂² is negative semidefinite [12][15]. Under Δ=−∇², positive means hill-like. A reel (or textbook) that writes Δ without defining it has an unseated sign until the convention is printed. Physics usage in Poisson ∇²V=−ρ/ε₀ and heat ∂_t T=α∇²T follows the analyst sign [13]; spectral geometry/graph-Laplacian contexts often flip it.
**“Pit/hill” is weaker than local min/max — sub-claim FAILS if read as extremum:** f=2x²−y² has ∇²f=2>0 at the origin but is a saddle, not a pit; f=−2x²+y² has ∇²f=−2<0 and is also a saddle (symbolic check in this court). Positive Laplacian says “below the *average* of neighbours,” not “below *every* neighbour.” Likewise a true local min forces ∇²f≥0 (necessary), but ∇²f>0 does not force a local min (not sufficient).
**Falsifier:** The saddle pair above kills the extremum reading; a text defining Δ=−∇·∇ kills the sign reading *for that text* while leaving the analyst-convention statement intact.

---

## Cross-cutting coordinates for the Deep Dive

1. **Dimension is a seat, not a footnote:** divergence per area (2D) vs per volume (3D); curl as scalar (2D, =z-component) vs vector (3D); gradient contour (2D level curve) vs level surface (3D). The caption mixes a 2D-flavoured divergence phrase with a 3D-flavoured (∇×v)·k̂ projection — print the dimension at each operator.
2. **Regularity:** all four operators as stated need differentiability (Laplacian: twice). Identities ∇×∇f=0 and ∇·(∇×F)=0 additionally need equality of mixed partials (C² suffices).
3. **Type discipline:** scalar→vector (grad), vector→scalar (div), vector→vector (curl), scalar→scalar (Laplacian on scalars; on vector fields ∇²F is componentwise in Cartesian coordinates only — in curvilinear coordinates it is not).
4. **House Arsenal seat (standing order):** No new house instrument is created by this slice. Synergy found: the dimension/sign coordinates above are exactly the kind of boundary-coordinate reporting the house zero-point method requires, and A3/A5 are reusable “parting-point” examples for pontifex/teaching tables — each assignment above carries its reasoning inline per standing rule. Gain-of-function candidate, not built here: a one-page ∇ operator card with dimension + sign-convention seats printed, so “per area” and Δ-sign can never travel unseated. Empty beyond that, with proof: no code, font, or device claim was in the commission.

## Sources

1. Del operator — three operations (gradient/divergence/curl) from one symbol: https://en.wikipedia.org/wiki/Del
2. Gradient, divergence, curl; Laplacian as ∇·(∇f): https://www.huntsvilleengineers.com/math/gradient-divergence-and-curl
3. Nabla symbol uses incl. ∇²: https://www.useoctree.com/blog/nabla-symbol-meaning-how-to-type
4. Khan Academy, gradient: steepest ascent, magnitude = slope, ⊥ contours: https://en.khanacademy.org/math/multivariable-calculus/multivariable-derivatives/partial-derivative-and-gradient-articles/a/the-gradient
5. Gradient derivation D_u f=∇f·u, max ‖∇f‖, ∇f·T=0: https://interactiveprimer.com/concepts/mathematics/calculus/multivariable/the-gradient
6. MIT Unified Engineering math review: 2D outflow = div × d(area); 3D outflow = div × d(volume): https://ocw.mit.edu/courses/16-01-unified-engineering-i-ii-iii-iv-fall-2005-spring-2006/3f93639e0916cee73c9d587aadf75db2_f07mathdivcurl_fall.pdf
7. Plane divergence as outward flux per unit area; curl/2 paddle wheel: https://mathatlas.app/vector-calculus/greens-theorem
8. Divergence as net outward flux per unit volume, limit definition: https://beta.fermi.ai/wiki/aq-em-divergence
9. Divergence/curl coordinate-free limits (flux/volume; circulation/area): https://www.socratopia.app/library/physics-tt-math-methods-1-en/chapter-4
10. Paddle-wheel derivation ω=½(∇×v)·n̂; rigid-rotation calibration: https://www.socratopia.app/library/physics-tt-math-methods-1-en/chapter-4
11. Curl, paddle wheel half, shear/vortex counterexamples: https://flowlabcourse.com/vector-calculus/curl-and-vorticity
12. Laplace operator definition, neighbour-average limit, sign conventions (no single standard): https://en.wikipedia.org/wiki/Laplace_operator
13. Laplacian neighbour comparison, positive valley / negative peak, Poisson/heat: https://beta.fermi.ai/wiki/aq-em-laplacian-and-second-derivatives
14. Laplacian as comparison with neighbours, sign reading: https://www.socratopia.app/library/physics-tt-math-methods-1-en/chapter-7
15. Analyst vs geometer sign, eigenvalue flip: http://jovanaeducation.com/guides/g2-gan-4

*Method note: web sources above were read via search results on 2026-12-23; algebraic checks (rigid-rotation curl, radial divergence, Laplacian pit/hill/saddle values) were recomputed symbolically in this court and agree with the cited statements.*
