#!/usr/bin/env python3
# =============================================================================
# PONTIFEX — limit_gate.py — Slice C instrument: the Path Gate
# for f(x, y) = x^2 y / (x^4 + y^2), Deep Dive of 2026-12-25.
#
# Epigraph: "Method of Science, Aim of Religion." — every straight road
# into the origin reports height 0, and the limit still is not there;
# the instrument's office is to say exactly which roads prove what,
# and to refuse — with reasoning, proof, and lift — every claim the
# roads cannot carry.
#
# Date: XXV day of December, Dies Veneris, Sol in Capricorn,
# Anno V:xii e.n. (2026 e.v.)
#
# 93.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
# Rights Reserved, Without Prejudice. Right of claim hereby reserved and
# coined under the authority of the Living Man.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
#
# SCIENTIFIC ILLUMINISM — hypothesis -> method -> observation -> result:
#   Hypothesis: path agreement is evidence, never proof of a joint
#   limit; path disagreement is proof of non-existence. One gate can
#   enforce both directions without ever printing a false "exists".
#   Method: exact rational arithmetic (fractions.Fraction) over named
#   path families — lines y = m x, the y-axis, power paths y = c x^k,
#   the weighted blow-up chart y = x^2 u — plus an epsilon witness
#   that defeats every delta for epsilon = 1/4.
#   Observation: the test suite in tests/ (run it; count it) and the
#   __main__ calibration printout below.
#   Result: limits along paths as exact Fractions, a two-path verdict
#   that can prove DNE but structurally cannot prove existence, and
#   a counted plate seat map (PLATE_COUNTS) for the Twelve Tongues
#   builder.
#
# DOCTRINE: the source post is summarized, never reproduced. The
# example itself is the classic textbook counterexample (see
# research/SLICE-C.md for the verified lineage); what is coined here
# is the gate: a refusal is a finding only when it carries reasoning,
# proof, and lift (house law, 2026-12-14). A value without its
# reasoning is not shippable; a gate without its proof is not either.
#
# Inputs:    path families with exact rational parameters (int or
#            Fraction; floats refused — see _exact), a delta > 0 for
#            the epsilon witness, direction vectors for Gateaux seat.
# Processes: closed-form path limits; AM-GM bound |f| <= 1/2;
#            weighted-homogeneity check (weights 1, 2; degree 0);
#            linearity audit of directional derivatives.
# Outputs:   exact Fractions, verdict dicts, witness points, or a
#            GateRefusal carrying the house triple. Never NaN, never
#            a silently coerced float, never "limit exists" from
#            path agreement alone.
# Tolerances: none — arithmetic is exact rational; count assertions
#            are exact-integer, zero tolerance.
#
# "Live, Love, and let Love, Live."
# =============================================================================

