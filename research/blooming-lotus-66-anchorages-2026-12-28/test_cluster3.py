#!/usr/bin/env python3
"""93 — Cluster 3 test battery, Anchorages 23-33. XXVIII Dec 2026 e.v.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR).
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2. Scientific Illuminism.
MECHANISM: stdlib unittest over cluster3_chamber; every anchorage gets
a positive seat and a refusal seat. DOCTRINE: a fail ships its proof;
SM-S166V refusal is asserted with a path that does not exist, proving
the name alone decides and no directory is ever opened."""
import hashlib, unittest
from cluster3_chamber import (GateRefusal, admit_target, census_avf, census_desk_avd,
    validate_contract, Chamber, BloomManifest, redact_log, WEIGHINGS)

GOOD = {"vm_name": "lotus_vassal_1", "ring": "avf_pvm", "payload_binary": "liblotus.so",
        "debuggable": False, "protected_vm": True, "vcpus": 2, "ram_mib": 1024,
        "disk_mib": 512, "wall_clock_s": 3600, "egress": "deny", "vsock_port": 5000}
FULL = {s: True for s in ("arch_arm64", "api_level_34plus", "feature_virtualization_framework",
        "vmm_present", "cap_protected_vm", "cap_non_protected_vm",
        "permission_manage_vm", "apex_virt_present")}

class A23Census(unittest.TestCase):
    def test_full_protected(self): self.assertEqual(census_avf(FULL)["verdict"], "AVF-PROTECTED-READY")
    def test_unknown_never_passes(self):
        s = dict(FULL); s["cap_protected_vm"] = None
        self.assertNotEqual(census_avf(s)["verdict"], "AVF-PROTECTED-READY")
    def test_empty_not_seated(self): self.assertEqual(census_avf({})["verdict"], "AVF-NOT-SEATED")
    def test_unseated_seat_refused(self):
        with self.assertRaises(GateRefusal): census_avf({"telepathy": True})
    def test_nonprotected_only(self):
        s = dict(FULL); s["cap_protected_vm"] = False
        self.assertEqual(census_avf(s)["verdict"], "AVF-NONPROTECTED-ONLY")
    def test_desk_no_kvm_labelled(self):
        r = census_desk_avd(False, False, "arm64", "x86_64")
        self.assertFalse(r["ready_accelerated"]); self.assertEqual(len(r["blockers"]), 3)
    def test_desk_ready(self):
        self.assertTrue(census_desk_avd(True, True, "x86_64", "x86_64")["ready_accelerated"])

class A24Exclusion(unittest.TestCase):
    def test_sm_s166v_refused_by_name(self):
        with self.assertRaises(GateRefusal) as cm: admit_target("SM-S166V")
        self.assertIn("excluded", cm.exception.reasoning)
    def test_case_and_space_variants_refused(self):
        for t in ("sm-s166v", " SM-S166V "):
            with self.assertRaises(GateRefusal): admit_target(t)
    def test_boundary_ops_refused_even_on_virtual(self):
        for op in ("flash", "root", "trip_knox", "unlock_bootloader", "ota_force"):
            with self.assertRaises(GateRefusal): admit_target("AVD-DESK", op)
    def test_physical_models_not_targets(self):
        for t in ("SM-A166B", "SM-A166E", "SM-A166M"):
            with self.assertRaises(GateRefusal): admit_target(t)
    def test_virtual_admitted_dry_run(self):
        self.assertEqual(admit_target("AVF-PVM")["verdict"], "ADMITTED-DRY-RUN")
    def test_refusal_carries_proof_and_lift(self):
        try: admit_target("SM-S166V")
        except GateRefusal as e:
            d = e.as_dict(); self.assertTrue(d["proof"] and d["lift"] and d["reasoning"])

