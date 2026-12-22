#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93 93/93

TESTS OF THE GLAGOLITIC PAIRINGS -- Slice A, 963 x 990.
A Scientific Illuminist court for glagolitic_pairings.py: every plate
claim recomputed by an independent road where one exists.

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXII day of December, Dies Martis, Sol in Capricorn,
Anno V:xii e.n. (2026 e.v.)
Classification: Enterprise - Educational - Research & Development
Method of Science, Aim of Religion.
Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

FULL INQUIRY: Who -- the desk, courting the Founder plate of
2026-12-22. What -- Trinity 311/611/911, 11 branches, 33 partner
seats, 990-seat station-reference map. Where -- beside the engine.
When -- 2026-12-22. Why -- a claim without a falsifying test is a
CLAIM, not a finding (house law 2026-12-14); these tests are the
killing evidence, kept loaded. How -- unittest, stdlib only,
independent recomputation (house tables read directly, Roman numerals
re-parsed, JSON read back from disk, counts recounted from records).

MECHANISM / DOCTRINE: Inputs -- the engine's public builders and its
written export. Processes -- assert exact integers for every value
and count; assert categorical certainty flags where the plate is
doubtful, so a silent firming of an UNCERTAIN seat fails loud.
Outputs -- pass/fail per claim. Tolerances -- exact, zero.
DOCTRINE: the tests court the engine, not the Founder; where a seat
is BOUNDARY or UNCERTAIN the test pins the flag and its lift so drift
fails loud, and the header of glagolitic_pairings.py prints the road
to reseat it.

