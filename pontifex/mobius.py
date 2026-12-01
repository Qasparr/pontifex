#!/usr/bin/env python3
# =============================================================================
# PONTIFEX — mobius.py — the MÖBIUS instrument: frame transport on
# the band with the half-twist — the fold the house fold does not
# perform
# v0.1.0 "The Half-Twist, Sworn"
#
# Epigraph: "Nothing ever starts at one. Nothing always starts
# as two." — Esron N. Duncan, "The Möbius Torus: A Geometric
# Model of the Electron as a Confined Spinor Mode" (2026),
# CC BY 4.0, DOI 10.5281/zenodo.23650113; the found exhibit is
# seated at research/found-exhibits/EXHIBIT-mobius-torus-post.md
# and the audit at research/mobius-torus/THE-MOBIUS-TORUS-AUDIT.md.
#
# Thelemic date: Sol in 9° 44′ Sagittarius (249° 44′ ecliptical),
# Luna in 18° 02′ Virgo (168° 02′ ecliptical), dies Martis,
# Moon 10 / Day 5 of 28, Anno V:xii e.n. (2026-12-01)
#
# 93.
#
# Authorship: Johnathan 'Qasparr' (Κασπάρρ) Monroe,
# Keeper of the Secret Treasure.
# Built under the founder's order of 2026-12-01 17:13 EST: the
# same treatment as the day's prior dives — analyze the exhibit,
# and use what is useful across the projects in synergy.
# The doctrine is the author's; the mechanisms are not.
#
# SCIENTIFIC ILLUMINISM — hypothesis → method → observation → result:
#   Hypothesis: that the house's fold apparatus (diplomatic_folds:
#     a glyph collapsed onto itself along a crease, the two halves
#     identified by mirror — its sworn finding: the fold performs
#     NO twist) lacks the one operation the exhibit's geometry is
#     built on: a HALF-TWIST carried by a transported frame, whose
#     holonomy is −1 — one circuit negates the surface frame, two
#     restore it. That holonomy is the classical picture of spinor
#     double-valuedness, and it is computable to machine precision.
#   Method: parametrize the standard un-elongated Möbius band,
#     build the surface frame from the ANALYTIC partials, transport
#     it around the centreline twice, and print the frame at
#     0, 2π, 4π unsmoothed; the parity battery re-derives every
#     number by finite differences — a road that does not pass
#     through this module's formulas — and runs two controls (a
#     cylinder, no twist; a full-twist band) to prove the battery
#     can tell twist counts apart.
#   Observation: at 2π the transverse and normal are negated to
#     ~1e-16 while the tangent stands; at 4π the frame is restored
#     to ~1e-16. The flip lives entirely in the surface-attached
#     pair (e, n) — exactly the antiperiodic spin structure the
#     exhibit's §2.1 asserts in words ("a spinor section changes
#     sign after one circuit and returns to itself after two").
#   Result: the instrument below; its boundary against the house
#     fold is printed at BOUNDARY and in the audit's §V.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# =============================================================================
"""The Möbius instrument — frame transport on the half-twisted band.

The standard Möbius band, centreline a circle of radius R:

    X(u, v) = ((R + v·cos(u/2))·cos u,
               (R + v·cos(u/2))·sin u,
               v·sin(u/2)),        u ∈ [0, 4π], v ∈ [−w, w]

A surface-attached frame (tangent t, transverse e, normal n = t × e)
carried around the centreline returns NEGATED in (e, n) after one
circuit and restored after two: the holonomy of the half-twist is
−1 on the surface frame. This module computes that transport from
the analytic partial derivatives; the spinor's algebraic factor
exp(−iθ/2) is exposed separately, as algebra, never dressed as
geometry.

THE BOUNDARY (the zero point between this instrument and the house
fold, printed at BOUNDARY below): diplomatic_folds identifies two
halves of a glyph along a crease, by mirror, in the plane — no
frame is transported and no twist occurs. This instrument
transports a frame in space along a band closed with a half-twist.
Same word "fold", two operations; the instruments part at the
crease, and the parting is the finding.
"""

import math

TWO_PI = 2.0 * math.pi

BOUNDARY = (
    "The house fold (diplomatic_folds) collapses a glyph onto "
    "itself along a crease and identifies the halves by mirror, "
    "in the plane: no frame is transported, and its sworn finding "
    "is that the fold performs no twist. The Möbius instrument "
    "transports a surface frame in space around a band closed "
    "with one half-twist: the frame's holonomy is -1 (negated at "
    "one circuit, restored at two). The zero point between the "
    "two instruments is the crease itself — the founder's point "
    "where convergence and divergence cross paths: on one side, "
    "identification without transport; on the other, transport "
    "with a half-twist. Neither instrument does the other's work."
)


# ----------------------------------------------------------------------
# Small vector helpers (tuples, no dependencies)
# ----------------------------------------------------------------------
def _norm(v):
    return math.sqrt(sum(x * x for x in v))


