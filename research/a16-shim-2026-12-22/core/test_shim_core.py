#!/usr/bin/env python3
"""93 — Tests for the A16 Knox/TEE shim verifier core. XXII Dec 2026 e.v.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR).
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2. Scientific Illuminism.

MECHANISM: unittest battery over shim_core — policy table, measurement
chain, 49-slot registry under the 93 countersign, HMAC stand-in quote,
mouth-block never-tier refusal. Every gate is tested for its coordinates
(reasoning/proof/lift present), not merely for raising.
DOCTRINE: a refusal that cannot show its proof is a claim; these tests
hold the core to the standing order of 2026-12-14.
"""
import hashlib
import tempfile
import unittest
from pathlib import Path

import shim_core as S
from shim_core import GateRefusal

TOKEN = b"93-countersign-test-token"  # test fixture only; no real seat
KEY = b"standin-quote-test-key"
DIGEST = hashlib.sha256(b"attestation-fixture").hexdigest()


def assert_gate(case, fn, *args, **kwargs):
    """The refusal must carry reasoning, proof, and lift — all non-empty."""
    with case.assertRaises(GateRefusal) as ctx:
        fn(*args, **kwargs)
    refusal = ctx.exception
    for field_name in ("op", "reasoning", "proof", "lift"):
        case.assertTrue(getattr(refusal, field_name),
                        f"gate field {field_name} empty")
    case.assertEqual(refusal.as_dict()["verdict"], "REFUSED")
    return refusal


class TestWeighings(unittest.TestCase):
    def test_seats(self):
        self.assertEqual(S.WEIGHINGS["SHIM"], 49)
        self.assertEqual(S.WEIGHINGS["VAULT"], 76)
        self.assertEqual(S.WEIGHINGS["ENCLAVE"], S.WEIGHINGS["HOST"])
        self.assertEqual(S.REGISTRY_SLOTS, S.WEIGHINGS["SHIM"])
        self.assertEqual(S.COUNTERSIGN_NUMBER, 93)


class TestPolicyTable(unittest.TestCase):
    def test_census(self):
        census = S.policy_census()
        self.assertEqual(census["ops"], census["allowed"] + census["refused"])
        self.assertEqual(census["allowed"], 6)
        self.assertEqual(census["refused"], 6)

    def test_allowed_ops(self):
        for op in ("attest", "measure", "register_node", "audit_manifest",
                   "quote_standin", "verify_quote"):
            self.assertEqual(S.request_op(op)["verdict"], "ALLOWED")

    def test_boundary_ops_refuse_with_coordinates(self):
        for op in ("extract_root_key", "bypass_boot_chain", "trip_knox_fuse",
                   "export_private_key", "sideload_ta",
                   "disable_security_stack"):
            refusal = assert_gate(self, S.request_op, op)
            self.assertEqual(refusal.op, op)
            self.assertIn("boundary IS the design", refusal.lift)

    def test_unknown_op_fail_closed(self):
        assert_gate(self, S.request_op, "root_the_phone")
        assert_gate(self, S.request_op, "")


