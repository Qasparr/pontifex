#!/usr/bin/env python3
"""
mobius_transport.py -- Mobius band frame transport (house audit)

What it computes:
  1. The standard (un-elongated) Mobius band, centreline a circle of
     radius R in the xy-plane, half-width w:
         X(u, v) = ((R + v*cos(u/2))*cos u,
                    (R + v*cos(u/2))*sin u,
                     v*sin(u/2)),
     with u in [0, 4*pi] (two circuits of the centreline), v in [-w, w].

  2. A surface-attached orthonormal frame transported along the
     centreline (v = 0): tangent t along the centreline, in-surface
     transverse direction e (the v-direction), and surface normal
     n = t x e.  The frame is printed at u = 0, 2*pi, 4*pi.

Why:
  After ONE circuit (u = 2*pi) the centreline point is the same point
  in space, but e and n come back NEGATED -- the half-twist.  After
  TWO circuits (u = 4*pi) the frame is restored exactly.  This is the
  classical geometric picture of spinor double-valuedness (4*pi
  symmetry, Dirac belt trick), and the same transport is the direct
  numerical proof that the surface is non-orientable: no continuous
  choice of normal exists around the closed centreline.

  Part 3 is kept separate on purpose: the algebraic spinor statement.
  A two-component spinor under rotation by theta about a fixed axis
  is multiplied by exp(-i*theta*sigma/2), which is -1 at theta = 2*pi
  and +1 at theta = 4*pi.  The band is the picture; this is the algebra.

Method:
  All frame vectors are built from the analytic partial derivatives
  Xu and Xv of X(u, v), normalised, not from finite differences, so
  the printed values are the derivatives themselves, not an
  approximation of them.  Orthonormality is then checked numerically
  on a dense sample of the whole path.
"""

import numpy as np

# ----------------------------------------------------------------------
# Parameters of the standard band
# ----------------------------------------------------------------------
R = 2.0   # centreline radius
W = 0.5   # half-width (v in [-W, W]); the transport itself runs at v = 0

np.set_printoptions(precision=10, suppress=False, linewidth=120)


# ----------------------------------------------------------------------
# Geometry: surface point and analytic partial derivatives
# ----------------------------------------------------------------------
def surface_point(u, v):
    """X(u, v) on the Mobius band."""
    c = R + v * np.cos(u / 2.0)
    return np.array([
        c * np.cos(u),
        c * np.sin(u),
        v * np.sin(u / 2.0),
    ])


def partial_u(u, v):
    """dX/du, analytic.

    X = ((R + v cos(u/2)) cos u, (R + v cos(u/2)) sin u, v sin(u/2))
    d/du of the radial factor (R + v cos(u/2)) is -(v/2) sin(u/2).
    """
    c = R + v * np.cos(u / 2.0)
    dc = -(v / 2.0) * np.sin(u / 2.0)
    return np.array([
        dc * np.cos(u) - c * np.sin(u),
        dc * np.sin(u) + c * np.cos(u),
        (v / 2.0) * np.cos(u / 2.0),
    ])


def partial_v(u, v):
    """dX/dv, analytic: derivative w.r.t. the transverse coordinate."""
    return np.array([
        np.cos(u / 2.0) * np.cos(u),
        np.cos(u / 2.0) * np.sin(u),
        np.sin(u / 2.0),
    ])


def frame_at(u):
    """Surface-attached orthonormal frame on the centreline (v = 0).

    t = Xu / |Xu|   tangent along the centreline
    e = Xv / |Xv|   in-surface transverse direction
    n = t x e       surface normal

    Returns (point, t, e, n).
    """
    point = surface_point(u, 0.0)
    xu = partial_u(u, 0.0)
    xv = partial_v(u, 0.0)
    t = xu / np.linalg.norm(xu)
    e = xv / np.linalg.norm(xv)
    n = np.cross(t, e)
    return point, t, e, n


def fmt(vec):
    return np.array2string(vec, precision=10, suppress_small=False,
                           formatter={"float_kind": lambda x: f"{x:+.10f}"})


