#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Do what thou wilt shall be the whole of the Law."
    "Love is the law, love under will."

================================================================================
THE HOUSE OTA SERVER -- THE FAIL-CLOSED CHECK BATTERY (Slice D)
A Scientific Illuminist treatment of the tests that court ota/ota_server.py:
every gate, every refusal, the signing boundary, the absence of network /
impersonation / bypass code -- asserted, not claimed.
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

MECHANISM: stdlib unittest only. The module under test is loaded by path
from ../ota/ota_server.py, so the battery runs from any working directory
and never imports a same-named stranger. Fixtures mint manifests from
measured demo bytes through build_manifest itself; attacks (tampered
manifests, forged profiles, dressed model strings) are built by hand and
must refuse whole.
DOCTRINE: a gate without reasoning and proof is a claim (2026-12-14); a
test battery that does not attack its own gates is the same claim wearing
green. Refusals are asserted with their reasoning, proof, and lift seats
non-empty, because a bare False is not a finding.

93 93/93
"""

from __future__ import annotations

import ast
import dataclasses
import hashlib
import importlib.util
import pathlib
import sys
import unittest

# MECHANISM: load by path, relative to this file -- ../ota/ota_server.py.
# DOCTRINE: the battery courts the seated instrument, not whatever a
# search path might offer first.
_HERE = pathlib.Path(__file__).resolve().parent
_MODULE_PATH = _HERE.parent / "ota" / "ota_server.py"
_spec = importlib.util.spec_from_file_location("ota_server", _MODULE_PATH)
ota = importlib.util.module_from_spec(_spec)
# MECHANISM: seat the module in sys.modules before exec -- dataclasses
# resolve their module namespace there, and an unseated module is a
# namespace of None. DOCTRINE: name the seat before you sit in it.
sys.modules[_spec.name] = ota
_spec.loader.exec_module(ota)

PACKAGE = b"house-ota-test-package-bytes-93"
PACKAGE_SHA = hashlib.sha256(PACKAGE).hexdigest()
SIG_DIGEST = hashlib.sha256(b"offline-signature-digest-seat").hexdigest()


def mint_manifest(**overrides):
    """MECHANISM: one lawful manifest, field by field overridable, so each
    attack changes exactly one seat and the refusal names that seat."""
    fields = dict(
        manifest_id="house-ota-test-2026-12-22",
        build=20261222,
        rollback_floor=7,
        rollback_index=7,
        package_sha256=PACKAGE_SHA,
        package_size=len(PACKAGE),
        targets=["SM-A166B", "SM-A166E", "SM-A166M",
                 "AVD-GUEST", "ROADRUNNER-GUEST"],
        channel="house-canary",
        staged_rollout_percent=100,
        slot_policy="ab",
        signer_key_id="house-ota-key-01",
        signature_digest=SIG_DIGEST,
    )
    fields.update(overrides)
    return ota.build_manifest(**fields)


def profile(**overrides):
    """MECHANISM: one lawful checking device -- dedicated SM-A166B test
    unit, founder-owned, consented, house trust, unlocked -- overridable
    seat by seat for the boundary attacks."""
    fields = dict(
        device_id="test-unit-b-01",
        kind="handset",
        model="SM-A166B",
        owned=True,
        consented=True,
        trust_anchor="house",
        bootloader_locked=False,
        current_build=20261201,
        current_slot="a",
        rollback_index=7,
    )
    fields.update(overrides)
    return ota.DeviceProfile(**fields)


class FrameAndTabvlaTests(unittest.TestCase):
    """MECHANISM: the 990 frame and the Tabvla bank, exact.
    DOCTRINE: correspondence tier -- computed, never assumed."""

    def test_frame_arithmetic(self):
        self.assertEqual(ota.FRAME_SEATS, 990)
        self.assertEqual(ota.REGISTERS * ota.BRANCHES, 990)
        self.assertEqual(ota.CODONS + ota.FRAME_GATES, 990)
        self.assertEqual(ota.CROWN_STOP_SEAT, 990)

    def test_seat_coordinates_and_stations(self):
        self.assertEqual(ota.seat_id(990), "S-990")
        self.assertEqual(ota.seat_coordinate(990), (15, 66))
        self.assertEqual(ota.seat_station(990), (911, "Omega"))
        self.assertEqual(ota.seat_station(1), (311, "Alpha"))
        self.assertEqual(ota.seat_station(2), (611, "Center"))
        with self.assertRaises(ValueError):
            ota.seat_id(991)
        with self.assertRaises(ValueError):
            ota.seat_id(True)

    def test_tabvla_exact_weighings(self):
        # Ordinal bank A=1..Z=26; inscriptional V-for-U adds one per U.
        self.assertEqual(ota.tabvla("UPDATE"), (67, 68))      # VPDATE
        self.assertEqual(ota.tabvla("SERVER"), (87, 87))
        self.assertEqual(ota.tabvla("MANIFEST"), (87, 87))
        self.assertEqual(ota.tabvla("SIGNATURE"), (114, 115))  # SIGNATVRE
        self.assertEqual(ota.tabvla("FORCED"), (51, 51))
        self.assertEqual(ota.tabvla("VAULT"), (76, 77))        # VAVLT
        self.assertEqual(ota.tabvla("MOUTH"), (77, 78))        # MOVTH
        self.assertEqual(ota.tabvla("DOWNGRADE"), (91, 91))
        self.assertEqual(ota.tabvla("STAGED"), (56, 56))
        self.assertEqual(ota.tabvla("OTA"), (36, 36))
        with self.assertRaises(ValueError):
            ota.tabvla("OTA-1")


class ManifestBuilderTests(unittest.TestCase):
    """MECHANISM: build_manifest gates, in order, fail-closed.
    DOCTRINE: the register is seated before the fleet checks in."""

    def test_lawful_manifest_offerable_and_seated(self):
        manifest = mint_manifest()
        self.assertTrue(manifest.offerable)
        self.assertEqual([g.name for g in manifest.gates],
                         list(ota.GATE_ORDER))
        self.assertTrue(all(g.passed for g in manifest.gates))
        self.assertEqual(
            [seat.id for seat in manifest.seats],
            ["S-001", "S-002", "S-003", "S-004", "S-005", "S-006",
             "S-067", "S-068", "S-069", "S-990"],
        )
        self.assertEqual(manifest.crown_stop.kind, "crown-stop")
        self.assertTrue(manifest.log.verify())

    def test_denied_target_refuses_whole_never_trimmed(self):
        manifest = mint_manifest(targets=["SM-A166B", "SM-S166V"])
        self.assertFalse(manifest.offerable)
        self.assertEqual(manifest.gates[0].name, "deny-list")
        self.assertFalse(manifest.gates[0].passed)
        self.assertIn("SM-S166V", manifest.gates[0].reasoning)
        # Board prints whole; no payload seat minted past the refusal.
        self.assertEqual(len(manifest.gates), len(ota.GATE_ORDER))
        self.assertEqual(
            [seat.kind for seat in manifest.seats],
            ["gate"] * 6 + ["crown-stop"],
        )
        self.assertTrue(manifest.log.verify())

    def test_every_denied_variant_refuses(self):
        for model in sorted(ota.DENYLIST):
            manifest = mint_manifest(targets=[model])
            self.assertFalse(manifest.offerable, model)
            self.assertFalse(manifest.gates[0].passed, model)

    def test_dressed_denied_target_still_refuses(self):
        manifest = mint_manifest(targets=[" sm-s166v "])
        self.assertFalse(manifest.offerable)
        self.assertFalse(manifest.gates[0].passed)

    def test_samsung_signer_claim_refuses_at_boundary(self):
        for signer in ("samsung-ota-key", "carrier-signing", "verizon-key",
                       ""):
            manifest = mint_manifest(signer_key_id=signer)
            self.assertFalse(manifest.offerable, signer)
            self.assertTrue(manifest.gates[0].passed, signer)
            self.assertEqual(manifest.gates[1].name, "signing-boundary")
            self.assertFalse(manifest.gates[1].passed, signer)
            self.assertTrue(manifest.gates[1].lift, signer)

    def test_unknown_and_empty_targets_refuse_by_silence(self):
        for targets in (["SM-A1660"], ["SM-A166L"], ["SM-G991B"], []):
            manifest = mint_manifest(targets=targets)
            self.assertFalse(manifest.offerable, targets)
            self.assertEqual(manifest.gates[2].name, "allowlist")
            self.assertFalse(manifest.gates[2].passed, targets)

    def test_package_integrity_faults_refuse(self):
        for overrides in (
            dict(package_sha256="not-a-hash"),
            dict(package_sha256="ab" * 31),
            dict(package_size=0),
            dict(package_size=-5),
            dict(signature_digest=""),
            dict(channel=""),
            dict(manifest_id=""),
        ):
            manifest = mint_manifest(**overrides)
            self.assertFalse(manifest.offerable, overrides)
            self.assertEqual(manifest.gates[3].name, "package-integrity")
            self.assertFalse(manifest.gates[3].passed, overrides)

    def test_rollout_policy_faults_refuse(self):
        for overrides in (
            dict(staged_rollout_percent=101),
            dict(staged_rollout_percent=-1),
            dict(staged_rollout_percent=True),
            dict(slot_policy="wildcard"),
            dict(build=0),
            dict(rollback_floor=-1),
            dict(rollback_index=6),  # below its own declared floor 7
        ):
            manifest = mint_manifest(**overrides)
            self.assertFalse(manifest.offerable, overrides)
            self.assertEqual(manifest.gates[4].name, "rollout-policy")
            self.assertFalse(manifest.gates[4].passed, overrides)

    def test_manifest_deterministic(self):
        first, second = mint_manifest(), mint_manifest()
        self.assertEqual(first.log.head, second.log.head)
        self.assertEqual(first.as_dict(), second.as_dict())


class ManifestValidatorTests(unittest.TestCase):
    """MECHANISM: validate_manifest re-derives; tamper breaks seats.
    DOCTRINE: a manifest is evidence, not authority."""

    def test_lawful_manifest_validates_with_bytes(self):
        manifest = mint_manifest()
        results = ota.validate_manifest(manifest, PACKAGE)
        self.assertTrue(all(g.passed for g in results),
                        [g.render() for g in results])

    def test_wrong_bytes_refuse(self):
        manifest = mint_manifest()
        results = ota.validate_manifest(manifest, b"other bytes")
        package_gate = [g for g in results
                        if g.name == "validate:package"][0]
        self.assertFalse(package_gate.passed)

    def test_tampered_offerable_flag_caught(self):
        refused = mint_manifest(targets=["SM-S166V"])
        forged = dataclasses.replace(refused, offerable=True)
        results = ota.validate_manifest(forged)
        self.assertFalse(all(g.passed for g in results))

    def test_tampered_targets_caught(self):
        manifest = mint_manifest()
        forged = dataclasses.replace(
            manifest, targets=manifest.targets + ("SM-S166V",))
        results = ota.validate_manifest(forged)
        gate = [g for g in results
                if g.name == "validate:targets-and-signer"][0]
        self.assertFalse(gate.passed)

    def test_broken_chain_caught(self):
        manifest = mint_manifest()
        manifest.log.entries[0] = (
            manifest.log.entries[0][0], "edited payload",
            manifest.log.entries[0][2],
        )
        self.assertFalse(manifest.log.verify())
        results = ota.validate_manifest(manifest)
        gate = [g for g in results
                if g.name == "validate:seats-and-chain"][0]
        self.assertFalse(gate.passed)


class UpdateCheckTests(unittest.TestCase):
    """MECHANISM: check_update -- OFFER / HOLD / REFUSED with coordinates.
    DOCTRINE: the server offers; the device verifies; compulsion is a
    client-policy seat inside the consenting fleet, never claimed here."""

    def test_lawful_test_unit_offered_inactive_slot(self):
        decision = ota.check_update(profile(), mint_manifest())
        self.assertEqual(decision.verdict, "OFFER")
        self.assertTrue(decision.offer)
        self.assertEqual(decision.target_slot, "b")  # running a -> write b
        self.assertEqual(decision.lift, "")
        self.assertTrue(decision.log.verify())
        self.assertEqual(len(decision.gates), len(ota.GATE_ORDER))

    def test_slot_b_offers_a(self):
        decision = ota.check_update(
            profile(current_slot="b"), mint_manifest())
        self.assertEqual(decision.target_slot, "a")

    def test_guests_offered(self):
        manifest = mint_manifest()
        for kind, model in (("avd", "AVD-GUEST"),
                            ("roadrunner-guest", "ROADRUNNER-GUEST")):
            decision = ota.check_update(
                profile(device_id=f"{kind}-01", kind=kind, model=model),
                manifest)
            self.assertEqual(decision.verdict, "OFFER", kind)

    def test_founder_handset_refused_first_by_name(self):
        # Even attested owned/consented/house-trust/unlocked -- dress
        # cannot seat SM-S166V; deny-list reads before every other gate.
        decision = ota.check_update(
            profile(model="SM-S166V"), mint_manifest())
        self.assertEqual(decision.verdict, "REFUSED")
        self.assertEqual(decision.gates[0].name, "deny-list")
        self.assertFalse(decision.gates[0].passed)
        self.assertIn("SM-S166V", decision.reasoning)
        self.assertTrue(decision.proof)
        self.assertTrue(decision.lift)
        self.assertEqual(decision.target_slot, "")

    def test_dressed_founder_model_refused(self):
        decision = ota.check_update(
            profile(model=" sm-s166v "), mint_manifest())
        self.assertEqual(decision.verdict, "REFUSED")
        self.assertFalse(decision.gates[0].passed)

    def test_locked_samsung_trust_refused_at_boundary(self):
        decision = ota.check_update(
            profile(trust_anchor="samsung", bootloader_locked=True),
            mint_manifest())
        self.assertEqual(decision.verdict, "REFUSED")
        self.assertTrue(decision.gates[0].passed)
        self.assertEqual(decision.gates[1].name, "signing-boundary")
        self.assertFalse(decision.gates[1].passed)
        self.assertIn("ownership + unlocked", decision.lift)

    def test_unowned_or_unconsented_refused(self):
        for overrides in (dict(owned=False), dict(consented=False),
                          dict(owned="yes"), dict(consented=1)):
            decision = ota.check_update(profile(**overrides),
                                        mint_manifest())
            self.assertEqual(decision.verdict, "REFUSED", overrides)
            self.assertFalse(decision.gates[1].passed, overrides)

    def test_locked_claiming_house_trust_refused(self):
        decision = ota.check_update(
            profile(bootloader_locked=True), mint_manifest())
        self.assertEqual(decision.verdict, "REFUSED")
        self.assertFalse(decision.gates[1].passed)

    def test_carrier_and_none_anchors_refused(self):
        for anchor in ("carrier", "none", "house-ish"):
            decision = ota.check_update(
                profile(trust_anchor=anchor), mint_manifest())
            self.assertEqual(decision.verdict, "REFUSED", anchor)
            self.assertFalse(decision.gates[1].passed, anchor)

    def test_unknown_model_and_kind_crossing_refused(self):
        for overrides in (
            dict(model="SM-A1660"),
            dict(model="SM-G991B"),
            dict(kind="avd", model="SM-A166B"),       # guest dress
            dict(kind="handset", model="AVD-GUEST"),  # handset dress
            dict(kind="emulator", model="AVD-GUEST"),
        ):
            decision = ota.check_update(profile(**overrides),
                                        mint_manifest())
            self.assertEqual(decision.verdict, "REFUSED", overrides)
            self.assertFalse(decision.gates[2].passed, overrides)

    def test_manifest_not_naming_target_refused(self):
        manifest = mint_manifest(targets=["SM-A166E"])
        decision = ota.check_update(profile(), manifest)
        self.assertEqual(decision.verdict, "REFUSED")
        self.assertFalse(decision.gates[3].passed)

    def test_refused_manifest_offers_nothing(self):
        manifest = mint_manifest(targets=["SM-S166V"])
        decision = ota.check_update(profile(), manifest)
        self.assertEqual(decision.verdict, "REFUSED")
        self.assertFalse(decision.gates[3].passed)

    def test_downgrade_refused(self):
        decision = ota.check_update(
            profile(current_build=20270101), mint_manifest())
        self.assertEqual(decision.verdict, "REFUSED")
        self.assertFalse(decision.gates[4].passed)
        self.assertIn("downgrade", decision.reasoning)

    def test_rollback_regression_refused(self):
        decision = ota.check_update(
            profile(rollback_index=9), mint_manifest())
        self.assertEqual(decision.verdict, "REFUSED")
        self.assertFalse(decision.gates[4].passed)
        self.assertIn("rollback", decision.reasoning)

    def test_already_current_holds(self):
        decision = ota.check_update(
            profile(current_build=20261222), mint_manifest())
        self.assertEqual(decision.verdict, "HOLD")
        self.assertFalse(decision.offer)
        self.assertTrue(decision.lift)

    def test_staged_cohort_holds_outside_percent(self):
        manifest = mint_manifest(staged_rollout_percent=0)
        decision = ota.check_update(profile(), manifest)
        self.assertEqual(decision.verdict, "HOLD")
        self.assertIsNotNone(decision.bucket)
        self.assertTrue(decision.lift)

    def test_cohort_bucket_deterministic_and_bounded(self):
        bucket = ota.cohort_bucket("test-unit-b-01",
                                   "house-ota-test-2026-12-22")
        self.assertEqual(
            bucket,
            ota.cohort_bucket("test-unit-b-01",
                              "house-ota-test-2026-12-22"))
        self.assertTrue(0 <= bucket <= 99)
        # Widening admits in order: bucket < percent is monotone in percent.
        for percent in range(0, 101):
            if bucket < percent:
                self.assertTrue(bucket < min(100, percent + 1))

    def test_guest_snapshot_policy_seats(self):
        manifest = mint_manifest(slot_policy="guest-snapshot",
                                 targets=["AVD-GUEST"])
        guest = profile(device_id="avd-01", kind="avd", model="AVD-GUEST",
                        current_slot="guest")
        decision = ota.check_update(guest, manifest)
        self.assertEqual(decision.verdict, "OFFER")
        self.assertEqual(decision.target_slot, "guest")
        # The same manifest naming a handset target still refuses the
        # handset at the slot seat.
        handset_manifest = mint_manifest(slot_policy="guest-snapshot",
                                         targets=["SM-A166B"])
        decision = ota.check_update(profile(), handset_manifest)
        self.assertEqual(decision.verdict, "REFUSED")

    def test_every_refusal_carries_reasoning_proof_lift(self):
        manifest = mint_manifest()
        profiles = (
            profile(model="SM-S166V"),
            profile(trust_anchor="samsung", bootloader_locked=True),
            profile(owned=False),
            profile(model="SM-A1660"),
            profile(current_build=20270101),
        )
        for prof in profiles:
            decision = ota.check_update(prof, manifest)
            self.assertEqual(decision.verdict, "REFUSED")
            self.assertTrue(decision.reasoning)
            self.assertTrue(decision.proof)
            self.assertTrue(decision.lift)
            for gate in decision.gates:
                self.assertTrue(gate.reasoning, gate.name)
                self.assertTrue(gate.proof, gate.name)


class HandlerAndTripleLockTests(unittest.TestCase):
    """MECHANISM: dry-run handler plan; serve_offer triple lock.
    DOCTRINE: built is not wired, and wired is not armed."""

    def _request(self, **overrides):
        request = dict(
            manifest_id="house-ota-test-2026-12-22",
            device_id="test-unit-b-01", kind="handset", model="SM-A166B",
            owned=True, consented=True, trust_anchor="house",
            bootloader_locked=False, current_build=20261201,
            current_slot="a", rollback_index=7,
        )
        request.update(overrides)
        return request

    def test_dry_run_handler_offer_plan_serves_nothing(self):
        register = {"house-ota-test-2026-12-22": mint_manifest()}
        plan = ota.dry_run_handler(self._request(), register)
        self.assertEqual(plan["verdict"], "OFFER")
        self.assertTrue(plan["dry_run"])
        self.assertFalse(plan["served"])
        self.assertEqual(plan["would_serve"]["package_sha256"], PACKAGE_SHA)
        self.assertNotIn("package_bytes", plan["would_serve"])

    def test_dry_run_handler_refuses_unknown_manifest(self):
        with self.assertRaises(ota.GateRefusal):
            ota.dry_run_handler(self._request(manifest_id="nope"), {})

    def test_dry_run_handler_refuses_missing_attestation(self):
        register = {"house-ota-test-2026-12-22": mint_manifest()}
        request = self._request()
        del request["consented"]
        with self.assertRaises(ota.GateRefusal) as caught:
            ota.dry_run_handler(request, register)
        self.assertTrue(caught.exception.lift)

    def test_serve_offer_triple_lock(self):
        manifest = mint_manifest()
        decision = ota.check_update(profile(), manifest)
        self.assertEqual(decision.verdict, "OFFER")

        class Executor:
            def serve(self, manifest_, decision_):
                return "receipt-93"

        # Each lock missing in turn refuses whole.
        with self.assertRaises(ota.GateRefusal):
            ota.serve_offer(manifest, decision, armed=False,
                            executor=Executor())
        with self.assertRaises(ota.GateRefusal):
            ota.serve_offer(manifest, decision, armed=True, executor=None)
        with self.assertRaises(ota.GateRefusal):
            ota.serve_offer(manifest, decision, armed="yes",
                            executor=Executor())
        hold = ota.check_update(
            profile(current_build=20261222), manifest)
        with self.assertRaises(ota.GateRefusal):
            ota.serve_offer(manifest, hold, armed=True,
                            executor=Executor())
        # All three locks seated: delegates, chains the receipt.
        result = ota.serve_offer(manifest, decision, armed=True,
                                 executor=Executor())
        self.assertTrue(result["served"])
        self.assertEqual(result["receipt"], "receipt-93")
        self.assertTrue(decision.log.verify())


class BoundaryAndAbsenceTests(unittest.TestCase):
    """MECHANISM: boundary ops refuse unconditionally; network /
    impersonation / bypass code is absent from the source, asserted.
    DOCTRINE: the absence is the guarantee."""

    def test_house_boundary_ops_refuse(self):
        for op in sorted(ota.BOUNDARY_OPS):
            with self.assertRaises(ota.BoundaryRefusal, msg=op):
                ota.request_boundary_op(op)

    def test_ota_boundary_ops_refuse_with_lift_seat(self):
        for op in sorted(ota.OTA_BOUNDARY_OPS):
            with self.assertRaises(ota.BoundaryRefusal, msg=op) as caught:
                ota.request_boundary_op(op)
            self.assertTrue(caught.exception.reasoning, op)
            self.assertTrue(caught.exception.proof, op)
            self.assertIn("ownership", caught.exception.lift, op)

    def test_unknown_op_improvises_nothing(self):
        with self.assertRaises(ValueError):
            ota.request_boundary_op("serve_everyone")

    def test_allowlist_denylist_seats_exact(self):
        self.assertEqual(ota.ALLOWLIST,
                         frozenset({"SM-A166B", "SM-A166E", "SM-A166M"}))
        self.assertIn("SM-S166V", ota.DENYLIST)
        self.assertFalse(ota.ALLOWLIST & ota.DENYLIST)
        self.assertEqual(ota.FOUNDER_MODEL, "SM-S166V")

    def test_source_holds_no_network_or_bypass_code(self):
        source = _MODULE_PATH.read_text(encoding="utf-8")
        tree = ast.parse(source)
        imported = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(alias.name.split(".")[0]
                                for alias in node.names)
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imported.add(node.module.split(".")[0])
        # Stdlib decision furniture only: no network, shell, or transport.
        self.assertEqual(imported, {"hashlib", "dataclasses", "typing",
                                    "__future__"})
        banned_calls = {"connect", "bind", "listen", "serve_forever",
                        "urlopen", "system", "popen", "exec", "eval"}
        called = {
            node.func.attr for node in ast.walk(tree)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
        }
        self.assertFalse(called & banned_calls,
                         f"banned call seats present: {called & banned_calls}")
        # No endpoint dress: no URLs, no hostnames, no Samsung endpoint
        # impersonation furniture anywhere in the source.
        for token in ("http://", "https://", "://", ".com", ".net",
                      "fota-cloud", "ospserver"):
            self.assertNotIn(token, source, token)

    def test_invocation_byte_exact_and_not_seated_printed(self):
        source = _MODULE_PATH.read_text(encoding="utf-8")
        self.assertIn("All Rights Reserved without Prejudice.\n"
                      "Under the Authority of the Living Man, standing "
                      "in his Reservation.", source)
        self.assertTrue(ota.NOT_SEATED)
        for seat in ota.NOT_SEATED:
            self.assertIn("NOT-SEATED", seat)
            self.assertIn("lift:", seat)

    def test_main_board_runs_dry(self):
        self.assertEqual(ota.main([]), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
