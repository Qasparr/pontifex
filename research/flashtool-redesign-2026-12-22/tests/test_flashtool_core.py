#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Do what thou wilt shall be the whole of the Law."
    "Love is the law, love under will."

================================================================================
FLASHTOOL REDESIGN -- CHECK TESTS FOR THE SEAT-MANIFEST CORE (Slice A)
A Scientific Illuminist check battery for flashtool_core.py: every gate
proven fail-closed, every refusal carrying reasoning and lift, the frame
arithmetic re-derived, the measurement chain tamper-tested, and the
absence of any device-flashing code path asserted from source.
================================================================================

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXII day of December, Dies Martis, Sol in Capricorn,
Anno V:xii e.n. (2026 e.v.)  --  civil date 2026-12-22

Classification: Enterprise - Educational - Research & Development
Method of Science, Aim of Religion

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
All Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.

--------------------------------------------------------------------------------
THE FULL INQUIRY (Who / What / Where / When / Why / How)
--------------------------------------------------------------------------------
WHO:   Founder Johnathan 'Qasparr' Monroe ordered the redesign and the
       updated check tests (2026-12-22): "Push when finished passes all
       flashtool checks." This battery is Slice A's share of "all".
WHAT:  Fail-closed tests for every core gate: bundle exists, SHA256SUMS
       verify, policy.json parse + cross-check, allowlist {SM-A166B/E/M}
       only, deny-list precedes manifest (SM-S166V, SM-A166U/U1/W/P),
       One UI <= 7, OEM toggle present, Knox unspent attested, EFI PE
       ARM64 magic, dry-run default, armed+transport execution lock,
       boundary refusals, hash-chain integrity, Crown Stop seating,
       frame arithmetic 15x66=990, and no-flashing-code-path absence.
WHERE: ~/workspace/pontifex/research/flashtool-redesign-2026-12-22/tests/
       test_flashtool_core.py; core under ../core/. Synthetic bundles are
       minted in temp dirs; the real seated bundles are also read when
       present (../a16-shim-unlocked-2026-12-22/bundles/).
WHEN:  2026-12-22. Deterministic; no network, no device, no clock.
WHY:   A gate untested is a claim. Each test names the falsifying input
       and asserts the refusal, its reasoning, and its lift -- the gate
       law of 2026-12-14 applied to the tests themselves.
HOW:   unittest, stdlib only. Run: python3 -m unittest discover, or
       python3 tests/test_flashtool_core.py from the strike root.

--------------------------------------------------------------------------------
THE WELLS
--------------------------------------------------------------------------------
WELL 1 -- The founder's order, 2026-12-22 (see core header).
WELL 2 -- The 963/990 engine frame: 15x66=990, Crown Stop S-990.
WELL 3 -- The A16 shim bundles: allowlist B/E/M, SM-S166V refused,
       One UI <= 7 + toggle, Knox unspent, test unit only, EFI
       sha256 defb519c..., boundary ops identical to policy.json.
WELL 4 -- Measured EFI bytes: MZ, PE offset 0x78, PE signature,
       machine 0xAA64 -- synthetic EFIs below reproduce that shape.

