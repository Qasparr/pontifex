#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Method of Science, Aim of Religion."

TESTS OF THE STAGGERED LATTICE INSTRVMENT
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXIII day of December, Dies Mercurii, Sol in Capricorn,
Anno V:xii e.n. (2026 e.v.)

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

MECHANISM: stdlib unittest only -- the suite must run wherever the
instrument runs, with no pytest road to be gated by.  Every numeric
expectation below is derived independently of the implementation
(by hand arithmetic stated in the comment, or by a second formula),
never copied from the instrument's own output: a test that merely
echoes the code proves nothing, and a claim that cannot be
disproven is not seated as proof.

Run:  python3 -m unittest test_staggered_lattice -v
  or: python3 test_staggered_lattice.py

93 -- Live, Love, and let Love, Live.
"""

import cmath
import math
import unittest

from staggered_lattice import (
    SATVRN_SQVARE,
    STAVE_DELAYS_SAMPLES,
    STAVE_OFFSETS_DEG,
    comb_frequency_response,
    comb_peaks_and_notches,
    comb_response_at,
    non_convergence_metric,
    pairwise_phase_differences,
    require_satvrn_sqvare,
    staggered_comb_response,
    staggered_lattice,
    stave_phasors,
    summarize,
    validate_satvrn_sqvare,
)


class TestSatvrnSqvare(unittest.TestCase):
    """The square seat: exact integer arithmetic, no tolerance."""

    def test_canonical_square_is_magic_and_canonical(self):
        report = validate_satvrn_sqvare()
        self.assertTrue(report.is_magic)
        self.assertTrue(report.is_canonical)
        self.assertTrue(report.is_permutation_1_to_9)
        self.assertEqual(report.magic_constant, 15)
        self.assertEqual(report.total, 45)
        self.assertEqual(report.row_sums, (15, 15, 15))
        self.assertEqual(report.col_sums, (15, 15, 15))
        self.assertEqual(report.diag_sums, (15, 15))
        self.assertEqual(report.centre, 5)
        self.assertTrue(report.opposite_pairs_sum_to_10)
        self.assertEqual(report.errors, ())

    def test_rotation_is_magic_but_not_canonical(self):
        # DOCTRINE: magic and canon are separate seats.  Rotating
        # Saturn's square 90 degrees keeps every line at 15 and
        # loses the canonical arrangement; the report must say both.
        rotated = tuple(
            tuple(SATVRN_SQVARE[2 - c][r] for c in range(3))
            for r in range(3)
        )
        report = validate_satvrn_sqvare(rotated)
        self.assertTrue(report.is_magic)
        self.assertFalse(report.is_canonical)
        self.assertEqual(report.magic_constant, 15)

    def test_duplicate_cell_breaks_permutation(self):
        broken = ((4, 9, 2), (3, 5, 7), (8, 1, 1))  # 6 struck, 1 doubled
        report = validate_satvrn_sqvare(broken)
        self.assertFalse(report.is_magic)
        self.assertFalse(report.is_permutation_1_to_9)
        self.assertTrue(report.errors)

    def test_all_fives_is_line_consistent_but_not_saturn(self):
        # Every line sums to 15, yet no permutation: not Saturn.
        report = validate_satvrn_sqvare(((5, 5, 5),) * 3)
        self.assertEqual(report.magic_constant, 15)
        self.assertFalse(report.is_magic)

    def test_wrong_shape_and_types_are_named_not_raised(self):
        self.assertFalse(validate_satvrn_sqvare(((1, 2), (3, 4))).is_magic)
        self.assertFalse(
            validate_satvrn_sqvare(((4, 9, 2), (3, 5, 7), (8, 1, 6.0))).is_magic
        )
        # True == 1 in Python; the boolean must not smuggle itself in.
        self.assertFalse(
            validate_satvrn_sqvare(((4, 9, 2), (3, 5, 7), (8, True, 6))).is_magic
        )

    def test_require_raises_with_reasons(self):
        with self.assertRaises(ValueError):
            require_satvrn_sqvare(((1, 2, 3), (4, 5, 6), (7, 8, 9)))
        self.assertTrue(require_satvrn_sqvare().is_magic)


class TestStaggeredStaves(unittest.TestCase):
    """The stagger seat: 20 / 60 / 90, separations 40 / 70 / 30."""

    def test_offsets_are_the_commissioned_stagger(self):
        self.assertEqual(STAVE_OFFSETS_DEG, (20.0, 60.0, 90.0))
        self.assertEqual(STAVE_DELAYS_SAMPLES, (4, 9, 2))  # top row

    def test_phasors_are_unit_and_at_their_angles(self):
        for phi, phasor in zip(STAVE_OFFSETS_DEG, stave_phasors()):
            self.assertAlmostEqual(abs(phasor), 1.0, places=12)
            self.assertAlmostEqual(
                math.degrees(cmath.phase(phasor)), phi, places=9
            )

    def test_pairwise_differences(self):
        self.assertEqual(
            pairwise_phase_differences(),
            ((0, 1, 40.0), (0, 2, 70.0), (1, 2, 30.0)),
        )

    def test_lattice_seats_nine_cells_with_row_stagger(self):
        cells = staggered_lattice()
        self.assertEqual(len(cells), 9)
        self.assertEqual(sorted(c.value for c in cells), list(range(1, 10)))
        # Spatial stagger: x - col == phi/360 of a pitch, per row.
        for cell in cells:
            expected = STAVE_OFFSETS_DEG[cell.row] / 360.0
            self.assertAlmostEqual(cell.x - cell.col, expected, places=12)
            self.assertAlmostEqual(
                abs(cell.weighted_phasor), cell.value, places=12
            )
        # Weighted sum, derived independently: row sums are all 15,
        # so the total is 15 * sum of the three stave phasors.
        independent = 15 * sum(
            cmath.exp(1j * math.radians(phi)) for phi in STAVE_OFFSETS_DEG
        )
        seated = sum(c.weighted_phasor for c in cells)
        self.assertAlmostEqual(seated.real, independent.real, places=9)
        self.assertAlmostEqual(seated.imag, independent.imag, places=9)

    def test_lattice_refuses_unvalidated_square_and_wrong_stave_count(self):
        with self.assertRaises(ValueError):
            staggered_lattice(((1, 2, 3), (4, 5, 6), (7, 8, 9)))
        with self.assertRaises(ValueError):
            staggered_lattice(offsets_deg=(20.0, 60.0))


class TestCombFilter(unittest.TestCase):
    """The comb seat: DC and notch magnitudes derived by hand."""

    def test_feedforward_dc_and_notch(self):
        # fs=48000, D=4: peaks at k*12000, notches at 6000+ k*12000.
        # |H(0)| = |1+g| = 1.5; |H(6000)| = |1-g| = 0.5 for g=0.5.
        dc = comb_response_at(0.0, 48000.0, 4, 0.5)
        notch = comb_response_at(6000.0, 48000.0, 4, 0.5)
        self.assertAlmostEqual(dc.magnitude, 1.5, places=12)
        self.assertAlmostEqual(notch.magnitude, 0.5, places=12)
        self.assertAlmostEqual(
            dc.magnitude_db, 20 * math.log10(1.5), places=9
        )

    def test_feedback_dc_and_stability_gate(self):
        # |H(0)| = 1/|1-g| = 2 for g=0.5; |g| >= 1 refused with proof.
        dc = comb_response_at(0.0, 48000.0, 4, 0.5, kind="feedback")
        self.assertAlmostEqual(dc.magnitude, 2.0, places=12)
        with self.assertRaises(ValueError):
            comb_response_at(0.0, 48000.0, 4, 1.0, kind="feedback")
        # Feedforward is FIR: g=2 is lawful and gives |H(0)| = 3.
        self.assertAlmostEqual(
            comb_response_at(0.0, 48000.0, 4, 2.0).magnitude, 3.0, places=12
        )

    def test_exact_null_reports_minus_inf_db(self):
        # g=1 feedforward at the notch: H = 0 exactly (to float dust
        # the magnitude is ~1e-16, so test the g=1, f=fs/2D seat by
        # magnitude bound rather than demanding literal -inf).
        point = comb_response_at(6000.0, 48000.0, 4, 1.0)
        self.assertLess(point.magnitude, 1e-12)

    def test_peaks_and_notches_analytic_vs_evaluated(self):
        peaks, notches = comb_peaks_and_notches(48000.0, 4, 0.5)
        self.assertEqual(peaks, (0.0, 12000.0, 24000.0))
        self.assertEqual(notches, (6000.0, 18000.0))
        for f in peaks:
            self.assertAlmostEqual(
                comb_response_at(f, 48000.0, 4, 0.5).magnitude, 1.5, places=9
            )
        for f in notches:
            self.assertAlmostEqual(
                comb_response_at(f, 48000.0, 4, 0.5).magnitude, 0.5, places=9
            )
        # Negative gain exchanges the seats; zero gain is flat.
        peaks_neg, notches_neg = comb_peaks_and_notches(48000.0, 4, -0.5)
        self.assertEqual((peaks_neg, notches_neg), (notches, peaks))
        self.assertEqual(comb_peaks_and_notches(48000.0, 4, 0.0), ((), ()))

    def test_above_nyquist_refused_not_aliased(self):
        with self.assertRaises(ValueError):
            comb_response_at(24001.0, 48000.0, 4, 0.5)
        with self.assertRaises(ValueError):
            comb_response_at(-1.0, 48000.0, 4, 0.5)

    def test_response_over_probe_set_preserves_order(self):
        points = comb_frequency_response([6000.0, 0.0], 48000.0, 4, 0.5)
        self.assertEqual([p.freq_hz for p in points], [6000.0, 0.0])

    def test_staggered_comb_at_dc_derived_independently(self):
        # At DC every comb answers (1+g) regardless of delay, so the
        # staggered response is (1+g) * mean stave phasor exactly.
        point = staggered_comb_response([0.0], 48000.0, gain=0.5)[0]
        mean_phasor = sum(
            cmath.exp(1j * math.radians(phi)) for phi in STAVE_OFFSETS_DEG
        ) / 3
        expected = 1.5 * mean_phasor
        self.assertAlmostEqual(point.response.real, expected.real, places=12)
        self.assertAlmostEqual(point.response.imag, expected.imag, places=12)
        # |mean phasor| = R ~= 0.8786466854, so |H| ~= 1.3179700281.
        self.assertAlmostEqual(point.magnitude, 1.5 * 0.8786466854365784,
                               places=9)

    def test_staggered_comb_delay_count_must_match_staves(self):
        with self.assertRaises(ValueError):
            staggered_comb_response([0.0], delays_samples=(4, 9))


class TestNonConvergence(unittest.TestCase):
    """The metric seat: static dispersion and the dynamic floor."""

    def test_twenty_sixty_ninety_never_converges(self):
        report = non_convergence_metric()
        self.assertFalse(report.converged)
        self.assertEqual(report.period_steps, 36)  # lcm(18, 6, 4)
        # R and dispersion, hand-derived from the mean phasor
        # (0.4798975403 + 0.7360151824j), |.| = 0.8786466854.
        self.assertAlmostEqual(report.resultant_length, 0.8786466854365784,
                               places=9)
        self.assertAlmostEqual(report.circular_dispersion, 0.1213533145634216,
                               places=9)
        self.assertAlmostEqual(report.mean_phase_deg, 56.894795196346145,
                               places=9)

    def test_step_floor_is_the_chord_formula_at_every_step(self):
        # MECHANISM: the falsifiable joint.  Observed min and max
        # over a full 36-step period must both equal the exact floor
        # sqrt(mean((2 sin(phi/2))^2)) -- if any step settled, the
        # minimum would fall away from the floor and this test dies.
        report = non_convergence_metric(steps=36)
        floor = math.sqrt(
            sum((2 * math.sin(math.radians(p) / 2)) ** 2
                for p in STAVE_OFFSETS_DEG) / 3
        )
        self.assertAlmostEqual(report.step_floor, floor, places=12)
        self.assertAlmostEqual(report.observed_min_step, floor, places=9)
        self.assertAlmostEqual(report.observed_max_step, floor, places=9)
        self.assertGreater(report.step_floor, 1.0)  # ~1.0199, not marginal

    def test_whole_turn_offsets_converge(self):
        report = non_convergence_metric(offsets_deg=(0.0, 360.0, 720.0))
        self.assertTrue(report.converged)
        self.assertAlmostEqual(report.step_floor, 0.0, places=12)
        self.assertAlmostEqual(report.circular_dispersion, 0.0, places=12)
        self.assertEqual(report.period_steps, 1)

    def test_static_agreement_is_not_dynamic_convergence(self):
        # Three staves in perfect agreement at 20 degrees: dispersion
        # 0, yet the state marches 20 degrees a step forever.  The
        # two seats must not be blurred into one verdict.
        report = non_convergence_metric(offsets_deg=(20.0, 20.0, 20.0))
        self.assertAlmostEqual(report.circular_dispersion, 0.0, places=12)
        self.assertFalse(report.converged)
        self.assertEqual(report.period_steps, 18)

    def test_opposed_staves_maximal_dispersion(self):
        report = non_convergence_metric(offsets_deg=(0.0, 180.0))
        self.assertAlmostEqual(report.resultant_length, 0.0, places=12)
        self.assertAlmostEqual(report.circular_dispersion, 1.0, places=12)

    def test_invalid_metric_inputs_refused(self):
        with self.assertRaises(ValueError):
            non_convergence_metric(offsets_deg=())
        with self.assertRaises(ValueError):
            non_convergence_metric(steps=0)
        with self.assertRaises(ValueError):
            non_convergence_metric(epsilon=0.0)
        with self.assertRaises(ValueError):
            non_convergence_metric(offsets_deg=(20.0, math.inf))


class TestSummary(unittest.TestCase):
    """The plate seat: one summary, JSON-shaped, verdicts intact."""

    def test_summary_carries_every_seat(self):
        summary = summarize()
        self.assertTrue(summary["satvrn_sqvare"]["is_canonical"])
        self.assertEqual(summary["staves"]["offsets_deg"], [20.0, 60.0, 90.0])
        self.assertEqual(summary["staves"]["delays_samples"], [4, 9, 2])
        self.assertFalse(summary["non_convergence"]["converged"])
        self.assertEqual(summary["non_convergence"]["period_steps"], 36)
        self.assertEqual(len(summary["comb"]["staggered_response"]), 5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
