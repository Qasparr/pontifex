#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

Tests for the gyroscopic precession court instrument, 2026-12-24.
XXIV day of December, Dies Iovis, Sol in Capricorn, 2026 e.v.

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice).

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

Scientific Illuminism: Method of Science, Aim of Religion.

MECHANISM: unittest seats, runnable with plain python3, no third-party
dependency; each test names the court claim it guards.
DOCTRINE: a test that cannot fail is decoration; every seat below
carries a numeric expectation derived independently of the code path
it checks (hand algebra, conservation, or the exact quadratic).

93 — Live, Love, and let Love, Live.
"""

import math
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from gyroscopic_precession import (
    integrate_L,
    ordinal_weighing,
    precession_rate_approx,
    sleeping_top_threshold,
    sleeping_top_threshold_shortened,
    steady_precession_roots,
    torque_vector,
)

# MECHANISM: the court's worked example, shared across seats.
# DOCTRINE: one geometry, weighed at every seat, so partings are
# attributable to the formula and never to a changed example.
M, R_CM, R_DISK = 0.1, 0.03, 0.025
I3 = 0.5 * M * R_DISK ** 2
I1 = 0.25 * M * R_DISK ** 2 + M * R_CM ** 2
OMEGA_1500 = 1500.0 * 2.0 * math.pi / 60.0


class TestFastTopRate(unittest.TestCase):
    # DOCTRINE: the plate's headline formula, guarded at its number.

    def test_worked_example_rate(self):
        # MECHANISM: 0.1*9.81*0.03 / (3.125e-5 * 157.0796) = 5.9954.
        self.assertAlmostEqual(
            precession_rate_approx(M, R_CM, I3, OMEGA_1500), 5.9954, places=3
        )

    def test_inverse_spin_scaling(self):
        # MECHANISM: doubling spin halves the rate, exactly.
        base = precession_rate_approx(M, R_CM, I3, OMEGA_1500)
        doubled = precession_rate_approx(M, R_CM, I3, 2.0 * OMEGA_1500)
        self.assertAlmostEqual(doubled, base / 2.0, places=12)

    def test_refuses_nonpositive_spin(self):
        # DOCTRINE: fail-closed gate carries reasoning/proof/lift.
        with self.assertRaises(ValueError) as ctx:
            precession_rate_approx(M, R_CM, I3, 0.0)
        for word in ("Reasoning:", "Proof:", "Lift:"):
            self.assertIn(word, str(ctx.exception))


class TestExactRoots(unittest.TestCase):
    # DOCTRINE: the approximation is measured against the exact top.

    def test_slow_root_at_20_degrees(self):
        slow, fast = steady_precession_roots(
            M, R_CM, I1, I3, OMEGA_1500, math.radians(20.0)
        )
        self.assertAlmostEqual(slow, 6.9808, places=3)
        self.assertAlmostEqual(fast, 42.4750, places=3)

    def test_roots_satisfy_quadratic(self):
        theta = math.radians(35.0)
        slow, fast = steady_precession_roots(M, R_CM, I1, I3, OMEGA_1500, theta)
        for omega_p in (slow, fast):
            residual = (
                I1 * math.cos(theta) * omega_p ** 2
                - I3 * OMEGA_1500 * omega_p
                + M * 9.81 * R_CM
            )
            self.assertAlmostEqual(residual, 0.0, places=12)

    def test_theta_90_degrees_is_exact_seat(self):
        # MECHANISM: cos(pi/2)=0 kills the quadratic term; the plate
        # formula is exact here within the steady model.
        slow, fast = steady_precession_roots(
            M, R_CM, I1, I3, OMEGA_1500, math.pi / 2.0
        )
        self.assertIsNone(fast)
        self.assertAlmostEqual(
            slow, precession_rate_approx(M, R_CM, I3, OMEGA_1500), places=9
        )

    def test_no_steady_precession_refused_with_proof(self):
        # MECHANISM: spin far below threshold => negative discriminant.
        with self.assertRaises(ValueError) as ctx:
            steady_precession_roots(M, R_CM, I1, I3, 10.0, math.radians(5.0))
        self.assertIn("discriminant", str(ctx.exception))

    def test_sleeping_theta_refused_here(self):
        with self.assertRaises(ValueError):
            steady_precession_roots(M, R_CM, I1, I3, OMEGA_1500, 0.0)


class TestSleepingThreshold(unittest.TestCase):
    # DOCTRINE: the shortened formula's parting, measured not asserted.

    def test_correct_threshold(self):
        crit = sleeping_top_threshold(M, R_CM, I1, I3)
        self.assertAlmostEqual(crit, 112.8388, places=3)
        self.assertAlmostEqual(crit * 60.0 / (2.0 * math.pi), 1077.53, places=1)

    def test_shortened_form_parts_by_sqrt_I1_over_I3(self):
        ratio = sleeping_top_threshold(
            M, R_CM, I1, I3
        ) / sleeping_top_threshold_shortened(M, R_CM, I3)
        self.assertAlmostEqual(ratio, math.sqrt(I1 / I3), places=12)
        self.assertGreater(ratio, 1.8)

    def test_counterexample_800_rpm(self):
        # MECHANISM: at 800 RPM the shortened form seats stability;
        # the correct threshold refuses it. The FAIL's proof, in code.
        omega_800 = 800.0 * 2.0 * math.pi / 60.0
        self.assertGreater(omega_800, sleeping_top_threshold_shortened(M, R_CM, I3))
        self.assertLess(omega_800, sleeping_top_threshold(M, R_CM, I1, I3))


class TestVectorModel(unittest.TestCase):
    # DOCTRINE: direction claims are computed from definitions.

    def test_torque_perpendicular_to_axis_and_gravity(self):
        theta = math.radians(20.0)
        axis = (math.sin(theta), 0.0, math.cos(theta))
        tau = torque_vector(M, R_CM, axis)
        dot_axis = sum(t * a for t, a in zip(tau, axis))
        self.assertAlmostEqual(dot_axis, 0.0, places=15)
        self.assertAlmostEqual(tau[2], 0.0, places=15)  # horizontal
        # MECHANISM: |tau| = m g r sin(theta), pointing along +y here:
        # r_vec in x-z plane crossed with downward force.
        self.assertAlmostEqual(
            math.sqrt(sum(t * t for t in tau)),
            M * 9.81 * R_CM * math.sin(theta),
            places=12,
        )
        self.assertGreater(tau[1], 0.0)

    def test_integration_conserves_L_and_theta(self):
        audit = integrate_L(M, R_CM, I3, OMEGA_1500, math.radians(20.0), 2.0, 0.001)
        self.assertAlmostEqual(audit["L_final"], audit["L_initial"], places=9)
        self.assertAlmostEqual(
            audit["theta_final"], audit["theta_initial"], places=9
        )

    def test_integration_rate_matches_prediction(self):
        audit = integrate_L(M, R_CM, I3, OMEGA_1500, math.radians(20.0), 2.0, 0.001)
        self.assertAlmostEqual(
            audit["mean_precession_rad_s"],
            audit["predicted_precession_rad_s"],
            places=6,
        )
        self.assertGreater(audit["azimuth_swept_rad"], 0.0)


class TestWeighings(unittest.TestCase):
    # DOCTRINE: TABVLA candidates weighed exactly, tier in the court file.

    def test_precession_equals_gyroscope(self):
        self.assertEqual(ordinal_weighing("PRECESSION"), 123)
        self.assertEqual(ordinal_weighing("GYROSCOPE"), 123)

    def test_seated_weighings(self):
        expected = {
            "TORQUE": 96,
            "SPIN": 58,
            "AXIS": 53,
            "TOP": 51,
            "GYROSCOPIC": 130,
            "ANGULAR": 74,
            "MOMENTUM": 114,
            "NUTATION": 114,
        }
        for word, value in expected.items():
            self.assertEqual(ordinal_weighing(word), value, word)

    def test_refuses_non_alpha(self):
        with self.assertRaises(ValueError):
            ordinal_weighing("TOP-51")


if __name__ == "__main__":
    unittest.main(verbosity=2)