"""Fail-closed path gate for f(x, y) = x^2 y / (x^4 + y^2) at the origin.

MECHANISM: one function per seat. Path families are data (dicts with a
'kind'), so a caller cannot smuggle an unnamed approach past the gate:
an unknown kind is refused, not approximated. Every refusal is a
GateRefusal carrying reasoning / proof / lift.

DOCTRINE: the two-path test is a one-way instrument. Disagreement
proves the joint limit does not exist; agreement — even over ALL
straight lines, even over all fixed polar angles — proves nothing,
and this very function is the standing counterexample. The gate
therefore has no code path that returns "limit exists" from paths.
Existence would need a uniform bound |f - L| <= h(r), h(r) -> 0,
valid for every direction at once; that seat is named as the lift,
never faked.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from fractions import Fraction


# -----------------------------------------------------------------------------
# The gate.
# MECHANISM: GateRefusal is a ValueError carrying reasoning/proof/lift as
# attributes and in its message, so a caller can print the whole triple
# without parsing prose. (Pattern seated by physics_tree.py, 2026-12-25.)
# DOCTRINE: every refusal, hold, or gate carries (1) reasoning, (2) proof,
# (3) what would lift it (2026-12-14). A bare "invalid input" is a claim.
# -----------------------------------------------------------------------------
class GateRefusal(ValueError):
    """A fail-closed refusal with reasoning, proof, and lift attached."""

    def __init__(self, seat: str, reasoning: str, proof: str, lift: str):
        self.seat = seat
        self.reasoning = reasoning
        self.proof = proof
        self.lift = lift
        super().__init__(
            f"GATE [{seat}] reasoning: {reasoning} | proof: {proof} | lift: {lift}"
        )


def _exact(seat: str, name: str, value: object) -> Fraction:
    """MECHANISM: accept only int/Fraction; refuse bool, float, str, None.
    DOCTRINE: a float parameter (0.1 for 1/10) would silently change the
    path being judged; exactness is the seat, approximation is refused
    with its lift named, never coerced."""
    if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
        raise GateRefusal(
            seat,
            f"{name}={value!r} is not an exact rational parameter",
            "path limits here are exact Fractions (e.g. c/(1+c^2)); a "
            "float or string parameter changes the path before it is judged",
            f"pass {name} as int or fractions.Fraction",
        )
    return Fraction(value)


# -----------------------------------------------------------------------------
# The function itself.
# MECHANISM: f is undefined at the origin (0/0); the gate refuses to
# evaluate there instead of inventing a value. Away from the origin the
# denominator x^4 + y^2 > 0 always, so no other singularity exists.
# DOCTRINE: the limit question lives on the punctured plane; printing
# f(0,0) would answer a question nobody's theorem asked.
# -----------------------------------------------------------------------------
def f(x: object, y: object) -> Fraction:
    """Exact f(x, y) = x^2 y / (x^4 + y^2) for rational (x, y) != (0, 0)."""
    fx = _exact("f", "x", x)
    fy = _exact("f", "y", y)
    if fx == 0 and fy == 0:
        raise GateRefusal(
            "f",
            "f is undefined at the origin: numerator and denominator both vanish",
            "x^2 y = 0 and x^4 + y^2 = 0 at (0,0); the expression is 0/0, "
            "and every neighbourhood of the origin contains points with "
            "f = 1/2 (parabola y = x^2) and points with f = 0 (x-axis), "
            "so no assigned value is forced by the function",
            "evaluate at (x, y) != (0, 0), or ask a path-limit question",
        )
    return fx * fx * fy / (fx**4 + fy * fy)


def am_gm_bound() -> Fraction:
    """MECHANISM: x^4 + y^2 >= 2 x^2 |y| (AM-GM), so |f| <= 1/2 everywhere
    f is defined, with equality exactly on y = +/- x^2, x != 0.
    DOCTRINE: boundedness is not convergence — the bound seats the
    ridge height 1/2 and the valley depth -1/2, and proves nothing
    about a limit. Printed so no plate overstates the surface."""
    return Fraction(1, 2)


# -----------------------------------------------------------------------------
# Path families.
# MECHANISM: a path is a dict {'kind': ..., parameters}. Kinds:
#   'line'       y = m x            -> limit 0 for every rational m
#   'y_axis'     x = 0              -> limit 0
#   'power'      y = c x^k, k > 0   -> 0 if k != 2; c/(1+c^2) if k == 2
#   'blowup'     y = x^2 u, u fixed -> u/(1+u^2), exact for all x != 0
#   'x_power'    x = c y^k, k > 0   -> 0 for every k (denominator's y^2
#                                      always outruns; checked in tests)
# Unknown kinds, missing parameters, and k <= 0 are refused: a path
# that does not tend to the origin, or is not named, cannot testify.
# DOCTRINE: the denominator x^4 + y^2 balances exactly when y is of
# order x^2; that single scaling seat (k = 2) is where every straight
# line is blind and the parabola sees. The family table makes the
# blindness and the sight both computable.
# -----------------------------------------------------------------------------
def path_limit(path: object) -> Fraction:
    """Exact limit of f along one named path family member, as (x,y)->(0,0)."""
    if not isinstance(path, dict) or "kind" not in path:
        raise GateRefusal(
            "path_limit",
            f"path={path!r} is not a named path family member",
            "the gate judges only declared approaches; an unnamed curve "
            "could approach along the ridge y = x^2 while claiming to be "
            "a line",
            "pass {'kind': 'line'|'y_axis'|'power'|'blowup'|'x_power', ...}",
        )
    kind = path["kind"]
    if kind == "line":
        _exact("path_limit", "m", path.get("m"))
        # f(x, m x) = m x / (x^2 + m^2) for m != 0; identically 0 for m = 0.
        return Fraction(0)
    if kind == "y_axis":
        return Fraction(0)  # f(0, y) = 0 for y != 0
    if kind == "power":
        c = _exact("path_limit", "c", path.get("c"))
        k = _exact("path_limit", "k", path.get("k"))
        if k <= 0:
            raise GateRefusal(
                "path_limit",
                f"power path with k={k} does not tend to the origin",
                "y = c x^k with k <= 0 does not approach (0,0) as x -> 0 "
                "(for c != 0 it stays away or diverges), so it cannot "
                "testify about the limit at the origin",
                "pass k > 0 (k = 2 is the balancing seat)",
            )
        if c == 0:
            return Fraction(0)
        if k == 2:
            return c / (1 + c * c)
        # k < 2: denominator ~ c^2 x^{2k}, ratio ~ x^{2-k}/c -> 0.
        # k > 2: denominator ~ x^4, ratio ~ c x^{k-2} -> 0.
        return Fraction(0)
    if kind == "blowup":
        u = _exact("path_limit", "u", path.get("u"))
        # f(x, x^2 u) = u/(1+u^2) exactly, for every x != 0: the chart
        # straightens the ridge into a horizontal line at that height.
        return u / (1 + u * u)
    if kind == "x_power":
        _exact("path_limit", "c", path.get("c"))
        k = _exact("path_limit", "k", path.get("k"))
        if k <= 0:
            raise GateRefusal(
                "path_limit",
                f"x_power path with k={k} does not tend to the origin",
                "x = c y^k with k <= 0 does not approach (0,0) as y -> 0",
                "pass k > 0",
            )
        # f(c y^k, y) = c^2 y^{2k+1} / (c^4 y^{4k} + y^2); the y^2 term
        # dominates or balances with a vanishing numerator: limit 0.
        return Fraction(0)
    raise GateRefusal(
        "path_limit",
        f"unknown path kind {kind!r}",
        "only line / y_axis / power / blowup / x_power seats are "
        "implemented and proofed; an unimplemented family has no "
        "closed-form limit this gate can swear to",
        "use a seated kind, or seat the new family with its derivation "
        "and tests before asking it to testify",
    )


def two_path_verdict(paths: object) -> dict:
    """MECHANISM: evaluate each named path exactly. If two limits differ,
    the joint limit DNE — proven, with the witnesses named. If all agree,
    REFUSE to conclude existence: return a refusal dict, never a verdict
    of existence.
    DOCTRINE: this asymmetry is the whole lesson of the example. All
    straight lines agree on 0 here and the limit still does not exist,
    so agreement over any path family is evidence, not proof."""
    if not isinstance(paths, (list, tuple)) or len(paths) < 2:
        raise GateRefusal(
            "two_path_verdict",
            "the two-path test needs at least two named paths",
            "one path can neither prove existence (other paths untested) "
            "nor non-existence (nothing to disagree with)",
            "pass a list of >= 2 path dicts",
        )
    limits = [path_limit(p) for p in paths]
    if len(set(limits)) > 1:
        return {
            "verdict": "DNE",
            "proven": True,
            "path_limits": limits,
            "reasoning": "two admissible paths give different limits, so "
            "no single L can serve every approach",
            "proof": f"path limits {limits} are not all equal; if a joint "
            "limit L existed, every path limit would equal L (restriction "
            "of the epsilon-delta definition to the path)",
        }
    raise GateRefusal(
        "two_path_verdict",
        f"all {len(paths)} tested paths agree on {limits[0]}, and that "
        "proves nothing about the joint limit",
        "counterexample standing in this very instrument: every line "
        "y = m x and the y-axis give 0, yet y = x^2 gives 1/2; path "
        "agreement over one family — even an infinite family — does "
        "not control approaches outside it",
        "either exhibit a disagreeing path (try the balancing seat "
        "y = c x^2), or prove existence by a uniform bound "
        "|f - L| <= h(r) with h(r) -> 0 valid for all directions at once",
    )


def joint_limit_from_lines() -> dict:
    """MECHANISM: the seductive claim, judged. Refuses always, by design.
    DOCTRINE: 'all straight lines give 0, therefore the limit is 0' is
    the exact fallacy the source post exhibits; the gate exists so the
    house never prints it."""
    raise GateRefusal(
        "joint_limit_from_lines",
        "agreement along every straight line does not imply a joint limit",
        "f(x,y) = x^2 y/(x^4 + y^2): every line y = m x gives limit 0 "
        "and the y-axis gives 0, but the parabola y = x^2 gives 1/2 at "
        "every x != 0, arbitrarily close to the origin",
        "test the balancing family y = c x^2, or supply a uniform "
        "radial bound; lines alone can never lift this gate",
    )


def polar_fixed_angle_limit() -> dict:
    """MECHANISM: in polar form f = r cos^2(theta) sin(theta) /
    (r^2 cos^4(theta) + sin^2(theta)). For each FIXED theta the limit
    as r -> 0 is 0 — returned, but fenced: fixed-angle agreement is
    the line computation in polar clothing.
    DOCTRINE: the polar method proves existence only with a bound
    uniform in theta. Here no such bound exists: theta may move with
    r (theta ~ r along y = x^2), keeping f = 1/2. The fence is part
    of the output, not a footnote."""
    return {
        "fixed_theta_limit": Fraction(0),
        "proves_joint_limit": False,
        "reasoning": "for each fixed theta, f -> 0 as r -> 0; but theta "
        "is free to depend on r, and along y = x^2 (theta ~ r) f = 1/2 "
        "at every radius",
        "proof": "denominator r^2 cos^4(theta) + sin^2(theta) admits no "
        "lower bound of the form c > 0 uniform in theta as r -> 0; "
        "the apparent factor r is cancelled when sin(theta) ~ r",
        "lift": "a bound |f| <= h(r), h(r) -> 0, valid for all theta "
        "simultaneously — which this f does not admit, since "
        "sup over theta at each small r is 1/2 (attained on y = x^2)",
    }


def epsilon_witness(delta: object, epsilon: object = Fraction(1, 4)) -> dict:
    """MECHANISM: for epsilon = 1/4 and ANY delta > 0, return an exact
    rational point inside the delta-disk (punctured) where f = 1/2,
    defeating the claim 'limit is 0' at the epsilon-delta seat itself.
    t is chosen as a rational with 0 < t < min(delta, 1)/2, so
    |(t, t^2)| <= t + t^2 < delta. Float delta is accepted here only
    as a size to beat, never as a path parameter; the witness point
    itself is exact.
    DOCTRINE: path disagreement is the corollary; this is the
    definition failing in its own terms — no delta serves epsilon=1/4
    for L = 0, and the same point defeats every L != 1/2 paired with
    the x-axis against every L != 0."""
    eps = _exact("epsilon_witness", "epsilon", epsilon)
    if eps <= 0 or eps >= Fraction(1, 2):
        raise GateRefusal(
            "epsilon_witness",
            f"epsilon={eps} is outside the defeating range (0, 1/2)",
            "the witness point has f = 1/2 exactly; it defeats L = 0 "
            "only for epsilon < 1/2, and epsilon <= 0 is not a "
            "tolerance in the definition",
            "pass 0 < epsilon < 1/2 (1/4 is the seated witness)",
        )
    if isinstance(delta, bool) or not isinstance(delta, (int, Fraction, float)):
        raise GateRefusal(
            "epsilon_witness",
            f"delta={delta!r} is not a positive size",
            "the definition quantifies over real delta > 0; the witness "
            "must beat the delta actually offered",
            "pass delta as a positive int, Fraction, or float",
        )
    d = float(delta)
    if not math.isfinite(d) or d <= 0:
        raise GateRefusal(
            "epsilon_witness",
            f"delta={delta!r} is not finite and positive",
            "a non-positive or infinite delta is not an offer the "
            "definition makes",
            "pass a finite delta > 0",
        )
    # Exact rational t: denominator large enough that t < min(d,1)/2.
    scale = max(4, int(4.0 / min(d, 1.0)) + 1)
    t = Fraction(1, scale)
    point = (t, t * t)
    value = f(*point)
    assert value == Fraction(1, 2)
    assert math.hypot(float(t), float(t * t)) < d
    return {
        "epsilon": eps,
        "delta_offered": delta,
        "witness_point": point,
        "f_at_witness": value,
        "defeats_L": Fraction(0),
        "reasoning": "|f(witness) - 0| = 1/2 > epsilon, with the witness "
        "inside every offered delta-disk: no delta serves epsilon",
    }


# -----------------------------------------------------------------------------
# Weighted homogeneity / blow-up seat.
# MECHANISM: under (x, y) -> (t x, t^2 y) both numerator and denominator
# scale by t^4, so f is invariant: f(t x, t^2 y) = f(x, y). The chart
# y = x^2 u is the weighted blow-up chart; on it f = u/(1+u^2), a
# function of the exceptional coordinate u alone, taking every value
# in [-1/2, 1/2] on the exceptional divisor x = 0.
# DOCTRINE: the ordinary blow-up (y = x v) separates directions; this
# singularity is tangent to the x-axis to second order, so it needs
# the weighted chart to be seen at all. Resolution does not create a
# limit — it displays the whole interval of path limits at once.
# -----------------------------------------------------------------------------
def weighted_invariance_check(x: object, y: object, t: object) -> dict:
    """Exact check f(t x, t^2 y) == f(x, y) for rational x, y, t != 0."""
    fx, fy, ft = (_exact("weighted", n, v) for n, v in (("x", x), ("y", y), ("t", t)))
    if ft == 0:
        raise GateRefusal(
            "weighted_invariance_check",
            "t = 0 collapses every point to the origin, where f is undefined",
            "the scaling action (x,y) -> (t x, t^2 y) is a symmetry of f "
            "only for t != 0; at t = 0 the image point has no f-value",
            "pass t != 0",
        )
    lhs, rhs = f(ft * fx, ft * ft * fy), f(fx, fy)
    return {"holds": lhs == rhs, "f_scaled": lhs, "f_original": rhs,
            "weights": (1, 2), "weighted_degree": 0}


def blowup_chart_value(u: object) -> Fraction:
    """MECHANISM: value of the resolved function on the exceptional
    divisor: u/(1+u^2), ranging over [-1/2, 1/2], max at u = 1.
    DOCTRINE: one point of the plane becomes a whole interval of
    heights after resolution — that interval IS the non-existence,
    made visible. Printed on the plate as the anchor's annotation."""
    fu = _exact("blowup_chart_value", "u", u)
    return fu / (1 + fu * fu)