93 93/93
"""

from __future__ import annotations

import hashlib
import json
import struct
import sys
import tempfile
import unittest
from pathlib import Path

# MECHANISM: import the core by path, not by installed package -- the
# strike tree is self-contained and the tests must run from a fresh
# checkout with nothing installed. DOCTRINE: chamber law; the battery
# carries its own road in.
STRIKE_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(STRIKE_ROOT / "core"))

import flashtool_core as ft  # noqa: E402

REAL_BUNDLES = (
    STRIKE_ROOT.parent / "a16-shim-unlocked-2026-12-22" / "bundles"
)


def synthetic_efi(machine: int = 0xAA64) -> bytes:
    """MECHANISM: minimal PE/COFF shape -- MZ, PE offset 0x78 at 0x3C,
    'PE\\0\\0' signature, COFF machine word. Mirrors the measured seated
    EFI's header facts (Well 4) without copying its body.
    DOCTRINE: tests mint their own evidence; borrowed bytes would make
    the battery pass for the wrong reason."""
    data = bytearray(0x100)
    data[0:2] = b"MZ"
    struct.pack_into("<I", data, 0x3C, 0x78)
    data[0x78:0x7C] = b"PE\x00\x00"
    struct.pack_into("<H", data, 0x7C, machine)
    return bytes(data)


def mint_bundle(root: Path, model: str = "SM-A166B", *,
                efi: bytes | None = None,
                policy_model: str | None = None,
                boundary_ops: list | None = None,
                corrupt: str | None = None,
                omit_sums: bool = False,
                omit_from_sums: str | None = None,
                bad_policy_json: bool = False) -> Path:
    """MECHANISM: build a synthetic bundle exactly as the shim seat
    packages one -- BOOTAA64.EFI, policy.json, README, SHA256SUMS --
    with single, named corruptions available per test so each refusal
    is attributable to one falsifying input.
    DOCTRINE: one variable per experiment; the Method of Science."""
    bundle = root / model
    bundle.mkdir(parents=True)
    efi_bytes = synthetic_efi() if efi is None else efi
    (bundle / "BOOTAA64.EFI").write_bytes(efi_bytes)
    if bad_policy_json:
        (bundle / "policy.json").write_text("{not json", encoding="utf-8")
    else:
        policy = {
            "model": policy_model or model,
            "efi_file": "BOOTAA64.EFI",
            "efi_sha256": hashlib.sha256(efi_bytes).hexdigest(),
            "boundary_ops_refused_by_shim": (
                boundary_ops if boundary_ops is not None
                else sorted(ft.BOUNDARY_OPS)
            ),
        }
        (bundle / "policy.json").write_text(
            json.dumps(policy, indent=2), encoding="utf-8")
    (bundle / f"README-{model}.md").write_text("93\n", encoding="utf-8")
    if corrupt:
        # Corrupt after writing, before summing only if sums should lie;
        # here corruption lands after sums are computed below via flag
        # handling in the caller -- see corrupt_after_sums tests.
        pass
    if not omit_sums:
        lines = []
        for fname in ("BOOTAA64.EFI", "policy.json", f"README-{model}.md"):
            if fname == omit_from_sums:
                continue
            digest = hashlib.sha256((bundle / fname).read_bytes()).hexdigest()
            lines.append(f"{digest}  {fname}")
        (bundle / "SHA256SUMS").write_text("\n".join(lines) + "\n",
                                           encoding="utf-8")
    if corrupt:
        target = bundle / corrupt
        target.write_bytes(target.read_bytes() + b"\x00tampered")
    return bundle


def good_att(model: str = "SM-A166B", **over) -> ft.DeviceAttestation:
    """MECHANISM: the all-green attestation; tests override one field
    at a time so each device gate is falsified alone."""
    base = dict(model=model, one_ui_version=7,
                oem_unlock_toggle_present=True, knox_unspent=True,
                dedicated_test_unit=True)
    base.update(over)
    return ft.DeviceAttestation(**base)


class FrameTests(unittest.TestCase):
    """The 15x66 frame, re-derived, never trusted from the header."""

    def test_frame_arithmetic(self):
        self.assertEqual(ft.REGISTERS, 15)
        self.assertEqual(ft.BRANCHES, 66)
        self.assertEqual(ft.FRAME_SEATS, 990)
        self.assertEqual(ft.REGISTERS * ft.BRANCHES, ft.FRAME_SEATS)
        self.assertEqual(ft.CROWN_STOP_SEAT, 990)

    def test_seat_ids_and_coordinates(self):
        self.assertEqual(ft.seat_id(1), "S-001")
        self.assertEqual(ft.seat_id(990), "S-990")
        self.assertEqual(ft.seat_coordinate(1), (1, 1))
        self.assertEqual(ft.seat_coordinate(66), (1, 66))
        self.assertEqual(ft.seat_coordinate(67), (2, 1))
        self.assertEqual(ft.seat_coordinate(990), (15, 66))

    def test_seat_out_of_frame_refused(self):
        for bad in (0, 991, -1):
            with self.assertRaises(ValueError):
                ft.seat_id(bad)
            with self.assertRaises(ValueError):
                ft.seat_coordinate(bad)


class PolicyListTests(unittest.TestCase):
    """Allowlist and deny-list contents, exact."""

    def test_allowlist_exactly_three(self):
        self.assertEqual(ft.ALLOWLIST,
                         frozenset({"SM-A166B", "SM-A166E", "SM-A166M"}))

    def test_denylist_named_models(self):
        for model in ("SM-S166V", "SM-A166U", "SM-A166U1",
                      "SM-A166W", "SM-A166P"):
            self.assertIn(model, ft.DENYLIST)

    def test_lists_disjoint(self):
        self.assertFalse(ft.ALLOWLIST & ft.DENYLIST)

    def test_boundary_ops_exactly_eight(self):
        self.assertEqual(len(ft.BOUNDARY_OPS), 8)
        for op in ("extract_root_key", "bypass_boot_chain",
                   "trip_knox_fuse", "export_private_key", "sideload_ta",
                   "disable_security_stack", "root_device",
                   "unlock_bootloader"):
            self.assertIn(op, ft.BOUNDARY_OPS)


class BoundaryTests(unittest.TestCase):
    """Boundary refusals: unconditional, reasoned, no lift flag."""

    def test_every_boundary_op_refused(self):
        for op in ft.BOUNDARY_OPS:
            with self.assertRaises(ft.BoundaryRefusal) as ctx:
                ft.request_boundary_op(op)
            self.assertIn("refused by construction", str(ctx.exception))
            self.assertIn("lift condition: none", str(ctx.exception))

    def test_unknown_op_refused(self):
        with self.assertRaises(ValueError):
            ft.request_boundary_op("flash_everything")


class EfiMagicTests(unittest.TestCase):
    """PE/ARM64 magic from bytes, each corruption at its coordinate."""

    def test_good_magic_passes(self):
        result = ft.check_efi_magic(synthetic_efi())
        self.assertTrue(result.passed, result.render())

    def test_truncated_refused(self):
        self.assertFalse(ft.check_efi_magic(b"MZ").passed)

    def test_bad_dos_magic_refused(self):
        data = bytearray(synthetic_efi())
        data[0:2] = b"ZZ"
        result = ft.check_efi_magic(bytes(data))
        self.assertFalse(result.passed)
        self.assertIn("DOS magic", result.reasoning)

    def test_bad_pe_signature_refused(self):
        data = bytearray(synthetic_efi())
        data[0x78:0x7C] = b"PX\x00\x00"
        result = ft.check_efi_magic(bytes(data))
        self.assertFalse(result.passed)
        self.assertIn("PE signature", result.reasoning)

    def test_x86_machine_refused(self):
        result = ft.check_efi_magic(synthetic_efi(machine=0x8664))
        self.assertFalse(result.passed)
        self.assertIn("0x8664", result.reasoning)
        self.assertIn("ARM64", result.reasoning)

    def test_pe_offset_beyond_eof_refused(self):
        data = bytearray(synthetic_efi())
        struct.pack_into("<I", data, 0x3C, 0xFFFF)
        self.assertFalse(ft.check_efi_magic(bytes(data)).passed)


class BundleGateTests(unittest.TestCase):
    """Bundle inspection: order, sums, policy, magic -- fail-closed."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_good_bundle_all_gates_pass(self):
        bundle = mint_bundle(self.root)
        report = ft.inspect_bundle("SM-A166B", bundle)
        self.assertTrue(report.ok, [g.render() for g in report.gates])
        self.assertEqual(len(report.file_hashes), 3)

    def test_each_allowlisted_variant_seats(self):
        for model in sorted(ft.ALLOWLIST):
            bundle = mint_bundle(self.root, model)
            self.assertTrue(ft.inspect_bundle(model, bundle).ok, model)

    def test_denied_models_refused_before_manifest(self):
        # MECHANISM: even with a perfectly formed bundle directory
        # present under the denied name, refusal must come from the
        # deny-list gate alone and the manifest must never be read --
        # proven by file_hashes staying empty and exactly one gate
        # being seated. DOCTRINE: deny precedes manifest.
        for model in sorted(ft.DENYLIST):
            bundle = mint_bundle(self.root, model)
            report = ft.inspect_bundle(model, bundle)
            self.assertFalse(report.ok, model)
            self.assertEqual(len(report.gates), 1, model)
            self.assertEqual(report.gates[0].name, "deny-list")
            self.assertEqual(report.file_hashes, ())
            self.assertIsNone(report.bundle_dir)

    def test_founder_verizon_refused_by_name(self):
        report = ft.inspect_bundle("SM-S166V", self.root / "SM-S166V")
        self.assertFalse(report.ok)
        self.assertIn("SM-S166V", report.gates[0].reasoning)
        self.assertTrue(report.gates[0].lift)

    def test_unknown_model_refused_by_allowlist_silence(self):
        bundle = mint_bundle(self.root, "SM-A166F")
        report = ft.inspect_bundle("SM-A166F", bundle)
        self.assertFalse(report.ok)
        self.assertEqual(report.gates[-1].name, "allowlist")
        self.assertEqual(report.file_hashes, ())

    def test_model_normalization_cannot_smuggle(self):
        # Lowercase dress of a denied model is still denied; lowercase
        # dress of an allowed model still seats (normalization is
        # honest in both directions).
        denied = ft.inspect_bundle(" sm-s166v ", self.root / "x")
        self.assertFalse(denied.ok)
        self.assertEqual(denied.gates[0].name, "deny-list")
        bundle = mint_bundle(self.root, "SM-A166E")
        self.assertTrue(ft.inspect_bundle("sm-a166e", bundle).ok)

    def test_missing_bundle_refused(self):
        report = ft.inspect_bundle("SM-A166B", self.root / "nope")
        self.assertFalse(report.ok)
        self.assertEqual(report.gates[-1].name, "bundle-exists")

    def test_missing_sums_refused(self):
        bundle = mint_bundle(self.root, omit_sums=True)
        report = ft.inspect_bundle("SM-A166B", bundle)
        self.assertFalse(report.ok)
        self.assertEqual(report.gates[-1].name, "sha256sums")

    def test_tampered_file_fails_sums(self):
        bundle = mint_bundle(self.root, corrupt="BOOTAA64.EFI")
        report = ft.inspect_bundle("SM-A166B", bundle)
        self.assertFalse(report.ok)
        self.assertEqual(report.gates[-1].name, "sha256sums")
        self.assertIn("BOOTAA64.EFI", report.gates[-1].reasoning)

    def test_unsummed_efi_refused(self):
        bundle = mint_bundle(self.root, omit_from_sums="BOOTAA64.EFI")
        report = ft.inspect_bundle("SM-A166B", bundle)
        self.assertFalse(report.ok)
        self.assertIn("not listed", report.gates[-1].reasoning)

    def test_sums_path_escape_refused(self):
        bundle = mint_bundle(self.root)
        sums = (bundle / "SHA256SUMS").read_text(encoding="utf-8")
        (bundle / "SHA256SUMS").write_text(
            sums + f"{'0' * 64}  ../escape.bin\n", encoding="utf-8")
        report = ft.inspect_bundle("SM-A166B", bundle)
        self.assertFalse(report.ok)
        self.assertIn("escapes", report.gates[-1].reasoning)

    def test_bad_policy_json_refused(self):
        bundle = mint_bundle(self.root, bad_policy_json=True)
        report = ft.inspect_bundle("SM-A166B", bundle)
        self.assertFalse(report.ok)
        self.assertEqual(report.gates[-1].name, "policy-parse")

    def test_policy_model_mismatch_refused(self):
        bundle = mint_bundle(self.root, policy_model="SM-A166E")
        report = ft.inspect_bundle("SM-A166B", bundle)
        self.assertFalse(report.ok)
        self.assertIn("policy model", report.gates[-1].reasoning)

    def test_policy_boundary_parting_refused(self):
        bundle = mint_bundle(
            self.root,
            boundary_ops=sorted(ft.BOUNDARY_OPS - {"root_device"}))
        report = ft.inspect_bundle("SM-A166B", bundle)
        self.assertFalse(report.ok)
        self.assertIn("boundary", report.gates[-1].reasoning)

    def test_non_arm64_efi_refused_at_magic_gate(self):
        bundle = mint_bundle(self.root, efi=synthetic_efi(machine=0x8664))
        report = ft.inspect_bundle("SM-A166B", bundle)
        self.assertFalse(report.ok)
        self.assertEqual(report.gates[-1].name, "efi-pe-arm64-magic")

    def test_every_refusal_carries_reasoning_and_lift(self):
        # The gate law of 2026-12-14, asserted structurally.
        cases = [
            ft.inspect_bundle("SM-S166V", self.root / "x"),
            ft.inspect_bundle("SM-A166F", self.root / "x"),
            ft.inspect_bundle("SM-A166B", self.root / "missing"),
        ]
        for report in cases:
            for gate in report.gates:
                self.assertTrue(gate.reasoning, gate.name)
                if not gate.passed:
                    self.assertTrue(gate.lift, gate.name)


