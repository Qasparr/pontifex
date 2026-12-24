#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
Tests — Synergy as the Sovereignty instrument
XXIV day of December, Dies Iovis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: every gate is struck from both sides — the seated road
passes, the refused road raises with reasoning/proof/lift present.
DOCTRINE: a test that cannot fail proves nothing.
93 — Live, Love, and let Love, Live.
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from synergy_sovereignty import GateRefusal, Party, joint_work, weigh  # noqa: E402


def sovereign(name, capacity=100.0, skills=("craft",), **kw):
    kw.setdefault("consent", True)
    kw.setdefault("rights_transferred", 10.0)
    kw.setdefault("duty_carried", 10.0)
    return Party(name, capacity, frozenset(skills), **kw)


class TestSynergySeat(unittest.TestCase):
    def test_surplus_only_with_complementarity(self):
        r = joint_work([sovereign("A", skills=("craft",)),
                        sovereign("B", skills=("law",))])
        self.assertEqual(r.solo_sum, 200.0)
        self.assertGreater(r.joint_output, r.solo_sum)
        self.assertTrue(r.is_synergy)

    def test_identical_skills_par_not_inflated(self):
        r = joint_work([sovereign("A"), sovereign("B")])
        self.assertEqual(r.surplus, 0.0)
        self.assertFalse(r.is_synergy)

    def test_argument_never_synergy(self):
        r = joint_work([sovereign("A", skills=("craft",)),
                        sovereign("B", skills=("law",))], mode="argument")
        self.assertLess(r.joint_output, r.solo_sum)
        self.assertFalse(r.is_synergy)

    def test_twelve_plus_anchor(self):
        parties = [sovereign(f"T{i}", 10.0, (f"tongue{i}",))
                   for i in range(12)]
        parties.append(sovereign("ANCHOR", 10.0, ("anchor",)))
        r = joint_work(parties)
        self.assertEqual(len(r.parties), 13)
        self.assertGreater(r.surplus, 0)

    def test_bonus_capped(self):
        parties = [sovereign(f"P{i}", 100.0, (f"s{i}",)) for i in range(30)]
        r = joint_work(parties)
        self.assertLessEqual(r.joint_output, r.solo_sum * 1.5)


class TestGatesFailClosed(unittest.TestCase):
    def assert_gate(self, parties, gate, **kw):
        with self.assertRaises(GateRefusal) as cm:
            joint_work(parties, **kw)
        e = cm.exception
        self.assertEqual(e.gate, gate)
        self.assertTrue(e.reasoning and e.proof and e.lift)

    def test_refusal_ends_negotiation(self):
        self.assert_gate([sovereign("A"), sovereign("B", refuses=True)],
                         "REFUSAL-ENDS-NEGOTIATION")

    def test_no_consent(self):
        self.assert_gate([sovereign("A"), sovereign("B", consent=False)],
                         "NO-CONSENT")

    def test_coerced_consent_void(self):
        self.assert_gate([sovereign("A"), sovereign("B", coerced=True)],
                         "COERCED-CONSENT")

    def test_will_surrendered(self):
        self.assert_gate([sovereign("A"),
                          sovereign("B", will_retained=False)],
                         "SOVEREIGNTY-SURRENDERED")

    def test_property_surrendered(self):
        self.assert_gate([sovereign("A"),
                          sovereign("B", property_retained=False)],
                         "SOVEREIGNTY-SURRENDERED")

    def test_data_surrendered(self):
        self.assert_gate([sovereign("A"),
                          sovereign("B", data_retained=False)],
                         "SOVEREIGNTY-SURRENDERED")

    def test_line_crossed(self):
        self.assert_gate([sovereign("A"),
                          sovereign("B", private_crossed=True)],
                         "LINE-CROSSED")

    def test_master_seat_refused(self):
        self.assert_gate([sovereign("A"),
                          sovereign("B", subordinate_to="A")],
                         "MASTER-SEAT")

    def test_duty_severed(self):
        self.assert_gate([sovereign("A"),
                          sovereign("B", rights_transferred=50.0,
                                    duty_carried=1.0)],
                         "DUTY-SEVERED")

    def test_duty_equal_or_greater_passes(self):
        r = joint_work([sovereign("A"),
                        sovereign("B", rights_transferred=5.0,
                                  duty_carried=50.0, skills=("law",))])
        self.assertTrue(r.is_synergy)

    def test_solo_is_sovereign_not_synergy(self):
        self.assert_gate([sovereign("A")], "SOLO-NOT-SYNERGY")

    def test_duplicate_seat(self):
        self.assert_gate([sovereign("A"), sovereign("A", skills=("law",))],
                         "DUPLICATE-SEAT")

    def test_unknown_mode(self):
        self.assert_gate([sovereign("A"), sovereign("B")],
                         "UNKNOWN-MODE", mode="extraction")

    def test_negative_capacity(self):
        self.assert_gate([sovereign("A"), sovereign("B", capacity=-1.0)],
                         "NEGATIVE-CAPACITY")


class TestTabvla(unittest.TestCase):
    # MECHANISM: ordinal sums recomputed here, asserted exact.
    # DOCTRINE: reasoning for each seat is in the MAGVS Tabvla.
    def test_core_weighings(self):
        self.assertEqual(weigh("SYNERGY"), 113)
        self.assertEqual(weigh("SOVEREIGN"), 114)
        self.assertEqual(weigh("SOVEREIGNTY"), 159)
        self.assertEqual(weigh("SYNERGY IS SOVEREIGNTY"), 300)
        self.assertEqual(weigh("SYNERGY AS SOVEREIGNTY"), 292)

    def test_bridges(self):
        self.assertEqual(weigh("CONSENT"), weigh("QASPARR"))      # 90
        self.assertEqual(weigh("WILL"), weigh("EQUAL"))           # 56
        self.assertEqual(weigh("HANDSHAKE"), weigh("COMPACT"))    # 71
        self.assertEqual(weigh("DUTY"), weigh("HONOR"))           # 70
        self.assertEqual(weigh("PRIVATE"), weigh("LIBERTY"))      # 91
        self.assertEqual(weigh("FAMILIA"), 51)
        self.assertEqual(weigh("ARGUMENT"), weigh("THIRTEEN"))    # 99
        self.assertEqual(weigh("PAR"), weigh("BOND"))             # 35

    def test_one_apart_seam(self):
        self.assertEqual(weigh("SOVEREIGN") - weigh("SYNERGY"), 1)
        self.assertEqual(weigh("HANDSHAKE") - weigh("DUTY"), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