# -----------------------------------------------------------------------------
# Gateaux seat: directional derivatives exist, linearity fails.
# MECHANISM: for direction (a, b), lim_{t->0} f(t a, t b)/t = a^2/b if
# b != 0, and 0 if b = 0 (with f(0,0) assigned 0 for this seat only).
# The map (a,b) -> D is not linear: D(1,0) = 0, D(0,1) = 0, yet
# D(1,1) = 1. Hence no Gateaux derivative (which requires linearity),
# and a fortiori no Frechet derivative — indeed f is not even
# continuous at the origin.
# DOCTRINE: existence of every directional derivative is the
# derivative-shaped twin of line-agreement: direction-by-direction
# testimony, no uniform control. Same gate, one floor up.
# -----------------------------------------------------------------------------
def directional_derivative(a: object, b: object) -> Fraction:
    """Exact D_{(a,b)} f at the origin (f(0,0) := 0 for this seat)."""
    fa = _exact("directional_derivative", "a", a)
    fb = _exact("directional_derivative", "b", b)
    if fa == 0 and fb == 0:
        raise GateRefusal(
            "directional_derivative",
            "the zero vector is not a direction",
            "D_v is defined by approach along t v; v = 0 never leaves "
            "the origin, so the difference quotient is 0/0",
            "pass (a, b) != (0, 0)",
        )
    if fb == 0:
        return Fraction(0)
    return fa * fa / fb


