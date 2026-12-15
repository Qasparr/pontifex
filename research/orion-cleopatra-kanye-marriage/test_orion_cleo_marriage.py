# 93
# "Method of Science, Aim of Religion."
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# Scientific Illuminism — Enterprise, Educational, Research & Development
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
"""TESTS — every marriage seat falsifiable (I-06). Run:
python3 -m unittest test_orion_cleo_marriage.py -v"""
import unittest
from datetime import datetime, timezone

import belt_variance
import cleo_seat
import hub_plate
import inquiries
import sky_clock
import triangle_test
import wells


class TestSkyClock(unittest.TestCase):
    def test_chain_measure_sign_verify(self):
        log = sky_clock.SkyClockLog()
        dt = datetime(2026, 12, 15, tzinfo=timezone.utc)
        log.measure("one", dt.isoformat(), sky_clock.low_precision_face(dt))
        log.measure("two", dt.isoformat(), sky_clock.low_precision_face(dt))
        self.assertEqual(log.verify_chain(), (True, 2))

    def test_tamper_breaks_verify(self):
        log = sky_clock.SkyClockLog()
        dt = datetime(2026, 12, 15, tzinfo=timezone.utc)
        e = log.measure("one", dt.isoformat(), sky_clock.low_precision_face(dt))
        e.measure = "forged"
        self.assertFalse(e.verify())
        self.assertEqual(log.verify_chain(), (False, 0))

    def test_low_precision_never_de421(self):
        face = sky_clock.low_precision_face(datetime(2026, 12, 15, tzinfo=timezone.utc))
        self.assertIn("NOT DE421", face.provenance)
        # Dec 15 Sol in Sagittarius: longitude roughly 262-264 deg
        self.assertTrue(255.0 < face.sol_longitude_deg < 270.0)


class TestHubPlate(unittest.TestCase):
    def test_eight_spokes_direction_only(self):
        self.assertEqual(len(hub_plate.SPOKES), 8)
        self.assertEqual([az for _, az in hub_plate.SPOKES],
                         [0, 45, 90, 135, 180, 225, 270, 315])

    def test_compass_west_agreement(self):
        self.assertEqual(hub_plate.compass_west_spoke(), ("W", 270.0))
        self.assertEqual(cleo_seat.COMPASS_WEST_DEG, 270.0)

    def test_course_display_labeled_constructed(self):
        d = hub_plate.course_display_spoke(13)
        self.assertIn("CONSTRUCTED", d["tier"])

    def test_procyon_correction_computed(self):
        # Procyon lies east-slightly-south of Betelgeuse: PA > 90, small +
        self.assertTrue(0.0 < hub_plate.procyon_correction_deg() < 20.0)


class TestTriangle(unittest.TestCase):
    def test_separations_sane(self):
        sides = triangle_test.triangle_sides()
        self.assertEqual(len(sides), 3)
        for v in sides.values():
            self.assertTrue(1.0 < v < 20.0)
        # Alnitak-South-east vertex pair is the short side
        self.assertLess(sides[("Alnitak", "Saiph")], sides[("Saiph", "Rigel")])

    def test_m42_center_report(self):
        cr = triangle_test.center_report()
        self.assertEqual(set(cr["m42_to_vertex_deg"]), {"Alnitak", "Saiph", "Rigel"})
        self.assertGreater(cr["centroid_offset_deg"], 0.0)  # measured, not assumed


class TestBeltVariance(unittest.TestCase):
    def test_three_sets_side_by_side(self):
        self.assertEqual(len(belt_variance.plate()), 3)

    def test_no_single_number(self):
        with self.assertRaises(belt_variance.SingleNumberRefused):
            belt_variance.single_distance("Alnilam")

    def test_variance_real(self):
        rep = belt_variance.variance_report()
        for star in belt_variance.BELT:
            self.assertGreater(rep[star]["range_ly"], 100.0)


class TestCleoSeat(unittest.TestCase):
    def test_course_selector_law(self):
        self.assertEqual(cleo_seat.course_of_hour(12), 13)   # meridian
        self.assertEqual(cleo_seat.course_of_hour(7), 6)     # fan edge
        self.assertEqual(cleo_seat.course_of_hour(17), 6)    # fan edge
        self.assertAlmostEqual(cleo_seat.course_float(12), 13.0)

    def test_clock_kahn(self):
        self.assertEqual(cleo_seat.CLOCK_KAHN, ((13, 8), (10, 6), (7, 4)))
        self.assertAlmostEqual(cleo_seat.clock_kahn_ratios()[0], 1.625)

    def test_mother_vowels_five(self):
        self.assertEqual(cleo_seat.MOTHER_VOWELS, ("A", "E", "I", "O", "U"))

    def test_five_spoke_eight_thru_seven_anchored_at_eight(self):
        m = hub_plate.mother_spoke_mapping()
        self.assertEqual(m["founder_mapping"],
                         "The 5 spoke the 8 thru the 7 and anchored at 8")
        self.assertEqual(len(m["five_mothers"]), 5)
        self.assertEqual(len(m["three_anchors"]), 3)
        self.assertEqual(len(m["thru_seven"]), 7)
        self.assertEqual(len(m["anchored_at_eight"]), 8)
        self.assertEqual(len(m["spokes"]), 8)
        self.assertIn("display only", m["tier"])

    def test_denunciation_not_decoder(self):
        self.assertEqual(cleo_seat.denunciate("kanye"), "anyekay")
        self.assertIn("FAILS", cleo_seat.DECODER_VERDICT)
        self.assertIn("Denunciation Calibration", cleo_seat.DECODER_VERDICT)

    def test_shadow_law_meridian_zero(self):
        self.assertAlmostEqual(cleo_seat.shadow_angle_deg(12), 0.0, places=9)
        self.assertLess(cleo_seat.shadow_angle_deg(9), 0.0)
        self.assertGreater(cleo_seat.shadow_angle_deg(15), 0.0)


class TestWellsInquiries(unittest.TestCase):
    def test_six_wells(self):
        self.assertEqual(len(wells.WELLS), 6)

    def test_fourteen_inquiries_constructed(self):
        self.assertEqual(len(inquiries.INQVIRIES), 14)
        self.assertEqual(inquiries.TIER, "CONSTRUCTED")
        self.assertIn("NOT-SEATED", inquiries.ORIGINAL_TEXT)


if __name__ == "__main__":
    unittest.main()

# Full Inquiries: I-06, I-12 (see inquiries.py)
# 93 — Live, Love, and let Love, Live.