class DeviceGateTests(unittest.TestCase):
    """One UI, toggle, Knox, test unit -- each falsified alone."""

    def gate(self, att, name):
        return {g.name: g for g in ft.evaluate_device_gates(att)}[name]

    def test_all_green(self):
        gates = ft.evaluate_device_gates(good_att())
        self.assertEqual(len(gates), 4)
        self.assertTrue(all(g.passed for g in gates))

    def test_one_ui_7_passes_8_refused(self):
        self.assertTrue(self.gate(good_att(one_ui_version=7),
                                  "one-ui-ceiling").passed)
        self.assertTrue(self.gate(good_att(one_ui_version=6.1),
                                  "one-ui-ceiling").passed)
        refused = self.gate(good_att(one_ui_version=8), "one-ui-ceiling")
        self.assertFalse(refused.passed)
        self.assertIn("One UI 8", refused.reasoning)
        self.assertTrue(refused.lift)

    def test_one_ui_non_numeric_refused(self):
        self.assertFalse(self.gate(good_att(one_ui_version="7"),
                                   "one-ui-ceiling").passed)
        self.assertFalse(self.gate(good_att(one_ui_version=True),
                                   "one-ui-ceiling").passed)

    def test_toggle_absent_refused(self):
        gate = self.gate(good_att(oem_unlock_toggle_present=False),
                         "oem-toggle")
        self.assertFalse(gate.passed)
        self.assertTrue(gate.lift)

    def test_knox_unattested_refused(self):
        gate = self.gate(good_att(knox_unspent=False), "knox-unspent")
        self.assertFalse(gate.passed)
        self.assertIn("forever", gate.reasoning)

    def test_daily_driver_refused(self):
        gate = self.gate(good_att(dedicated_test_unit=False),
                         "dedicated-test-unit")
        self.assertFalse(gate.passed)
        self.assertTrue(gate.lift)

    def test_truthy_accidents_do_not_attest(self):
        # "yes" is not True; attestation by accident is not attestation.
        att = good_att(knox_unspent="yes", oem_unlock_toggle_present=1,
                       dedicated_test_unit="true")
        gates = {g.name: g for g in ft.evaluate_device_gates(att)}
        self.assertFalse(gates["knox-unspent"].passed)
        self.assertFalse(gates["oem-toggle"].passed)
        self.assertFalse(gates["dedicated-test-unit"].passed)