93 -- Live, Love, and let Love, Live.
"""

import json
import sys
import unittest
from collections import Counter
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import glagolitic_pairings as gp  # noqa: E402

# Independent road to the house tables: read pontifex.tables directly,
# not through the engine's loader, so the two roads can disagree.
for _ancestor in HERE.parents:
    if (_ancestor / "pontifex" / "tables.py").is_file():
        sys.path.insert(0, str(_ancestor))
        break
from pontifex import tables as house  # noqa: E402


class TrinityTests(unittest.TestCase):
    """The Trinity Seat: codepoints, values, tail law, statuses."""

    @classmethod
    def setUpClass(cls):
        cls.trinity = {t.station: t for t in gp.build_trinity()}

    def test_stations_and_verbs(self):
        self.assertEqual(
            {s: t.verb for s, t in self.trinity.items()},
            {311: "SAY", 611: "SEE", 911: "FEEL"})

    def test_codepoints_are_the_plate_codepoints(self):
        self.assertEqual(self.trinity[311].codepoints,
                         ("U+2C15", "U+2C00", "U+2C0A"))
        self.assertEqual(self.trinity[611].codepoints,
                         ("U+2C18", "U+2C00", "U+2C0A"))
        self.assertEqual(self.trinity[911].codepoints,
                         ("U+2C1C", "U+2C00", "U+2C0A"))
        self.assertEqual(self.trinity[311].letter_names,
                         ("TVRIDO", "AZU", "IZHE"))
        self.assertEqual(self.trinity[611].letter_names,
                         ("HERU", "AZU", "IZHE"))
        self.assertEqual(self.trinity[911].letter_names,
                         ("TSI", "AZU", "IZHE"))

    def test_values_verified_against_house_glagolitic(self):
        # Direct lookup, independent of the engine: 2C15=300 etc.
        self.assertEqual(house.GLAGOLITIC["\u2c15"], 300)   # TVRIDO
        self.assertEqual(house.GLAGOLITIC["\u2c00"], 1)     # AZU
        self.assertEqual(house.GLAGOLITIC["\u2c0a"], 10)    # IZHE
        self.assertEqual(house.GLAGOLITIC["\u2c18"], 600)   # HERU
        self.assertEqual(house.GLAGOLITIC["\u2c1c"], 900)   # TSI
        for station, want in ((311, (300, 1, 10)), (611, (600, 1, 10)),
                              (911, (900, 1, 10))):
            t = self.trinity[station]
            self.assertEqual(t.decomposition, want)
            self.assertEqual(
                tuple(house.GLAGOLITIC[g] for g in t.glyphs), want)
            self.assertEqual(sum(want), station)

    def test_tail_a_i_ones_before_ten(self):
        for t in self.trinity.values():
            self.assertEqual(t.decomposition[1:], (1, 10))
            self.assertEqual(t.glyphs[1:], "\u2c00\u2c0a")

    def test_statuses_311_seated_611_911_boundary(self):
        self.assertEqual(self.trinity[311].status, "SEATED")
        self.assertEqual(self.trinity[611].status, "BOUNDARY")
        self.assertEqual(self.trinity[911].status, "BOUNDARY")


class BranchTests(unittest.TestCase):
    """Eleven branches, 33 partner seats, every sum its station."""

    @classmethod
    def setUpClass(cls):
        cls.branches = gp.build_branches()
        cls.by_id = {b.branch_id: b for b in cls.branches}
        cls.seats = [s for b in cls.branches for s in b.seats]

    def test_branch_ids_tongues_and_order_are_the_plates(self):
        self.assertEqual(
            [(b.branch_id, b.partner_tongue) for b in self.branches],
            [("BR-10", "Greek"), ("BR-20", "Hebrew"),
             ("BR-29", "Arabic"), ("BR-37", "Latin"),
             ("BR-44", "Japanese"), ("BR-50", "Ge'ez"),
             ("BR-55", "Armenian"), ("BR-59", "Coptic"),
             ("BR-62", "Georgian"), ("BR-64", "Cyrillic"),
             ("BR-66", "Korean")])

    def test_every_other_tongue_met_exactly_once(self):
        partners = [b.partner_tongue for b in self.branches]
        self.assertEqual(len(partners), 11)
        self.assertEqual(len(set(partners)), 11)
        self.assertEqual(comb(12, 2), 66)
        self.assertEqual(11 + 55, 66)   # 55 other branches BUILT

    def test_all_eleven_boundary_none_built(self):
        self.assertTrue(all(b.status == "BOUNDARY"
                            for b in self.branches))
        self.assertEqual(
            sum(1 for b in self.branches if b.status == "BUILT"), 0)
        # Branch BOUNDARY entire: even the 311 partner seats.
        self.assertTrue(all(s.status == "BOUNDARY" for s in self.seats))

    def test_33_partner_seats_eleven_per_station(self):
        self.assertEqual(len(self.seats), 33)
        self.assertEqual(Counter(s.station for s in self.seats),
                         Counter({311: 11, 611: 11, 911: 11}))
        self.assertEqual(len({s.seat_id for s in self.seats}), 33)

    def test_every_decomposition_sums_to_its_station(self):
        for seat in self.seats:
            self.assertEqual(
                sum(v for _part, v in seat.decomposition),
                seat.station, seat.seat_id)

    def test_house_table_sums_independent_road(self):
        # Recompute glyph sums straight from pontifex.tables.
        roads = {"BR-10": house.GREEK, "BR-20": house.HEBREW,
                 "BR-29": house.ARABIC_ABJAD, "BR-62": house.GEORGIAN,
                 "BR-64": house.CYRILLIC, "BR-59": house.COPTIC}
        for branch_id, table in roads.items():
            for seat in self.by_id[branch_id].seats:
                self.assertEqual(
                    sum(table[g] for g in seat.partner_glyphs),
                    seat.station, seat.seat_id)
        # Armenian: plate lowercase against uppercase house seats.
        for seat in self.by_id["BR-55"].seats:
            self.assertEqual(
                sum(house.ARMENIAN[g.upper()]
                    for g in seat.partner_glyphs),
                seat.station, seat.seat_id)

    def test_plate_forms(self):
        forms = {b.branch_id: [s.partner_form_plate for s in b.seats]
                 for b in self.branches}
        self.assertEqual(forms["BR-10"], ["τια", "χια", "ϡια"])
        self.assertEqual(forms["BR-20"], ["שיא", "תריא", "תתקיא"])
        self.assertEqual(forms["BR-29"], ["شيا", "خيا", "ظيا"])
        self.assertEqual(forms["BR-37"], ["CCCXI", "DCXI", "CMXI"])
        self.assertEqual(forms["BR-44"],
                         ["三百十一", "六百十一", "九百十一"])
        self.assertEqual(forms["BR-55"], ["յժա", "ոժա", "ջժա"])
        self.assertEqual(forms["BR-59"],
                         ["TI-I-A", "KHI-I-A", "SAMPI-I-A"])
        self.assertEqual(forms["BR-62"], ["ტია", "ქია", "შია"])
        self.assertEqual(forms["BR-66"],
                         ["sam-baek-sip-il", "yuk-baek-sip-il",
                          "gu-baek-sip-il"])

    def test_hebrew_hundreds_additive_no_single_600_900(self):
        self.assertNotIn(600, house.HEBREW.values())
        self.assertNotIn(900, house.HEBREW.values())
        seats = {s.station: s for s in self.by_id["BR-20"].seats}
        self.assertEqual([v for _p, v in seats[611].decomposition],
                         [400, 200, 10, 1])
        self.assertEqual([v for _p, v in seats[911].decomposition],
                         [400, 400, 100, 10, 1])

    def test_latin_roman_parse_independent(self):
        def parse(text):
            vals = {"I": 1, "V": 5, "X": 10, "L": 50,
                    "C": 100, "D": 500, "M": 1000}
            total, prev = 0, 0
            for ch in reversed(text):
                v = vals[ch]
                total = total - v if v < prev else total + v
                prev = max(prev, v)
            return total
        for seat in self.by_id["BR-37"].seats:
            self.assertEqual(parse(seat.partner_glyphs), seat.station)

    def test_greek_sampi_seated_with_note(self):
        seat911 = self.by_id["BR-10"].seats[2]
        self.assertEqual(seat911.partner_glyphs, "ϡια")
        self.assertEqual(house.GREEK["ϡ"], 900)
        self.assertEqual(seat911.certainty, gp.CERT_SEATED_WITH_NOTE)
        self.assertIn("sampi-like", seat911.uncertainty)

    def test_coptic_glyphs_derived_plate_romanized(self):
        for seat in self.by_id["BR-59"].seats:
            self.assertEqual(seat.certainty, gp.CERT_DERIVED)
            self.assertIn("DERIVED", seat.uncertainty)
        self.assertEqual(
            [s.partner_glyphs for s in self.by_id["BR-59"].seats],
            ["ⲧⲓⲁ", "ⲭⲓⲁ", "ⳁⲓⲁ"])

    def test_cyrillic_codepoints_not_latin_ones_before_ten(self):
        seats = self.by_id["BR-64"].seats
        self.assertEqual([s.codepoints for s in seats],
                         [("U+0422", "U+0410", "U+0406"),
                          ("U+0425", "U+0410", "U+0406"),
                          ("U+0426", "U+0410", "U+0406")])
        for seat in seats:
            # No Latin codepoint seated in a Cyrillic branch.
            self.assertTrue(all(
                int(cp[2:], 16) >= 0x400 for cp in seat.codepoints))
            # Tail ones before ten, matching the Glagolitic tail.
            self.assertEqual(
                [v for _p, v in seat.decomposition][1:], [1, 10])
            self.assertEqual(seat.certainty,
                             gp.CERT_SEATED_WITH_NOTE)

    def test_geez_uncertain_candidate_never_seated_as_read(self):
        for seat in self.by_id["BR-50"].seats:
            self.assertEqual(seat.certainty, gp.CERT_UNCERTAIN)
            self.assertIn("UNCERTAIN", seat.partner_form_plate)
            self.assertIn("UNCERTAIN", seat.uncertainty)
            self.assertIn("Lift:", seat.uncertainty)
            # Arithmetic only: parts sum to the station.
            self.assertEqual(
                sum(v for _p, v in seat.decomposition), seat.station)

    def test_korean_romanization_only_no_hangul_invented(self):
        for seat in self.by_id["BR-66"].seats:
            self.assertEqual(seat.certainty, gp.CERT_ROMANIZATION)
            self.assertTrue(all(ord(c) < 128
                                for c in seat.partner_glyphs))
        self.assertEqual(self.by_id["BR-66"].pairing_label,
                         "Glagolitic x Korean")

    def test_reasoning_rides_with_every_seat(self):
        for seat in self.seats:
            self.assertTrue(seat.reasoning.strip(), seat.seat_id)
        for branch in self.branches:
            self.assertTrue(branch.reasoning.strip(), branch.branch_id)


class SeatMapTests(unittest.TestCase):
    """The 990 map: station reference per seat, flag lifted, bounded."""

    @classmethod
    def setUpClass(cls):
        (cls.trinity, cls.branches, cls.seat_map,
         cls.source, cls.report) = gp.build_all()

    def test_990_seats_330_per_station(self):
        self.assertEqual(len(self.seat_map), 990)
        self.assertEqual(Counter(s.station for s in self.seat_map),
                         Counter({311: 330, 611: 330, 911: 330}))
        self.assertEqual([s.seat_number for s in self.seat_map],
                         list(range(1, 991)))
        self.assertEqual(self.seat_map[0].seat_id, "S-001")
        self.assertEqual(self.seat_map[-1].seat_id, "S-990")

    def test_every_seat_station_reference_matches_its_station(self):
        for seat in self.seat_map:
            self.assertEqual(seat.station_pairing_reference,
                             f"TRINITY-{seat.station}")
            self.assertEqual(len(seat.partner_seat_ids), 11)
            self.assertTrue(all(
                pid.endswith(f"@{seat.station}")
                for pid in seat.partner_seat_ids))

    def test_flag_lifted_not_seated_to_boundary_seated(self):
        for seat in self.seat_map:
            self.assertEqual(seat.flag_before, "NOT-SEATED")
            self.assertEqual(seat.glagolitic_pair_flag,
                             "BOUNDARY-seated")

    def test_references_are_not_seats(self):
        # 10,890 incidences referenced; 33 partner seats seated.
        self.assertEqual(
            self.report["partner_seat_reference_incidences"], 990 * 11)
        self.assertEqual(self.report["partner_seats"], 33)
        seated_ids = {s.seat_id for b in self.branches for s in b.seats}
        referenced = {pid for s in self.seat_map
                      for pid in s.partner_seat_ids}
        self.assertEqual(referenced, seated_ids)

    def test_no_per_seat_branch_assignment_claimed(self):
        # The record carries a station reference and the eleven ids at
        # that station -- never a single assigned branch.
        seat = self.seat_map[0]
        self.assertFalse(hasattr(seat, "branch_id"))
        self.assertEqual(len(seat.partner_seat_ids), 11)

    def test_counts_report_exact(self):
        r = self.report
        self.assertEqual(
            (r["branches_total_C_12_2"], r["glagolitic_branches"],
             r["other_branches_built_plate_claim"],
             r["partner_seats"], r["pairing_seats_total"],
             r["branches_boundary"],
             r["branches_built_in_this_engine"],
             r["trinity_seated"], r["trinity_boundary"],
             r["seats_mapped"], r["seats_flag_boundary_seated"],
             r["seats_flag_not_seated_remaining"]),
            (66, 11, 55, 33, 36, 11, 0, 1, 2, 990, 990, 0))


class ExportTests(unittest.TestCase):
    """pairings.json read back from disk agrees with the build."""

    def test_export_roundtrip(self):
        path = gp.export_ledger()
        self.assertEqual(path.name, "pairings.json")
        document = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(document["counts"]["partner_seats"], 33)
        self.assertEqual(document["counts"]["seats_mapped"], 990)
        self.assertEqual(len(document["trinity"]), 3)
        self.assertEqual(len(document["branches"]), 11)
        self.assertEqual(
            sum(len(b["seats"]) for b in document["branches"]), 33)
        self.assertEqual(len(document["seat_map"]), 990)
        self.assertTrue(all(
            s["glagolitic_pair_flag"] == "BOUNDARY-seated"
            for s in document["seat_map"]))
        # Uncertainties travel with the ledger: Ge'ez 3, Coptic 3,
        # Greek 3 (note), Cyrillic 3 (note), Korean 3.
        self.assertEqual(len(document["uncertainties"]), 15)
        geez = [u for u in document["uncertainties"]
                if u["seat_id"].startswith("BR-50")]
        self.assertEqual(len(geez), 3)
        self.assertTrue(all(u["certainty"] == "UNCERTAIN"
                            for u in geez))
        # The bounded definition prints in the export itself.
        self.assertIn("branch/station level",
                      document["definition_990_map"])
        self.assertIn("No per-seat branch assignment",
                      document["definition_990_map"])


if __name__ == "__main__":
    unittest.main(verbosity=2)

# =============================================================================
# COLOPHON
# =============================================================================
# Generated at the desk 2026-12-22 beside the pairings engine.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe,
# ARR, All Rights Reserved, Without Prejudice.
# Method of Science. Aim of Religion.
# 93 -- Live, Love, and let Love, Live.
# =============================================================================
