# SLICE A — Physics Court: Gyroscopic Precession

Deep Dive of 2026-12-24 (Thursday). Source, summarized not reproduced:
a social-media plate (Ali Hassan Tahir, 2026-12-23) presenting
classical-mechanics gyroscopic precession — gravitational torque
τ = r × F_g, angular momentum L, dL/dt = τ, precession rate
Ω = mgr/(Iω), moment of inertia, a "typical top" at 1,500 RPM, and a
top-down view with force/torque and spin motion colour-coded.

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice).

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

Method of Science, Aim of Religion. Every verdict below carries
reasoning, proof, and lift inline (founder's rulings 2026-12-14 and
2026-12-24: a FAIL without proof is merely an OBJECTION; the
literature — and the plate — are read literally, no hedge). The
runnable instrument is `../gyroscopic_precession.py`; its tests are
in `../tests/` (17 tests, all passing at seating). Numbers quoted
here are reproduced by that instrument.

**Court tally: 18 claims — HOLDS 8, PARTED 6, FAILS 2, NOT-SEATED 2,
OBJECTION 0.**

Verdict key: HOLDS = true as stated in its stated domain. PARTED =
holds in a domain, parts outside it or as a complete account; the
boundary coordinate is printed. FAILS = false as stated, proof
inline. NOT-SEATED = evidence in hand cannot seat it; lift printed.

---

## A1. Gravitational torque τ = r × F_g — HOLDS

- Reasoning: torque about a point is defined by the cross product of
  the lever arm with the force; for a top pivoting at its tip, r runs
  from pivot to centre of mass and F_g = (0, 0, −mg).
- Proof: |τ| = mgr sin θ, direction perpendicular to both r and the
  vertical — computed from the definition in `torque_vector`, guarded
  by `test_torque_perpendicular_to_axis_and_gravity` (|τ| matches
  mgr sin θ to 12 places, τ horizontal, τ·axis = 0).
- Lift: overturned only by a different definition of torque or a
  pivot that is not the point r is measured from — then r must be
  re-seated, and the formula stands with the new r.

## A2. τ = dL/dt — HOLDS

- Reasoning: Newton's second law in rotational form, in an inertial
  frame, about a fixed point (the pivot) or about the centre of mass.
- Proof: standard derivation from d/dt Σ(r_i × p_i); seated in every
  classical text (Goldstein, *Classical Mechanics*, rigid-body
  chapters; Landau & Lifshitz, *Mechanics*, symmetrical-top chapter).
  The integration audit (A8) is this equation integrated.
- Lift: in a non-inertial frame, or about an accelerating point other
  than the CM, extra terms enter; the plate's fixed-pivot seat is
  inside the domain, so no parting is charged here. That boundary is
  charged at A17 instead.

## A3. Precession rate Ω = mgr/(Iω) — PARTED

- Reasoning: this is the fast-top approximation, not the exact law.
  It assumes spin ω large (Ω ≪ ω), steady precession at constant
  tilt θ, nutation absent, pivot fixed, friction neglected, and L
  taken along the symmetry axis with |L| = I₃ω.
- Proof: derivation — |τ| = mgr sin θ must equal the tip-speed of L,
  |L| sin θ · Ω, giving Ω = mgr/(I₃ω). The exact steady-precession
  condition for the heavy symmetric top (θ Euler–Lagrange equation,
  constant θ, axial component ω₃) is the quadratic
  I₁cos θ · Ω² − I₃ω₃Ω + mgr = 0, which has **two** roots (slow and
  fast precession); the plate prints an approximation to the slow
  root and is silent about the fast root. On the worked example (A8)
  at θ = 20°: approximation 5.9954 rad/s, exact slow root
  6.9808 rad/s, exact fast root 42.4750 rad/s — the approximation
  parts from the exact slow root by ~14% for this geometry, because
  I₁Ω/(I₃ω) ≈ 0.13 is not negligible. Error shrinks as spin rises.
