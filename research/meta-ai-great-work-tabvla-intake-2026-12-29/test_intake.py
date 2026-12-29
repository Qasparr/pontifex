#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
TABVLA INTAKE TESTS — XXIX December, Dies Martis, Sol in Capricorn,
Anno V:xii e.n. (2026 e.v.) Authorship attributed exclusively to
Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved,
Without Prejudice). Scientific Illuminism.
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
MECHANISM: proves the gate refuses invention and admits witnessed rows.
DOCTRINE: a fail without proof is an objection; these fails proofed.
93 — Live, Love, and let Love, Live.
"""
import hashlib, unittest
from intake_register import (BANKS, SCHEMA, SOURCE, STATIONS, VOCARE,
                             Gate, ordinal, validate_row, verification_chain)

def row(tier="CONSTRUCTED"):
    v = "placeholder desk row, not source content"
    return dict(row_id="R1", table_id="T0", cell="A1", verbatim=v,
                locator="desk", sha256=hashlib.sha256(v.encode()).hexdigest(),
                tier=tier, witness="desk", vocare="ADVOKE", bank=58,
                disposition="held")

class Intake(unittest.TestCase):
    def test_source_not_seated(self):
        self.assertEqual(SOURCE["seat"], "NOT-SEATED")
        self.assertFalse(SOURCE["content_in_hand"])
    def test_stations_counted_8(self):
        self.assertEqual(len(STATIONS), 8)
    def test_weighings_recomputed(self):
        for w, n in {**VOCARE, **BANKS}.items():
            self.assertEqual(ordinal(w), n, w)
        self.assertEqual(ordinal("TABVLA"), 58)
        self.assertEqual(ordinal("MAGVS"), 62)
    def test_schema_eleven_fields(self):
        self.assertEqual(len(SCHEMA), 11)
    def test_constructed_row_admitted(self):
        self.assertTrue(validate_row(row()))
    def test_attested_refused_without_source(self):
        with self.assertRaises(Gate):
            validate_row(row("ATTESTED"), source_in_hand=False)
    def test_attested_admitted_with_source(self):
        self.assertTrue(validate_row(row("ATTESTED"), source_in_hand=True))
    def test_missing_field_refused(self):
        r = row(); del r["witness"]
        with self.assertRaises(Gate): validate_row(r)
    def test_hash_mismatch_refused(self):
        r = row(); r["sha256"] = "0" * 64
        with self.assertRaises(Gate): validate_row(r)
    def test_bad_tier_and_verb_refused(self):
        with self.assertRaises(Gate): validate_row(row("ANCIENT"))
        r = row(); r["vocare"] = "SUMMON"
        with self.assertRaises(Gate): validate_row(r)
    def test_applicable_seat_honest_no(self):
        self.assertTrue(verification_chain()["applicable"].startswith("NO"))
    def test_gate_carries_lift(self):
        try: validate_row(row("ATTESTED"))
        except Gate as e: self.assertIn("lift:", str(e))

if __name__ == "__main__":
    unittest.main(verbosity=2)
# 93 — Live, Love, and let Love, Live.
