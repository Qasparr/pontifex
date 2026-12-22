#!/usr/bin/env python3
"""93 — Tests for the A16 unlocked-variant shim package. XXII Dec 2026 e.v.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR).
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2. Scientific Illuminism.

MECHANISM: unittest battery over variants.json, package_bundles, and
validate_bundles, building into temp dirs so the seated bundles/ tree is
never the fixture. Gates are tested for their coordinates
(reasoning/proof/lift), tampering is tested by tampering, and the
founder's SM-S166V is tested refused three ways: by deny-list, by a
tampered manifest that tries to seat it eligible, and by a forged
bundle directory the validator must part on.
DOCTRINE: a refusal that cannot show its proof is a claim (order
2026-12-14); these tests hold the package to it.
"""
import hashlib
import json
import shutil
import tempfile
import unittest
from pathlib import Path

import package_bundles as P
import validate_bundles as V

HERE = Path(__file__).resolve().parent
MANIFEST = P.load_manifest()
ELIGIBLE = [r["model"] for r in MANIFEST["variants"]
            if r["eligibility"] == "ELIGIBLE-CONDITIONAL"]


def assert_gate(case, fn, *args, **kwargs):
    with case.assertRaises(P.GateRefusal) as ctx:
        fn(*args, **kwargs)
    gate = ctx.exception
    case.assertTrue(gate.reasoning and gate.proof and gate.lift,
                    f"gate missing coordinates: {gate}")
    return gate


class ManifestSeats(unittest.TestCase):
    def test_ten_models_seated(self):
        self.assertEqual(len(MANIFEST["variants"]), 10)

    def test_eligible_are_international_three(self):
        self.assertEqual(sorted(ELIGIBLE),
                         ["SM-A166B", "SM-A166E", "SM-A166M"])

    def test_founder_unit_refused_in_manifest(self):
        row = P.variant_row(MANIFEST, "SM-S166V")
        self.assertEqual(row["eligibility"], "REFUSED")
        self.assertIn("Knox fuse unspent", row["unlock_road"])

    def test_us_canada_refused_china_korea_not_seated(self):
        for m in ("SM-A166U", "SM-A166U1", "SM-A166W"):
            self.assertEqual(P.variant_row(MANIFEST, m)["eligibility"],
                             "REFUSED", m)
        for m in ("SM-A1660", "SM-A166L"):
            self.assertEqual(P.variant_row(MANIFEST, m)["eligibility"],
                             "NOT-SEATED", m)

    def test_every_row_carries_road_format_warnings(self):
        for row in MANIFEST["variants"]:
            for field in V.ROW_FIELDS:
                self.assertTrue(row.get(field), f"{row['model']}:{field}")
            for w in row["warnings"]:
                self.assertIn(w, MANIFEST["common_warnings"])

    def test_warnings_cover_knox_avb_warranty(self):
        for key in ("knox", "avb", "warranty"):
            self.assertIn(key, MANIFEST["common_warnings"])
        self.assertIn("0x1", MANIFEST["common_warnings"]["knox"])
        self.assertIn("disable-verity", MANIFEST["common_warnings"]["avb"])

    def test_one_ui_8_warning_seated_as_reported(self):
        self.assertIn("One UI 8", MANIFEST["one_ui_8_warning"])
        self.assertIn("REPORTED", MANIFEST["one_ui_8_warning"])


