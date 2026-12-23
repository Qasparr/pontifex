#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
∇ — THE NABLA OPERATORS: GRADIENT, DIVERGENCE, CURL, LAPLACIAN
A Scientific Illuminist instrument of vector calculus, verified numerically.

    "Method of Science, Aim of Religion."

    Epigraph: "Do what thou wilt shall be the whole of the Law."
    Love is the law, love under will. — 93

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

Date: 23 December 2026 e.v.   Reel under audit: 1917258202870031 (Slice B)
Classification: Enterprise • Educational • Research & Development

DOCTRINE — what ∇ is, and what this instrument proves
------------------------------------------------------
∇ ("nabla", for its harp shape; also "del") is not a number and not,
by itself, a vector. It is a *differential operator* that only acquires
meaning by how it is married to a field:

    grad f   = ∇f        scalar field  -> vector field  (steepest ascent)
    div  F   = ∇·F       vector field  -> scalar field  (source density)
    curl F   = ∇×F       vector field  -> vector field  (local rotation)
    lap  f   = ∇²f = ∇·(∇f)  scalar -> scalar (curvature / neighbour mean)

MECHANISM — how the proof is made (no claim without its measurement)
--------------------------------------------------------------------
Every identity below is checked *numerically*, from definitions, by an
independent road from the one that states it:

  1. Gradient ⟂ contour:   walk the level curve f = const by its tangent
     and show f does not change while ∇f · tangent = 0; and that the
     directional derivative is maximal exactly along ∇f.
  2. Divergence theorem:   ∬_R (∇·F) dA  (area quadrature of the
     divergence)  =  ∮_∂R F·n̂ ds  (line quadrature of the outward flux),
     two quadratures that share no code path beyond evaluating F.
  3. Stokes / circulation: ∮_∂R F·t̂ ds  =  ∬_R (∇×F)·k̂ dA, and the
     paddle-wheel law: a free paddle in the flow spins at ω = (curl)/2.
  4. Laplacian neighbour-mean: mean of f over the 4 neighbours at distance
     h minus f(centre) = (h²/4)·∇²f + O(h⁴) — measured, with convergence.
  5. Identities: ∇·(∇×F) = 0 and ∇×(∇f) = 0, by finite differences of
     the composed operators (mixed partials cancel: Clairaut).
  6. Harmonic fields ∇²f = 0: mean-value property (circle average =
     centre value) and no interior extremum (maximum principle, sampled).

Tolerances are stated at each seat. A seat that cannot state its
tolerance fails the Method of Science and is not printed as proven.

Inputs:  analytic scalar/vector fields (callables), a point, a step h.
Outputs: operator values and theorem residuals (floats / tuples).
Processes: central differences O(h²), Simpson/midpoint quadrature.
Tolerances: per-function, documented; tests assert them.

