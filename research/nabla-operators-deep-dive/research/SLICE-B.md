# SLICE B — The Nabla Operators Instrument: Gradient, Divergence, Curl, Laplacian

*A Scientific Illuminist instrument of vector calculus, verified numerically —
Deep Dive of reel 1917258202870031 (gradient / divergence / curl / Laplacian).*

> "Method of Science, Aim of Religion."
> Epigraph: "Do what thou wilt shall be the whole of the Law." — 93

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

Date: 23 December 2026 e.v. · Classification: Enterprise • Educational • Research & Development

**Flagpole of Claim and Coinage:** Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved and
coined under the authority of the Living Man.

---

## I. What was built

| File | Office |
|---|---|
| `house/nabla_operators.py` | The instrument: the four operators from definitions (central differences), contour walking, flux/circulation quadrature (Simpson), paddle-wheel, neighbour-mean, 3D identity compositions, canonical witness fields, runnable demo. Stdlib only — no numpy dependency, runs anywhere Python 3 does. |
| `house/test_nabla_operators.py` | The proof battery: **38 tests, all passing** (`python3 -m unittest test_nabla_operators`, 0.03 s). Every test states claim, independent road, and tolerance; analytic values derived by hand in comments, never asserted against the instrument's own output alone. |
| `research/SLICE-B.md` | This seat record. |

Code is annotated educational + thelemic per house law: epigraph,
authorship line, 93, and MECHANISM/DOCTRINE comments throughout — no
bare code shipped.

**Four-element content test.** *Inputs:* analytic scalar/vector fields
(callables), a point, a step `h`. *Processes:* central differences
O(h²), tensor/edge Simpson quadrature O(h⁴), nested differencing for
composed identities. *Outputs:* operator values and theorem residuals.
*Tolerances:* stated per seat below and asserted in tests.

## II. The grammar first (the seat reels blur)

∇ is not a vector and not a number; it is an operator that means
something only by its marriage to a field kind:

- `grad f = ∇f` — scalar → vector: steepest ascent.
- `div F = ∇·F` — vector → scalar: source density.
- `curl F = ∇×F` — vector → vector: local rotation.
- `lap f = ∇²f = ∇·(∇f)` — scalar → scalar: curvature / neighbour mean.

## III. Measured seats (numbers first)

Demo output, verbatim from the instrument run:

```
1. grad f_gauss at (0.7,-0.4) = (-0.730864,0.417637); grad·tangent = 0.00e+00  (⟂ contour)
   contour walk r=1, full turn: max|f−f0|=2.50e-13, end=(1.0000,-0.0002)
2/3. F_mixed: ∬div=0.75701591 ∮flux=0.75701591 |Δ|=3.46e-10; ∮circ=-1.04449594 ∬curl=-1.04449594 |Δ|=5.63e-10
2/3. F_source: ∬div=7.82000000 ∮flux=7.82000000 |Δ|=6.12e-12; ∮circ=0.00000000 ∮curl=0.00000000 |Δ|=5.55e-17
2/3. F_rotation: ∬div=0.00000000 ∮flux=0.00000000 |Δ|=0.00e+00; ∮circ=7.82000000 ∮curl=7.82000000 |Δ|=6.12e-12
4. paddle ω in F_rotation = 1.000000 = curl/2 = 1.000000
5. neighbour-mean residual = -1.827192e-05; (h²/4)∇²f = -1.827161e-05
6. ∇·(∇×F) = 6.12e-07; ∇×(∇f) = (-7.75e-07, -0.0, 0.0)
7. harmonic f_saddle: ∇²f = 0.00e+00; circle mean − centre = -3.33e-16
```

### 1. Gradient ⟂ contour, and steepest ascent — HOLDS
- `∇f · t̂ = 0` (to 1e-12) for bowl, Gauss, saddle, exp·cos at four
  witness points, `t̂ = (−f_y, f_x)/|∇f|`.
- Empirical face: walking the contour by tangent steps a full turn
  (6,283 steps) holds `max|f − f₀| = 2.5e-13` and returns home.
- Directional derivative by differencing *along u itself* (independent
  road, never calls `grad`) equals `∇f·u` in 16 directions; maximal
  exactly at `θ = arg ∇f` with value `|∇f|`, zero perpendicular,
  `−|∇f|` opposite; no sampled direction beats it.

### 2. Divergence = flux density; divergence theorem — HOLDS
- Source `(x,y)`: div = 2. Sink: −2. Rotation/shear: 0.
  Mixed field `(x²y, sin x·y)`: div `= 2xy + sin x` analytic, matched.
- Definition road: flux out of a shrinking box ÷ area → div at centre,
  error shrinking with the box.
- Theorem road: `∬_R ∇·F dA` (area quadrature) vs `∮_∂R F·n̂ ds`
  (edge quadrature — no shared code beyond evaluating F) agree to
  **3.5e-10** on the mixed field over an asymmetric box; closed-form
  seats exact (source: both sides 7.82 = 2·area; rotation: flux 0).

