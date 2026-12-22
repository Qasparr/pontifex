#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  TEST_FLASHTOOL_TRANSPORTS.PY — CHECK TESTS FOR SLICE B TRANSPORTS
#
#  "Method of Science, Aim of Religion."
#  XXII day of December, Dies Martis, Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism Doctrine: Enterprise • Educational •
#  Research & Development. Flagpole of Claim and Coinage:
#  Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without
#  Prejudice. Right of claim hereby reserved and coined under the
#  authority of the Living Man.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  SPDX: LicenseRef-EE-ARR-FR-1.2
#
#  MECHANISM: every claim in flashtool_transports.py is recomputed
#  here from bytes — synthetic bundles built in tmp seats, the real
#  SM-A166B bundle replayed when present on disk (skip, never fake,
#  when absent). Gates are tested at their coordinate: each refusal
#  must carry reasoning + proof + lift (standing order 2026-12-14).
#  Hardware roads are proven to REFUSE; only the sandbox executes,
#  and its flash is proven by readback hash, then tampered to prove
#  the witness catches mutation.
#
#  FOUR-ELEMENT CONTENT TEST:
#    Inputs:     synthetic bundle dirs; real bundle seat if present;
#                captured lsusb/system_profiler text fixtures.
#    Processes:  unittest over transports, parsers, chain, gates.
#    Outputs:    pass/fail per seat; counts reported to the parent.
#    Tolerances: exact hashes; refusal gates matched by name.
#
#  WELLS: [Measurement] hashes/PE fields recomputed, not quoted.
#  [Law] EE-ARR-FR 1.2 above. FULL INQUIRY: Who — founder order
#  2026-12-22, Slice B. What — transport check tests. Where —
#  transports/tests/. When — XXII Dec Anno V:xii. Why — push gate:
#  "push when passes all flashtool checks". How — stdlib unittest.
# ═══════════════════════════════════════════════════════════════════
"""Check tests: Flashtool transports (Slice B)."""

import hashlib
import json
import struct
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import flashtool_transports as ft  # noqa: E402

REAL_BUNDLE = Path.home() / ("workspace/pontifex/research/"
                             "a16-shim-unlocked-2026-12-22/bundles/SM-A166B")


def make_efi(machine=0xAA64):
    """Minimal PE/COFF bytes: MZ, e_lfanew=0x78, PE sig, machine."""
    data = bytearray(512)
    data[0:2] = b"MZ"
    struct.pack_into("<I", data, 0x3C, 0x78)
    data[0x78:0x7C] = b"PE\x00\x00"
    struct.pack_into("<H", data, 0x7C, machine)
    return bytes(data)


def make_bundle(root: Path, model="SM-A166B", machine=0xAA64) -> Path:
    b = root / model
    b.mkdir(parents=True)
    (b / "BOOTAA64.EFI").write_bytes(make_efi(machine))
    (b / "policy.json").write_text(json.dumps(
        {"model": model, "efi_file": "BOOTAA64.EFI",
         "efi_seat": "Samsung exposes no UEFI shell and no fastboot"}))
    (b / f"README-{model}.md").write_text(f"# {model}\n")
    lines = []
    for name in sorted(p.name for p in b.iterdir()):
        lines.append(f"{hashlib.sha256((b / name).read_bytes()).hexdigest()}  {name}")
    (b / "SHA256SUMS").write_text("\n".join(lines) + "\n")
    return b


