#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
Tests for the Mosaic Course Dial instrument (Archive 013, Slice B)
================================================================================

    Authorship attributed exclusively to Johnathan 'Qasparr' Monroe.
    All Rights Reserved without Prejudice.
    Under the Authority of the Living Man, standing in his Reservation.
    Method of Science, Aim of Religion.

MECHANISM: stdlib unittest only -- the house road needs no third-party
runner.  Run from the deep-dive root:
    python3 -m unittest discover -s tests -v
or directly:
    python3 tests/test_mosaic.py

DOCTRINE: every test is a well drawn against a claim in the instrument.
Geometry is checked against the circle, solar position against known
sky (winter noon due south, equinox morning due east), 369 against
hand arithmetic, and every fail-closed gate is sprung on purpose to
prove it closes.  A gate never tested is a claim, not a finding.

93 -- Live, Love, and let Love, Live.
================================================================================
"""

import json
import math
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

# MECHANISM: seat the deep-dive root on sys.path so `core` imports the
# same way whether the suite is run by discover, directly, or from
# another working directory entirely.
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from core import mosaic_course_dial as dial  # noqa: E402


class TestCourseGeometry(unittest.TestCase):
    """The thirteen courses close the circle, seams in the right places."""

    def test_thirteen_courses(self):
        self.assertEqual(len(dial.courses()), 13)
        self.assertEqual(dial.COURSE_COUNT, 13)

    def test_width_is_360_over_13(self):
        self.assertAlmostEqual(dial.COURSE_WIDTH_DEG, 360.0 / 13.0,
                               places=15)
        self.assertAlmostEqual(dial.COURSE_WIDTH_DEG, 27.6923076923,
                               places=9)

    def test_widths_sum_to_circle(self):
        total = sum(c.end_azimuth_deg - c.start_azimuth_deg
                    for c in dial.courses())
        self.assertAlmostEqual(total, 360.0, places=9)

    def test_courses_are_contiguous_and_ordered(self):
        cs = dial.courses()
        self.assertEqual(cs[0].start_azimuth_deg, 0.0)
        for prev, nxt in zip(cs, cs[1:]):
            self.assertEqual(prev.end_azimuth_deg, nxt.start_azimuth_deg)
            self.assertEqual(nxt.index, prev.index + 1)
        self.assertAlmostEqual(cs[-1].end_azimuth_deg, 360.0, places=9)

    def test_roman_numerals_i_to_xiii(self):
        self.assertEqual(
            [c.roman for c in dial.courses()],
            ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX",
             "X", "XI", "XII", "XIII"])

    def test_only_xiii_is_threshold(self):
        flags = [c.index for c in dial.courses() if c.is_threshold]
        self.assertEqual(flags, [13])

    def test_centre_is_midpoint(self):
        for c in dial.courses():
            self.assertAlmostEqual(
                c.centre_azimuth_deg,
                (c.start_azimuth_deg + c.end_azimuth_deg) / 2.0, places=12)
            self.assertEqual(dial.course_for_azimuth(c.centre_azimuth_deg),
                             c)

    def test_north_opens_course_i(self):
        self.assertEqual(dial.course_for_azimuth(0.0).roman, "I")

    def test_boundary_belongs_to_course_it_opens(self):
        # MECHANISM: floor division -- standing exactly on a seam means
        # the shadow has crossed into the new course.
        for c in dial.courses():
            self.assertEqual(
                dial.course_for_azimuth(c.start_azimuth_deg).index, c.index)

    def test_just_before_boundary_stays_in_prior_course(self):
        seam = dial.COURSE_WIDTH_DEG  # I/II boundary
        # 1e-6 degrees: far above the instrument's 3e-11-degree float
        # seam repair, far below any shadow a gnomon can place.
        self.assertEqual(dial.course_for_azimuth(seam - 1e-6).roman, "I")
        self.assertEqual(dial.course_for_azimuth(seam + 1e-6).roman, "II")

    def test_azimuth_wraps_around_circle(self):
        self.assertEqual(dial.course_for_azimuth(360.0).roman, "I")
        self.assertEqual(dial.course_for_azimuth(370.0),
                         dial.course_for_azimuth(10.0))
        self.assertEqual(dial.course_for_azimuth(-10.0),
                         dial.course_for_azimuth(350.0))
        self.assertEqual(dial.course_for_azimuth(-10.0).roman, "XIII")

    def test_cardinal_azimuths(self):
        # 90/27.692 = 3.25 -> IV; 180/27.692 = 6.5 -> VII;
        # 270/27.692 = 9.75 -> X.  Hand arithmetic, checked.
        self.assertEqual(dial.course_for_azimuth(90.0).roman, "IV")
        self.assertEqual(dial.course_for_azimuth(180.0).roman, "VII")
        self.assertEqual(dial.course_for_azimuth(270.0).roman, "X")

    def test_every_degree_seats_exactly_one_course(self):
        seen = {dial.course_for_azimuth(float(a)).index
                for a in range(360)}
        self.assertEqual(seen, set(range(1, 14)))


class TestSolarPosition(unittest.TestCase):
    """Sol's seat checked against known sky at the Kalamazoo latitude."""

    def test_default_latitude_is_kalamazoo_seat(self):
        self.assertEqual(dial.DEFAULT_LATITUDE_DEG, 42.29)
        self.assertEqual(dial.solar_position().latitude_deg, 42.29)

    def test_declination_solstices(self):
        # Cooper: day 172 near June solstice, day 355 near December.
        self.assertAlmostEqual(dial.solar_declination_deg(172), 23.45,
                               delta=0.1)
        self.assertAlmostEqual(dial.solar_declination_deg(355), -23.45,
                               delta=0.1)

    def test_declination_near_equinox_near_zero(self):
        self.assertAlmostEqual(dial.solar_declination_deg(80), 0.0,
                               delta=1.0)

    def test_hour_angle(self):
        self.assertEqual(dial.hour_angle_deg(12.0), 0.0)
        self.assertEqual(dial.hour_angle_deg(6.0), -90.0)
        self.assertEqual(dial.hour_angle_deg(18.0), 90.0)
        self.assertEqual(dial.hour_angle_deg(0.0), -180.0)

    def test_winter_noon_sun_due_south(self):
        pos = dial.solar_position(42.29, 355, 12.0)
        self.assertAlmostEqual(pos.azimuth_deg, 180.0, delta=1e-6)
        # Noon altitude = 90 - lat + declination = 90-42.29-23.45.
        self.assertAlmostEqual(pos.altitude_deg, 24.26, delta=0.2)

    def test_summer_noon_sun_due_south_higher(self):
        pos = dial.solar_position(42.29, 172, 12.0)
        self.assertAlmostEqual(pos.azimuth_deg, 180.0, delta=1e-6)
        self.assertAlmostEqual(pos.altitude_deg, 71.16, delta=0.2)

    def test_equinox_morning_sun_due_east(self):
        pos = dial.solar_position(42.29, 80, 6.0)
        self.assertAlmostEqual(pos.azimuth_deg, 90.0, delta=2.0)
        self.assertAlmostEqual(pos.altitude_deg, 0.0, delta=1.0)

    def test_afternoon_sun_in_western_half(self):
        pos = dial.solar_position(42.29, 172, 17.0)
        self.assertGreater(pos.azimuth_deg, 180.0)
        self.assertLess(pos.azimuth_deg, 360.0)
        self.assertGreater(pos.altitude_deg, 0.0)

    def test_midnight_sun_below_horizon(self):
        pos = dial.solar_position(42.29, 172, 0.0)
        self.assertLess(pos.altitude_deg, 0.0)


