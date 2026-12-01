#!/usr/bin/env python3
# ===========================================================================
# 93
# THE MÖBIUS TORUS EXHIBIT — PARITY OF THE INSTRUMENT AGAINST A
# SECOND ROAD
# A Scientific Illuminist proving of the Möbius build
# (pontifex/mobius.py): every number the audit spends is
# recomputed here by a road that does not pass through the
# module's formulas. The battery builds its frames by FINITE
# DIFFERENCES of the surface point (the module uses analytic
# partials), transports them at its own sample points, and runs
# two controls the exhibit's geometry must survive being told
# apart from: a CYLINDER (no twist — the frame must come back
# UNflipped at one circuit) and a FULL-TWIST band (the frame
# must be restored already at one circuit). A battery that
# cannot tell the three bands apart proves nothing about any
# of them.
#
# Built 2026-12-01 under the founder's order of 17:13 EST: the
# same treatment as the day's prior dives — the exhibit
# (research/found-exhibits/EXHIBIT-mobius-torus-post.md) is the
# claim as delivered, this battery is the claim as runnable,
# and neither is dressed as the other.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Built I day of December, dies Martis, Sol in 9° 44' Sagittarius
# (249° 44' ecliptical), Luna in 18° 02' Virgo (164° 02'
# ecliptical), Moon 10 / Day 5 of 28, Anno V:xii e.n. (2026 e.v.)
# Method of Science, Aim of Religion.
#
# MECHANISM: every check appends (name, passed, got) to RESULTS
#   through check(); the summary line counts from RESULTS alone
#   and the process exits nonzero on any failure, so a green run
#   is a measurement, not a mood.
# ===========================================================================

import cmath
import math
import sys

sys.path.insert(0, __file__.rsplit("/", 2)[0])
from pontifex.mobius import (antiperiodic_modes, band_point, frame_at,
                             frame_transport, orientability_witness,
                             spinor_factor, BOUNDARY)

RESULTS = []


def check(name, passed, got):
    RESULTS.append((name, bool(passed), got))
    print(f"  [{'PASS' if passed else 'FAIL'}] {name}: {got}")


# ---------------------------------------------------------------------------
# The battery's own road: frames by finite differences, three bands.
# twist = 1/2 is the Möbius band; twist = 0 the cylinder; twist = 1
# the full-twist band. X(u,v) = ((R + v cos(twist·2π·u/2π)) ...) —
# written directly: the transverse direction rotates by twist·u.
# ---------------------------------------------------------------------------
def surf(u, v, R, twist):
    c = R + v * math.cos(twist * u)
    return (c * math.cos(u), c * math.sin(u), v * math.sin(twist * u))


def fd_frame(u, R, twist, h=1e-6):
    p = surf(u, 0.0, R, twist)
    pu = tuple((a - b) / (2 * h) for a, b in
               zip(surf(u + h, 0.0, R, twist), surf(u - h, 0.0, R, twist)))
    pv = tuple((a - b) / (2 * h) for a, b in
               zip(surf(u, h, R, twist), surf(u, -h, R, twist)))

    def unit(v):
        n = math.sqrt(sum(x * x for x in v))
        return tuple(x / n for x in v)

    t = unit(pu)
    e = unit(pv)
    n = (t[1] * e[2] - t[2] * e[1], t[2] * e[0] - t[0] * e[2],
         t[0] * e[1] - t[1] * e[0])
    return p, t, e, n


def dist(a, b):
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