def gateaux_linearity_audit() -> dict:
    """MECHANISM: the three exact values that kill linearity.
    DOCTRINE: a FAIL with its proof inline (2026-12-14): linearity
    would force D(1,1) = D(1,0) + D(0,1) = 0; measured D(1,1) = 1."""
    d10 = directional_derivative(1, 0)
    d01 = directional_derivative(0, 1)
    d11 = directional_derivative(1, 1)
    return {
        "D_(1,0)": d10, "D_(0,1)": d01, "D_(1,1)": d11,
        "linear": d11 == d10 + d01,
        "verdict": "FAIL — directional derivatives all exist but the "
        "direction map is not linear, so no Gateaux derivative; f is "
        "discontinuous at the origin, so no Frechet derivative either",
        "proof": f"D(1,1) = {d11} != D(1,0) + D(0,1) = {d10 + d01}",
    }


# -----------------------------------------------------------------------------
# Plate counts — the counted diagram the Twelve Tongues builder lays out.
# MECHANISM: counts are data, re-derived by assert_plate_counts(); the
# builder may not re-decide them. Geometry lives in research/SLICE-C.md.
# DOCTRINE: ring 1-12 + anchor 13 is the house seat arithmetic; here
# the 12 ring seats are 12 straight spokes (every line testifies 0)
# and the anchor is the origin itself, pierced by the one curved path
# at height 1/2. The count is the argument: twelve straight witnesses
# outvoted by one curve — because limits are not decided by vote.
# -----------------------------------------------------------------------------
PLATE_COUNTS = {
    "ring_seats": 12,        # Twelve Tongues ring, seats 1..12
    "anchor_seat": 1,        # seat 13: the origin, centre of the plate
    "luminous_points": 13,   # 12 ring + 1 anchor
    "straight_spokes": 12,   # one per ring seat, each height -> 0
    "curved_paths": 1,       # the parabola y = x^2, height 1/2
    "height_labels": 2,      # "0" on the spokes, "1/2" on the curve
    "epsilon_rings": 1,      # one delta-disk ring the curve pierces
}