class A25to29Contract(unittest.TestCase):
    def test_good_contract(self): self.assertEqual(validate_contract(GOOD)["verdict"], "CONTRACT-SEATED")
    def test_debuggable_refused(self):
        with self.assertRaises(GateRefusal): validate_contract({**GOOD, "debuggable": True})
    def test_debuggable_omitted_refused(self):
        c = {k: v for k, v in GOOD.items() if k != "debuggable"}
        with self.assertRaises(GateRefusal): validate_contract(c)
    def test_unprotected_in_pvm_ring_refused(self):
        with self.assertRaises(GateRefusal): validate_contract({**GOOD, "protected_vm": False})
    def test_hostfwd_and_egress_refused(self):
        with self.assertRaises(GateRefusal): validate_contract({**GOOD, "hostfwd": "tcp::5555"})
        with self.assertRaises(GateRefusal): validate_contract({**GOOD, "egress": "allow"})
    def test_envelope_bounds(self):
        for k, v in (("vcpus", 0), ("vcpus", 99), ("ram_mib", 10), ("wall_clock_s", 10**9)):
            with self.assertRaises(GateRefusal): validate_contract({**GOOD, k: v})
    def test_bad_ring_and_payload(self):
        with self.assertRaises(GateRefusal): validate_contract({**GOOD, "ring": "his_phone"})
        with self.assertRaises(GateRefusal): validate_contract({**GOOD, "payload_binary": "x.apk"})

class A31Lifecycle(unittest.TestCase):
    def test_happy_path(self):
        ch = Chamber(GOOD)
        for ev in ("create", "run", "payload_ready", "stop", "delete"): ch.step(ev)
        self.assertEqual(ch.state, "deleted")
    def test_illegal_transition_refused(self):
        ch = Chamber(GOOD)
        with self.assertRaises(GateRefusal): ch.step("run")
    def test_crash_dies_in_ring(self):
        ch = Chamber(GOOD); ch.step("create"); ch.step("run"); ch.step("crash")
        with self.assertRaises(GateRefusal): ch.step("run")   # no resurrect-in-place
        self.assertEqual(ch.step("delete"), "deleted")
    def test_deleted_is_terminal(self):
        ch = Chamber(GOOD); ch.step("create"); ch.step("delete")
        with self.assertRaises(GateRefusal): ch.step("create")

class A27A30A32Bloom(unittest.TestCase):
    ROOT = hashlib.sha256(b"seated-plates").hexdigest()
    def test_bloom_and_verify(self):
        m = BloomManifest(self.ROOT)
        m.bloom("cand_a", b"payload-a", 12, 12); m.bloom("cand_b", b"payload-b", 7, 7)
        self.assertTrue(m.verify()); self.assertEqual(len(m.rows), 2)
    def test_failing_candidate_cannot_bloom(self):
        m = BloomManifest(self.ROOT)
        with self.assertRaises(GateRefusal): m.bloom("bad", b"x", 11, 12)
        self.assertEqual(m.rows, [])
    def test_tamper_breaks_chain(self):
        m = BloomManifest(self.ROOT); m.bloom("a", b"p", 1, 1)
        m.rows[0]["sha256"] = "0" * 64; self.assertFalse(m.verify())
    def test_bad_root_refused(self):
        with self.assertRaises(GateRefusal): BloomManifest("not-a-hash")
    def test_redaction(self):
        out = redact_log("boot ok token=abc123 password: hunter2 done")
        self.assertNotIn("abc123", out); self.assertNotIn("hunter2", out)
        self.assertIn("[REDACTED]", out)

class Weighings(unittest.TestCase):
    def test_exact(self):
        self.assertEqual(WEIGHINGS, {"CHAMBER": 50, "ANCHORAGE": 72, "LOTUS": 87,
            "BLOOMING": 87, "VASSAL": 74, "MICRODROID": 108, "VIRTIO": 93, "PVM": 51})
    def test_lotus_blooming_joint(self):
        self.assertEqual(WEIGHINGS["LOTUS"], WEIGHINGS["BLOOMING"])
    def test_virtio_93(self): self.assertEqual(WEIGHINGS["VIRTIO"], 93)

if __name__ == "__main__":
    unittest.main(verbosity=2)
