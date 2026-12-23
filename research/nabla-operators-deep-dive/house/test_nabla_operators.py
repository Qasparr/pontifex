#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tests for the ∇ nabla-operators instrument — Slice B, reel 1917258202870031.

    "Method of Science, Aim of Religion."
    Epigraph: "Do what thou wilt shall be the whole of the Law." — 93

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

Date: 23 December 2026 e.v.
Classification: Enterprise • Educational • Research & Development

DOCTRINE: each test states the claim, the independent road that checks
it, and its tolerance. Analytic values are derived by hand in comments;
nothing is asserted against the instrument's own output alone.
Run: python3 -m unittest test_nabla_operators -v   (or pytest)
93 — Live, Love, and let Love, Live.
"""

import math
import unittest

from nabla_operators import (
    grad, div, curl_z, laplacian, directional_derivative, contour_tangent,
    walk_contour, area_integral, flux_outward, circulation,
    flux_per_area_limit, circulation_per_area_limit,
    paddle_angular_velocity, neighbour_mean_residual, circle_mean,
    div_curl_3d, curl_grad_3d,
    f_bowl, f_saddle, f_exp_cos, f_log_r, f_gauss, f_cubic,
    F_source, F_sink, F_rotation, F_shear, F_vortex, F_mixed, F_grad_bowl,
)

POINTS = [(0.7, -0.4), (-1.2, 0.9), (0.3, 1.4), (2.0, 0.5)]


class TestGradient(unittest.TestCase):
    """∇f: values, ⟂ contour, steepest ascent."""

    def test_grad_bowl_analytic(self):
        # f=x²+y² ⇒ ∇f=(2x,2y) exactly; central diff is exact for quadratics.
        for x, y in POINTS:
            gx, gy = grad(f_bowl, x, y)
            self.assertAlmostEqual(gx, 2 * x, places=9)
            self.assertAlmostEqual(gy, 2 * y, places=9)

    def test_grad_gauss_analytic(self):
        # f=e^{−r²} ⇒ ∇f=−2(x,y)e^{−r²}: points *inward*, downhill to centre peak.
        for x, y in POINTS:
            gx, gy = grad(f_gauss, x, y)
            e = math.exp(-(x * x + y * y))
            self.assertAlmostEqual(gx, -2 * x * e, delta=1e-8)
            self.assertAlmostEqual(gy, -2 * y * e, delta=1e-8)

    def test_grad_perpendicular_to_contour_tangent(self):
        # The headline seat: ∇f · t̂ = 0 and |t̂|=1 at every witness point.
        for f in (f_bowl, f_gauss, f_saddle, f_exp_cos):
            for x, y in POINTS:
                gx, gy = grad(f, x, y)
                tx, ty = contour_tangent(f, x, y)
                self.assertAlmostEqual(math.hypot(tx, ty), 1.0, places=12)
                self.assertAlmostEqual(gx * tx + gy * ty, 0.0, delta=1e-12)

    def test_walking_contour_keeps_f_constant_full_turn(self):
        # Empirical ⟂: walk the unit circle contour of x²+y² a full turn
        # (6283 steps × 0.001 ≈ 2π); f must stay 1 and we must come home.
        worst, ex, ey = walk_contour(f_bowl, 1.0, 0.0, steps=6283, ds=0.001)
        self.assertLess(worst, 1e-9)
        self.assertAlmostEqual(ex, 1.0, delta=2e-3)
        self.assertAlmostEqual(ey, 0.0, delta=2e-3)

    def test_walking_gauss_contour_keeps_f_constant(self):
        worst, _, _ = walk_contour(f_gauss, 0.8, 0.0, steps=2000, ds=0.001)
        self.assertLess(worst, 1e-9)

    def test_directional_derivative_equals_grad_dot_u(self):
        # Independent road: differencing along u vs ∇f·u, 16 directions.
        x, y = 0.7, -0.4
        gx, gy = grad(f_gauss, x, y)
        for k in range(16):
            theta = 2 * math.pi * k / 16
            du = directional_derivative(f_gauss, x, y, theta)
            self.assertAlmostEqual(du, gx * math.cos(theta) + gy * math.sin(theta),
                                   delta=1e-8)

    def test_steepest_ascent_is_grad_direction_and_magnitude(self):
        # D_u f is maximal at θ = arg(∇f), value |∇f|; zero ⟂; min −|∇f| opposite.
        x, y = 0.7, -0.4
        gx, gy = grad(f_exp_cos, x, y)
        theta_star = math.atan2(gy, gx)
        mag = math.hypot(gx, gy)
        self.assertAlmostEqual(directional_derivative(f_exp_cos, x, y, theta_star),
                               mag, delta=1e-8)
        self.assertAlmostEqual(
            directional_derivative(f_exp_cos, x, y, theta_star + math.pi / 2),
            0.0, delta=1e-8)
        self.assertAlmostEqual(
            directional_derivative(f_exp_cos, x, y, theta_star + math.pi),
            -mag, delta=1e-8)
        # No sampled direction beats it.
        for k in range(72):
            self.assertLessEqual(
                directional_derivative(f_exp_cos, x, y, 2 * math.pi * k / 72),
                mag + 1e-8)

    def test_grad_vanishes_at_peak(self):
        gx, gy = grad(f_gauss, 0.0, 0.0)
        self.assertAlmostEqual(gx, 0.0, delta=1e-12)
        self.assertAlmostEqual(gy, 0.0, delta=1e-12)


class TestDivergence(unittest.TestCase):
    """∇·F: source/sink/incompressible, flux definition, theorem."""

    def test_div_source_sink_rotation_shear(self):
        for x, y in POINTS:
            self.assertAlmostEqual(div(F_source, x, y), 2.0, delta=1e-9)
            self.assertAlmostEqual(div(F_sink, x, y), -2.0, delta=1e-9)
            self.assertAlmostEqual(div(F_rotation, x, y), 0.0, delta=1e-9)
            self.assertAlmostEqual(div(F_shear, x, y), 0.0, delta=1e-9)

    def test_div_mixed_analytic(self):
        # F=(x²y, sin x·y) ⇒ div = 2xy + sin x.
        for x, y in POINTS:
            self.assertAlmostEqual(div(F_mixed, x, y), 2 * x * y + math.sin(x),
                                   delta=1e-8)

    def test_div_is_flux_per_area_limit(self):
        # Definition road: shrink the box, flux/area → div at centre,
        # with error shrinking as the box does (O(half²) by symmetry).
        x, y = 0.7, -0.4
        exact = div(F_mixed, x, y)
        errs = [abs(flux_per_area_limit(F_mixed, x, y, half) - exact)
                for half in (0.2, 0.1, 0.05)]
        self.assertLess(errs[-1], 1e-3)
        self.assertLess(errs[1], errs[0])
        self.assertLess(errs[2], errs[1])

    def test_divergence_theorem_mixed_field(self):
        # ∬div dA (area quadrature) = ∮F·n̂ds (edge quadrature), asymmetric box.
        box = (-1.0, 1.3, -0.6, 1.1)
        area = area_integral(lambda a, b: div(F_mixed, a, b), *box, n=120)
        flux = flux_outward(F_mixed, *box)
        self.assertAlmostEqual(area, flux, delta=1e-6)

    def test_divergence_theorem_source_closed_form(self):
        # F=(x,y), div=2, box area = 2.3×1.7 ⇒ both sides = 2·area = 7.82.
        box = (-1.0, 1.3, -0.6, 1.1)
        self.assertAlmostEqual(flux_outward(F_source, *box), 2 * 2.3 * 1.7, delta=1e-9)
        self.assertAlmostEqual(
            area_integral(lambda a, b: div(F_source, a, b), *box, n=60),
            2 * 2.3 * 1.7, delta=1e-9)

    def test_divergence_theorem_rotation_zero_flux(self):
        # Incompressible rotation: net outward flux exactly zero.
        self.assertAlmostEqual(flux_outward(F_rotation, -1, 1.3, -0.6, 1.1),
                               0.0, delta=1e-10)

    def test_sink_flux_negative(self):
        self.assertLess(flux_outward(F_sink, -1, 1, -1, 1), 0.0)


class TestCurlStokesPaddle(unittest.TestCase):
    """∇×F: circulation definition, Stokes, paddle ω=curl/2, traps."""

    def test_curl_canonical_fields(self):
        for x, y in POINTS:
            self.assertAlmostEqual(curl_z(F_rotation, x, y), 2.0, delta=1e-9)
            self.assertAlmostEqual(curl_z(F_shear, x, y), -1.0, delta=1e-9)
            self.assertAlmostEqual(curl_z(F_source, x, y), 0.0, delta=1e-9)
            self.assertAlmostEqual(curl_z(F_grad_bowl, x, y), 0.0, delta=1e-9)

    def test_curl_mixed_analytic(self):
        # F=(x²y, sin x·y) ⇒ curl = ∂x(sin x·y) − ∂y(x²y) = y cos x − x².
        for x, y in POINTS:
            self.assertAlmostEqual(curl_z(F_mixed, x, y), y * math.cos(x) - x * x,
                                   delta=1e-8)

    def test_curl_is_circulation_per_area_limit(self):
        x, y = 0.7, -0.4
        exact = curl_z(F_mixed, x, y)
        errs = [abs(circulation_per_area_limit(F_mixed, x, y, half) - exact)
                for half in (0.2, 0.1, 0.05)]
        self.assertLess(errs[-1], 1e-3)
        self.assertLess(errs[2], errs[0])

    def test_stokes_theorem_mixed_field(self):
        # ∮F·t̂ds = ∬(∇×F)·k̂dA, independent quadratures.
        box = (-1.0, 1.3, -0.6, 1.1)
        circ = circulation(F_mixed, *box)
        curl_area = area_integral(lambda a, b: curl_z(F_mixed, a, b), *box, n=120)
        self.assertAlmostEqual(circ, curl_area, delta=1e-6)

    def test_stokes_rotation_closed_form(self):
        # curl=2 ⇒ circulation = 2·area(box) = 2·2.3·1.7.
        self.assertAlmostEqual(circulation(F_rotation, -1, 1.3, -0.6, 1.1),
                               2 * 2.3 * 1.7, delta=1e-9)

    def test_paddle_half_solid_rotation(self):
        # THE factor-½ seat: F=(−y,x) is rotation at ω=1; curl=2; paddle ω=1.
        for x, y in POINTS:
            omega = paddle_angular_velocity(F_rotation, x, y, radius=0.05)
            self.assertAlmostEqual(omega, 1.0, delta=1e-9)
            self.assertAlmostEqual(omega, curl_z(F_rotation, x, y) / 2, delta=1e-9)

    def test_paddle_half_general_field_limit(self):
        # For a general field ω(r)→curl/2 as r→0, error shrinking with r.
        x, y = 0.7, -0.4
        half_curl = curl_z(F_mixed, x, y) / 2
        errs = [abs(paddle_angular_velocity(F_mixed, x, y, radius=r) - half_curl)
                for r in (0.2, 0.1, 0.05)]
        self.assertLess(errs[-1], 5e-3)
        self.assertLess(errs[2], errs[0])

    def test_trap_shear_straight_lines_nonzero_curl(self):
        # F=(y,0): streamlines are straight horizontal lines, yet curl=−1
        # and the paddle spins clockwise. Curl ≠ curved path.
        self.assertAlmostEqual(paddle_angular_velocity(F_shear, 0.3, 0.8, radius=0.05),
                               -0.5, delta=1e-9)

    def test_trap_vortex_circular_lines_zero_curl(self):
        # F=(−y,x)/r²: streamlines are circles, yet curl=0 for r>0 and a
        # small paddle (not enclosing origin) does not spin. The dual trap.
        for x, y in [(1.0, 0.0), (0.6, 0.8), (-1.5, 0.5)]:
            self.assertAlmostEqual(curl_z(F_vortex, x, y), 0.0, delta=1e-8)
            self.assertAlmostEqual(div(F_vortex, x, y), 0.0, delta=1e-8)
            self.assertAlmostEqual(
                paddle_angular_velocity(F_vortex, x, y, radius=0.05),
                0.0, delta=1e-3)


class TestLaplacian(unittest.TestCase):
    """∇²f: values, neighbour-mean law with convergence, sign reading."""

    def test_laplacian_bowl_and_gauss_analytic(self):
        for x, y in POINTS:
            self.assertAlmostEqual(laplacian(f_bowl, x, y), 4.0, delta=1e-6)
            r2 = x * x + y * y
            self.assertAlmostEqual(laplacian(f_gauss, x, y),
                                   (4 * r2 - 4) * math.exp(-r2), delta=1e-5)

    def test_laplacian_is_div_of_grad(self):
        # ∇²f = ∇·(∇f) by composing the operators (independent differencing).
        for x, y in POINTS:
            composed = div(lambda a, b: grad(f_gauss, a, b, h=1e-4), x, y, h=1e-3)
            self.assertAlmostEqual(composed, laplacian(f_gauss, x, y), delta=1e-4)

    def test_neighbour_mean_relation(self):
        # mean(neighbours) − centre = (h²/4)∇²f + O(h⁴).
        for f in (f_gauss, f_exp_cos, f_cubic):
            x, y = 0.7, -0.4
            h = 0.01
            residual = neighbour_mean_residual(f, x, y, h)
            predicted = h * h / 4 * laplacian(f, x, y)
            self.assertAlmostEqual(residual, predicted, delta=1e-7)

    def test_neighbour_mean_convergence_order(self):
        # Ratio test: halving h must cut the relation's error ~16× (O(h⁴)
        # remainder). Assert >8× to leave quadrature headroom — this is
        # what distinguishes a law from a coincidence at one h.
        x, y = 0.7, -0.4
        lap = (4 * (x * x + y * y) - 4) * math.exp(-(x * x + y * y))  # analytic
        errs = []
        for h in (0.2, 0.1, 0.05):
            errs.append(abs(neighbour_mean_residual(f_gauss, x, y, h)
                            - h * h / 4 * lap))
        self.assertGreater(errs[0] / errs[1], 8.0)
        self.assertGreater(errs[1] / errs[2], 8.0)

    def test_sign_reading_bowl_dome(self):
        # Bowl centre below neighbour mean (∇²>0); Gauss peak above (∇²<0).
        self.assertGreater(neighbour_mean_residual(f_bowl, 0.0, 0.0, 0.1), 0.0)
        self.assertLess(neighbour_mean_residual(f_gauss, 0.0, 0.0, 0.1), 0.0)
        self.assertAlmostEqual(laplacian(f_gauss, 0.0, 0.0), -4.0, delta=1e-5)


class TestIdentities(unittest.TestCase):
    """∇·(∇×F)=0 and ∇×(∇f)=0 — smallness AND h² shrink rate."""

    F3 = staticmethod(lambda a, b, c: (a * b * c, math.sin(a) * c, b * b - a))
    f3 = staticmethod(lambda a, b, c: a * a * b + math.sin(b * c) + c ** 3)

    def test_div_curl_zero(self):
        for pt in [(0.4, -0.7, 1.1), (-0.9, 0.3, 0.6)]:
            self.assertAlmostEqual(div_curl_3d(self.F3, *pt), 0.0, delta=1e-5)

    def test_curl_grad_zero(self):
        for pt in [(0.4, -0.7, 1.1), (-0.9, 0.3, 0.6)]:
            for component in curl_grad_3d(self.f3, *pt):
                self.assertAlmostEqual(component, 0.0, delta=1e-5)

    def test_curl_grad_planar(self):
        # Planar face of the same law: curl of any gradient field is 0.
        for f in (f_gauss, f_exp_cos, f_cubic):
            for x, y in POINTS:
                c = curl_z(lambda a, b, f=f: grad(f, a, b, h=1e-4), x, y, h=1e-3)
                self.assertAlmostEqual(c, 0.0, delta=1e-5)

    def test_identity_residue_shrinks_quadratically(self):
        # A true identity's finite-difference residue is pure truncation:
        # halving h cuts it ~4×. A merely small nonzero value would not.
        vals = [abs(div_curl_3d(self.F3, 0.4, -0.7, 1.1, h=h))
                for h in (4e-3, 2e-3, 1e-3)]
        self.assertGreater(vals[0] / vals[1], 3.0)
        self.assertGreater(vals[1] / vals[2], 3.0)

    def test_gradient_circulation_zero_conservative(self):
        # ∮∇f·dl = 0 around a closed loop (path independence, Stokes face).
        circ = circulation(lambda a, b: grad(f_gauss, a, b, h=1e-4),
                           -1, 1.3, -0.6, 1.1, n=200)
        self.assertAlmostEqual(circ, 0.0, delta=1e-6)


class TestHarmonic(unittest.TestCase):
    """∇²f=0: witnesses, mean-value property, maximum principle."""

    HARMONIC = [(f_saddle, (0.9, 0.2)), (f_exp_cos, (0.4, 0.7)),
                (f_cubic, (0.6, -0.8)), (f_log_r, (1.3, 0.4))]

    def test_harmonic_laplacian_zero(self):
        for f, (x, y) in self.HARMONIC:
            self.assertAlmostEqual(laplacian(f, x, y), 0.0, delta=1e-5,
                                   msg=f.__name__)

    def test_mean_value_property_circle(self):
        # Harmonic ⇒ mean over any circle (in domain) = centre value,
        # at several radii — the neighbour-mean law integrated.
        for f, (x, y) in self.HARMONIC:
            for r in (0.1, 0.3, 0.5):
                if f is f_log_r and r >= math.hypot(x, y):
                    continue  # circle must not enclose the singularity
                self.assertAlmostEqual(circle_mean(f, x, y, r), f(x, y),
                                       delta=1e-6, msg=f"{f.__name__} r={r}")

    def test_mean_value_fails_for_nonharmonic(self):
        # Control seat: the bowl's circle mean exceeds centre by exactly r²
        # (mean of x²+y² over circle radius r about origin = r²). If this
        # also passed at centre value, the harmonic test would prove nothing.
        self.assertAlmostEqual(circle_mean(f_bowl, 0.0, 0.0, 0.5), 0.25, delta=1e-9)

    def test_maximum_principle_sampled(self):
        # Harmonic on a disc: interior samples never exceed boundary max
        # (nor go below boundary min) — no interior peak or pit.
        f, cx, cy, R = f_exp_cos, 0.2, -0.1, 0.8
        boundary = [f(cx + R * math.cos(2 * math.pi * k / 360),
                      cy + R * math.sin(2 * math.pi * k / 360)) for k in range(360)]
        lo, hi = min(boundary), max(boundary)
        for i in range(-8, 9):
            for j in range(-8, 9):
                x, y = cx + i * R / 10, cy + j * R / 10
                if math.hypot(x - cx, y - cy) < R:
                    self.assertLessEqual(f(x, y), hi + 1e-12)
                    self.assertGreaterEqual(f(x, y), lo - 1e-12)


if __name__ == "__main__":
    unittest.main(verbosity=2)