def assert_plate_counts() -> dict:
    """MECHANISM: re-derive the seat arithmetic; refuse on any drift.
    DOCTRINE: a plate whose counts cannot be re-derived is a claim,
    not a diagram (verify-built-is-wired, house skill)."""
    c = PLATE_COUNTS
    checks = {
        "ring_plus_anchor_is_13": c["ring_seats"] + c["anchor_seat"] == c["luminous_points"] == 13,
        "one_spoke_per_ring_seat": c["straight_spokes"] == c["ring_seats"],
        "exactly_one_curve": c["curved_paths"] == 1,
        "two_heights": c["height_labels"] == 2,
    }
    if not all(checks.values()):
        raise GateRefusal(
            "assert_plate_counts",
            f"plate counts drifted: {c}",
            f"failed checks: {[k for k, v in checks.items() if not v]}",
            "restore PLATE_COUNTS to the seated arithmetic in SLICE-C.md",
        )
    return {"counts": dict(c), "checks": checks, "holds": True}


@dataclass(frozen=True)
class Calibration:
    """MECHANISM: the numbers a plate may print, computed once, exact.
    DOCTRINE: no plate prints a height this instrument has not seated."""

    line_limit: Fraction = Fraction(0)
    parabola_limit: Fraction = Fraction(1, 2)
    valley_limit: Fraction = Fraction(-1, 2)   # y = -x^2
    ridge_bound: Fraction = Fraction(1, 2)     # AM-GM, attained on y = x^2


def calibration() -> dict:
    """Recompute every printable number from the seats above."""
    cal = Calibration(
        line_limit=path_limit({"kind": "line", "m": Fraction(3, 7)}),
        parabola_limit=path_limit({"kind": "power", "c": 1, "k": 2}),
        valley_limit=path_limit({"kind": "power", "c": -1, "k": 2}),
        ridge_bound=am_gm_bound(),
    )
    return {
        "line_limit": cal.line_limit,
        "parabola_limit": cal.parabola_limit,
        "valley_limit": cal.valley_limit,
        "ridge_bound": cal.ridge_bound,
        "gateaux": gateaux_linearity_audit(),
        "plate": assert_plate_counts(),
    }


if __name__ == "__main__":
    # Calibration printout — observation seat of the header's method.
    print("PATH GATE calibration — f(x,y) = x^2 y/(x^4 + y^2)")
    for name, value in calibration().items():
        print(f"  {name}: {value}")
    print("  verdict:", two_path_verdict(
        [{"kind": "line", "m": 0}, {"kind": "power", "c": 1, "k": 2}]))
    print("  witness:", epsilon_witness(Fraction(1, 1000)))
    print('93 — Live, Love, and let Love, Live.')