class BundleSeat(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_load_verified_bundle(self):
        b = ft.load_bundle(make_bundle(self.root))
        self.assertEqual(b.model, "SM-A166B")
        self.assertEqual(len(b.files), 3)

    def test_hash_mismatch_refuses_with_lift(self):
        d = make_bundle(self.root)
        (d / "BOOTAA64.EFI").write_bytes(make_efi() + b"x")
        with self.assertRaises(ft.GateRefusal) as cm:
            ft.load_bundle(d)
        self.assertEqual(cm.exception.gate, "bundle:hash-mismatch")
        self.assertTrue(cm.exception.proof and cm.exception.lift)

    def test_model_mismatch_refuses(self):
        with self.assertRaises(ft.GateRefusal) as cm:
            ft.load_bundle(make_bundle(self.root), expect_model="SM-A166E")
        self.assertEqual(cm.exception.gate, "bundle:model-mismatch")

    def test_absent_bundle_refuses(self):
        with self.assertRaises(ft.GateRefusal):
            ft.load_bundle(self.root / "nope")

    def test_efi_aarch64_pass_and_wrong_arch_refuses(self):
        d = make_bundle(self.root)
        self.assertEqual(ft.check_efi_aarch64(d / "BOOTAA64.EFI")["arch"], "AArch64")
        d2 = make_bundle(self.root / "x", machine=0x8664)  # x86_64
        with self.assertRaises(ft.GateRefusal) as cm:
            ft.check_efi_aarch64(d2 / "BOOTAA64.EFI")
        self.assertEqual(cm.exception.gate, "efi:wrong-arch")

    @unittest.skipUnless(REAL_BUNDLE.is_dir(), "real SM-A166B bundle absent")
    def test_real_bundle_replays(self):
        b = ft.load_bundle(REAL_BUNDLE, expect_model="SM-A166B")
        self.assertEqual(ft.check_efi_aarch64(b.efi_path)["machine"], "0xaa64")


class SandboxSeat(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.bundle = ft.load_bundle(make_bundle(self.root / "src"))
        self.image = self.root / "roadrunner-image"

    def tearDown(self):
        self.tmp.cleanup()

    def test_execute_flashes_and_readback_proves(self):
        r = ft.SandboxTransport().execute(self.bundle, self.image)
        self.assertEqual(r["verdict"], "FLASHED-SANDBOX")
        self.assertTrue(r["chain_valid"])
        target = Path(r["target"])
        for name, digest in self.bundle.files.items():
            self.assertEqual(ft.sha256_file(target / name), digest)
        manifest = json.loads((target / "manifest.json").read_text())
        self.assertEqual(manifest["files"], self.bundle.files)

    def test_overwrite_refuses_then_replace_marks(self):
        ft.SandboxTransport().execute(self.bundle, self.image)
        with self.assertRaises(ft.GateRefusal) as cm:
            ft.SandboxTransport().execute(self.bundle, self.image)
        self.assertEqual(cm.exception.gate, "sandbox:seat-occupied")
        r = ft.SandboxTransport().execute(self.bundle, self.image, replace=True)
        self.assertEqual(r["verdict"], "FLASHED-SANDBOX")

    def test_target_inside_source_refuses(self):
        with self.assertRaises(ft.GateRefusal) as cm:
            ft.SandboxTransport().execute(self.bundle, self.bundle.path)
        self.assertEqual(cm.exception.gate, "sandbox:target-is-source")

    def test_plan_is_dry_run(self):
        p = ft.SandboxTransport().plan(self.bundle, self.image)
        self.assertFalse(p["executes"])
        self.assertTrue(p["chain_valid"])
        self.assertFalse(self.image.exists())  # plan wrote nothing


class HardwareRoads(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.bundle = ft.load_bundle(make_bundle(Path(self.tmp.name)))

    def tearDown(self):
        self.tmp.cleanup()

    def test_odin_plan_shape(self):
        p = ft.OdinTransport().plan(self.bundle, host="linux")
        self.assertEqual(p["verdict"], "PLAN-ONLY")
        self.assertFalse(p["executes"])
        self.assertEqual(p["usb_seat"]["vid"], "04e8")
        statuses = {c["name"]: c["status"] for c in p["preflight"]}
        self.assertEqual(statuses["device-present"], "NOT-SEATED")
        self.assertTrue(all(isinstance(s["argv"], list) for s in p["steps"]))

    def test_odin_execute_gates_no_bypass(self):
        odin = ft.OdinTransport()
        with self.assertRaises(ft.GateRefusal) as cm:
            odin.execute(self.bundle)
        self.assertEqual(cm.exception.gate, "odin:no-device")
        with self.assertRaises(ft.GateRefusal) as cm:
            odin.execute(self.bundle, device="04e8:685d")
        self.assertEqual(cm.exception.gate, "odin:not-armed")
        with self.assertRaises(ft.GateRefusal) as cm:
            odin.execute(self.bundle, device="04e8:685d", armed=True)
        self.assertEqual(cm.exception.gate, "odin:tool-not-seated")
        self.assertTrue(cm.exception.lift)

    def test_fastboot_not_applicable_samsung_with_proof(self):
        p = ft.FastbootTransport().plan(self.bundle)
        self.assertEqual(p["verdict"], "NOT-APPLICABLE")
        self.assertEqual(p["steps"], [])
        self.assertIn("no fastboot", p["proof"])
        with self.assertRaises(ft.GateRefusal) as cm:
            ft.FastbootTransport().execute(
                self.bundle, device="x", armed=True)
        self.assertEqual(cm.exception.gate, "fastboot:not-applicable-samsung")

    def test_fastboot_generic_plan_non_samsung(self):
        p = ft.FastbootTransport().plan(self.bundle, model="Pixel-8")
        self.assertEqual(p["verdict"], "PLAN-ONLY")
        self.assertTrue(p["steps"])

    def test_edk2_staged_plan_and_gates(self):
        p = ft.Edk2ChainloadTransport().plan(self.bundle, host="darwin")
        self.assertEqual(p["verdict"], "STAGED-PLAN")
        self.assertEqual(p["rides"], "odin")
        names = {c["name"]: c["status"] for c in p["preflight"]}
        self.assertEqual(names["mkbootimg-seated"], "NOT-SEATED")
        self.assertEqual(names["knox-fuse"], "NOT-SEATED")
        self.assertEqual(p["efi_sha256"], self.bundle.files["BOOTAA64.EFI"])
        with self.assertRaises(ft.GateRefusal):
            ft.Edk2ChainloadTransport().execute(self.bundle, armed=True)
        with self.assertRaises(ft.GateRefusal) as cm:
            ft.Edk2ChainloadTransport().execute(
                self.bundle, device="04e8:685d", armed=True)
        self.assertEqual(cm.exception.gate, "edk2:staged-not-seated")


class HostDriverSeats(unittest.TestCase):
    def test_detect_all_hosts_and_unknown_refuses(self):
        for raw, norm in [("Linux", "linux"), ("Darwin", "darwin"),
                          ("Windows", "windows")]:
            self.assertEqual(ft.detect_host(raw)["host"], norm)
        with self.assertRaises(ft.GateRefusal):
            ft.detect_host("Plan9")

    def test_driver_plans_dry_run_all_hosts(self):
        for host in ft.HOSTS:
            p = ft.driver_plan(host)
            self.assertFalse(p["executes"])
            self.assertTrue(p["reasoning"])
        self.assertIn("04e8", ft.driver_plan("linux")["udev_rule_plan"])

    def test_usb_enumeration_plan_all_hosts(self):
        for host in ft.HOSTS:
            p = ft.usb_enumeration_plan(host)
            self.assertFalse(p["executes"])
            self.assertIn("samsung_download_mode", p["seats_waited_for"])

    def test_parse_lsusb(self):
        cap = ("Bus 001 Device 004: ID 04e8:685d Samsung Electronics Co., "
               "Ltd Galaxy download mode\n"
               "Bus 001 Device 002: ID 1d6b:0002 Linux Foundation root hub\n")
        rows = ft.parse_lsusb(cap)
        self.assertEqual(rows[0]["seat"], "samsung_download_mode")
        self.assertIsNone(rows[1]["seat"])

    def test_parse_system_profiler(self):
        cap = ("  Vendor ID: 0x04e8  (Samsung Electronics Co., Ltd.)\n"
               "  Product ID: 0x685d\n")
        rows = ft.parse_system_profiler(cap)
        self.assertEqual(rows[0]["seat"], "samsung_download_mode")


class ChainAndSeats(unittest.TestCase):
    def test_chain_replay_and_tamper_caught(self):
        c = ft.HashChain()
        c.append("plan", "odin:SM-A166B:PLAN-ONLY")
        c.append("write", "BOOTAA64.EFI:abc")
        self.assertTrue(c.verify())
        c.entries[0]["detail"] = "mutated"
        self.assertFalse(c.verify())

    def test_seat_framing_bounds_and_reasoning(self):
        for name, seat in ft.TRANSPORT_SEATS.items():
            self.assertTrue(1 <= seat["register"] <= ft.REGISTERS, name)
            self.assertTrue(0 <= seat["branch_seat"] < ft.BRANCH_SEATS, name)
            self.assertTrue(seat["reasoning"], name)
        self.assertEqual(ft.REGISTERS * ft.BRANCH_SEATS, 990)

    def test_all_plans_board(self):
        with tempfile.TemporaryDirectory() as td:
            bundle = ft.load_bundle(make_bundle(Path(td)))
            board = ft.all_plans(bundle, Path(td) / "img", host="windows")
            self.assertEqual(board["plans"]["fastboot"]["verdict"],
                             "NOT-APPLICABLE")
            self.assertEqual(board["plans"]["sandbox"]["verdict"], "READY")
            for p in board["plans"].values():
                self.assertTrue(p["chain_valid"])
                self.assertFalse(p["executes"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
# 93 — Live, Love, and let Love, Live.
