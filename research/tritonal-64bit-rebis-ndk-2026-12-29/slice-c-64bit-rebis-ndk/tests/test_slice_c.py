#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
SLICE C TESTS — word format, REBIS environment, Vocare gate, layers
XXIX day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: unittest; every gate is struck from both faces — what must
hold is asserted holding, what must refuse is asserted refusing with
reasoning/proof/lift present. DOCTRINE: a test that only walks the
happy road is a claim; these walk the fences too.
93 — Live, Love, and let Love, Live.
"""
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from tritonal64 import (Word, encode, decode, crc8, device_gate, GateRefusal,
                        FIELD_BITS, SEATS, VERBS, TONVS)
from rebis_env import RebisEnv
from layers import LAYERS, diagram

# MECHANISM: golden vectors; the C++ test carries these same constants,
# so Python<->NDK parity is proven, not asserted.
GOLDEN = [(Word(66, 2, 8, 8191, 255, -8, 7, 0, 6, 5), 0x6128FFFFFC386A71),
          (Word(0, 0, 0, 0, 0, 0, 0, 0, 0, 0), 0x4000000000000045),
          (Word(33, 1, 4, 432, 128, 1, -1, 2, 5, 1), 0x50940D8400F952CD)]


class WordFormat(unittest.TestCase):
    def test_field_bits_counted_64(self):
        self.assertEqual(sum(FIELD_BITS.values()), 64)
        self.assertEqual(FIELD_BITS["scalar"], 21)  # seed13+intensity8 inherited

    def test_golden_vectors(self):
        for w, x in GOLDEN:
            self.assertEqual(encode(w), x); self.assertEqual(decode(x), w)

    def test_roundtrip_sweep(self):
        n = 0
        for anchor in (0, 1, 33, 66):
            for tonvs in range(5):
                for matrix in range(9):
                    for seat in range(7):
                        for verb in range(6):
                            w = Word(anchor, tonvs, matrix, 432, 93,
                                     -8, 0, 7, seat, verb)
                            self.assertEqual(decode(encode(w)), w); n += 1
        self.assertEqual(n, 4 * 5 * 9 * 7 * 6)

    def test_scalar_and_vector_extremes(self):
        for seed, inten in ((0, 0), (8191, 255), (8191, 0), (0, 255)):
            for v in (-8, -1, 0, 7):
                w = Word(1, 0, 0, seed, inten, v, v, v, 0, 0)
                self.assertEqual(decode(encode(w)), w)

    def test_every_single_bit_flip_refuses(self):
        x = encode(GOLDEN[2][0])
        for bit in range(64):
            with self.assertRaises(GateRefusal):
                decode(x ^ (1 << bit))

    def test_invalid_fields_refuse_with_lift(self):
        bad = [Word(67, 0, 0, 0, 0, 0, 0, 0, 0, 0), Word(0, 5, 0, 0, 0, 0, 0, 0, 0, 0),
               Word(0, 0, 9, 0, 0, 0, 0, 0, 0, 0), Word(0, 0, 0, 8192, 0, 0, 0, 0, 0, 0),
               Word(0, 0, 0, 0, 256, 0, 0, 0, 0, 0), Word(0, 0, 0, 0, 0, 8, 0, 0, 0, 0),
               Word(0, 0, 0, 0, 0, 0, 0, -9, 0, 0), Word(0, 0, 0, 0, 0, 0, 0, 0, 7, 0),
               Word(0, 0, 0, 0, 0, 0, 0, 0, 0, 6), Word(True, 0, 0, 0, 0, 0, 0, 0, 0, 0)]
        for w in bad:
            with self.assertRaises(GateRefusal) as cm:
                encode(w)
            self.assertTrue(cm.exception.reasoning and cm.exception.proof
                            and cm.exception.lift)

    def test_forged_version_and_reserved_refuse(self):
        base = encode(GOLDEN[1][0])
        for forged in ((base & ~(3 << 62)) | (2 << 62), base | (1 << 8)):
            forged = (forged & ~0xFF) | crc8(forged >> 8)  # honest checksum, bad law
            with self.assertRaises(GateRefusal):
                decode(forged)

    def test_names_seated(self):
        w = decode(encode(Word(66, 2, 8, 1, 1, 0, 0, 0, 5, 1)))
        self.assertEqual((w.tonvs_name, w.seat_name, w.verb_name, w.matrix_rc),
                         ("U", "VESTIGATOR", "INVOKE", (2, 2)))
        self.assertEqual(len(SEATS), 7); self.assertEqual(len(VERBS), 6)
        self.assertEqual(TONVS, ("I", "A", "U", "E", "O"))

    def test_device_gate_boundary(self):
        self.assertEqual(device_gate("SM-S166V"), "EXCLUDE-SM-S166V")
        self.assertEqual(device_gate("SM-S166V", knox_spent=True, rooted=True),
                         "EXCLUDE-SM-S166V")  # named first, any dress
        for m in ("SM-A166B", "SM-A166E", "SM-A166M"):
            self.assertEqual(device_gate(m), "ALLOW-TEST-UNIT")
        self.assertEqual(device_gate("SM-A166B", knox_spent=True), "REFUSE-KNOX-SPENT")
        self.assertEqual(device_gate("SM-A166B", rooted=True), "REFUSE-ROOTED")
        self.assertEqual(device_gate("host"), "CHAMBER-ONLY")
        self.assertEqual(device_gate(None), "CHAMBER-ONLY")


def open_env():
    e = RebisEnv(); e.advoke("witness-a"); e.advoke("witness-b")
    e.invoke("REBIS", proof=True); return e


class RebisEnvTests(unittest.TestCase):
    def test_full_lifecycle_seals(self):
        e = open_env()
        out = e.route(encode(Word(33, 1, 4, 432, 128, 1, -1, 2, 0, 4)))
        self.assertIn("AUDITVS", out)
        r1, r2 = e.evoke("stimulus"), e.evoke("stimulus")
        self.assertEqual(r1, r2)  # measurable: same stimulus, same response
        seal = e.convoke(["witness-a", "witness-b"])
        self.assertEqual(e.state, "SEALED"); self.assertEqual(len(seal), 64)
        self.assertTrue(e.verify_legality())
        with self.assertRaises(GateRefusal): e.route(encode(GOLDEN[1][0]))

    def test_invoke_without_proof_or_witness_refuses(self):
        e = RebisEnv()
        with self.assertRaises(GateRefusal): e.invoke("REBIS", proof=True)
        e.advoke("w")
        with self.assertRaises(GateRefusal): e.invoke("REBIS", proof=False)
        with self.assertRaises(GateRefusal): e.route(encode(GOLDEN[1][0]))
        e.invoke("REBIS", proof="chain"); self.assertEqual(e.state, "OPEN")

    def test_routing_all_seven_seats(self):
        e = open_env()
        for seat in range(7):
            out = e.route(encode(Word(1, 0, 0, 1, 1, 0, 0, 0, seat, 4)))
            self.assertIn(SEATS[seat], out)
            self.assertEqual(len(e.seats[seat].record), 1)
        self.assertTrue(e.verify_legality())

    def test_convoke_missing_witness_refuses(self):
        e = open_env()
        with self.assertRaises(GateRefusal): e.convoke(["witness-a"])
        self.assertEqual(e.state, "OPEN")  # refusal seals nothing

    def test_revoke_terminal_record_stands(self):
        e = open_env(); e.route(encode(GOLDEN[1][0]))
        with self.assertRaises(GateRefusal): e.revoke("grant:wrong")
        e.revoke("grant:REBIS"); self.assertEqual(e.state, "REVOKED")
        self.assertTrue(e.verify_legality())  # record whole, never vanished
        with self.assertRaises(GateRefusal): e.evoke("x")

    def test_devoke_seat_and_authority_gate(self):
        e = open_env()
        with self.assertRaises(GateRefusal): e.devoke("REBIS")  # authority: REVOKE road
        e.devoke("VISVS")
        with self.assertRaises(GateRefusal):
            e.route(encode(Word(1, 0, 0, 1, 1, 0, 0, 0, 1, 4)))
        e.devoke("witness-a"); self.assertEqual(e.devoked_voices, ["VISVS", "witness-a"])
        with self.assertRaises(GateRefusal): e.devoke("nobody")

    def test_proof_chain_tamper_caught(self):
        e = open_env(); e.route(encode(GOLDEN[1][0]))
        self.assertTrue(e.log.verify_chain())
        e.log.entries[0]["payload"]["witness"] = "forged"
        self.assertFalse(e.log.verify_chain())
        self.assertFalse(e.verify_legality())

    def test_forged_legality_caught_despite_honest_hashes(self):
        e = RebisEnv()
        e.log.append("route", {"word": "0x0", "seat": "AUDITVS"})  # no INVOKE first
        self.assertTrue(e.log.verify_chain())       # hashes honest...
        self.assertFalse(e.verify_legality())       # ...legality is not


class LayersTests(unittest.TestCase):
    def test_seven_counted_layers(self):
        self.assertEqual(len(LAYERS), 7)
        self.assertEqual([l[0] for l in LAYERS], list(range(7)))
        d = diagram()
        for _, name, *_ in LAYERS:
            self.assertIn(name, d)
        self.assertIn("SM-S166V", LAYERS[0][3] + LAYERS[6][5])


if __name__ == "__main__":
    unittest.main(verbosity=2)
# 93 — Live, Love, and let Love, Live.