class TestMeasurementChain(unittest.TestCase):
    def _chain(self):
        chain = S.MeasurementChain()
        for label in ("boot", "tee", "keystore"):
            chain.extend(label, hashlib.sha256(label.encode()).hexdigest())
        return chain

    def test_genesis_and_extend(self):
        chain = S.MeasurementChain()
        self.assertEqual(chain.head, S.GENESIS_HEAD)
        self.assertTrue(chain.verify())  # empty chain verifies at genesis
        head = chain.extend("boot", DIGEST)
        self.assertNotEqual(head, S.GENESIS_HEAD)
        self.assertTrue(chain.verify())

    def test_deterministic(self):
        self.assertEqual(self._chain().head, self._chain().head)

    def test_order_committed(self):
        a, b = S.MeasurementChain(), S.MeasurementChain()
        d1, d2 = "a" * 64, "b" * 64
        a.extend("one", d1); a.extend("two", d2)
        b.extend("two", d2); b.extend("one", d1)
        self.assertNotEqual(a.head, b.head)

    def test_label_boundary_cannot_smuggle(self):
        # Length-prefixed fields: ("a|b", d) and ("a", ...) cannot collide
        # through separator games the way a naive join could.
        a, b = S.MeasurementChain(), S.MeasurementChain()
        a.extend("x|y", "a" * 64)
        b.extend("x", "a" * 64)
        self.assertNotEqual(a.head, b.head)

    def test_tamper_detected(self):
        chain = self._chain()
        chain.entries[1]["digest"] = "f" * 64
        self.assertFalse(chain.verify())

    def test_reorder_detected(self):
        chain = self._chain()
        chain.entries[0], chain.entries[1] = chain.entries[1], chain.entries[0]
        self.assertFalse(chain.verify())

    def test_truncation_detected(self):
        chain = self._chain()
        chain.entries.pop()
        self.assertFalse(chain.verify())

    def test_bad_digest_and_label_refuse(self):
        chain = S.MeasurementChain()
        assert_gate(self, chain.extend, "boot", "xyz")
        assert_gate(self, chain.extend, "boot", "A" * 64)  # uppercase
        assert_gate(self, chain.extend, "  ", DIGEST)
        self.assertEqual(chain.entries, [])  # refusals mutate nothing

    def test_export_import_round_trip(self):
        chain = self._chain()
        loaded = S.MeasurementChain.import_(chain.export())
        self.assertEqual(loaded.head, chain.head)
        self.assertTrue(loaded.verify())

    def test_import_tampered_refuses(self):
        data = self._chain().export()
        data["entries"][0]["label"] = "forged"
        assert_gate(self, S.MeasurementChain.import_, data)
        assert_gate(self, S.MeasurementChain.import_, {"nope": 1})


class TestRegistry(unittest.TestCase):
    def test_register_and_census(self):
        reg = S.Registry.enroll(TOKEN)
        record = reg.register(0, "node-alpha", DIGEST, TOKEN)
        self.assertEqual(record["disposition"], "seated")
        self.assertIn("NOT-SEATED", record["pq_seat"])
        census = reg.census()
        self.assertEqual((census["slots"], census["occupied"],
                          census["free"]), (49, 1, 48))
        self.assertTrue(census["countersign_enrolled"])

    def test_last_slot_seats(self):
        reg = S.Registry.enroll(TOKEN)
        reg.register(48, "node-omega", DIGEST, TOKEN)
        self.assertEqual(reg.lookup(48)["node_id"], "node-omega")
        self.assertIsNone(reg.lookup(47))

    def test_no_countersign_no_seat(self):
        reg = S.Registry.enroll(TOKEN)
        assert_gate(self, reg.register, 0, "n", DIGEST, None)
        assert_gate(self, reg.register, 0, "n", DIGEST, b"")
        assert_gate(self, reg.register, 0, "n", DIGEST, b"wrong-token")
        self.assertEqual(reg.census()["occupied"], 0)

    def test_unenrolled_registry_fail_closed(self):
        reg = S.Registry()  # no countersign enrolled: nothing can seat
        assert_gate(self, reg.register, 0, "n", DIGEST, TOKEN)
        self.assertFalse(reg.census()["countersign_enrolled"])
        assert_gate(self, S.Registry.enroll, b"")

    def test_slot_bounds(self):
        reg = S.Registry.enroll(TOKEN)
        for bad in (-1, 49, 100, "0", True):
            assert_gate(self, reg.register, bad, "n", DIGEST, TOKEN)

    def test_occupied_slot_refuses_and_retire_marks(self):
        reg = S.Registry.enroll(TOKEN)
        reg.register(7, "first", DIGEST, TOKEN)
        assert_gate(self, reg.register, 7, "second", DIGEST, TOKEN)
        retired = reg.retire(7, TOKEN)
        self.assertEqual(retired["disposition"], "retired-marked")
        # Marked, never vanished: slot stays spent, record stands.
        assert_gate(self, reg.register, 7, "third", DIGEST, TOKEN)
        self.assertEqual(reg.lookup(7)["node_id"], "first")
        census = reg.census()
        self.assertEqual((census["seated"], census["retired_marked"]), (0, 1))

    def test_retire_needs_countersign_and_occupant(self):
        reg = S.Registry.enroll(TOKEN)
        reg.register(3, "n", DIGEST, TOKEN)
        assert_gate(self, reg.retire, 3, b"wrong")
        assert_gate(self, reg.retire, 4, TOKEN)
        self.assertEqual(reg.lookup(3)["disposition"], "seated")

    def test_bad_node_and_digest_refuse(self):
        reg = S.Registry.enroll(TOKEN)
        assert_gate(self, reg.register, 0, " ", DIGEST, TOKEN)
        assert_gate(self, reg.register, 0, "n", "short", TOKEN)