# ----------------------------------------------------------------------
# Part 1 + 2: frame transport around the centreline, twice
# ----------------------------------------------------------------------
def main():
    print("=" * 72)
    print("MOBIUS BAND FRAME TRANSPORT")
    print("=" * 72)
    print(f"Centreline radius R = {R}, half-width w = {W}")
    print("X(u,v) = ((R + v cos(u/2)) cos u, (R + v cos(u/2)) sin u, v sin(u/2))")
    print("Frame at v=0:  t = Xu/|Xu| (tangent),  e = Xv/|Xv| (transverse),")
    print("               n = t x e (surface normal)")
    print()

    frames = {}
    for label, u in [("u = 0", 0.0), ("u = 2*pi (ONE circuit)", 2.0 * np.pi),
                     ("u = 4*pi (TWO circuits)", 4.0 * np.pi)]:
        point, t, e, n = frame_at(u)
        frames[u] = (point, t, e, n)
        print(f"--- {label} ---")
        print(f"  centreline point X(u,0) = {fmt(point)}")
        print(f"  tangent     t           = {fmt(t)}")
        print(f"  transverse  e           = {fmt(e)}")
        print(f"  normal      n           = {fmt(n)}")
        print()

    _, t0, e0, n0 = frames[0.0]
    _, t1, e1, n1 = frames[2.0 * np.pi]
    _, t2, e2, n2 = frames[4.0 * np.pi]

    print("--- Comparison: one circuit vs start ---")
    print(f"  e(2pi) + e(0)  = {fmt(e1 + e0)}   (zero => e negated)")
    print(f"  n(2pi) + n(0)  = {fmt(n1 + n0)}   (zero => n negated)")
    print(f"  t(2pi) - t(0)  = {fmt(t1 - t0)}   (zero => t unchanged)")
    print(f"  |e(2pi) + e(0)| = {np.linalg.norm(e1 + e0):.3e}")
    print(f"  |n(2pi) + n(0)| = {np.linalg.norm(n1 + n0):.3e}")
    print()
    print("--- Comparison: two circuits vs start ---")
    print(f"  e(4pi) - e(0)  = {fmt(e2 - e0)}   (zero => e restored)")
    print(f"  n(4pi) - n(0)  = {fmt(n2 - n0)}   (zero => n restored)")
    print(f"  t(4pi) - t(0)  = {fmt(t2 - t0)}   (zero => t restored)")
    print(f"  |e(4pi) - e(0)| = {np.linalg.norm(e2 - e0):.3e}")
    print(f"  |n(4pi) - n(0)| = {np.linalg.norm(n2 - n0):.3e}")
    print(f"  |t(4pi) - t(0)| = {np.linalg.norm(t2 - t0):.3e}")
    print()

    # ------------------------------------------------------------------
    # Sanity check A: orthonormality along the whole path
    # ------------------------------------------------------------------
    print("=" * 72)
    print("SANITY CHECK A: orthonormality along the path, u in [0, 4*pi]")
    print("=" * 72)
    us = np.linspace(0.0, 4.0 * np.pi, 4001)
    max_dev = 0.0
    for u in us:
        _, t, e, n = frame_at(u)
        gram = np.array([
            [t @ t, t @ e, t @ n],
            [e @ t, e @ e, e @ n],
            [n @ t, n @ e, n @ n],
        ])
        dev = np.max(np.abs(gram - np.eye(3)))
        max_dev = max(max_dev, dev)
    print(f"  samples checked                 = {len(us)}")
    print(f"  max |Gram - I| deviation        = {max_dev:.3e}")
    print()

    # ------------------------------------------------------------------
    # Sanity check B: non-orientability at the same spatial point
    # ------------------------------------------------------------------
    print("=" * 72)
    print("SANITY CHECK B: non-orientability (same point, opposite normal)")
    print("=" * 72)
    p0, _, _, n_start = frame_at(0.0)
    p1, _, _, n_one = frame_at(2.0 * np.pi)
    print(f"  X(0,0)    = {fmt(p0)}")
    print(f"  X(2pi,0)  = {fmt(p1)}")
    print(f"  |X(2pi,0) - X(0,0)|   = {np.linalg.norm(p1 - p0):.3e}  (same point)")
    print(f"  n(0)                  = {fmt(n_start)}")
    print(f"  n(2pi)                = {fmt(n_one)}")
    print(f"  |n(2pi) + n(0)|       = {np.linalg.norm(n_one + n_start):.3e}  (n(2pi) = -n(0))")
    print(f"  n(2pi) . n(0)         = {n_one @ n_start:+.10f}  (-1 => exactly opposite)")
    print()

    # ------------------------------------------------------------------
    # Part 3 (separate): the algebraic spinor statement
    # ------------------------------------------------------------------
    print("=" * 72)
    print("PART 3 (ALGEBRA, SEPARATE FROM THE BAND): spinor under rotation")
    print("=" * 72)
    print("Rotation about the fixed z-axis by theta acts on a two-component")
    print("spinor as U(theta) = exp(-i theta sigma_z / 2)")
    print("                   = diag(exp(-i theta/2), exp(+i theta/2)).")
    print("Initial spinor psi(0) = (1/sqrt(2)) * (1, 1), chosen generic so")
    print("that an overall sign flip is visible in both components.")
    print()
    sigma_z = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=complex)
    psi0 = np.array([1.0, 1.0], dtype=complex) / np.sqrt(2.0)

    def spinor_at(theta):
        # exp(-i theta sigma_z / 2), evaluated as a diagonal matrix.
        u_mat = np.diag([np.exp(-0.5j * theta), np.exp(+0.5j * theta)])
        return u_mat, u_mat @ psi0

    for label, theta in [("theta = 0", 0.0),
                         ("theta = 2*pi", 2.0 * np.pi),
                         ("theta = 4*pi", 4.0 * np.pi)]:
        u_mat, psi = spinor_at(theta)
        ratio = psi / psi0  # componentwise ratio to the initial spinor
        print(f"--- {label} ---")
        print(f"  exp(-i theta/2) = {np.exp(-0.5j * theta):+.10f}")
        print(f"  psi(theta)      = ({psi[0]:+.10f}, {psi[1]:+.10f})")
        print(f"  psi / psi(0)    = ({ratio[0]:+.10f}, {ratio[1]:+.10f})"
              "   (overall factor)")
        print()
    print("Reading: at theta = 2*pi the overall factor is -1 in BOTH")
    print("components (psi = -psi(0)); at theta = 4*pi it is +1")
    print("(psi = +psi(0)). The spinor is double-valued under rotation;")
    print("the band frame above shows the same 2pi-flip / 4pi-restore")
    print("pattern geometrically.")


if __name__ == "__main__":
    main()
