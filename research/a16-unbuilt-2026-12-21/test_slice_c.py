#!/usr/bin/env python3
# 93 -- Slice C test battery. Authorship: Johnathan 'Qasparr' Monroe,
# -ARR, All Rights Reserved, Without Prejudice. EE-ARR-FR 1.2.
# MECHANISM: every validator exercised both ways -- seated road
# passes, gated road refuses with reasoning/proof/lift.
# DOCTRINE: unknown is not pass; a refusal without proof is a CLAIM.
import unittest

from instruments import (
    CANTS, DIALPAD, DRIVERS, HAL_SURFACE, REFERENCE_TREES, ROADMAP,
    TEE_LAYERS, GateRefusal, audit, claim_driver_issues_to_hardware,
    classify_dialpad, dial_instruction, driver_census, fetch_blob_payload,
    ordinal, roadmap_advance_claim, tee_access_claim, validate_cants,
)


class TestReference(unittest.TestCase):
    def test_five_trees_four_pinned(self):
        self.assertEqual(len(REFERENCE_TREES), 5)
        self.assertEqual(sum(1 for t in REFERENCE_TREES
                             if t[4] == "PINNED-REFERENCE"), 4)

    def test_blob_payload_refuses_with_lift(self):
        with self.assertRaises(GateRefusal) as cm:
            fetch_blob_payload("vendor/lib64/libfoo.so")
        self.assertTrue(cm.exception.proof and cm.exception.lift)


class TestDrivers(unittest.TestCase):
    def test_census_counts(self):
        c = driver_census()
        self.assertEqual(sum(c.values()), len(DRIVERS))
        self.assertEqual(c["UNBUILT"], 2)        # FocalTech + kernel build
        self.assertEqual(c["NOT-STARTED"], 1)    # a16x tree

    def test_focaltech_is_the_a16_unbuilt_flagship(self):
        d = next(d for d in DRIVERS if d.name == "hdev_touch_focaltech")
        self.assertEqual(d.state, "UNBUILT")
        self.assertIn("3-0038", d.part)

    def test_no_driver_claims_hardware_issuance(self):
        for d in DRIVERS:
            with self.assertRaises(GateRefusal):
                claim_driver_issues_to_hardware(d.name)

    def test_unknown_driver_refuses(self):
        with self.assertRaises(GateRefusal):
            claim_driver_issues_to_hardware("hdev_invented")

    def test_every_unbuilt_seat_names_its_empty_seat(self):
        for d in DRIVERS:
            if d.state in ("UNBUILT", "NOT-STARTED", "CHARTERED"):
                self.assertTrue(d.empty_seat, d.name)

    def test_hal_surface_seated(self):
        self.assertIn("android.hardware.security.keymint", HAL_SURFACE)
        self.assertIn("android.hardware.gatekeeper", HAL_SURFACE)
        self.assertGreaterEqual(len(HAL_SURFACE), 20)


class TestRoadmap(unittest.TestCase):
    def test_six_stages_drivers_first_silicon_last(self):
        self.assertEqual(len(ROADMAP), 6)
        self.assertIn("drivers", ROADMAP[0][1].lower())
        self.assertIn("silicon", ROADMAP[-1][1].lower())

    def test_no_stage_claims_complete(self):
        for stage, *_ in ROADMAP:
            with self.assertRaises(GateRefusal) as cm:
                roadmap_advance_claim(stage)
            self.assertTrue(cm.exception.lift)


class TestDialpad(unittest.TestCase):
    def test_classify_known(self):
        self.assertEqual(classify_dialpad("*#06#").risk, "READ-ONLY")
        self.assertEqual(classify_dialpad("*2767*3855#").risk,
                         "DESTRUCTIVE-NEVER")

    def test_unknown_code_not_seated_not_safe(self):
        c = classify_dialpad("*#9999#")
        self.assertEqual(c.risk, "UNVERIFIED")
        self.assertIn("NOT-SEATED", c.published_purpose)

    def test_bad_syntax_refuses(self):
        with self.assertRaises(GateRefusal):
            classify_dialpad("call mum")

    def test_desk_never_instructs_dialling(self):
        for c in DIALPAD:
            with self.assertRaises(GateRefusal) as cm:
                dial_instruction(c.code)
            self.assertTrue(cm.exception.proof and cm.exception.lift)

    def test_destructive_refusal_is_unconditional(self):
        with self.assertRaises(GateRefusal) as cm:
            dial_instruction("*2767*3855#")
        self.assertIn("destructive", cm.exception.gate)


class TestTee(unittest.TestCase):
    def test_nine_layers_bottom_to_top(self):
        self.assertEqual([t.layer for t in TEE_LAYERS], list(range(9)))

    def test_keystore_api_is_the_one_honest_road(self):
        tee_access_claim(5, "api")  # seated, no raise

    def test_house_design_tier_only(self):
        tee_access_claim(8, "design")
        with self.assertRaises(GateRefusal):
            tee_access_claim(8, "real")

    def test_deep_layers_refuse(self):
        for layer in (0, 1, 2, 3, 4, 6, 7):
            with self.assertRaises(GateRefusal) as cm:
                tee_access_claim(layer, "api")
            self.assertTrue(cm.exception.proof and cm.exception.lift)

    def test_strongbox_not_seated_not_absent(self):
        sb = next(t for t in TEE_LAYERS if "StrongBox" in t.name)
        self.assertEqual(sb.house_access, "NOT-SEATED")


class TestCantsAndAudit(unittest.TestCase):
    def test_every_cant_carries_proof_and_lift(self):
        self.assertEqual(validate_cants(), [])
        self.assertGreaterEqual(len(CANTS), 8)

    def test_weighings_exact(self):
        # DERIVED ordinal bank; reasoning: native bank for English.
        self.assertEqual(ordinal("DRIVER"), 76)    # = VAULT 76, 76 Bank
        self.assertEqual(ordinal("FIRMWARE"), 93)  # the Will's number
        self.assertEqual(ordinal("TEEGRIS"), 83)
        self.assertEqual(ordinal("KEYMINT"), 97)   # = BENEFICIARY/CONTROL 97
        self.assertEqual(ordinal("DIALPAD"), 47)   # 47 Trinity seat

    def test_audit_recomputes_and_hashes(self):
        a = audit()
        self.assertEqual(a["drivers_total"], len(DRIVERS))
        self.assertEqual(a["cants_missing_proof_or_lift"], [])
        self.assertEqual(len(a["sha256"]), 64)
        self.assertEqual(audit()["sha256"], a["sha256"])  # deterministic


if __name__ == "__main__":
    unittest.main(verbosity=2)

# 93 -- Live, Love, and let Love, Live.
