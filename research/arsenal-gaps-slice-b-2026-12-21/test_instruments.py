#!/usr/bin/env python3
# 93 -- "Method of Science, Aim of Religion."
# XXI day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause.
# MECHANISM: each test names its falsifier -- the measured result
# that would kill the seat it guards. DOCTRINE: green tests prove
# the instrument, never the office/definition/promotion (pen seats).
import unittest
from instruments import (ordinal, osint_toolkit, osint_validate_entry,
    VPAN_SEAT, ROADRUNNER_SEAT, spec_validate, abrahadabra_plate_data,
    plates1001_expanded, validate_plates_expanded, BANKS_STRIKES,
    QUEUE_BANKS, catch_execute, catch_packets, CATCHES)

OK = {"seat_label": "SYNTHETIC", "claim": "placeholder",
      "source_citation": "fixture", "source_date": "2026-12-21",
      "public_record_basis": "synthetic", "tier": "CONSTRUCTED",
      "reasoning": "proof", "falsifier": "private field accepted"}

class TookieToolkit(unittest.TestCase):
    def test_weighing_75(self):  # falsifier: ordinal != 75
        self.assertEqual(ordinal("TOOKIE"), 75)
    def test_unseated_scope_refuses(self):  # falsifier: accepted w/o scope
        self.assertFalse(osint_validate_entry(OK, False)["accepted"])
    def test_private_field_refuses_even_seated(self):
        r = osint_validate_entry({**OK, "phone": "x"}, True)
        self.assertEqual(r["gate"], "PRIVATE-FIELD-REFUSED")
    def test_identifier_shape_refuses(self):
        r = osint_validate_entry({**OK, "claim": "id 123-45-6789"}, True)
        self.assertEqual(r["gate"], "IDENTIFIER-SHAPE-REFUSED")
    def test_incomplete_refuses(self):
        self.assertFalse(osint_validate_entry({"claim": "y"}, True)["accepted"])
    def test_synthetic_complete_accepts_with_hash(self):
        r = osint_validate_entry(OK, True)
        self.assertTrue(r["accepted"] and len(r["sha256"]) == 64)
    def test_toolkit_proofs_all_refuse_but_synthetic(self):
        p = osint_toolkit()["proofs"]
        self.assertTrue(p["seated_scope_accepts_synthetic"]["accepted"])
        for k in ("unseated_scope_refuses", "private_field_refuses",
                  "identifier_shape_refuses", "incomplete_refuses"):
            self.assertFalse(p[k]["accepted"], k)

class SpecInstruments(unittest.TestCase):
    def test_weighings(self):  # falsifier: VPAN!=53 or ROADRUNNER!=128
        self.assertEqual((VPAN_SEAT["value"], ROADRUNNER_SEAT["value"]), (53, 128))
    def test_empty_spec_not_seated_honest(self):
        self.assertFalse(spec_validate(VPAN_SEAT)["seated"])
        self.assertFalse(spec_validate(ROADRUNNER_SEAT)["seated"])
    def test_definition_without_source_refused(self):
        row = {**VPAN_SEAT, "spec": {**VPAN_SEAT["spec"],
                                     "definition": "invented"}}
        self.assertEqual(spec_validate(row)["gate"],
                         "DEFINITION-WITHOUT-SOURCE-REFUSED")
    def test_no_expansion_invented(self):
        self.assertIsNone(VPAN_SEAT["spec"]["expansion"])
        self.assertIsNone(ROADRUNNER_SEAT["spec"]["office"])

class AbrahadabraPlate(unittest.TestCase):
    def test_57_not_93(self):  # falsifier: value 93 on ordinal bank
        p = abrahadabra_plate_data()
        self.assertEqual(p["value"], 57); self.assertTrue(p["not_93"])
    def test_nested_rows_and_sums(self):
        p = abrahadabra_plate_data()
        self.assertEqual([r["length"] for r in p["nested_rows"]],
                         [11, 9, 7, 5, 3, 1])
        for r in p["nested_rows"]:
            self.assertEqual(r["ordinal_sum"], ordinal(r["text"]))
    def test_letter_coordinates_cumulative(self):
        p = abrahadabra_plate_data()
        self.assertEqual(p["letters"][-1]["cumulative"], 57)
        self.assertEqual(p["counts"], {"A": 5, "B": 2, "D": 1, "H": 1, "R": 2})
        self.assertFalse(p["palindrome"])

class Plates1001(unittest.TestCase):
    def test_crt_unique_1001(self):  # falsifier: duplicate CRT triple
        v = validate_plates_expanded(plates1001_expanded())
        self.assertEqual(v["crt_unique"], 1001)
    def test_divisibility_counts_floor(self):
        v = validate_plates_expanded(plates1001_expanded())
        self.assertEqual((v["div7"], v["div11"], v["div13"]),
                         (1001 // 7, 1001 // 11, 1001 // 13))
    def test_zero_canonized_bank_joints(self):
        v = validate_plates_expanded(plates1001_expanded())
        self.assertEqual(v["canonized"], 0)
        self.assertEqual(v["bank_joint_seats"],
                         sorted([51, 56, 65, 76, 91] + QUEUE_BANKS))

class BanksStrikes(unittest.TestCase):
    def test_every_queue_bank_struck(self):  # falsifier: bank missing/empty
        self.assertEqual([b for b, _ in BANKS_STRIKES], QUEUE_BANKS)
        self.assertTrue(all(len(s) >= 3 for _, s in BANKS_STRIKES))
    def test_every_seat_recomputes_with_reasoning(self):
        for bank, seats in BANKS_STRIKES:
            for s in seats:
                self.assertEqual(ordinal(s["word"]), bank, s["word"])
                self.assertTrue(s["reasoning"].strip(), s["word"])
    def test_100_filled_marked_supersession(self):
        seats100 = dict(BANKS_STRIKES)[100]
        self.assertIn("ANALYSIS", [s["word"] for s in seats100])
        self.assertIn("supersession", seats100[0]["reasoning"])
    def test_alignedpath_weighing_only(self):
        s = next(s for s in dict(BANKS_STRIKES)[97]
                 if s["word"] == "ALIGNEDPATH")
        self.assertIn("NOT-SEATED", s["reasoning"])

class CatchExecution(unittest.TestCase):
    def test_eight_catches_scoped(self):
        self.assertEqual(len(catch_packets()), 8)
        self.assertEqual([c[0] for c in CATCHES],
            ["Southern pooled", "Nahuatl", "Qur'an S.91", "Igbo", "Yoruba",
             "Mapudungun", "Wayuu", "Muisca"])
    def test_real_execution_not_run_refused(self):  # falsifier: promotion
        for p in catch_packets():
            self.assertEqual(p["real_execution"]["status"], "NOT-RUN")
            self.assertEqual(p["real_execution"]["promotion"], "REFUSED")
    def test_synthetic_proof_still_refuses_promotion(self):
        for p in catch_packets():
            self.assertEqual(p["synthetic_proof"]["status"],
                             "EXECUTED-SYNTHETIC")
            self.assertIn("REFUSED", p["synthetic_proof"]["promotion"])
    def test_unnamed_margin_refused(self):
        r = catch_execute("Igbo", held_out_corpus="SYNTHETIC-FIXTURE",
                          margin=1.0)
        self.assertEqual(r["gate"], "UNNAMED-MARGIN-REFUSED")
    def test_unknown_catch_raises(self):
        with self.assertRaises(ValueError):
            catch_execute("Nope")

if __name__ == "__main__":
    unittest.main(verbosity=2)
# 93 -- Live, Love, and let Love, Live.