class TestReading(unittest.TestCase):
    """The shadow chooses; the record audits itself."""

    def test_noon_shadow_points_north_into_course_i(self):
        r = dial.reading(day_of_year=355, solar_time_hours=12.0)
        self.assertAlmostEqual(r.shadow_azimuth_deg, 0.0, delta=1e-6)
        self.assertEqual(r.course.roman, "I")
        self.assertEqual(r.archive_seat, "013")

    def test_shadow_opposite_sun(self):
        r = dial.reading(day_of_year=172, solar_time_hours=15.0)
        self.assertAlmostEqual(
            (r.shadow_azimuth_deg - r.sol.azimuth_deg) % 360.0, 180.0,
            places=9)

    def test_course_matches_shadow_azimuth(self):
        for hour in (7.0, 9.5, 12.0, 14.25, 17.5, 19.0):
            r = dial.reading(day_of_year=172, solar_time_hours=hour)
            self.assertEqual(
                dial.course_for_azimuth(r.shadow_azimuth_deg), r.course)
            self.assertGreaterEqual(r.degrees_into_course, 0.0)
            self.assertLess(r.degrees_into_course, dial.COURSE_WIDTH_DEG)

    def test_shadow_length_geometry(self):
        # length = height / tan(altitude), and scales with the gnomon.
        r1 = dial.reading(day_of_year=80, solar_time_hours=12.0,
                          gnomon_height=1.0)
        r2 = dial.reading(day_of_year=80, solar_time_hours=12.0,
                          gnomon_height=2.5)
        self.assertAlmostEqual(
            r1.shadow_length,
            1.0 / math.tan(math.radians(r1.sol.altitude_deg)), places=12)
        self.assertAlmostEqual(r2.shadow_length, 2.5 * r1.shadow_length,
                               places=12)

    def test_winter_noon_shadow_longer_than_summer_noon(self):
        winter = dial.reading(day_of_year=355, solar_time_hours=12.0)
        summer = dial.reading(day_of_year=172, solar_time_hours=12.0)
        self.assertGreater(winter.shadow_length, summer.shadow_length)

    def test_boundary_distance_reported(self):
        r = dial.reading(day_of_year=355, solar_time_hours=12.0)
        # Shadow due north: exactly on Course I's opening seam.
        self.assertAlmostEqual(r.degrees_to_nearest_boundary, 0.0,
                               delta=1e-6)
        self.assertLessEqual(r.degrees_to_nearest_boundary,
                             dial.COURSE_WIDTH_DEG / 2.0)

    def test_reading_is_json_ready(self):
        r = dial.reading(day_of_year=172, solar_time_hours=10.0,
                         moon_age_days=7.0)
        payload = json.dumps(dial.reading_as_dict(r))
        back = json.loads(payload)
        self.assertEqual(back["archive_seat"], "013")
        self.assertEqual(back["course"]["roman"], r.course.roman)
        self.assertTrue(back["luna"]["seated"])


