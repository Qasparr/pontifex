#!/usr/bin/env python3
# =============================================================================
# PONTIFEX — tests/test_physics_tree.py — Slice C instrument tests
# Physics Christmas Tree Deep Dive, MAGVS Teacher's Revision plate.
#
# Epigraph: "Method of Science, Aim of Religion."
# Date: XXV day of December, Dies Veneris, Sol in Capricorn,
# Anno V:xii e.n. (2026 e.v.)
# 93.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
#
# SCIENTIFIC ILLUMINISM: hypothesis (each seat computes its calibration
# and refuses outside its domain) -> method (unittest, stdlib only, no
# third-party road) -> observation (runner output, counted) -> result.
# DOCTRINE: gate tests assert the whole triple — reasoning, proof, lift
# present in the refusal — not merely that *a* refusal happened.
# "Live, Love, and let Love, Live."
# =============================================================================

"""Tests for physics_tree. Run: python3 -m unittest discover -s tests -v
(from the project directory) or python3 tests/test_physics_tree.py."""

import math
import os
import sys
import unittest

# MECHANISM: import the instrument from the project root regardless of
# the caller's cwd, so the suite runs the same from anywhere.
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import physics_tree as pt  # noqa: E402


class GateAssertions:
    """DOCTRINE: a gate without reasoning/proof/lift is a claim; the
    helper makes every gate test prove the triple is seated."""

    def assertGate(self, fn, *args, **kwargs):
        with self.assertRaises(pt.GateRefusal) as ctx:
            fn(*args, **kwargs)
        err = ctx.exception
        for field in ("seat", "reasoning", "proof", "lift"):
            self.assertTrue(getattr(err, field), f"gate missing {field}")
        for word in ("reasoning:", "proof:", "lift:"):
            self.assertIn(word, str(err))
        return err


class TestStarRestEnergy(GateAssertions, unittest.TestCase):
    def test_electron_rest_energy_is_511_kev(self):
        ev = pt.rest_energy(pt.M_ELECTRON) / pt.E_CHARGE
        self.assertAlmostEqual(ev, 510_998.95, delta=1.0)

    def test_zero_mass_is_zero_energy_limit(self):
        self.assertEqual(pt.rest_energy(0.0), 0.0)

    def test_negative_mass_refused_with_triple(self):
        self.assertGate(pt.rest_energy, -1.0)

    def test_bool_and_string_and_nan_refused(self):
        self.assertGate(pt.rest_energy, True)
        self.assertGate(pt.rest_energy, "1 kg")
        self.assertGate(pt.rest_energy, math.nan)
        self.assertGate(pt.rest_energy, math.inf)


class TestBranchesSchrodinger(GateAssertions, unittest.TestCase):
    def test_level_ratios_are_1_4_9_16(self):
        e1 = pt.schrodinger_box_energy(1, pt.M_ELECTRON, 1e-10)
        ratios = [pt.schrodinger_box_energy(n, pt.M_ELECTRON, 1e-10) / e1
                  for n in (1, 2, 3, 4)]
        self.assertEqual(ratios, [1.0, 4.0, 9.0, 16.0])

    def test_stationary_check_holds_and_fails_honestly(self):
        e2 = pt.schrodinger_box_energy(2, pt.M_ELECTRON, 1e-10)
        good = pt.schrodinger_stationary_check(2, pt.M_ELECTRON, 1e-10, e2)
        self.assertTrue(good["holds"])
        self.assertEqual(good["rel_residual"], 0.0)
        bad = pt.schrodinger_stationary_check(2, pt.M_ELECTRON, 1e-10, e2 * 1.1)
        self.assertFalse(bad["holds"])
        self.assertAlmostEqual(bad["rel_residual"], 0.1, places=12)

    def test_n_zero_and_fractional_n_refused(self):
        self.assertGate(pt.schrodinger_box_energy, 0, pt.M_ELECTRON, 1e-10)
        self.assertGate(pt.schrodinger_box_energy, 1.5, pt.M_ELECTRON, 1e-10)
        self.assertGate(pt.schrodinger_box_energy, True, pt.M_ELECTRON, 1e-10)

    def test_bad_mass_length_and_tolerance_refused(self):
        self.assertGate(pt.schrodinger_box_energy, 1, 0.0, 1e-10)
        self.assertGate(pt.schrodinger_box_energy, 1, pt.M_ELECTRON, -1e-10)
        self.assertGate(pt.schrodinger_stationary_check,
                        1, pt.M_ELECTRON, 1e-10, 1e-18, rel_tol=0.0)
        self.assertGate(pt.schrodinger_stationary_check,
                        1, pt.M_ELECTRON, 1e-10, 1e-18, rel_tol=1.0)

    def test_de_broglie_wavelength(self):
        # Electron at 1e6 m/s: lambda = h/(m v) ~ 7.27e-10 m.
        lam = pt.de_broglie_wavelength(pt.M_ELECTRON * 1e6)
        self.assertAlmostEqual(lam, 7.2739e-10, delta=1e-13)
        self.assertGate(pt.de_broglie_wavelength, 0.0)
        self.assertGate(pt.de_broglie_wavelength, -1e-24)