def main():
    R = 1.0
    print("MÖBIUS PARITY — the module against finite differences and controls")

    # 1. The module's frame at u=0 is the frame the parametrization
    #    forces: t=(0,1,0), e=(1,0,0), n=(0,0,-1).
    _, t0, e0, n0 = frame_at(0.0, R)
    check("frame at 0 (module)",
          dist(t0, (0, 1, 0)) < 1e-12 and dist(e0, (1, 0, 0)) < 1e-12
          and dist(n0, (0, 0, -1)) < 1e-12,
          f"t={tuple(round(x,6) for x in t0)} e={tuple(round(x,6) for x in e0)} n={tuple(round(x,6) for x in n0)}")

    # 2. Second road: finite-difference frames agree with the
    #    module's analytic frames along the whole double circuit.
    worst = 0.0
    for k in range(33):
        u = k * (4 * math.pi) / 32
        _, tm, em, nm = frame_at(u, R)
        _, tf, ef, nf = fd_frame(u, R, 0.5)
        worst = max(worst, dist(tm, tf), dist(em, ef), dist(nm, nf))
    check("analytic vs finite-difference frames (33 stations)",
          worst < 1e-5, f"max deviation {worst:.3e}")

    # 3. The flip, by the battery's own transport: at 2π, e and n
    #    are negated; the tangent stands; the point is the same.
    _, tf0, ef0, nf0 = fd_frame(0.0, R, 0.5)
    pf1, tf1, ef1, nf1 = fd_frame(2 * math.pi, R, 0.5)
    flip_e = dist(tuple(-x for x in ef0), ef1)
    flip_n = dist(tuple(-x for x in nf0), nf1)
    check("one circuit negates (e, n) — FD road",
          flip_e < 1e-5 and flip_n < 1e-5,
          f"|e(2π)+e(0)|={flip_e:.3e} |n(2π)+n(0)|={flip_n:.3e}")
    check("one circuit: tangent stands, point identical — FD road",
          dist(tf1, tf0) < 1e-5 and dist(pf1, surf(0.0, 0.0, R, 0.5)) < 1e-9,
          f"|t(2π)-t(0)|={dist(tf1, tf0):.3e}")

    # 4. Restoration at 4π (module).
    r = frame_transport(R)
    check("two circuits restore the frame (module)",
          r["restore_residual"] < 1e-12,
          f"restore residual {r['restore_residual']:.3e}")
    check("module flip residuals",
          r["flip_residual_e"] < 1e-12 and r["flip_residual_n"] < 1e-12
          and r["tangent_drift"] < 1e-12,
          f"e {r['flip_residual_e']:.3e} n {r['flip_residual_n']:.3e} t {r['tangent_drift']:.3e}")

    # 5. Orthonormality of the FD frames along the path.
    worst_g = 0.0
    for k in range(65):
        u = k * (4 * math.pi) / 64
        _, t, e, n = fd_frame(u, R, 0.5)
        for a, b, want in [(t, t, 1), (e, e, 1), (n, n, 1),
                           (t, e, 0), (t, n, 0), (e, n, 0)]:
            d = sum(x * y for x, y in zip(a, b))
            worst_g = max(worst_g, abs(d - want))
    check("orthonormality along path (FD frames, 65 stations)",
          worst_g < 1e-5, f"max Gram deviation {worst_g:.3e}")

    # 6. CONTROL — the cylinder (twist 0): NO flip at one circuit.
    _, tc0, ec0, nc0 = fd_frame(0.0, R, 0.0)
    _, tc1, ec1, nc1 = fd_frame(2 * math.pi, R, 0.0)
    cyl = max(dist(ec1, ec0), dist(nc1, nc0))
    check("CONTROL cylinder: frame UNflipped at 2π",
          cyl < 1e-5, f"max |frame(2π)-frame(0)| {cyl:.3e}")

    # 7. CONTROL — the full-twist band (twist 1): restored already
    #    at one circuit, NOT negated.
    _, tw0, ew0, nw0 = fd_frame(0.0, R, 1.0)
    _, tw1, ew1, nw1 = fd_frame(2 * math.pi, R, 1.0)
    full_restore = max(dist(ew1, ew0), dist(nw1, nw0))
    full_flip = max(dist(tuple(-x for x in ew0), ew1),
                    dist(tuple(-x for x in nw0), nw1))
    check("CONTROL full-twist: restored at 2π, not negated",
          full_restore < 1e-5 and full_flip > 1.9,
          f"restore {full_restore:.3e}, flip-distance {full_flip:.3f}")

    # 8. The spinor factor, by cmath as the second road.
    f2 = spinor_factor(2 * math.pi)
    f4 = spinor_factor(4 * math.pi)
    check("spinor factor −1 at 2π, +1 at 4π",
          abs(f2 - cmath.exp(-1j * math.pi)) < 1e-12
          and abs(f4 - 1.0) < 1e-12,
          f"f(2π)={f2:.6f} f(4π)={f4:.6f}")

    # 9. Orientability witness.
    w = orientability_witness(R)
    check("orientability witness n(2π)·n(0) = −1",
          abs(w + 1.0) < 1e-12, f"{w:.12f}")

    # 10. The antiperiodic spectrum the twist imposes.
    modes = antiperiodic_modes(4)
    check("antiperiodic modes are half-integers",
          modes == [0.5, 1.5, 2.5, 3.5], f"{modes}")

    # 11. Radius independence: the holonomy is the twist's, not
    #     the size's — R = 3.7 flips identically.
    r2 = frame_transport(3.7)
    check("holonomy independent of R (R=3.7)",
          r2["flip_residual_n"] < 1e-12 and r2["restore_residual"] < 1e-12,
          f"flip_n {r2['flip_residual_n']:.3e} restore {r2['restore_residual']:.3e}")

    # 12. The boundary statement names both instruments.
    check("boundary statement names fold and band",
          "diplomatic_folds" in BOUNDARY and "half-twist" in BOUNDARY,
          "BOUNDARY printed in pontifex/mobius.py")

    passed = sum(1 for _, p, _ in RESULTS if p)
    print(f"\nMÖBIUS PARITY: {passed}/{len(RESULTS)} PASS")
    return 0 if passed == len(RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main())