class RefusalByConstruction(unittest.TestCase):
    def test_deny_list_refuses_with_coordinates(self):
        for model in P.DENY_LIST:
            assert_gate(self, P.check_eligible, MANIFEST, model)

    def test_tampered_manifest_cannot_seat_founder_unit(self):
        forged = json.loads(json.dumps(MANIFEST))
        for row in forged["variants"]:
            if row["model"] == "SM-S166V":
                row["eligibility"] = "ELIGIBLE-CONDITIONAL"
        gate = assert_gate(self, P.check_eligible, forged, "SM-S166V")
        self.assertIn("founder", gate.reasoning)

    def test_not_seated_and_unknown_refuse(self):
        assert_gate(self, P.check_eligible, MANIFEST, "SM-A1660")
        assert_gate(self, P.check_eligible, MANIFEST, "SM-A166L")
        assert_gate(self, P.check_eligible, MANIFEST, "SM-XXXXX")

    def test_build_bundle_refuses_before_touching_disk(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "bundles"
            assert_gate(self, P.build_bundle, MANIFEST, "SM-S166V",
                        P.DEFAULT_EFI, out)
            self.assertFalse(out.exists())

    def test_missing_efi_refuses(self):
        with tempfile.TemporaryDirectory() as tmp:
            assert_gate(self, P.build_bundle, MANIFEST, "SM-A166B",
                        Path(tmp) / "nope.EFI", Path(tmp) / "bundles")


class BundleBuildAndValidate(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.out = Path(self.tmp.name) / "bundles"
        self.result = P.build_all(P.DEFAULT_MANIFEST, P.DEFAULT_EFI, self.out)

    def tearDown(self):
        self.tmp.cleanup()

    def test_census_three_built_seven_refused(self):
        self.assertEqual(self.result["census"], {"built": 3, "refused": 7})
        refused = {r["model"] for r in self.result["refused"]}
        self.assertIn("SM-S166V", refused)

    def test_no_refused_bundle_dir_exists(self):
        for model in P.DENY_LIST:
            self.assertFalse((self.out / model).exists(), model)

    def test_validator_holds_on_fresh_build(self):
        verdict = V.validate(P.DEFAULT_MANIFEST, P.DEFAULT_EFI, self.out)
        self.assertEqual(verdict["verdict"], "HOLDS", verdict["failed"])
        self.assertGreater(verdict["checks"], 100)

    def test_bundle_efi_byte_identical_to_chamber(self):
        source = P.DEFAULT_EFI.read_bytes()
        for model in ELIGIBLE:
            self.assertEqual((self.out / model / "BOOTAA64.EFI").read_bytes(),
                             source, model)

    def test_sha256sums_rederive(self):
        for model in ELIGIBLE:
            bundle = self.out / model
            for line in (bundle / "SHA256SUMS").read_text().splitlines():
                digest, _, name = line.partition("  ")
                actual = hashlib.sha256(
                    (bundle / name.strip()).read_bytes()).hexdigest()
                self.assertEqual(actual, digest.strip(), f"{model}:{name}")

    def test_readme_carries_road_caveats_rollback(self):
        for model in ELIGIBLE:
            readme = (self.out / model / f"README-{model}.md").read_text()
            for seat in ("OEM unlocking", "Download mode", "Odin",
                         "fastboot", "vbmeta", "Rollback", "KNOX",
                         "factory-resets", "no flashable"):
                self.assertIn(seat, readme, f"{model}:{seat}")

    def test_policy_never_tier_and_boundary_ops(self):
        for model in ELIGIBLE:
            policy = json.loads(
                (self.out / model / "policy.json").read_text())
            never = {r["label"] for r in policy["policy_rows"]
                     if r["tier"] == "never"}
            self.assertTrue(V.POLICY_NEVER_LABELS <= never, model)
            self.assertIn("unlock_bootloader",
                          policy["boundary_ops_refused_by_shim"])

    def test_tampered_efi_parts_validator(self):
        target = self.out / "SM-A166B" / "BOOTAA64.EFI"
        data = bytearray(target.read_bytes())
        data[100] ^= 0xFF
        target.write_bytes(bytes(data))
        verdict = V.validate(P.DEFAULT_MANIFEST, P.DEFAULT_EFI, self.out)
        self.assertEqual(verdict["verdict"], "PARTS")

    def test_forged_founder_bundle_parts_validator(self):
        forged = self.out / "SM-S166V"
        shutil.copytree(self.out / "SM-A166B", forged)
        verdict = V.validate(P.DEFAULT_MANIFEST, P.DEFAULT_EFI, self.out)
        self.assertEqual(verdict["verdict"], "PARTS")
        failed = {c["check"] for c in verdict["failed"]}
        self.assertIn("bundles:refused-absent:SM-S166V", failed)

    def test_missing_file_parts_validator(self):
        (self.out / "SM-A166M" / "policy.json").unlink()
        verdict = V.validate(P.DEFAULT_MANIFEST, P.DEFAULT_EFI, self.out)
        self.assertEqual(verdict["verdict"], "PARTS")

    def test_rebuild_is_whole_not_merged(self):
        stray = self.out / "SM-A166B" / "STRAY.txt"
        stray.write_text("stray")
        P.build_bundle(MANIFEST, "SM-A166B", P.DEFAULT_EFI, self.out)
        self.assertFalse(stray.exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)

# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