class TestGarlandMaxwell(GateAssertions, unittest.TestCase):
    def test_maxwell_speed_recovers_c(self):
        check = pt.maxwell_c_check()
        self.assertTrue(check["holds"])
        self.assertLess(check["rel_diff"], 1e-9)
        self.assertAlmostEqual(check["speed_m_s"], pt.C, delta=1e-3)

    def test_medium_speed_is_c_over_n(self):
        # epsilon = 4 eps0, mu = mu0 -> v = c/2 (refractive index 2).
        v = pt.maxwell_wave_speed(4.0 * pt.EPSILON_0, pt.MU_0)
        self.assertAlmostEqual(v, pt.C / 2.0, delta=1e-3)

    def test_nonpositive_constants_and_bad_tol_refused(self):
        self.assertGate(pt.maxwell_wave_speed, 0.0, pt.MU_0)
        self.assertGate(pt.maxwell_wave_speed, pt.EPSILON_0, -pt.MU_0)
        self.assertGate(pt.maxwell_c_check, rel_tol=0.0)


class TestCurvesDirac(GateAssertions, unittest.TestCase):
    def test_gap_is_twice_rest_energy_and_1022_kev_for_electron(self):
        self.assertEqual(pt.dirac_gap(pt.M_ELECTRON),
                         2.0 * pt.rest_energy(pt.M_ELECTRON))
        self.assertAlmostEqual(pt.dirac_gap(pt.M_ELECTRON) / pt.E_CHARGE,
                               1_021_997.90, delta=2.0)

    def test_branches_mirror_and_meet_gap_at_rest(self):
        plus, minus = pt.dirac_energy_branches(0.0, pt.M_ELECTRON)
        self.assertEqual(plus, -minus)
        self.assertAlmostEqual(plus - minus, pt.dirac_gap(pt.M_ELECTRON),
                               delta=1e-25)

    def test_massless_branch_is_pc_and_sign_of_p_irrelevant(self):
        p = 1e-21
        self.assertEqual(pt.dirac_energy_branches(p, 0.0),
                         pt.dirac_energy_branches(-p, 0.0))
        self.assertAlmostEqual(pt.dirac_energy_branches(p, 0.0)[0],
                               p * pt.C, delta=1e-25)

    def test_origin_and_negative_mass_refused(self):
        self.assertGate(pt.dirac_energy_branches, 0.0, 0.0)
        self.assertGate(pt.dirac_gap, -pt.M_ELECTRON)
        self.assertGate(pt.dirac_energy_branches, 1e-21, -1.0)