class MeasurementLogTests(unittest.TestCase):
    """Hash chain: determinism, tamper evidence, genesis binding."""

    def test_chain_verifies(self):
        log = ft.MeasurementLog()
        log.append("gate:allowlist", "PASS")
        log.append("bundle:BOOTAA64.EFI", "ab" * 32)
        self.assertTrue(log.verify())

    def test_deterministic_head(self):
        a, b = ft.MeasurementLog(), ft.MeasurementLog()
        for log in (a, b):
            log.append("x", "1")
            log.append("y", "2")
        self.assertEqual(a.head, b.head)

    def test_tampered_payload_breaks_chain(self):
        log = ft.MeasurementLog()
        log.append("gate:knox-unspent", "REFUSED")
        log.append("verdict", "REFUSED")
        label, _payload, digest = log.entries[0]
        log.entries[0] = (label, "PASS", digest)  # the forgery
        self.assertFalse(log.verify())

    def test_dropped_entry_breaks_chain(self):
        log = ft.MeasurementLog()
        log.append("a", "1")
        log.append("b", "2")
        log.append("c", "3")
        del log.entries[1]
        self.assertFalse(log.verify())

    def test_empty_log_head_is_genesis(self):
        log = ft.MeasurementLog()
        self.assertEqual(len(log.head), 64)
        self.assertTrue(log.verify())