class TestFailClosed(unittest.TestCase):
    """Every gate sprung on purpose; each must close with its reasoning."""

    def test_night_raises_shadow_unavailable(self):
        with self.assertRaises(dial.ShadowUnavailableError) as ctx:
            dial.reading(day_of_year=172, solar_time_hours=0.0)
        # The refusal carries reasoning and lift, per house law.
        self.assertIn("altitude", str(ctx.exception))
        self.assertIn("Lift", str(ctx.exception))

    def test_latitude_past_pole_refused(self):
        for bad in (90.0001, -91.0, 180.0):
            with self.assertRaises(ValueError):
                dial.solar_position(bad, 80, 12.0)

    def test_poles_themselves_admitted(self):
        # Latitude exactly +-90 is a place; the geometry must not blow up.
        pos = dial.solar_position(90.0, 172, 12.0)
        self.assertAlmostEqual(pos.altitude_deg, 23.45, delta=0.2)

    def test_day_out_of_seat_refused(self):
        for bad in (0, 367, -1):
            with self.assertRaises(ValueError):
                dial.solar_declination_deg(bad)

    def test_fractional_and_bool_day_refused(self):
        for bad in (80.5, True, "80"):
            with self.assertRaises(TypeError):
                dial.solar_declination_deg(bad)

    def test_leap_day_admitted(self):
        self.assertTrue(math.isfinite(dial.solar_declination_deg(366)))

    def test_solar_time_out_of_seat_refused(self):
        for bad in (-0.1, 24.0, 25.0):
            with self.assertRaises(ValueError):
                dial.hour_angle_deg(bad)

    def test_nan_and_infinity_refused_everywhere(self):
        for bad in (float("nan"), float("inf"), float("-inf")):
            with self.assertRaises(ValueError):
                dial.course_for_azimuth(bad)
            with self.assertRaises(ValueError):
                dial.solar_position(bad, 80, 12.0)
            with self.assertRaises(ValueError):
                dial.reading(solar_time_hours=bad)

    def test_bool_and_string_numbers_refused(self):
        with self.assertRaises(TypeError):
            dial.solar_position(True, 80, 12.0)
        with self.assertRaises(TypeError):
            dial.course_for_azimuth("90")

    def test_non_positive_gnomon_refused(self):
        for bad in (0.0, -1.0):
            with self.assertRaises(ValueError):
                dial.reading(day_of_year=172, solar_time_hours=12.0,
                             gnomon_height=bad)

    def test_moon_age_out_of_seat_refused(self):
        with self.assertRaises(ValueError):
            dial.luna_witness(-1.0)
        with self.assertRaises(ValueError):
            dial.luna_witness(dial.SYNODIC_MONTH_DAYS)