class TestOrnamentsKepler(GateAssertions, unittest.TestCase):
    def test_earth_period_is_one_year(self):
        days = pt.kepler_period(pt.AU, pt.M_SUN) / 86_400.0
        self.assertAlmostEqual(days, 365.25, delta=0.05)

    def test_period_scales_as_a_to_three_halves(self):
        t1 = pt.kepler_period(pt.AU, pt.M_SUN)
        t8 = pt.kepler_period(4.0 * pt.AU, pt.M_SUN)  # 4^(3/2) = 8
        self.assertAlmostEqual(t8 / t1, 8.0, places=12)

    def test_nonpositive_axis_or_mass_refused(self):
        self.assertGate(pt.kepler_period, 0.0, pt.M_SUN)
        self.assertGate(pt.kepler_period, pt.AU, 0.0)
        self.assertGate(pt.kepler_period, -pt.AU, pt.M_SUN)


class TestStandHawking(GateAssertions, unittest.TestCase):
    def test_solar_mass_temperature(self):
        self.assertAlmostEqual(pt.hawking_temperature(pt.M_SUN),
                               6.17e-8, delta=0.02e-8)

    def test_temperature_inverse_in_mass(self):
        t1 = pt.hawking_temperature(pt.M_SUN)
        t2 = pt.hawking_temperature(2.0 * pt.M_SUN)
        self.assertAlmostEqual(t1 / t2, 2.0, places=12)

    def test_schwarzschild_radius_solar(self):
        self.assertAlmostEqual(pt.schwarzschild_radius(pt.M_SUN),
                               2953.0, delta=5.0)  # ~2.95 km

    def test_zero_and_negative_mass_refused(self):
        self.assertGate(pt.hawking_temperature, 0.0)
        self.assertGate(pt.hawking_temperature, -pt.M_SUN)
        self.assertGate(pt.schwarzschild_radius, 0.0)


class TestCountedPlate(GateAssertions, unittest.TestCase):
    def test_counts_assert_and_sum_to_thirteen_ring(self):
        counts = pt.assert_plate_counts()
        self.assertEqual(counts["equation_seats"], 6)
        self.assertEqual(counts["star_anchors"] + counts["ornament_seats"],
                         counts["luminous_points"])
        self.assertEqual(counts["luminous_points"], 13)
        self.assertEqual(counts["branch_tiers"] * counts["ornaments_per_tier"],
                         counts["ornament_seats"])

    def test_ornament_seats_geometry(self):
        self.assertEqual(len(pt.ORNAMENT_SEATS), 12)
        self.assertEqual([s.index for s in pt.ORNAMENT_SEATS],
                         list(range(1, 13)))
        # Tiers descend, half-width widens: a tree silhouette.
        tier_y = [next(s.y for s in pt.ORNAMENT_SEATS if s.tier == t)
                  for t in (1, 2, 3, 4)]
        self.assertEqual(tier_y, sorted(tier_y, reverse=True))
        tier_w = [max(abs(s.x) for s in pt.ORNAMENT_SEATS if s.tier == t)
                  for t in (1, 2, 3, 4)]
        self.assertEqual(tier_w, sorted(tier_w))
        # Star above all ornaments, stand below all.
        self.assertGreater(pt.STAR_ANCHOR[1], max(s.y for s in pt.ORNAMENT_SEATS))
        self.assertLess(pt.STAND_CENTRE[1], min(s.y for s in pt.ORNAMENT_SEATS))

    def test_calibration_report_all_seats_present(self):
        report = pt.calibration_report()
        for key in ("star_electron_rest_ev", "branch_ratios_n1_to_n4",
                    "garland_maxwell_c_check", "curves_electron_gap_ev",
                    "ornament_earth_period_days", "stand_solar_hawking_k",
                    "stand_solar_schwarzschild_m", "plate_counts"):
            self.assertIn(key, report)
        self.assertTrue(report["garland_maxwell_c_check"]["holds"])


if __name__ == "__main__":
    unittest.main(verbosity=2)

# =============================================================================
# Closing motto: "Live, Love, and let Love, Live."
# 93. All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# =============================================================================