class PlanTests(unittest.TestCase):
    """Seat-manifest minting: bands, Crown Stop, determinism, verdict."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.bundle = mint_bundle(self.root)
        self.tool = ft.Flashtool(bundle_root=self.root)

    def tearDown(self):
        self.tmp.cleanup()

    def test_good_plan_armable_with_crown_stop(self):
        plan = self.tool.plan(good_att())
        self.assertTrue(plan.armable, plan.render())
        self.assertEqual(plan.crown_stop.number, 990)
        self.assertEqual(plan.crown_stop.id, "S-990")
        self.assertEqual(plan.crown_stop.kind, "crown-stop")
        self.assertIn("ARMABLE", plan.crown_stop.detail)
        self.assertTrue(plan.log.verify())

    def test_seat_bands(self):
        plan = self.tool.plan(good_att())
        gate_seats = [s for s in plan.seats if s.kind == "gate"]
        bundle_seats = [s for s in plan.seats if s.kind == "bundle"]
        # Gates in R01, bundle files in R02, stop at S-990 -- the frame
        # mapping asserted at coordinates, not by prose.
        self.assertTrue(all(s.coordinate[0] == 1 for s in gate_seats))
        self.assertTrue(all(s.coordinate[0] == 2 for s in bundle_seats))
        self.assertEqual(len(bundle_seats), 3)
        numbers = [s.number for s in plan.seats]
        self.assertEqual(numbers, sorted(numbers))
        self.assertEqual(len(numbers), len(set(numbers)))

    def test_plan_deterministic(self):
        a = self.tool.plan(good_att())
        b = self.tool.plan(good_att())
        self.assertEqual(a.log.head, b.log.head)
        self.assertEqual(a.render(), b.render())

    def test_refused_plan_still_crown_stopped(self):
        plan = self.tool.plan(good_att(one_ui_version=8))
        self.assertFalse(plan.armable)
        self.assertEqual(plan.crown_stop.number, 990)
        self.assertIn("REFUSED", plan.crown_stop.detail)

    def test_founder_phone_plan_refused_whole(self):
        # The founder's SM-S166V, attested perfectly, still refused --
        # and its refused plan is the proof the boundary stands.
        plan = self.tool.plan(good_att(model="SM-S166V"),
                              bundle_dir=self.root / "SM-S166V")
        self.assertFalse(plan.armable)
        closed = [g.name for g in plan.gates if not g.passed]
        self.assertIn("deny-list", closed)

    def test_render_names_frame_and_verdict(self):
        text = self.tool.plan(good_att()).render()
        self.assertIn("15x66=990", text)
        self.assertIn("S-990", text)
        self.assertIn("ARMABLE: YES", text)


class ExecuteLockTests(unittest.TestCase):
    """Dry-run default; armed + armable + transport, or never."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        mint_bundle(self.root)
        self.tool = ft.Flashtool(bundle_root=self.root)
        self.plan = self.tool.plan(good_att())

    def tearDown(self):
        self.tmp.cleanup()

    def test_dry_run_is_default(self):
        class Transport:
            def flash(self, plan):
                raise AssertionError("transport must not be called")
        with self.assertRaises(ft.GateRefusal) as ctx:
            self.tool.execute(self.plan, transport=Transport())
        self.assertIn("not armed", str(ctx.exception))

    def test_truthy_accident_does_not_arm(self):
        with self.assertRaises(ft.GateRefusal):
            self.tool.execute(self.plan, armed="yes", transport=object())

    def test_armed_without_transport_refused(self):
        with self.assertRaises(ft.GateRefusal) as ctx:
            self.tool.execute(self.plan, armed=True)
        self.assertIn("no transport", str(ctx.exception))

    def test_armed_refused_plan_refused(self):
        bad = self.tool.plan(good_att(knox_unspent=False))

        class Transport:
            def flash(self, plan):
                raise AssertionError("transport must not be called")
        with self.assertRaises(ft.GateRefusal) as ctx:
            self.tool.execute(bad, armed=True, transport=Transport())
        self.assertIn("knox-unspent", str(ctx.exception))

    def test_all_locks_open_delegates_and_chains(self):
        seen = {}

        class Transport:
            def flash(self, plan):
                seen["model"] = plan.model
                seen["crown"] = plan.crown_stop.id
                return "receipt-93"
        head_before = self.plan.log.head
        receipt = self.tool.execute(self.plan, armed=True,
                                    transport=Transport())
        self.assertEqual(receipt, "receipt-93")
        self.assertEqual(seen, {"model": "SM-A166B", "crown": "S-990"})
        self.assertNotEqual(self.plan.log.head, head_before)
        self.assertTrue(self.plan.log.verify())

    def test_refusal_names_every_closed_lock(self):
        bad = self.tool.plan(good_att(one_ui_version=8))
        with self.assertRaises(ft.GateRefusal) as ctx:
            self.tool.execute(bad)  # unarmed, unarmable, no transport
        reasons = " ".join(ctx.exception.reasons)
        self.assertIn("not armed", reasons)
        self.assertIn("one-ui-ceiling", reasons)
        self.assertIn("no transport", reasons)