def _unit(v):
    n = _norm(v)
    return tuple(x / n for x in v)


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def _sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def _add(a, b):
    return tuple(x + y for x, y in zip(a, b))


# ----------------------------------------------------------------------
# The band and its frame
# ----------------------------------------------------------------------
def band_point(u, v, R=1.0):
    """X(u, v) on the standard Möbius band of centreline radius R."""
    c = R + v * math.cos(u / 2.0)
    return (c * math.cos(u), c * math.sin(u), v * math.sin(u / 2.0))


def _partial_u(u, v, R):
    c = R + v * math.cos(u / 2.0)
    dc = -(v / 2.0) * math.sin(u / 2.0)
    return (dc * math.cos(u) - c * math.sin(u),
            dc * math.sin(u) + c * math.cos(u),
            (v / 2.0) * math.cos(u / 2.0))


def _partial_v(u, v, R):
    return (math.cos(u / 2.0) * math.cos(u),
            math.cos(u / 2.0) * math.sin(u),
            math.sin(u / 2.0))


def frame_at(u, R=1.0):
    """The surface frame on the centreline (v = 0) at parameter u.

    Returns (point, t, e, n): t the centreline tangent, e the
    in-surface transverse direction, n = t × e the surface normal.
    Built from the analytic partials, not finite differences.
    """
    point = band_point(u, 0.0, R)
    t = _unit(_partial_u(u, 0.0, R))
    e = _unit(_partial_v(u, 0.0, R))
    n = _cross(t, e)
    return point, t, e, n


def frame_transport(R=1.0):
    """Transport the frame twice around the centreline; report the
    states at 0, 2π, 4π and the flip/restore residuals.

    flip_residual: |e(2π) + e(0)| and |n(2π) + n(0)| — zero iff the
    surface pair is exactly negated by one circuit.
    tangent_drift: |t(2π) − t(0)| — zero iff the tangent stands.
    restore_residual: the frame's total departure from itself
    after two circuits — zero iff the transport closes at 4π.
    """
    p0, t0, e0, n0 = frame_at(0.0, R)
    p1, t1, e1, n1 = frame_at(TWO_PI, R)
    p2, t2, e2, n2 = frame_at(2.0 * TWO_PI, R)
    return {
        "R": R,
        "states": {0.0: (p0, t0, e0, n0),
                   TWO_PI: (p1, t1, e1, n1),
                   2.0 * TWO_PI: (p2, t2, e2, n2)},
        "flip_residual_e": _norm(_add(e1, e0)),
        "flip_residual_n": _norm(_add(n1, n0)),
        "tangent_drift": _norm(_sub(t1, t0)),
        "restore_residual": max(_norm(_sub(t2, t0)),
                                _norm(_sub(e2, e0)),
                                _norm(_sub(n2, n0))),
        "same_point_residual": _norm(_sub(p1, p0)),
    }


def orientability_witness(R=1.0):
    """n(2π) · n(0) at the same centreline point: −1 exactly iff the
    surface admits no continuous normal — the band is non-orientable,
    sworn by one dot product."""
    _, _, _, n0 = frame_at(0.0, R)
    _, _, _, n1 = frame_at(TWO_PI, R)
    return _dot(n1, n0)


def spinor_factor(theta):
    """The algebraic statement, kept separate from the geometry:
    a spinor rotated by θ about a fixed axis carries the overall
    factor exp(−iθ/2) — −1 at θ = 2π, +1 at θ = 4π. Returned as a
    complex number; the band above is its picture, not its proof."""
    return complex(math.cos(theta / 2.0), -math.sin(theta / 2.0))


def antiperiodic_modes(count):
    """The mode numbers the half-twist imposes: a section that
    changes sign after one circuit quantizes at m = n + 1/2.
    Returns the first `count` mode numbers [1/2, 3/2, 5/2, ...] —
    the exhibit's §2.1 spectrum consequence, stated as arithmetic."""
    if count < 1:
        raise ValueError("count must be >= 1")
    return [n + 0.5 for n in range(count)]


def _self_check():
    r = frame_transport(1.0)
    assert r["flip_residual_e"] < 1e-12, r["flip_residual_e"]
    assert r["flip_residual_n"] < 1e-12, r["flip_residual_n"]
    assert r["tangent_drift"] < 1e-12, r["tangent_drift"]
    assert r["restore_residual"] < 1e-12, r["restore_residual"]
    assert abs(orientability_witness(1.0) + 1.0) < 1e-12
    assert abs(spinor_factor(TWO_PI) + 1.0) < 1e-12
    assert abs(spinor_factor(2.0 * TWO_PI) - 1.0) < 1e-12
    assert antiperiodic_modes(3) == [0.5, 1.5, 2.5]
    print("mobius self-checks: 8/8 PASS")
    print("flip residuals (e, n):", r["flip_residual_e"], r["flip_residual_n"])
    print("restore residual:", r["restore_residual"])


if __name__ == "__main__":
    _self_check()