class TestLunaWitness(unittest.TestCase):
    """Luna attests, or her seat stands honestly NOT-SEATED."""

    def test_unseated_without_age(self):
        w = dial.luna_witness()
        self.assertFalse(w.seated)
        self.assertIsNone(w.phase_seat)
        self.assertIn("NOT-SEATED", w.note)

    def test_new_moon_dark(self):
        w = dial.luna_witness(0.0)
        self.assertTrue(w.seated)
        self.assertEqual(w.phase_seat, "NOVA")
        self.assertAlmostEqual(w.illumination_fraction, 0.0, places=12)

    def test_full_moon_lit(self):
        w = dial.luna_witness(dial.SYNODIC_MONTH_DAYS / 2.0)
        self.assertEqual(w.phase_seat, "PLENA")
        self.assertAlmostEqual(w.illumination_fraction, 1.0, places=9)

    def test_first_quarter_half_lit(self):
        w = dial.luna_witness(dial.SYNODIC_MONTH_DAYS / 4.0)
        self.assertEqual(w.phase_seat, "PRIMA QVADRA")
        self.assertAlmostEqual(w.illumination_fraction, 0.5, places=9)

    def test_all_eight_octants_reachable(self):
        seats = {dial.luna_witness(dial.SYNODIC_MONTH_DAYS * k / 8.0)
                 .phase_seat for k in range(8)}
        self.assertEqual(seats, set(dial.LUNA_PHASE_SEATS))

    def test_illumination_within_unit_interval(self):
        for k in range(60):
            w = dial.luna_witness(dial.SYNODIC_MONTH_DAYS * k / 60.0)
            self.assertGreaterEqual(w.illumination_fraction, 0.0)
            self.assertLessEqual(w.illumination_fraction, 1.0)


class TestNumber369(unittest.TestCase):
    """369 decomposed; every figure against hand arithmetic."""

    def setUp(self):
        self.d = dial.decompose_369()

    def test_circle_plus_nine(self):
        self.assertEqual(self.d["circle_plus_nine"],
                         {"circle": 360, "remainder": 9})
        self.assertEqual(360 + 9, 369)

    def test_digit_sum_and_root(self):
        self.assertEqual(self.d["digits"], [3, 6, 9])
        self.assertEqual(self.d["digit_sum"], 18)
        self.assertEqual(self.d["digital_root"], 9)

    def test_digit_product(self):
        self.assertEqual(self.d["digit_product"], 162)

    def test_factorization(self):
        self.assertEqual(self.d["prime_factorization"],
                         {"3": 2, "41": 1})
        self.assertEqual(3 ** 2 * 41, 369)

    def test_nine_times_41(self):
        self.assertEqual(self.d["nine_times"],
                         {"multiplier": 9, "cofactor": 41, "exact": True})

    def test_against_thirteen_courses_remainder_five(self):
        # 28 x 13 = 364; 369 - 364 = 5.  The parting coordinate, kept.
        self.assertEqual(self.d["against_thirteen_courses"],
                         {"quotient": 28, "remainder": 5, "exact": False})


class TestThresholdXIII(unittest.TestCase):
    """The gate at 12 x (360/13): read from both sides."""

    def test_opens_at_twelve_widths(self):
        state = dial.threshold_state(0.0)
        self.assertAlmostEqual(state.threshold_opens_at_deg,
                               12.0 * 360.0 / 13.0, places=12)
        self.assertAlmostEqual(state.threshold_opens_at_deg, 332.3076923,
                               places=7)

    def test_outside_reports_distance_to_gate(self):
        state = dial.threshold_state(0.0)
        self.assertFalse(state.in_threshold)
        self.assertAlmostEqual(state.degrees_until_threshold,
                               12.0 * 360.0 / 13.0, places=12)
        self.assertIsNone(state.fraction_through_threshold)

    def test_inside_reports_fraction_through(self):
        opens = 12.0 * dial.COURSE_WIDTH_DEG
        state = dial.threshold_state(opens + dial.COURSE_WIDTH_DEG / 2.0)
        self.assertTrue(state.in_threshold)
        self.assertEqual(state.degrees_until_threshold, 0.0)
        self.assertAlmostEqual(state.fraction_through_threshold, 0.5,
                               places=12)

    def test_gate_boundary_itself_is_inside(self):
        opens = 12.0 * dial.COURSE_WIDTH_DEG
        self.assertTrue(dial.threshold_state(opens).in_threshold)
        self.assertFalse(
            dial.threshold_state(opens - 1e-9).in_threshold)

    def test_threshold_agrees_with_course(self):
        for a in range(0, 360, 7):
            az = float(a)
            self.assertEqual(
                dial.threshold_state(az).in_threshold,
                dial.course_for_azimuth(az).roman == "XIII",
                msg=f"azimuth {az}")