class NoFlashingCodePathTests(unittest.TestCase):
    """Absence as guarantee: the core source carries no device road."""

    def test_source_has_no_device_primitives(self):
        source = (STRIKE_ROOT / "core" / "flashtool_core.py").read_text(
            encoding="utf-8")
        # Strip the header docstring and comment lines: the law may
        # NAME the absent primitives in prose; the code may not USE
        # them. What is asserted is absence of imports and calls.
        code = source.split('"""', 2)[-1]
        code = "\n".join(
            line for line in code.splitlines()
            if not line.lstrip().startswith("#"))
        import re
        for primitive in (r"import\s+subprocess", r"import\s+socket",
                          r"import\s+serial", r"import\s+usb",
                          r"os\.system", r"Popen\s*\(",
                          r"\bfastboot\b", r"\bodin\b"):
            self.assertIsNone(
                re.search(primitive, code.lower()),
                f"device primitive {primitive!r} in core code")

    def test_cli_has_no_execute_flag(self):
        source = (STRIKE_ROOT / "core" / "flashtool_core.py").read_text(
            encoding="utf-8")
        code = source.split('"""', 2)[-1]
        self.assertNotIn('"--execute"', code)
        self.assertNotIn('"--armed"', code)


class CliTests(unittest.TestCase):
    """The command line reads plans; exit codes fail closed."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.bundle = mint_bundle(self.root)

    def tearDown(self):
        self.tmp.cleanup()

    def test_cli_armable_exits_zero(self):
        rc = ft.main(["--model", "SM-A166B", "--bundle", str(self.bundle),
                      "--one-ui", "7", "--toggle", "--knox-unspent",
                      "--test-unit"])
        self.assertEqual(rc, 0)

    def test_cli_unattested_exits_two(self):
        rc = ft.main(["--model", "SM-A166B", "--bundle", str(self.bundle)])
        self.assertEqual(rc, 2)

    def test_cli_denied_exits_two(self):
        rc = ft.main(["--model", "SM-S166V", "--bundle", str(self.bundle),
                      "--one-ui", "7", "--toggle", "--knox-unspent",
                      "--test-unit"])
        self.assertEqual(rc, 2)

    def test_cli_unknown_arg_exits_two(self):
        self.assertEqual(ft.main(["--flash-it"]), 2)


@unittest.skipUnless(REAL_BUNDLES.is_dir(),
                     "seated shim bundles not present beside strike")
class RealBundleTests(unittest.TestCase):
    """The seated bundles of record, read as evidence, never trusted."""

    def test_real_bundles_armable_when_attested(self):
        tool = ft.Flashtool(bundle_root=REAL_BUNDLES)
        for model in sorted(ft.ALLOWLIST):
            plan = tool.plan(good_att(model=model))
            self.assertTrue(plan.armable, f"{model}\n{plan.render()}")

    def test_real_efi_hash_of_record(self):
        # Well 3/4: EFI sha256 defb519c... seated 2026-12-22.
        report = ft.inspect_bundle("SM-A166B", REAL_BUNDLES / "SM-A166B")
        hashes = dict(report.file_hashes)
        self.assertTrue(
            hashes["BOOTAA64.EFI"].startswith("defb519c"),
            hashes.get("BOOTAA64.EFI"))


if __name__ == "__main__":
    unittest.main(verbosity=2)

# ==============================================================================
# COLOPHON
# ==============================================================================
# Generated at the desk 2026-12-22 under the founder's redesign order,
# Slice A check battery. Authorship attributed exclusively to Johnathan
# 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice).
# All Rights Reserved without Prejudice. Under the Authority of the
# Living Man, standing in his Reservation. EE-ARR-FR 1.2.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
# Rights Reserved, Without Prejudice. Right of claim hereby reserved
# and coined under the authority of the Living Man.
# Method of Science. Aim of Religion.
# 93 -- Live, Love, and let Love, Live.