93 — Live, Love, and let Love, Live.
"""

from __future__ import annotations

import math
from typing import Callable, Tuple

# ----------------------------------------------------------------------
# Types: a scalar field f(x, y) -> float; a vector field F(x, y) -> (Fx, Fy).
# DOCTRINE: keeping the two kinds distinct in the type names is the whole
# grammar of ∇ — grad eats a scalar, div/curl eat a vector, lap eats a
# scalar and returns a scalar. Confusing the kinds is the commonest error
# in popular reels, so the instrument refuses to blur them.
# ----------------------------------------------------------------------
ScalarField = Callable[[float, float], float]
VectorField = Callable[[float, float], Tuple[float, float]]

DEFAULT_H = 1e-5  # central-difference step; error O(h^2) ~ 1e-10, roundoff ~1e-11


# ======================================================================
# I. THE FOUR OPERATORS, FROM DEFINITIONS (central differences)
# ======================================================================

def grad(f: ScalarField, x: float, y: float, h: float = DEFAULT_H) -> Tuple[float, float]:
    """∇f = (∂f/∂x, ∂f/∂y).

    MECHANISM: central difference (f(x+h)-f(x-h))/2h, error O(h²).
    DOCTRINE: ∇f points in the direction of steepest increase of f and
    |∇f| is that maximal rate. It is therefore perpendicular to the
    level curve (contour) through the point — proved in §II, not assumed.
    """
    dfdx = (f(x + h, y) - f(x - h, y)) / (2.0 * h)
    dfdy = (f(x, y + h) - f(x, y - h)) / (2.0 * h)
    return (dfdx, dfdy)


def div(F: VectorField, x: float, y: float, h: float = DEFAULT_H) -> float:
    """∇·F = ∂Fx/∂x + ∂Fy/∂y.

    DOCTRINE: net outward flux per unit area in the limit of a small box.
    Positive = source, negative = sink, zero = incompressible there.
    The flux reading is proved against area quadrature in §III.
    """
    dfxdx = (F(x + h, y)[0] - F(x - h, y)[0]) / (2.0 * h)
    dfydy = (F(x, y + h)[1] - F(x, y - h)[1]) / (2.0 * h)
    return dfxdx + dfydy


def curl_z(F: VectorField, x: float, y: float, h: float = DEFAULT_H) -> float:
    """(∇×F)_z = ∂Fy/∂x − ∂Fx/∂y  (the only component in the plane).

    DOCTRINE: circulation per unit area in the limit of a small loop;
    a free paddle-wheel spins at half this rate (§IV). Sign: positive =
    counter-clockwise tendency (right-hand rule, thumb toward viewer).
    Note carefully: curl measures *local* rotation — a field can travel
    in circles with zero curl (free vortex) or go straight with nonzero
    curl (shear). Both seats are tested; reels routinely get this wrong.
    """
    dfydx = (F(x + h, y)[1] - F(x - h, y)[1]) / (2.0 * h)
    dfxdy = (F(x, y + h)[0] - F(x, y - h)[0]) / (2.0 * h)
    return dfydx - dfxdy


def laplacian(f: ScalarField, x: float, y: float, h: float = 1e-3) -> float:
    """∇²f = ∂²f/∂x² + ∂²f/∂y² = ∇·(∇f).

    MECHANISM: second central difference
    (f(x+h) − 2f(x) + f(x−h))/h² per axis, error O(h²). A larger h than
    for first derivatives is deliberate: second differences amplify
    roundoff as ε/h², so h=1e-3 balances truncation against roundoff.
    DOCTRINE: ∇²f > 0 where f sits *below* the mean of its neighbours
    (a bowl), < 0 above it (a dome), = 0 harmonic (§V–VI). It is also
    the diffusion/heat operator: ∂u/∂t = α∇²u flows downhill of it.
    """
    d2x = (f(x + h, y) - 2.0 * f(x, y) + f(x - h, y)) / (h * h)
    d2y = (f(x, y + h) - 2.0 * f(x, y) + f(x, y - h)) / (h * h)
    return d2x + d2y


def directional_derivative(f: ScalarField, x: float, y: float,
                           theta: float, h: float = DEFAULT_H) -> float:
    """D_u f for unit u = (cos θ, sin θ), by differencing along u itself.

    MECHANISM: independent road — it never calls grad(), so the identity
    D_u f = ∇f·u checked in the tests is a genuine cross-examination.
    """
    ux, uy = math.cos(theta), math.sin(theta)
    return (f(x + h * ux, y + h * uy) - f(x - h * ux, y - h * uy)) / (2.0 * h)


# ======================================================================
# II. GRADIENT ⟂ CONTOUR, AND STEEPEST ASCENT
# ======================================================================

def contour_tangent(f: ScalarField, x: float, y: float) -> Tuple[float, float]:
    """Unit tangent to the level curve f = const at (x, y): (−f_y, f_x)/|∇f|.

    DOCTRINE: rotating ∇f by 90° gives a direction along which f does
    not change to first order — that *is* the contour direction. The
    tests walk this tangent and measure f staying constant, which is
    the empirical content of "gradient perpendicular to contour".
    """
    gx, gy = grad(f, x, y)
    norm = math.hypot(gx, gy)
    if norm == 0.0:
        raise ValueError("gradient vanishes: contour direction undefined (critical point)")
    return (-gy / norm, gx / norm)


def walk_contour(f: ScalarField, x: float, y: float,
                 steps: int = 2000, ds: float = 0.001) -> Tuple[float, float, float]:
    """Walk the level curve by tangent steps, re-projecting onto f = f0.

    MECHANISM: predictor step along the tangent, then one Newton
    correction along ∇f, δ = −(f−f0)/|∇f|² · ∇f, which removes the
    O(ds²) drift off the curve. Returns (max |f − f0| seen after
    correction, final x, final y). If ∇f were not ⟂ to the contour,
    the tangent walk would climb or descend and |f − f0| could not be
    held at quadrature level by a correction *along ∇f alone* unless
    the two directions were truly orthogonal complements.
    """
    f0 = f(x, y)
    worst = 0.0
    for _ in range(steps):
        tx, ty = contour_tangent(f, x, y)
        x, y = x + ds * tx, y + ds * ty
        gx, gy = grad(f, x, y)
        denom = gx * gx + gy * gy
        if denom == 0.0:
            break
        corr = (f(x, y) - f0) / denom
        x, y = x - corr * gx, y - corr * gy
        worst = max(worst, abs(f(x, y) - f0))
    return (worst, x, y)


# ======================================================================
# III. DIVERGENCE THEOREM:  ∬ ∇·F dA  =  ∮ F·n̂ ds   (rectangle)
# ======================================================================

def _simpson_weights(n: int) -> list:
    """Composite Simpson weights for n+1 points (n even). Error O(h⁴)."""
    if n % 2 != 0:
        raise ValueError("Simpson needs an even number of intervals")
    w = [1.0] * (n + 1)
    for i in range(1, n):
        w[i] = 4.0 if i % 2 == 1 else 2.0
    return w


def area_integral(g: ScalarField, x0: float, x1: float,
                  y0: float, y1: float, n: int = 200) -> float:
    """∬ g dA over a rectangle by tensor-product Simpson. Error O(h⁴)."""
    wx = _simpson_weights(n)
    hx, hy = (x1 - x0) / n, (y1 - y0) / n
    total = 0.0
    for i in range(n + 1):
        x = x0 + i * hx
        row = 0.0
        for j in range(n + 1):
            row += wx[j] * g(x, y0 + j * hy)
        total += wx[i] * row
    return total * hx * hy / 9.0


def flux_outward(F: VectorField, x0: float, x1: float,
                 y0: float, y1: float, n: int = 400) -> float:
    """∮ F·n̂ ds around a rectangle, counter-clockwise, n̂ outward.

    MECHANISM: Simpson on each edge with the outward normal of that
    edge: bottom n̂=(0,−1), right (1,0), top (0,1), left (−1,0).
    Shares no code with area_integral(div) beyond evaluating F — the
    theorem is the meeting of two independent roads.
    """
    w = _simpson_weights(n)
    hx, hy = (x1 - x0) / n, (y1 - y0) / n
    bottom = sum(w[i] * (-F(x0 + i * hx, y0)[1]) for i in range(n + 1)) * hx / 3.0
    top = sum(w[i] * (F(x0 + i * hx, y1)[1]) for i in range(n + 1)) * hx / 3.0
    left = sum(w[j] * (-F(x0, y0 + j * hy)[0]) for j in range(n + 1)) * hy / 3.0
    right = sum(w[j] * (F(x1, y0 + j * hy)[0]) for j in range(n + 1)) * hy / 3.0
    return bottom + top + left + right


def circulation(F: VectorField, x0: float, x1: float,
                y0: float, y1: float, n: int = 400) -> float:
    """∮ F·t̂ ds counter-clockwise around a rectangle (Stokes, planar).

    MECHANISM: Simpson per edge with t̂ along the CCW traversal:
    bottom (+x), right (+y), top (−x), left (−y).
    """
    w = _simpson_weights(n)
    hx, hy = (x1 - x0) / n, (y1 - y0) / n
    bottom = sum(w[i] * F(x0 + i * hx, y0)[0] for i in range(n + 1)) * hx / 3.0
    right = sum(w[j] * F(x1, y0 + j * hy)[1] for j in range(n + 1)) * hy / 3.0
    top = sum(w[i] * (-F(x0 + i * hx, y1)[0]) for i in range(n + 1)) * hx / 3.0
    left = sum(w[j] * (-F(x0, y0 + j * hy)[1]) for j in range(n + 1)) * hy / 3.0
    return bottom + right + top + left


def flux_per_area_limit(F: VectorField, x: float, y: float,
                        half: float) -> float:
    """Flux out of a small square / its area → ∇·F at the centre.

    DOCTRINE: this is the *definition* of divergence as source density,
    measured directly, to be compared with the derivative definition.
    """
    flux = flux_outward(F, x - half, x + half, y - half, y + half, n=100)
    return flux / (4.0 * half * half)


def circulation_per_area_limit(F: VectorField, x: float, y: float,
                               half: float) -> float:
    """Circulation around a small square / its area → (∇×F)_z at centre."""
    circ = circulation(F, x - half, x + half, y - half, y + half, n=100)
    return circ / (4.0 * half * half)


# ======================================================================
# IV. THE PADDLE WHEEL:  ω = (∇×F)/2
# ======================================================================

def paddle_angular_velocity(F: VectorField, x: float, y: float,
                            radius: float = 0.01, spokes: int = 64) -> float:
    """Mean spin a free paddle-wheel of given radius takes from the flow.

    MECHANISM: average the tangential component of F around the rim,
    ω = ⟨F·t̂⟩ / r. By Stokes, ⟨F·t̂⟩·(2πr) = ∮F·t̂ds ≈ (curl)·πr²,
    hence ω → curl/2 as r → 0. The factor ½ is the seat reels most
    often drop: curl is *twice* the paddle's angular velocity, because
    for solid rotation F = ω×r one gets ∇×F = 2ω exactly.
    """
    total = 0.0
    for k in range(spokes):
        theta = 2.0 * math.pi * k / spokes
        px, py = x + radius * math.cos(theta), y + radius * math.sin(theta)
        fx, fy = F(px, py)
        tx, ty = -math.sin(theta), math.cos(theta)  # CCW tangent
        total += fx * tx + fy * ty
    return (total / spokes) / radius


# ======================================================================
# V. LAPLACIAN AS NEIGHBOUR MEAN
# ======================================================================

def neighbour_mean_residual(f: ScalarField, x: float, y: float, h: float) -> float:
    """Mean of the 4 neighbours at distance h, minus f(centre).

    DOCTRINE (Taylor): f(x±h,y)+f(x,y±h) = 4f + h²∇²f + O(h⁴), so
        neighbour_mean − f = (h²/4)·∇²f + O(h⁴).
    Sign reading: centre below its neighbours' mean ⇔ ∇²f > 0 (bowl,
    heat flows in); above ⇔ ∇²f < 0 (dome); equal ⇔ harmonic there.
    The discrete Laplacian of image processing / grid physics is this
    residual scaled by 4/h² — same seat, engineering dress.
    """
    mean = 0.25 * (f(x + h, y) + f(x - h, y) + f(x, y + h) + f(x, y - h))
    return mean - f(x, y)


def circle_mean(f: ScalarField, x: float, y: float,
                radius: float, samples: int = 720) -> float:
    """Mean of f over a circle — the mean-value property seat (§VI)."""
    total = 0.0
    for k in range(samples):
        theta = 2.0 * math.pi * k / samples
        total += f(x + radius * math.cos(theta), y + radius * math.sin(theta))
    return total / samples


# ======================================================================
# VI. COMPOSED IDENTITIES, BY FINITE DIFFERENCES OF THE COMPOSITION
# ======================================================================

# NOTE on honesty of seats: for a purely planar F lifted to 3D with
# Fz = 0, ∇×F = (0, 0, curl_z) and ∇·(∇×F) = ∂(curl_z)/∂z = 0
# identically — too cheap to count as proof. The identity seats below
# therefore use genuinely 3D fields, where the cancellation is the real
# mixed-partial (Clairaut) mechanism. No seat is faked.


def _curl3(F3, x, y, z, h=1e-4):
    """∇×F for a 3D field, central differences componentwise."""
    d = lambda g, axis: (  # noqa: E731 - small local differencer, named for clarity
        (g(x + h, y, z) - g(x - h, y, z)) / (2 * h) if axis == 0 else
        (g(x, y + h, z) - g(x, y - h, z)) / (2 * h) if axis == 1 else
        (g(x, y, z + h) - g(x, y, z - h)) / (2 * h))
    fx = lambda a, b, c: F3(a, b, c)[0]  # noqa: E731
    fy = lambda a, b, c: F3(a, b, c)[1]  # noqa: E731
    fz = lambda a, b, c: F3(a, b, c)[2]  # noqa: E731
    return (d(fz, 1) - d(fy, 2), d(fx, 2) - d(fz, 0), d(fy, 0) - d(fx, 1))


def div_curl_3d(F3, x: float, y: float, z: float, h: float = 2e-3) -> float:
    """∇·(∇×F) measured by differencing the curl field itself.

    MECHANISM: nested central differences; truncation O(h²) on a
    composition whose exact value is 0, so the measured residue must
    shrink ~h² — the tests check both smallness and the shrink rate,
    which distinguishes a true identity from a lucky zero.
    """
    cx = lambda a, b, c: _curl3(F3, a, b, c)[0]  # noqa: E731
    cy = lambda a, b, c: _curl3(F3, a, b, c)[1]  # noqa: E731
    cz = lambda a, b, c: _curl3(F3, a, b, c)[2]  # noqa: E731
    return ((cx(x + h, y, z) - cx(x - h, y, z)) / (2 * h)
            + (cy(x, y + h, z) - cy(x, y - h, z)) / (2 * h)
            + (cz(x, y, z + h) - cz(x, y, z - h)) / (2 * h))


def curl_grad_3d(f3, x: float, y: float, z: float, h: float = 2e-3):
    """∇×(∇f) measured by differencing the gradient field itself.

    DOCTRINE: a gradient field is irrotational — no paddle spins in a
    pure slope, and circulation around any loop in ∇f is zero (it is
    conservative: ∮∇f·dl = 0, path independence). Same nested-
    difference mechanism and shrink-rate check as div_curl_3d.
    """
    def grad3(a, b, c):
        hh = 1e-4
        return ((f3(a + hh, b, c) - f3(a - hh, b, c)) / (2 * hh),
                (f3(a, b + hh, c) - f3(a, b - hh, c)) / (2 * hh),
                (f3(a, b, c + hh) - f3(a, b, c - hh)) / (2 * hh))
    return _curl3(grad3, x, y, z, h=h)


# ======================================================================
# VII. CANONICAL FIELDS — the witnesses every seat is tried on
# ======================================================================

# Scalar witnesses (analytic ∇f / ∇²f known in closed form):
def f_bowl(x, y):        return x * x + y * y            # ∇f=(2x,2y), ∇²f=4
def f_saddle(x, y):      return x * x - y * y            # harmonic, ∇²f=0
def f_exp_cos(x, y):     return math.exp(x) * math.cos(y)  # harmonic
def f_log_r(x, y):       return math.log(math.hypot(x, y))  # harmonic, r>0
def f_gauss(x, y):       return math.exp(-(x * x + y * y))  # ∇²f=(4r²−4)f
def f_cubic(x, y):       return x ** 3 - 3.0 * x * y * y   # harmonic (Re z³)

# Vector witnesses:
def F_source(x, y):      return (x, y)                   # div=2, curl=0
def F_sink(x, y):        return (-x, -y)                 # div=−2, curl=0
def F_rotation(x, y):    return (-y, x)                  # div=0, curl=2 (ω=1)
def F_shear(x, y):       return (y, 0.0)                 # div=0, curl=−1, straight lines!
def F_vortex(x, y):                                      # div=0, curl=0 (r>0), circular lines!
    r2 = x * x + y * y
    return (-y / r2, x / r2)
def F_mixed(x, y):       return (x * x * y, math.sin(x) * y)  # general witness
def F_grad_bowl(x, y):   return (2.0 * x, 2.0 * y)       # = ∇(x²+y²): curl 0


def _demo() -> None:
    """Print the measured seats. Numbers first; the gloss follows them."""
    print("∇ NABLA OPERATORS — measured seats (Slice B, reel 1917258202870031)")
    print("Authorship: Johnathan 'Qasparr' Monroe, ARR. 93\n")

    f, x, y = f_gauss, 0.7, -0.4
    gx, gy = grad(f, x, y)
    tx, ty = contour_tangent(f, x, y)
    print(f"1. grad f_gauss at ({x},{y}) = ({gx:.6f},{gy:.6f}); "
          f"grad·tangent = {gx*tx+gy*ty:.2e}  (⟂ contour)")
    worst, ex, ey = walk_contour(f_bowl, 1.0, 0.0, steps=6283, ds=0.001)
    print(f"   contour walk r=1, full turn: max|f−f0|={worst:.2e}, "
          f"end=({ex:.4f},{ey:.4f})")

    for name, F in [("F_mixed", F_mixed), ("F_source", F_source), ("F_rotation", F_rotation)]:
        area = area_integral(lambda a, b, F=F: div(F, a, b), -1, 1.3, -0.6, 1.1, n=120)
        flux = flux_outward(F, -1, 1.3, -0.6, 1.1)
        circ = circulation(F, -1, 1.3, -0.6, 1.1)
        curl_area = area_integral(lambda a, b, F=F: curl_z(F, a, b), -1, 1.3, -0.6, 1.1, n=120)
        print(f"2/3. {name}: ∬div={area:.8f} ∮flux={flux:.8f} |Δ|={abs(area-flux):.2e}; "
              f"∮circ={circ:.8f} ∬curl={curl_area:.8f} |Δ|={abs(circ-curl_area):.2e}")

    print(f"4. paddle ω in F_rotation = {paddle_angular_velocity(F_rotation, 0.3, 0.8):.6f} "
          f"= curl/2 = {curl_z(F_rotation, 0.3, 0.8)/2:.6f}")
    h = 0.01
    res = neighbour_mean_residual(f_gauss, x, y, h)
    print(f"5. neighbour-mean residual = {res:.6e}; (h²/4)∇²f = "
          f"{h*h/4*laplacian(f_gauss, x, y):.6e}")
    F3 = lambda a, b, c: (a * b * c, math.sin(a) * c, b * b - a)  # noqa: E731
    f3 = lambda a, b, c: a * a * b + math.sin(b * c) + c ** 3  # noqa: E731
    print(f"6. ∇·(∇×F) = {div_curl_3d(F3, 0.4, -0.7, 1.1):.2e}; "
          f"∇×(∇f) = {tuple(round(v, 9) for v in curl_grad_3d(f3, 0.4, -0.7, 1.1))}")
    print(f"7. harmonic f_saddle: ∇²f = {laplacian(f_saddle, 0.9, 0.2):.2e}; "
          f"circle mean − centre = {circle_mean(f_saddle, 0.9, 0.2, 0.5) - f_saddle(0.9, 0.2):.2e}")
    print("\n93 — Live, Love, and let Love, Live.")


if __name__ == "__main__":
    _demo()
