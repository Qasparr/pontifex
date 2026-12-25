#!/usr/bin/env python3
# =============================================================================
# PONTIFEX — tests/test_limit_gate.py — Path Gate test suite, 2026-12-25.
# Epigraph: "Method of Science, Aim of Religion."
# 93. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SCIENTIFIC ILLUMINISM: every seat of limit_gate.py is exercised,
# including every refusal — a gate untested is a claim.
# "Live, Love, and let Love, Live."
# =============================================================================
"""MECHANISM: unittest, exact Fraction assertions, no tolerances.
DOCTRINE: refusals are tested for their triple (reasoning/proof/lift),
not merely for raising."""

import sys
import unittest
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import limit_gate as lg  # noqa: E402


class TestFunctionSeat(unittest.TestCase):
    def test_parabola_height_exact(self):
        for t in (Fraction(1, 10), Fraction(1, 100), Fraction(-3, 7)):
            self.assertEqual(lg.f(t, t * t), Fraction(1, 2))

    def test_valley_depth_exact(self):
        self.assertEqual(lg.f(Fraction(1, 5), Fraction(-1, 25)), Fraction(-1, 2))

    def test_origin_refused_with_triple(self):
        with self.assertRaises(lg.GateRefusal) as ctx:
            lg.f(0, 0)
        self.assertTrue(ctx.exception.reasoning)
        self.assertTrue(ctx.exception.proof)
        self.assertTrue(ctx.exception.lift)

    def test_float_parameter_refused(self):
        with self.assertRaises(lg.GateRefusal):
            lg.f(0.1, 0.01)

    def test_am_gm_bound_holds_on_grid(self):
        bound = lg.am_gm_bound()
        self.assertEqual(bound, Fraction(1, 2))
        for i in range(-5, 6):
            for j in range(-5, 6):
                if i == j == 0:
                    continue
                v = lg.f(Fraction(i, 7), Fraction(j, 11))
                self.assertLessEqual(abs(v), bound)


class TestPathFamilies(unittest.TestCase):
    def test_all_lines_zero(self):
        for m in (0, 1, -1, Fraction(3, 7), Fraction(-100, 1)):
            self.assertEqual(lg.path_limit({"kind": "line", "m": m}), 0)

    def test_y_axis_zero(self):
        self.assertEqual(lg.path_limit({"kind": "y_axis"}), 0)

    def test_power_balancing_seat(self):
        self.assertEqual(lg.path_limit({"kind": "power", "c": 1, "k": 2}),
                         Fraction(1, 2))
        self.assertEqual(lg.path_limit({"kind": "power", "c": 2, "k": 2}),
                         Fraction(2, 5))
        self.assertEqual(lg.path_limit({"kind": "power", "c": -1, "k": 2}),
                         Fraction(-1, 2))

    def test_power_off_balance_zero(self):
        for k in (1, 3, Fraction(3, 2), Fraction(5, 2)):
            self.assertEqual(lg.path_limit({"kind": "power", "c": 3, "k": k}), 0)

    def test_blowup_chart_matches_power(self):
        for u in (0, 1, -1, Fraction(2, 3)):
            self.assertEqual(lg.path_limit({"kind": "blowup", "u": u}),
                             lg.blowup_chart_value(u))

    def test_x_power_zero(self):
        for k in (1, 2, Fraction(1, 2)):
            self.assertEqual(lg.path_limit({"kind": "x_power", "c": 1, "k": k}), 0)

    def test_bad_paths_refused(self):
        for bad in (None, {}, {"kind": "spiral"},
                    {"kind": "power", "c": 1, "k": 0},
                    {"kind": "power", "c": 1, "k": -2},
                    {"kind": "line", "m": 0.5}):
            with self.assertRaises(lg.GateRefusal):
                lg.path_limit(bad)