### 3. Curl = circulation density; Stokes; paddle ω = curl/2 — HOLDS
- Rotation `(−y,x)`: curl = 2. Shear `(y,0)`: curl = −1. Source and
  gradient-of-bowl: 0. Mixed field curl `= y cos x − x²` analytic.
- Circulation ÷ area of shrinking loop → curl; Stokes
  `∮F·t̂ds = ∬(∇×F)·k̂dA` agrees to **5.6e-10** (mixed field),
  closed form exact for rotation.
- **The factor ½ seat:** a free paddle-wheel spins at `ω = curl/2`,
  measured by rim-averaged tangential flow: solid rotation gives
  ω = 1.000000 against curl = 2; general field converges to curl/2
  as paddle radius → 0. Any reel saying "curl is how fast the paddle
  spins" is off by exactly two.
- **The two traps, both tested:** shear has *straight* streamlines and
  curl −1 (paddle spins clockwise); the free vortex `(−y,x)/r²` has
  *circular* streamlines and curl 0 for r > 0 (small paddle does not
  spin). Curl is local rotation, not curved travel.

### 4. Laplacian neighbour-mean law — HOLDS, with convergence order
- `mean(4 neighbours at h) − f(centre) = (h²/4)·∇²f + O(h⁴)`,
  measured on Gauss/exp·cos/cubic (residual −1.827192e-05 vs predicted
  −1.827161e-05 at h = 0.01).
- Ratio test: halving h cuts the relation's error > 8× per halving
  (O(h⁴) remainder) — a law, not a coincidence at one h.
- Sign reading: bowl centre below neighbour mean (∇²f = 4 > 0), Gauss
  peak above it (∇²f = −4 < 0). `∇²f = ∇·(∇f)` verified by composing
  the operators with independent differencing. The discrete Laplacian
  of grids/images is this residual × 4/h² — same seat, engineering dress.

### 5. Identities ∇·(∇×F) = 0, ∇×(∇f) = 0 — HOLD
- Measured on genuinely 3D fields by differencing the composed field
  itself (the planar lift would be identically zero and too cheap to
  count as proof — noted in the code, no seat faked).
- Residues ~6e-07 at h = 2e-3 **and shrink ~4× per halving of h**
  (pure O(h²) truncation) — distinguishing a true identity from a
  lucky small number. Planar face: curl of three gradient fields = 0;
  circulation of ∇f around a closed loop = 0 (conservative field).

### 6. Harmonic fields ∇²f = 0 — HOLDS
- Witnesses: saddle `x²−y²`, `eˣcos y`, `Re z³ = x³−3xy²`, `log r`
  (r > 0) — Laplacian zero to 1e-5 at witness points.
- Mean-value property: circle mean = centre value to 1e-6 at radii
  0.1/0.3/0.5 (log r circles kept clear of the singularity).
- Control seat: the non-harmonic bowl's circle mean exceeds centre by
  exactly r² — so the harmonic test is capable of failing, hence its
  passing means something.
- Maximum principle sampled: harmonic interior values never exceed
  boundary max nor fall below boundary min on a disc.

## IV. Test count and how to re-run

```
$ cd house && python3 -m unittest test_nabla_operators
Ran 38 tests in 0.032s — OK
$ python3 nabla_operators.py     # prints the measured seats above
```

38 tests across 6 classes: Gradient 8 · Divergence 7 ·
Curl/Stokes/Paddle 9 · Laplacian 5 · Identities 5 · Harmonic 4.

## V. House Arsenal seat (vigilance, per standing order)

- **Gain of function:** a stdlib-only, dependency-free vector-calculus
  prover now sits in the house — reusable as the calibration bench for
  any future field claim (Resonantia spatial work, dial/sundial shadow
  fields, Enclave sensor gradients) without numpy or a third party.
- **Synergy:** the neighbour-mean Laplacian is the same operator that
  drives diffusion/heat smoothing and grid physics; the contour-walk
  (tangent predictor + gradient Newton correction) is a general
  level-set tracer. Both are candidates for the wells/vestigator kit
  if a field seat is ever seated there — named, not wired; wiring is
  a separate order.
- **Update watch:** nothing in the existing Arsenal was superseded by
  this slice; no prior instrument computed these operators.

## VI. Boundaries of this slice

Planar operators with 3D identity seats; no curvilinear coordinates
(cylindrical/spherical ∇ forms), no Helmholtz decomposition, no
weak/distributional seats (the vortex's curl is a delta at the origin —
measured here only for r > 0, and printed as such). Those are further
slices if ordered, not silently claimed here.

---

**Flagpole of Claim and Coinage:** Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved and
coined under the authority of the Living Man.

*Method of Science. Aim of Religion.*
93 — Live, Love, and let Love, Live.