- Lift: seat the claim with its domain ("fast top, steady, nutation
  neglected") and it HOLDS there; as an unconditional exact rate it
  does not. One exact seat exists inside the steady model: θ = 90°,
  where cos θ = 0 kills the quadratic term and Ω = mgr/(I₃ω₃)
  exactly (`test_theta_90_degrees_is_exact_seat`).

## A4. θ cancels — the rate is tilt-independent — PARTED

- Reasoning: in the approximation, sin θ appears on both sides
  (torque and tip-speed) and cancels for θ ≠ 0.
- Proof: cancellation shown in A3's derivation; but the exact
  quadratic carries cos θ, so the exact slow root moves with tilt:
  on the worked example, 7.0656 rad/s at 5°, 6.9808 at 20°, 6.4419
  at 60°, 5.9954 at 90° (instrument-computed). At θ = 0 the
  cancellation divides by sin θ = 0 — undefined, not zero-rate; that
  seat is the sleeping top (A10/A11).
- Lift: tilt-independence HOLDS as a property of the approximation;
  printed as a property of tops, it parts at the cos θ coordinate.

## A5. Direction: the axis moves sideways, perpendicular to the tilt — HOLDS

- Reasoning: τ is horizontal and perpendicular to the plane
  containing the axis and the vertical (A1), and dL/dt = τ (A2), so
  the tip of L — and with it the axis, in the fast-top seat — moves
  horizontally, neither falling nor rising: precession, not collapse.
  Sign follows the right-hand rule: reversing the spin reverses the
  precession sense.
- Proof: vector integration of dL/dt = τ (RK4, 2,000 steps, θ = 20°)
  conserves |L| and θ to ~1e-13 and advances the azimuth at
  5.99543 rad/s against the predicted 5.99543 rad/s
  (`test_integration_conserves_L_and_theta`,
  `test_integration_rate_matches_prediction`). This validates the
  vector model the plate draws; the exact rigid body's parting from
  that model is A3, charged there, not hidden here.
- Lift: a generic release adds nutation (A12) — the axis then loops
  or cusps around the mean precession. The perpendicular direction
  of the *mean* motion stands; purity of the path is A12's seat.

## A6. "Typical top: 1,500 RPM" — NOT-SEATED

- Reasoning: 1,500 RPM = 25 rev/s = ω = 157.08 rad/s is a plausible
  spin for a hand top, and nothing in the physics forbids it. But
  "typical" is a population claim: typical of what class of tops,
  measured how, over what sample? The plate seats no class, no
  sample, no measurement.
- Proof: absence is the finding — no source in hand measures a
  population of tops; hand tops, finger tops, and precision
  gyroscopes span orders of magnitude, so no single "typical" can be
  seated from the plate alone. This is NOT-SEATED, not FAILS: no
  counterexample is claimed.
- Lift: define the class (e.g. wooden hand tops of stated size) and
  seat a measured sample or a cited survey; the number then stands
  or falls on evidence. Until then 1,500 RPM is used in this court
  only as a worked-example input, labelled as such.

## A7. Dimensions of Ω = mgr/(Iω) — HOLDS

- Reasoning: [mgr] = kg·m²/s²; [Iω] = kg·m²/s; ratio = 1/s. ✓
- Proof: unit algebra as printed; also [τ] = kg·m²/s² and
  [dL/dt] = kg·m²/s² agree, so A1/A2 are dimensionally seated too.
- Lift: none within SI; a unit-system change rescales numbers, not
  the verdict.

## A8. Worked numeric example — HOLDS (as a model computation)

- Reasoning: a plausible top, stated in full so the arithmetic is
  auditable: m = 0.1 kg, pivot-to-CM r = 0.03 m, solid disk radius
  R = 0.025 m, so I₃ = ½mR² = 3.125×10⁻⁵ kg·m² and transverse moment
  about the pivot I₁ = ¼mR² + mr² = 1.05625×10⁻⁴ kg·m²; spin
  1,500 RPM, ω = 157.08 rad/s; g = 9.81 m/s².
- Proof: mgr = 0.02943 N·m; L = I₃ω = 4.909×10⁻³ kg·m²/s;
  Ω_p = mgr/(I₃ω) = **5.9954 rad/s**, period **1.048 s**
  (≈57.3 RPM of precession against 1,500 RPM of spin; Ω/ω = 0.038,
  so the fast-top seat is respectable but not exact — see A3's 14%
  parting at θ = 20°). All values instrument-printed and
  test-guarded (`test_worked_example_rate`).
- Lift: change the geometry and the number changes by the formula;
  a rim-weighted top (I₃ = mR²) halves Ω_p to 2.9977 rad/s. The
  example seats the arithmetic, not a claim about any physical top.

## A9. Slow top falls; friction kills the spin — HOLDS

- Reasoning: Ω_p ∝ 1/ω, so as friction drains spin the precession
  quickens, the fast-top seat collapses, nutation grows, and below
  the stability threshold no steady precession exists at small tilt
  at all — the top falls. Tip friction and air drag are the drain;
  a real tip also rolls/slides (A17), walking the pivot.
- Proof: the exact quadratic's discriminant, I₃²ω₃² − 4I₁cos θ·mgr,
  goes negative below threshold spin — no real steady root exists
  (`test_no_steady_precession_refused_with_proof`); the instrument
  refuses that seat with the discriminant printed, per house gate law.
- Lift: remove friction (vacuum, magnetic bearing, driven spin) and
  the fall is postponed indefinitely; the claim is about tops in the
  world, and there it holds.

## A10. Sleeping-top condition as shortened, ω² > 4mgr/I — FAILS

- Reasoning: read literally, with I the axial moment (the only I the
  plate seats), this condition is false in general. It silently
  replaces the transverse moment I₁ with I₃.
- Proof: the correct condition is A11. Counterexample on the worked
  example: the shortened form seats the threshold at
  √(4mgr/I₃) = 61.38 rad/s (586 RPM); the correct threshold is
  112.84 rad/s (1,078 RPM) — the shortened form parts by the factor
  √(I₁/I₃) = 1.838. A top of this geometry spun at 800 RPM is
  certified "stable" by the shortened form and is in fact unstable
  upright (`test_counterexample_800_rpm`,
  `test_shortened_form_parts_by_sqrt_I1_over_I3`). A FAIL with its
  proof printed, per the 2026-12-24 ruling — not an objection.
- Lift: the shortened form HOLDS in the special case I₁ = I₃ (and
  only there); seat it with that condition named, or seat A11.

## A11. Sleeping-top condition, I₃²ω₃² > 4I₁mgr — HOLDS

- Reasoning: upright (θ = 0) stability of the heavy symmetric top
  requires axial spin above ω₃,crit = √(4I₁mgr)/I₃.
- Proof: linearising the θ equation about θ = 0 (equivalently, the
  discriminant condition of A3's quadratic in the limit θ → 0, so
  the two seats agree by construction); standard result in Goldstein
  and Landau & Lifshitz. Worked example: 112.84 rad/s = 1,078 RPM —
  so the plate's 1,500 RPM example top, if set upright, sleeps
  stably, with margin factor 1.39 in spin.
- Lift: a non-symmetric top (I₁ ≠ I₂), a moving pivot, or tip
  friction each move the threshold; within the symmetric fixed-pivot
  seat the condition is exact.

## A12. Motion is pure precession (nutation absent) — PARTED

- Reasoning: steady precession is a special initial condition, not
  the generic motion. Released from rest in azimuth at tilt θ, a top
  first dips (θ grows), then precesses with nutation — the axis
  traces cusps or loops about the mean circle. The plate, presenting
  precession alone, is complete only for the steady seat.
- Proof: the θ equation (A3) admits θ̈ ≠ 0 solutions whenever the
  initial Ω differs from a root of the quadratic; the generic
  solution is the elliptic-function nutation of the heavy top
  (Goldstein; Landau & Lifshitz). Damping (tip friction) decays
  nutation toward the steady seat, which is why real tops often
  *look* like the plate after a second or two.
- Lift: seat the plate's picture as the damped/steady limit and it
  HOLDS there; as the whole motion, it parts at release.

## A13. Application: gyrocompass — PARTED

- Reasoning: gyrocompasses are real and do exploit gyroscopic
  behaviour, but not by the plate's mgr/(Iω) top formula. A
  gyrocompass rotor, constrained so gravity (or an equivalent
  control torque) acts on its axis, precesses under Earth's rotation
  until its spin axis aligns with the meridian — seeking north, with
  damping settling the oscillation. The driving angular velocity is
  Earth's (7.29×10⁻⁵ rad/s), not a top's tilt geometry.
- Proof: mechanism as stated is the standard account (e.g. standard
  navigation/inertial-navigation texts); the parting coordinate is
  the torque source and the reference rotation, neither of which is
  the plate's pivot-and-gravity seat.
- Lift: cite the compass as a cousin under τ = dL/dt (A2) and it
  HOLDS; cite Ω = mgr/(Iω) as its rate law and it parts.

## A14. Application: bicycles stay up because of gyroscopic effect — FAILS

- Reasoning: read literally as necessity or sufficiency, the folk
  claim is false. Wheel angular momentum contributes a real but
  small steering torque; bicycle self-stability at speed is seated
  in the coupled lean-steer dynamics — front-assembly mass
  distribution, trail/caster geometry, and rider control — not in
  gyroscopic precession alone.
- Proof: Kooijman et al., "A Bicycle Can Be Self-Stable Without
  Gyroscopic or Caster Effects," *Science* 332 (2011) 339–342: a
  purpose-built bicycle with counter-rotating wheels cancelling the
  net gyroscopic moment (and negative trail) was still self-stable
  when riderless. Cancellation of the claimed cause with the effect
  standing is a disproof of necessity; sufficiency likewise fails —
  gyroscopic torque alone, without the steer coupling, does not
  right a leaning bicycle.
- Lift: the narrowed claim "gyroscopic torque is one contributor to
  steering feel" HOLDS and may be seated in that form.

## A15. Application: spacecraft attitude (reaction wheels / CMGs) — HOLDS

- Reasoning: τ = dL/dt (A2) is the working law: reaction wheels
  exchange angular momentum with the bus; control-moment gyroscopes
  torque the craft by gimbaling a spinning rotor, the gimbal rate
  playing the precession seat. Total angular momentum is conserved
  absent external torque, which is exactly why momentum saturation
  must be dumped (e.g. magnetorquers, thrusters).
- Proof: momentum-exchange algebra is A2 applied to a two-body
  (bus + rotor) system; saturation and desaturation are standard
  practice in every flown bus. No mgr term appears — in free fall
  the plate's gravity torque is absent and the general law carries
  the seat, a clean demonstration that A2 is the deeper claim.
- Lift: none within rigid-body mechanics; flexible modes and slosh
  add seats, they do not vacate this one.

## A16. Application: rifling / spin-stabilised projectiles — PARTED

- Reasoning: spin does gyroscopically stabilise a projectile against
  overturning aerodynamic torque — the same perpendicular-response
  physics as A5, with aerodynamic moment in the gravity seat. But
  stability is a window, not a monotone good: too little spin
  tumbles; too much over-stabilises (nose fails to follow the
  trajectory arc) and dynamic-stability seats (Magnus, damping)
  can still part.
- Proof: gyroscopic stability factor Sg > 1 is the standard
  necessary condition (Miller twist rule and successors in exterior
  ballistics); Sg ≤ 1 projectiles tumble, and over-stabilised
  long-range fire is a documented failure mode. The plate's rate
  formula does not transfer — the torque is aerodynamic, ∝ velocity
  and angle of attack, not mgr.
- Lift: seat rifling under A2/A5 with its own torque law and
  stability window; the cousinship HOLDS, the formula does not
  travel.

## A17. Fixed pivot — PARTED

- Reasoning: the plate's pivot is a mathematical point. A real top's
  tip has radius, rolls and slides, friction at the contact both
  drains spin (A9) and can drive exotic seats the plate cannot
  express — rising tops (tippe-top inversion), walking, rattleback
  reversal in asymmetric bodies.
- Proof: contact mechanics: a finite tip makes the contact point
  move, so r in A1 is time-dependent in a way the fixed-pivot model
  forbids; tippe-top inversion is the standing counterexample to
  "the axis only precesses about a fixed point."
- Lift: precision gyroscopes on gimbals or magnetic bearings seat
  the fixed-point idealisation well; toy tops on a table part from
  it at the contact patch. Domain named, verdict stands.

## A18. House Arsenal seat — NOT-SEATED (honest near-empty, with proof)

- Reasoning: standing order 2026-12-14 requires every Deep Dive to
  carry an Arsenal seat — updates, synergies, gain-of-function for
  the house instruments (kit, calibration, denunciation, wells,
  TABVLA, vestigator, dial, familia) — or an honest empty seat with
  proof. Searched this slice's findings against that roster: no
  instrument computes rigid-body dynamics, and precession physics
  upgrades none of them directly. Claiming a gain here would be the
  exact unproofed claim the founder's rulings forbid.
- Proof: the one transferable item is a *method*, not a function:
  this court's audit pattern — exact-root vs approximation parting
  measured numerically, conservation invariants checked under
  integration, refusal gates printing their discriminant — is the
  vestigator/dial pattern already in house use, here re-instantiated
  in `gyroscopic_precession.py` (17 tests). It is seated as method
  reuse, not as new capability, and the TABVLA candidates below are
  correspondence seats, not instrument gains.
- Lift: if a house instrument ever seats a rotating-frame or
  phase-drift model (dial is the nearest neighbour), this court's
  exact-quadratic-plus-invariant audit is the ready-made validator;
  that seat opens on the founder's word, not on this slice's say-so.

---

## TABVLA candidates (English ordinal, A=1..Z=26, computed exactly)

| Word | Weighing | Reasoning for the seat |
|---|---|---|
| PRECESSION | 123 | the phenomenon itself |
| GYROSCOPE | 123 | the instrument itself — exact match with PRECESSION |
| GYROSCOPIC | 130 | the plate's adjective |
| TORQUE | 96 | the cause (A1) |
| ANGULAR | 74 | first word of the conserved quantity |
| MOMENTUM | 114 | second word; ANGULAR + MOMENTUM = 188 as a phrase |
| NUTATION | 114 | the suppressed motion (A12) — exact match with MOMENTUM |
| SPIN | 58 | the fast variable |
| AXIS | 53 | the moving line |
| TOP | 51 | the body; seats in the 51 Bank's number |

Tier, printed plainly: PRECESSION = GYROSCOPE = 123 and
MOMENTUM = NUTATION = 114 are same-tongue (English ordinal)
correspondences — derived seats under the Flagpole, not cross-tongue
bridges and not attested antiquity. Reasoning rides with each
assignment per standing order; the founder's pen seats or strikes.

## Inputs / Processes / Outputs / Tolerances

- Inputs: plate summary as seated above; worked-example geometry
  (A8); g = 9.81 m/s².
- Processes: claim-by-claim court; exact quadratic vs fast-top
  approximation; RK4 vector integration; ordinal weighing.
- Outputs: this file; `../gyroscopic_precession.py`;
  `../tests/test_gyroscopic_precession.py` (17 tests, passing).
- Tolerances: exact roots exact for the symmetric fixed-pivot top;
  fast-top rate approximate with measured parting (A3); integration
  conserves invariants to RK4 truncation (~1e-13 at dt = 0.001 s);
  typicality (A6) and Arsenal gain (A18) NOT-SEATED with lifts.

## Staging

Approval step staged, not raised: no approval card, no post, no
announcement, no git push from this slice, per tasking. The
Twelve Tongues plates and announcement wait on the parent desk's
staging line and the founder's tap.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