class TestVerdicts(unittest.TestCase):
    def test_two_path_dne_proven(self):
        v = lg.two_path_verdict([{"kind": "line", "m": 0},
                                 {"kind": "power", "c": 1, "k": 2}])
        self.assertEqual(v["verdict"], "DNE")
        self.assertTrue(v["proven"])
        self.assertEqual(v["path_limits"], [Fraction(0), Fraction(1, 2)])

    def test_agreement_refused_not_existence(self):
        with self.assertRaises(lg.GateRefusal) as ctx:
            lg.two_path_verdict([{"kind": "line", "m": m}
                                 for m in (0, 1, -1, Fraction(3, 7))])
        self.assertIn("uniform", ctx.exception.lift)

    def test_single_path_refused(self):
        with self.assertRaises(lg.GateRefusal):
            lg.two_path_verdict([{"kind": "line", "m": 0}])

    def test_joint_from_lines_refused(self):
        with self.assertRaises(lg.GateRefusal):
            lg.joint_limit_from_lines()

    def test_polar_fenced(self):
        p = lg.polar_fixed_angle_limit()
        self.assertEqual(p["fixed_theta_limit"], 0)
        self.assertFalse(p["proves_joint_limit"])


class TestEpsilonWitness(unittest.TestCase):
    def test_witness_defeats_any_delta(self):
        for delta in (Fraction(1, 2), Fraction(1, 1000), 1e-9, 10):
            w = lg.epsilon_witness(delta)
            self.assertEqual(w["f_at_witness"], Fraction(1, 2))
            x, y = w["witness_point"]
            self.assertLess(float(x) ** 2 + float(y) ** 2, float(delta) ** 2)

    def test_bad_epsilon_refused(self):
        for eps in (Fraction(1, 2), Fraction(0), Fraction(-1, 4)):
            with self.assertRaises(lg.GateRefusal):
                lg.epsilon_witness(Fraction(1, 10), eps)

    def test_bad_delta_refused(self):
        for delta in (0, -1, float("inf")):
            with self.assertRaises(lg.GateRefusal):
                lg.epsilon_witness(delta)


class TestBlowupAndGateaux(unittest.TestCase):
    def test_weighted_invariance(self):
        r = lg.weighted_invariance_check(Fraction(2, 3), Fraction(1, 5),
                                         Fraction(1, 10))
        self.assertTrue(r["holds"])
        self.assertEqual(r["weights"], (1, 2))

    def test_zero_scale_refused(self):
        with self.assertRaises(lg.GateRefusal):
            lg.weighted_invariance_check(1, 1, 0)

    def test_blowup_range(self):
        self.assertEqual(lg.blowup_chart_value(1), Fraction(1, 2))
        self.assertEqual(lg.blowup_chart_value(-1), Fraction(-1, 2))
        self.assertEqual(lg.blowup_chart_value(0), 0)

    def test_directional_derivatives(self):
        self.assertEqual(lg.directional_derivative(1, 0), 0)
        self.assertEqual(lg.directional_derivative(0, 1), 0)
        self.assertEqual(lg.directional_derivative(1, 1), 1)
        with self.assertRaises(lg.GateRefusal):
            lg.directional_derivative(0, 0)

    def test_gateaux_linearity_fails_proofed(self):
        audit = lg.gateaux_linearity_audit()
        self.assertFalse(audit["linear"])
        self.assertIn("FAIL", audit["verdict"])


class TestPlateCounts(unittest.TestCase):
    def test_counts_hold(self):
        result = lg.assert_plate_counts()
        self.assertTrue(result["holds"])
        self.assertEqual(result["counts"]["luminous_points"], 13)
        self.assertEqual(result["counts"]["straight_spokes"], 12)
        self.assertEqual(result["counts"]["curved_paths"], 1)

    def test_calibration_numbers(self):
        cal = lg.calibration()
        self.assertEqual(cal["line_limit"], 0)
        self.assertEqual(cal["parabola_limit"], Fraction(1, 2))
        self.assertEqual(cal["valley_limit"], Fraction(-1, 2))
        self.assertEqual(cal["ridge_bound"], Fraction(1, 2))


if __name__ == "__main__":
    unittest.main()
