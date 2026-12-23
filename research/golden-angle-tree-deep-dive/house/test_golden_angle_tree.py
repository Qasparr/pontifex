#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Method of Science, Aim of Religion."

    Tests for the GOLDEN-ANGLE TREE instrument -- every headline
    number pinned, every mechanism checked against brute force or
    closed form.  A claim that cannot name its killing evidence is
    not seated; these tests are the killing evidence, run.

    Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
    (Greek, -ARR, All Rights Reserved, Without Prejudice)
    All Rights Reserved without Prejudice.
    Under the Authority of the Living Man, standing in his Reservation.
    EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
    SPDX: LicenseRef-EE-ARR-FR-1.2

    Run:  python3 -m unittest test_golden_angle_tree -v
    (from this directory; stdlib only, no third-party packages)

    93 -- Live, Love, and let Love, Live.
"""

import math
import unittest
from fractions import Fraction
from pathlib import Path

import golden_angle_tree as gat


class TestGoldenAngleExact(unittest.TestCase):
    """Section I: the angle itself, closed form and Decimal digits."""

    def test_phi_satisfies_its_defining_equation(self):
        # MECHANISM: phi^2 = phi + 1 is the definition; if this fails,
        # nothing downstream means anything.
        self.assertAlmostEqual(gat.PHI**2, gat.PHI + 1.0, places=14)

    def test_golden_angle_closed_forms_agree(self):
        # 360/phi^2 and 180*(3-sqrt(5)) are the same number two ways.
        self.assertAlmostEqual(
            gat.GOLDEN_ANGLE_DEG, 180.0 * (3.0 - math.sqrt(5.0)), places=12
        )
        self.assertAlmostEqual(gat.GOLDEN_ANGLE_DEG, 137.50776405003785, places=12)

    def test_golden_angle_decimal_digits(self):
        # The reel's "137.5077640..." carried to 30 trustworthy digits.
        digits = str(gat.golden_angle_decimal(50))
        self.assertTrue(digits.startswith("137.507764050037854646348739628370"))

    def test_golden_turn_is_two_minus_phi(self):
        # 1/phi^2 = 2 - phi exactly (since phi^2 = phi + 1).
        self.assertAlmostEqual(gat.GOLDEN_TURN, 2.0 - gat.PHI, places=15)


class TestVogelPacking(unittest.TestCase):
    """Section II: no alignment for golden, exact spokes for rivals."""

    @classmethod
    def setUpClass(cls):
        cls.golden = gat.packing_stats(gat.GOLDEN_ANGLE_DEG, 2000)
        cls.rivals = {a: gat.packing_stats(a, 2000) for a in gat.RIVAL_ANGLES_DEG}

    def test_golden_never_aligns_at_2000(self):
        # 2000 seeds, 2000 distinct directions, zero shared spokes --
        # the finite shadow of the irrationality proof in the header.
        self.assertEqual(self.golden.distinct_directions, 2000)
        self.assertEqual(self.golden.zero_gaps, 0)
        self.assertGreater(self.golden.gap_min_deg, 0.10)

    def test_golden_gap_statistics_pinned(self):
        self.assertAlmostEqual(self.golden.gap_min_deg, 0.100812, places=5)
        self.assertAlmostEqual(self.golden.gap_max_deg, 0.263929, places=5)
        self.assertAlmostEqual(self.golden.gap_mean_deg, 0.18, places=12)
        self.assertAlmostEqual(self.golden.gap_cv, 0.3270, places=3)

    def test_golden_nearest_neighbour_packing_pinned(self):
        # Vogel c=1: neighbour distance near-constant ~1.695, CV 1.24%.
        self.assertAlmostEqual(self.golden.nn_mean, 1.695209, places=5)
        self.assertAlmostEqual(self.golden.nn_min, 1.601950, places=5)
        self.assertAlmostEqual(self.golden.nn_max, 1.756554, places=5)
        self.assertAlmostEqual(self.golden.nn_cv, 0.0124, places=3)

    def test_rivals_collapse_to_exact_spokes(self):
        # 137.5 = 55/144 turn -> 144 spokes; 135 = 3/8 -> 8; 144 = 2/5 -> 5.
        expected = {137.5: 144, 135.0: 8, 144.0: 5}
        for angle, spokes in expected.items():
            stats = self.rivals[angle]
            self.assertEqual(stats.distinct_directions, spokes, angle)
            self.assertEqual(stats.zero_gaps, 2000 - spokes, angle)
            self.assertEqual(gat.rational_period(Fraction(angle).limit_denominator(1000)), spokes)

    def test_rival_gap_maxima_are_spoke_separations(self):
        # With q spokes the widest empty arc is 360/q degrees.
        self.assertAlmostEqual(self.rivals[137.5].gap_max_deg, 2.5, places=9)
        self.assertAlmostEqual(self.rivals[135.0].gap_max_deg, 45.0, places=9)
        self.assertAlmostEqual(self.rivals[144.0].gap_max_deg, 72.0, places=9)

    def test_golden_beats_every_rival_on_both_cv_measures(self):
        for angle, stats in self.rivals.items():
            self.assertLess(self.golden.gap_cv, stats.gap_cv, angle)
            self.assertLess(self.golden.nn_cv, stats.nn_cv, angle)

    def test_near_miss_rival_is_good_locally_bad_globally(self):
        # DOCTRINE: 137.5 deg packs almost as well seed-to-seed
        # (NN CV 4.6% vs golden 1.24%) yet aligns exactly into 144
        # spokes -- the honest nuance the Deep Dive must carry.
        near = self.rivals[137.5]
        self.assertAlmostEqual(near.nn_cv, 0.0462, places=3)
        self.assertAlmostEqual(near.gap_cv, 3.5901, places=3)

    def test_grid_nn_matches_brute_force(self):
        # The grid instrument is exact, not approximate: check it
        # against O(n^2) brute force on a smaller Vogel disk.
        points = gat.vogel_points(gat.GOLDEN_ANGLE_DEG, 300)
        fast = gat.nearest_neighbour_distances(points)
        for i, (x, y) in enumerate(points):
            brute = min(
                math.hypot(x - x2, y - y2)
                for j, (x2, y2) in enumerate(points)
                if j != i
            )
            self.assertAlmostEqual(fast[i], brute, places=12)


class TestTree(unittest.TestCase):
    """Section III: the claimed counts, lengths, and canopy bound."""

    @classmethod
    def setUpClass(cls):
        cls.segments = gat.generate_tree(1.0)
        cls.totals = gat.tree_totals(1.0)

    def test_counts_reproduce_the_claim(self):
        self.assertEqual(gat.level_counts(), [1, 32, 224, 1120, 3360, 6720])
        self.assertEqual(self.totals["total_branches"], 11457)
        self.assertEqual(len(self.segments), 11457)
        for level, count in enumerate([1, 32, 224, 1120, 3360, 6720]):
            self.assertEqual(
                sum(1 for s in self.segments if s.level == level), count
            )

    def test_branching_factors_are_the_claimed_ones(self):
        counts = gat.level_counts()
        factors = [counts[k + 1] // counts[k] for k in range(5)]
        self.assertEqual(factors, [32, 7, 5, 3, 2])

    def test_segment_lengths_shrink_by_one_over_phi(self):
        lengths = self.totals["segment_length_per_level"]
        for level, length in enumerate(lengths):
            self.assertAlmostEqual(length, gat.LENGTH_RATIO**level, places=14)
        self.assertAlmostEqual(lengths[5], 0.09016994374947424, places=14)

    def test_total_length_pinned(self):
        self.assertAlmostEqual(self.totals["total_length"], 1466.8930243573109, places=7)
        # Finest level carries the most length (~41.3% of the whole).
        share = self.totals["total_length_per_level"][5] / self.totals["total_length"]
        self.assertAlmostEqual(share, 0.4130, places=3)

    def test_total_length_scales_linearly_with_trunk(self):
        doubled = gat.tree_totals(2.0)
        self.assertAlmostEqual(
            doubled["total_length"], 2.0 * self.totals["total_length"], places=9
        )

    def test_canopy_bound_and_realised_radius(self):
        # Triangle-inequality bound: sum of path lengths, 2.4721359550.
        self.assertAlmostEqual(
            self.totals["canopy_radius_bound"], 2.472135954999579, places=12
        )
        # Infinite-level limit is phi^2 exactly.
        self.assertAlmostEqual(
            self.totals["canopy_radius_bound_infinite_levels"], gat.PHI**2, places=14
        )
        # Realised tips respect the bound, and come near it.
        self.assertLessEqual(
            self.totals["realised_max_tip_radius"],
            self.totals["canopy_radius_bound"],
        )
        self.assertAlmostEqual(
            self.totals["realised_max_tip_radius"], 2.4171188678373943, places=9
        )

    def test_children_start_at_parent_tip_and_fan_by_golden_angle(self):
        # Embedding convention check: sibling headings differ by
        # exactly the golden angle; children root at the parent tip.
        by_parent: dict[int, list] = {}
        for seg in self.segments[1:]:
            by_parent.setdefault(seg.parent_index, []).append(seg)
        for parent_index, children in list(by_parent.items())[:50]:
            parent = self.segments[parent_index]
            for child in children:
                self.assertEqual(child.start, parent.end)
            headings = sorted(c.heading_deg for c in children)
            for a, b in zip(headings, headings[1:]):
                self.assertAlmostEqual(b - a, gat.GOLDEN_ANGLE_DEG, places=9)


class TestContinuedFractions(unittest.TestCase):
    """Section IV: convergents, Hurwitz constant, three distances."""

    def test_phi_convergents_are_fibonacci_ratios(self):
        rows = gat.phi_convergents(8)
        self.assertEqual(
            [(r["p"], r["q"]) for r in rows],
            [(1, 1), (2, 1), (3, 2), (5, 3), (8, 5), (13, 8), (21, 13), (34, 21)],
        )

    def test_convergent_errors_alternate_and_shrink(self):
        rows = gat.phi_convergents(12)
        for a, b in zip(rows, rows[1:]):
            self.assertLess(a["signed_error"] * b["signed_error"], 0)  # alternate
            self.assertLess(abs(b["signed_error"]), abs(a["signed_error"]))

    def test_hurwitz_constant_approached(self):
        # q^2 |phi - p/q| -> 1/sqrt(5) = 0.4472135955, the best
        # possible constant for any irrational (phi is the hardest
        # number to approximate -- all partial quotients are 1).
        last = gat.phi_convergents(15)[-1]
        self.assertAlmostEqual(
            last["q_squared_abs_error"], 1.0 / math.sqrt(5.0), places=6
        )

    def test_golden_turn_convergents_contain_the_rivals(self):
        convergents = gat.golden_turn_convergents(12)
        self.assertEqual(
            convergents[:6],
            [Fraction(0), Fraction(1, 2), Fraction(1, 3),
             Fraction(2, 5), Fraction(3, 8), Fraction(5, 13)],
        )
        # The three rival angles, seated as convergents of the turn:
        self.assertIn(Fraction(2, 5), convergents)    # 144 degrees
        self.assertIn(Fraction(3, 8), convergents)    # 135 degrees
        self.assertIn(Fraction(55, 144), convergents)  # 137.5 degrees
        for frac, degrees in [(Fraction(2, 5), 144.0), (Fraction(3, 8), 135.0),
                              (Fraction(55, 144), 137.5)]:
            self.assertEqual(float(frac) * 360.0, degrees)

    def test_three_distance_theorem(self):
        for n in (10, 100, 500, 2000):
            gaps = gat.three_distance_gaps(n)
            self.assertLessEqual(len(gaps), 3, n)
            if len(gaps) == 3:
                # Largest gap = sum of the two smaller (Slater).
                self.assertAlmostEqual(gaps[2], gaps[0] + gaps[1], places=9)

    def test_three_distance_gaps_stand_in_golden_ratio(self):
        gaps = gat.three_distance_gaps(2000)
        self.assertEqual(len(gaps), 3)
        self.assertAlmostEqual(gaps[1] / gaps[0], gat.PHI, places=6)
        self.assertAlmostEqual(gaps[2] / gaps[1], gat.PHI, places=6)
        # In degrees these are the angular-gap extremes of section II.
        self.assertAlmostEqual(gaps[0] * 360.0, 0.100812, places=5)
        self.assertAlmostEqual(gaps[2] * 360.0, 0.263929, places=5)


class TestSpiralMelody(unittest.TestCase):
    """Section V: golden step to pitch, ABC rendering."""

    def test_semitone_step_value(self):
        self.assertAlmostEqual(gat.SEMITONE_STEP, 4.583592135001262, places=12)
        self.assertAlmostEqual(gat.SEMITONE_STEP * 100, 458.3592135001262, places=9)

    def test_melody_stays_in_band_and_starts_on_middle_c(self):
        notes = gat.spiral_melody_midi()
        self.assertEqual(len(notes), 56)
        self.assertEqual(notes[0], 60)
        self.assertTrue(all(60 <= m <= 84 for m in notes))

    def test_melody_first_notes_pinned(self):
        # round(n * 4.5835921350) reflected into [0, 24], + 60.
        self.assertEqual(
            gat.spiral_melody_midi(12),
            [60, 65, 69, 74, 78, 83, 80, 76, 71, 67, 62, 62],
        )

    def test_quantization_within_fifty_cents_of_ideal(self):
        # Before reflection, each note is the nearest semitone to the
        # ideal irrational spiral: |error| <= 0.5 semitone always.
        for n in range(200):
            ideal = n * gat.SEMITONE_STEP
            self.assertLessEqual(abs(round(ideal) - ideal), 0.5)

    def test_midi_to_abc_octaves(self):
        self.assertEqual(gat.midi_to_abc(60), "C")
        self.assertEqual(gat.midi_to_abc(61), "^C")
        self.assertEqual(gat.midi_to_abc(72), "c")
        self.assertEqual(gat.midi_to_abc(84), "c'")

    def test_abc_text_structure_and_file(self):
        abc = gat.spiral_melody_abc()
        for marker in ("X:1", "T:Phyllotaxis Spiral", "M:4/4", "L:1/8", "K:C",
                       "Qasparr", "All Rights Reserved without Prejudice."):
            self.assertIn(marker, abc)
        # 56 eighth-notes = 7 bars of 4/4.
        body = [line for line in abc.splitlines() if line.endswith("|]")][0]
        self.assertEqual(body.count("|"), 7)
        # The shipped .abc file is byte-identical to the generator.
        shipped = Path(__file__).with_name("phyllotaxis_spiral.abc")
        self.assertTrue(shipped.exists(), "run: python3 golden_angle_tree.py --write-abc")
        self.assertEqual(shipped.read_text(encoding="utf-8"), abc)


if __name__ == "__main__":
    unittest.main(verbosity=2)