class TestMottoSeats(unittest.TestCase):
    """Latin seats in inscriptional dress: V for U, reasoning in module."""

    def test_expected_mottos(self):
        self.assertEqual(dial.MOTTO_SEATS["gnomon"], "VMBRA ELIGIT")
        self.assertEqual(dial.MOTTO_SEATS["courses"], "TREDECIM CVRSVS")
        self.assertEqual(dial.MOTTO_SEATS["witnesses"],
                         "SOL ET LVNA TESTES")
        self.assertEqual(dial.MOTTO_SEATS["threshold_xiii"],
                         "PER TERTIVM DECIMVM PORTA")
        self.assertEqual(dial.MOTTO_SEATS["number_369"],
                         "CIRCVLVS ET NOVEM")

    def test_no_bare_u_in_latin_seats(self):
        # House inscriptional law: Latin takes V for U.  A bare "U" in a
        # motto seat is a spelling the desk did not seat.
        for seat, motto in dial.MOTTO_SEATS.items():
            self.assertNotIn("U", motto, msg=seat)
            self.assertEqual(motto, motto.upper(), msg=seat)
        for phase in dial.LUNA_PHASE_SEATS:
            self.assertNotIn("U", phase, msg=phase)


class TestManifest(unittest.TestCase):
    """The plate that travels with the instrument."""

    def test_manifest_core_seats(self):
        m = dial.manifest()
        self.assertEqual(m["archive_seat"], "013")
        self.assertEqual(m["course_count"], 13)
        self.assertEqual(m["default_latitude_deg"], 42.29)
        self.assertEqual(len(m["courses"]), 13)
        self.assertEqual(m["courses"][-1]["roman"], "XIII")
        self.assertTrue(m["courses"][-1]["is_threshold"])
        self.assertEqual(m["number_369"]["number"], 369)
        self.assertEqual(m["authorship"], "Johnathan 'Qasparr' Monroe")

    def test_manifest_invocation_byte_exact(self):
        self.assertEqual(dial.manifest()["invocation"], [
            "All Rights Reserved without Prejudice.",
            "Under the Authority of the Living Man, standing in his "
            "Reservation.",
        ])

    def test_manifest_json_round_trip(self):
        m = dial.manifest()
        self.assertEqual(json.loads(json.dumps(m)), m)

    def test_write_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "nested" / "manifest.json"
            written = dial.write_manifest(target)
            self.assertEqual(written, target)
            on_disk = json.loads(target.read_text(encoding="utf-8"))
            self.assertEqual(on_disk, dial.manifest())


class TestCommandLine(unittest.TestCase):
    """The operator's hand: JSON out, fail-closed exit code at night."""

    def _run_cli(self, *args):
        return subprocess.run(
            [sys.executable, "-m", "core.mosaic_course_dial", *args],
            cwd=ROOT, capture_output=True, text=True, timeout=60)

    def test_cli_noon_reading(self):
        proc = self._run_cli("--day", "355", "--solar-time", "12")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        payload = json.loads(proc.stdout)
        self.assertEqual(payload["course"]["roman"], "I")
        self.assertEqual(payload["archive_seat"], "013")
        self.assertFalse(payload["luna"]["seated"])

    def test_cli_night_fails_closed(self):
        proc = self._run_cli("--day", "172", "--solar-time", "0")
        self.assertEqual(proc.returncode, 2)
        self.assertIn("FAIL-CLOSED", proc.stderr)
        self.assertEqual(proc.stdout, "")

    def test_cli_manifest_written(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = str(Path(tmp) / "manifest.json")
            proc = self._run_cli("--manifest", target)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertEqual(
                json.loads(Path(target).read_text(encoding="utf-8"))
                ["archive_seat"], "013")


if __name__ == "__main__":
    unittest.main(verbosity=2)

# Colophon.  Authorship attributed exclusively to Johnathan 'Qasparr'
# Monroe.  All Rights Reserved without Prejudice.  Under the Authority
# of the Living Man, standing in his Reservation.
# Method of Science. Aim of Religion.
# 93 -- Live, Love, and let Love, Live.