class TestQuote(unittest.TestCase):
    def _quote(self):
        chain = S.MeasurementChain()
        chain.extend("boot", DIGEST)
        return S.sign_quote(KEY, chain.head, "nonce-1")

    def test_labels_are_standin(self):
        quote = self._quote()
        self.assertEqual(quote["kind"], "SOFTWARE-STANDIN-HMAC-SHA256")
        self.assertIs(quote["hardware_claim"], False)
        self.assertIs(quote["pq_claim"], False)
        self.assertIn("NOT-SEATED", quote["pq_seat"])

    def test_verify_round_trip(self):
        self.assertTrue(S.verify_quote(KEY, self._quote()))

    def test_wrong_key_nonce_head_mac_fail(self):
        quote = self._quote()
        self.assertFalse(S.verify_quote(b"other-key", quote))
        for field_name, forged in (("nonce", "nonce-2"),
                                   ("chain_head", "b" * 64),
                                   ("mac", "0" * 64)):
            tampered = dict(quote, **{field_name: forged})
            self.assertFalse(S.verify_quote(KEY, tampered), field_name)

    def test_mislabelled_quote_refuses_even_with_true_mac(self):
        quote = self._quote()
        for forged in (dict(quote, hardware_claim=True),
                       dict(quote, pq_claim=True),
                       dict(quote, kind="HARDWARE-TEE-QUOTE")):
            assert_gate(self, S.verify_quote, KEY, forged)

    def test_sign_refusals(self):
        assert_gate(self, S.sign_quote, b"", DIGEST, "n")
        assert_gate(self, S.sign_quote, KEY, "not-a-head", "n")
        assert_gate(self, S.sign_quote, KEY, DIGEST, "")
        assert_gate(self, S.verify_quote, KEY, "not-a-dict")


ROWS = [
    {"package": "com.example.mouth", "tier": "block", "action": "disable"},
    {"package": "com.example.data", "tier": "review", "action": "review"},
    {"package": "android.hardware.keystore", "tier": "never",
     "action": "never"},
]


class TestMouthBlock(unittest.TestCase):
    def test_audit_holds(self):
        audit = S.audit_mouth_block(ROWS)
        self.assertEqual(audit["verdict"], "HOLDS")
        self.assertEqual(audit["rows"], 3)
        self.assertEqual(audit["tiers"],
                         {"block": 1, "review": 1, "never": 1})
        self.assertEqual(audit["never_violations"], [])

    def test_audit_parts_on_violation_and_empty(self):
        bad = [dict(ROWS[2], action="disable")]
        audit = S.audit_mouth_block(bad)
        self.assertEqual(audit["verdict"], "PARTS")
        self.assertEqual(len(audit["never_violations"]), 1)
        self.assertEqual(S.audit_mouth_block([])["verdict"], "PARTS")

    def test_never_tier_plan_refuses_whole(self):
        refusal = assert_gate(
            self, S.validate_block_plan, ROWS,
            ["com.example.mouth", "android.hardware.keystore"])
        self.assertIn("NEVER tier", refusal.reasoning)
        self.assertIn("boundary is the design", refusal.lift)

    def test_unknown_and_review_refuse(self):
        assert_gate(self, S.validate_block_plan, ROWS, ["com.unknown"])
        assert_gate(self, S.validate_block_plan, ROWS, ["com.example.data"])
        plan = S.validate_block_plan(ROWS, ["com.example.data"],
                                     include_review=True)
        self.assertEqual(plan["verdict"], "ALLOWED")

    def test_block_plan_allowed_and_empty_refuses(self):
        plan = S.validate_block_plan(ROWS, ["com.example.mouth"])
        self.assertEqual(plan["verdict"], "ALLOWED")
        self.assertIn("nothing disabled", plan["note"])
        assert_gate(self, S.validate_block_plan, ROWS, [])

    def test_parse_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "packages.tsv"
            path.write_text(
                "# comment\n\n"
                "com.example.mouth\tblock\tdisable\n"
                "android.hardware.keystore\tnever\tnever\n"
                "malformed-row\n")
            rows = S.parse_mouth_block(path)
        self.assertEqual(len(rows), 2)
        self.assertEqual(S.audit_mouth_block(rows)["verdict"], "HOLDS")


if __name__ == "__main__":
    unittest.main(verbosity=2)

# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
