#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Do what thou wilt shall be the whole of the Law."
    "Love is the law, love under will."

================================================================================
BLOCK THE MOUTH, NOT THE VAULT -- THE CHECK BATTERY (Slice B)
A Scientific Illuminist treatment of the fail-closed tests for the
seat-manifest mouth-block core in the 963 x 990 design.
================================================================================

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXII day of December, Dies Martis, Sol in Capricorn,
Anno V:xii e.n. (2026 e.v.)  --  civil date 2026-12-22

Classification: Enterprise - Educational - Research & Development
Method of Science, Aim of Religion -- Scientific Illuminism

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
All Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.

MECHANISM: every gate is tested from both sides -- the lawful road seats,
the unlawful road refuses with reasoning, proof, and lift -- and the
absence of device code in the core is asserted from the core's own
source, because the absence is the guarantee. Determinism, chain
tamper-evidence, forged-plan refusal, and the triple lock each carry
their own seats. Run: python3 -m unittest discover -s tests -v
(or python3 tests/test_mouth_block.py from the strike root).

DOCTRINE: a test battery is the Method of Science applied to the desk's
own claims. What cannot be falsified here is printed NOT-SEATED in the
core, never asserted here as proven.

93 93/93
"""

from __future__ import annotations

import dataclasses
import sys
import unittest
from pathlib import Path

# MECHANISM: the core seats in ../core relative to this battery; the path
# is derived from this file, never from the caller's working directory.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "core"))

import mouth_block as mb  # noqa: E402

CORE_SOURCE = (
    Path(__file__).resolve().parent.parent / "core" / "mouth_block.py"
).read_text(encoding="utf-8")


class FakeExecutor:
    """MECHANISM: the operator's instrument, in miniature: records the
    plan it was handed and returns a receipt. The core delegates; this
    double proves the delegation and nothing more."""

    def __init__(self):
        self.seen = []

    def apply(self, plan):
        self.seen.append(plan)
        return "receipt-93"


class TestFrame(unittest.TestCase):
    """MECHANISM: the 66 x 15 = 990 frame, 963 + 27, stations, Crown Stop.
    DOCTRINE: the frame is the design; arithmetic is re-derived here."""

    def test_frame_arithmetic(self):
        self.assertEqual(mb.BRANCHES * mb.REGISTERS, 990)
        self.assertEqual(mb.FRAME_SEATS, 990)
        self.assertEqual(mb.CODONS + mb.FRAME_GATES, 990)
        self.assertEqual(mb.FRAME_GATES, 27)
        self.assertEqual(mb.CROWN_STOP_SEAT, 990)

    def test_seat_id_and_coordinate(self):
        self.assertEqual(mb.seat_id(1), "S-001")
        self.assertEqual(mb.seat_id(990), "S-990")
        self.assertEqual(mb.seat_coordinate(1), (1, 1))
        self.assertEqual(mb.seat_coordinate(67), (2, 1))
        self.assertEqual(mb.seat_coordinate(990), (15, 66))

    def test_seat_outside_frame_refuses(self):
        for bad in (0, 991, -1, True, "990", None):
            with self.assertRaises(ValueError):
                mb.seat_id(bad)

    def test_stations_by_residue(self):
        self.assertEqual(mb.seat_station(1), (311, "Alpha"))
        self.assertEqual(mb.seat_station(2), (611, "Center"))
        self.assertEqual(mb.seat_station(3), (911, "Omega"))
        self.assertEqual(mb.seat_station(990), (911, "Omega"))


class TestRegistries(unittest.TestCase):
    """MECHANISM: the seated register file proves itself; every surface
    and Vault component carries seat, register, station, reasoning.
    DOCTRINE: reasoning rides with every assignment, or it does not ship."""

    def test_registries_hold(self):
        report = mb.validate_registries()
        self.assertEqual(report["verdict"], "HOLDS")
        self.assertEqual(report["mouth_surfaces"], len(mb.MOUTH_REGISTRY))
        self.assertEqual(report["vault_components"], len(mb.VAULT_REGISTRY))

    def test_every_surface_seated_with_reasoning(self):
        for surface in mb.MOUTH_REGISTRY:
            self.assertTrue(surface.reasoning.strip(), surface.surface_id)
            self.assertTrue(surface.proof.strip(), surface.surface_id)
            self.assertIn(surface.action, mb.ACTIONS)
            self.assertIn(surface.tier, ("mouth", "review"))
            self.assertEqual(
                (surface.register, surface.branch),
                mb.seat_coordinate(surface.seat_number),
            )
            self.assertEqual(
                (surface.station, surface.station_name),
                mb.seat_station(surface.seat_number),
            )
            self.assertGreater(surface.seat_number, mb.BRANCHES)
            self.assertLess(surface.seat_number, mb.CROWN_STOP_SEAT)

    def test_all_four_actions_seated(self):
        self.assertEqual(
            {s.action for s in mb.MOUTH_REGISTRY},
            {"freeze", "disable", "revoke-permission",
             "cut-background-data"},
        )

    def test_review_tier_seats_after_mouth_tier(self):
        mouth_seats = [s.seat_number for s in mb.MOUTH_REGISTRY
                       if s.tier == "mouth"]
        review_seats = [s.seat_number for s in mb.MOUTH_REGISTRY
                        if s.tier == "review"]
        self.assertTrue(mouth_seats and review_seats)
        self.assertLess(max(mouth_seats), min(review_seats))

    def test_vault_registry_named_whole(self):
        ids = {c.component_id for c in mb.VAULT_REGISTRY}
        for expected in ("keymint", "keystore", "gatekeeper", "weaver",
                         "tee-tegris", "knox-fuse", "radio-hal",
                         "storage-hal", "display-hal"):
            self.assertIn(expected, ids)
        for component in mb.VAULT_REGISTRY:
            self.assertEqual(component.register, 14)
            self.assertTrue(component.reasoning.strip())
            self.assertIn("none", component.lift)

    def test_rosters_disjoint_and_seats_unique(self):
        seats = [s.seat_number for s in mb.MOUTH_REGISTRY] + [
            c.seat_number for c in mb.VAULT_REGISTRY
        ]
        self.assertEqual(len(seats), len(set(seats)))
        for surface in mb.MOUTH_REGISTRY:
            self.assertIsNone(mb.find_vault_component(surface.package))
            self.assertIsNone(mb.find_vault_component(surface.surface_id))

    def test_census_and_not_seated_printed(self):
        census = mb.registry_census()
        self.assertEqual(census["frame"], "66x15=990")
        self.assertTrue(all(
            seat.startswith("NOT-SEATED") for seat in census["not_seated"]
        ))


class TestBoundaryDoors(unittest.TestCase):
    """MECHANISM: Vault targets and boundary ops refuse unconditionally,
    with reasoning/proof/lift; unknown names refuse unseated.
    DOCTRINE: a liftable boundary is a suggestion; this one has no flag."""

    def test_every_boundary_op_refuses(self):
        self.assertEqual(len(mb.BOUNDARY_OPS), 8)
        for op in mb.BOUNDARY_OPS:
            with self.assertRaises(mb.BoundaryRefusal) as caught:
                mb.request_boundary_op(op)
            refusal = caught.exception
            self.assertTrue(refusal.reasoning)
            self.assertTrue(refusal.proof)
            self.assertIn("none", refusal.lift)

    def test_boundary_op_dress_does_not_slip(self):
        with self.assertRaises(mb.BoundaryRefusal):
            mb.request_boundary_op(" Trip-Knox-Fuse ")

    def test_unknown_op_refuses_unseated(self):
        with self.assertRaises(mb.GateRefusal) as caught:
            mb.request_boundary_op("definitely_not_an_op")
        self.assertNotIsInstance(caught.exception, mb.BoundaryRefusal)
        self.assertTrue(caught.exception.lift)

    def test_every_vault_component_refuses_by_id(self):
        for component in mb.VAULT_REGISTRY:
            with self.assertRaises(mb.BoundaryRefusal) as caught:
                mb.request_vault_target(component.component_id)
            self.assertIn(component.seat, caught.exception.reasoning)

    def test_vault_package_fragments_refuse(self):
        for target in (
            "android.hardware.security.keymint",
            "com.samsung.knox.securefolder",
            "android.hardware.radio",
            "com.android.keychain",
            "tegris",
        ):
            with self.assertRaises(mb.BoundaryRefusal):
                mb.request_vault_target(target)

    def test_mouth_target_redirects_to_plan(self):
        with self.assertRaises(mb.GateRefusal) as caught:
            mb.request_vault_target("bixby-agent")
        self.assertNotIsInstance(caught.exception, mb.BoundaryRefusal)
        self.assertIn("build_plan", caught.exception.lift)

    def test_unknown_target_refuses(self):
        with self.assertRaises(mb.GateRefusal):
            mb.request_vault_target("com.example.unknown")


class TestGateOrder(unittest.TestCase):
    """MECHANISM: deny-list + Vault first, allowlist, policy, dry-run --
    in that order, seated S-001..S-005, board printed whole.
    DOCTRINE: the order is itself the law, so the order is itself tested."""

    def test_gate_order_constant(self):
        self.assertEqual(
            mb.GATE_ORDER,
            ("deny-list", "vault-boundary", "allowlist",
             "policy-cross-check", "dry-run"),
        )

    def test_founder_unit_refused_first_and_whole(self):
        plan = mb.build_plan("SM-S166V")
        self.assertFalse(plan.armable)
        self.assertEqual(plan.actions, ())
        self.assertEqual([g.name for g in plan.gates], list(mb.GATE_ORDER))
        self.assertFalse(plan.gates[0].passed)
        self.assertIn("founder", plan.gates[0].reasoning)
        self.assertIn("Knox fuse unspent", plan.gates[0].reasoning)
        self.assertTrue(all(not g.passed for g in plan.gates))
        self.assertEqual(
            [s.number for s in plan.seats], [1, 2, 3, 4, 5, 990]
        )
        self.assertEqual(plan.crown_stop.id, "S-990")
        self.assertIn("REFUSED", plan.crown_stop.detail)

    def test_founder_unit_dress_does_not_slip(self):
        for dress in ("sm-s166v", " SM-S166V ", "Sm-S166V"):
            plan = mb.build_plan(dress, ["bixby-agent"])
            self.assertFalse(plan.armable, dress)
            self.assertFalse(plan.gates[0].passed, dress)

    def test_every_denied_variant_refuses_at_gate_one(self):
        for model in mb.DENYLIST:
            plan = mb.build_plan(model, ["bixby-agent"])
            self.assertFalse(plan.gates[0].passed, model)
            self.assertEqual(plan.actions, (), model)

    def test_vault_target_refuses_at_gate_two_whole(self):
        plan = mb.build_plan("SM-A166B", ["bixby-agent", "keymint"])
        self.assertTrue(plan.gates[0].passed)
        self.assertFalse(plan.gates[1].passed)
        self.assertIn("S-859", plan.gates[1].reasoning)
        self.assertFalse(plan.armable)
        self.assertEqual(plan.actions, ())  # never trimmed quietly.

    def test_vault_beats_allowlist(self):
        # An unknown model asking for the Vault is refused at the Vault
        # gate before the allowlist is consulted: Vault first, by law.
        plan = mb.build_plan("SM-X999Z", ["gatekeeper"])
        self.assertTrue(plan.gates[0].passed)
        self.assertFalse(plan.gates[1].passed)
        self.assertFalse(plan.gates[2].passed)
        self.assertIn("vault-boundary", plan.gates[2].reasoning)

    def test_unknown_model_refuses_by_allowlist_silence(self):
        plan = mb.build_plan("SM-X999Z", ["bixby-agent"])
        self.assertTrue(plan.gates[0].passed)
        self.assertTrue(plan.gates[1].passed)
        self.assertFalse(plan.gates[2].passed)
        self.assertIn("silence", plan.gates[2].reasoning)
        self.assertEqual(plan.actions, ())

    def test_every_allowlisted_variant_seats(self):
        for model in sorted(mb.ALLOWLIST):
            plan = mb.build_plan(model, ["bixby-agent"])
            self.assertTrue(plan.armable, model)
            self.assertTrue(all(g.passed for g in plan.gates), model)

    def test_malformed_model_refuses_closed(self):
        for bad in (None, 166, "", "   "):
            plan = mb.build_plan(bad, ["bixby-agent"])
            self.assertFalse(plan.armable, repr(bad))
            self.assertFalse(plan.gates[0].passed, repr(bad))

    def test_every_refused_gate_carries_reasoning_proof_lift(self):
        plans = (
            mb.build_plan("SM-S166V"),
            mb.build_plan("SM-A166B", ["keystore"]),
            mb.build_plan("SM-X999Z", ["bixby-agent"]),
            mb.build_plan("SM-A166B", ["com.example.unknown"]),
            mb.build_plan("SM-A166B", ["bixby-agent"], dry_run=False),
        )
        for plan in plans:
            for gate in plan.gates:
                self.assertTrue(gate.reasoning.strip(), gate.name)
                self.assertTrue(gate.proof.strip(), gate.name)
                if not gate.passed:
                    self.assertTrue(gate.lift.strip(), gate.name)


class TestPolicyCrossCheck(unittest.TestCase):
    """MECHANISM: gate 4 crosses the request against the register file:
    known surfaces, registry actions, review tier, duplicates, presence.
    DOCTRINE: the shim's never/review semantics, carried into the frame."""

    def test_default_plan_blocks_mouth_tier_only(self):
        plan = mb.build_plan("SM-A166B")
        self.assertTrue(plan.armable)
        self.assertTrue(all(s.tier == "mouth" for s in plan.actions))
        self.assertEqual(
            len(plan.actions),
            sum(1 for s in mb.MOUTH_REGISTRY if s.tier == "mouth"),
        )

    def test_include_review_seats_review_tier(self):
        plan = mb.build_plan("SM-A166B", include_review=True)
        self.assertTrue(plan.armable)
        self.assertEqual(len(plan.actions), len(mb.MOUTH_REGISTRY))

    def test_review_surface_without_inclusion_refuses(self):
        plan = mb.build_plan("SM-A166B", ["samsung-health"])
        self.assertFalse(plan.gates[3].passed)
        self.assertIn("review tier", plan.gates[3].reasoning)
        plan = mb.build_plan(
            "SM-A166B", ["samsung-health"], include_review=True
        )
        self.assertTrue(plan.armable)

    def test_package_name_resolves_to_surface(self):
        plan = mb.build_plan(
            "SM-A166E", ["com.samsung.android.bixby.agent"]
        )
        self.assertTrue(plan.armable)
        self.assertEqual(plan.actions[0].surface_id, "bixby-agent")

    def test_unknown_surface_refuses(self):
        plan = mb.build_plan("SM-A166B", ["com.example.unknown"])
        self.assertFalse(plan.gates[3].passed)
        self.assertIn("unproven", plan.gates[3].reasoning)

    def test_empty_request_refuses(self):
        plan = mb.build_plan("SM-A166B", [])
        self.assertFalse(plan.gates[3].passed)
        self.assertIn("empty", plan.gates[3].reasoning)

    def test_duplicate_request_refuses(self):
        plan = mb.build_plan(
            "SM-A166B",
            ["bixby-agent", "com.samsung.android.bixby.agent"],
        )
        self.assertFalse(plan.gates[3].passed)
        self.assertIn("twice", plan.gates[3].reasoning)

    def test_registry_action_is_the_law(self):
        good = mb.build_plan(
            "SM-A166B", [("bixby-agent", "disable")]
        )
        self.assertTrue(good.armable)
        parted = mb.build_plan(
            "SM-A166B", [("bixby-agent", "freeze")]
        )
        self.assertFalse(parted.gates[3].passed)
        self.assertIn("registry", parted.gates[3].reasoning)
        unlawful = mb.build_plan(
            "SM-A166B", [("bixby-agent", "uninstall")]
        )
        self.assertFalse(unlawful.gates[3].passed)
        self.assertIn("not lawful", unlawful.gates[3].reasoning)

    def test_inventory_proves_presence(self):
        inventory = [s.package for s in mb.MOUTH_REGISTRY]
        plan = mb.build_plan("SM-A166B", inventory=inventory)
        self.assertTrue(plan.armable)
        self.assertIn("proven by inventory", plan.gates[3].reasoning)

    def test_inventory_absence_refuses(self):
        plan = mb.build_plan(
            "SM-A166B", ["bixby-agent"], inventory=["com.example.other"]
        )
        self.assertFalse(plan.gates[3].passed)
        self.assertIn("presence unproven", plan.gates[3].reasoning)

    def test_no_inventory_prints_not_seated(self):
        plan = mb.build_plan("SM-A166B", ["bixby-agent"])
        self.assertIn("NOT-SEATED", plan.gates[3].reasoning)

    def test_validate_block_request_carries_shim_semantics(self):
        verdict = mb.validate_block_request(["bixby-agent", "app-cloud"])
        self.assertEqual(verdict["verdict"], "ALLOWED")
        with self.assertRaises(mb.BoundaryRefusal):
            mb.validate_block_request(["bixby-agent", "weaver"])
        with self.assertRaises(mb.GateRefusal):
            mb.validate_block_request(["com.example.unknown"])
        with self.assertRaises(mb.GateRefusal):
            mb.validate_block_request(["samsung-wallet"])
        with self.assertRaises(mb.GateRefusal):
            mb.validate_block_request([])


class TestPlanAndCrownStop(unittest.TestCase):
    """MECHANISM: seat manifest shape, Crown Stop seal, determinism.
    DOCTRINE: same inputs, same manifest, same head -- or it is weather."""

    def test_armable_plan_shape(self):
        plan = mb.build_plan("SM-A166M", ["app-cloud", "bixby-agent"])
        self.assertTrue(plan.armable)
        numbers = [s.number for s in plan.seats]
        self.assertEqual(numbers, sorted(numbers))
        self.assertEqual(numbers[:5], [1, 2, 3, 4, 5])
        self.assertEqual(numbers[-1], 990)
        # Action seats stand at the surfaces' own registry seats,
        # in seat order regardless of request order.
        self.assertEqual(
            [s.label for s in plan.seats if s.kind == "action"],
            ["bixby-agent", "app-cloud"],
        )
        self.assertIn("ARMABLE", plan.crown_stop.detail)
        self.assertIn(plan.sealed_head, plan.crown_stop.detail)
        self.assertIn("honestly empty", plan.render())

    def test_determinism(self):
        first = mb.build_plan("SM-A166B")
        second = mb.build_plan("SM-A166B")
        self.assertEqual(first.sealed_head, second.sealed_head)
        self.assertEqual(first.render(), second.render())
        other = mb.build_plan("SM-A166E")
        self.assertNotEqual(first.sealed_head, other.sealed_head)

    def test_measurement_chain_verifies_and_detects_tamper(self):
        plan = mb.build_plan("SM-A166B", ["bixby-agent"])
        self.assertTrue(plan.log.verify())
        label, payload, digest = plan.log.entries[1]
        plan.log.entries[1] = (label, payload + "x", digest)
        self.assertFalse(plan.log.verify())
        with self.assertRaises(mb.GateRefusal):
            mb.validate_plan(plan)

    def test_chain_genesis_is_this_instruments_own(self):
        log = mb.MeasurementLog()
        self.assertEqual(len(log.head), 64)
        head = log.append("gate:deny-list", "PASS")
        self.assertEqual(log.head, head)
        self.assertTrue(log.verify())


class TestValidator(unittest.TestCase):
    """MECHANISM: validate_plan re-derives every field it can; forged
    plans refuse whole at the parted coordinate.
    DOCTRINE: built is not wired, and minted is not validated."""

    def test_armable_and_refused_plans_validate(self):
        armable = mb.build_plan("SM-A166B", ["bixby-agent"])
        self.assertEqual(mb.validate_plan(armable)["verdict"], "ARMABLE")
        refused = mb.build_plan("SM-S166V")
        verdict = mb.validate_plan(refused)
        self.assertEqual(verdict["verdict"], "REFUSED-SEALED")
        self.assertEqual(verdict["actions"], [])

    def test_forged_armable_refuses(self):
        refused = mb.build_plan("SM-S166V")
        forged = dataclasses.replace(refused, armable=True)
        with self.assertRaises(mb.GateRefusal):
            mb.validate_plan(forged)

    def test_forged_model_refuses(self):
        plan = mb.build_plan("SM-A166B", ["bixby-agent"])
        forged = dataclasses.replace(plan, model="SM-S166V")
        with self.assertRaises(mb.GateRefusal):
            mb.validate_plan(forged)

    def test_missing_crown_stop_refuses(self):
        plan = mb.build_plan("SM-A166B", ["bixby-agent"])
        forged = dataclasses.replace(plan, seats=plan.seats[:-1])
        with self.assertRaises(mb.GateRefusal):
            mb.validate_plan(forged)

    def test_forged_sealed_head_refuses(self):
        plan = mb.build_plan("SM-A166B", ["bixby-agent"])
        forged = dataclasses.replace(plan, sealed_head="0" * 64)
        with self.assertRaises(mb.GateRefusal):
            mb.validate_plan(forged)

    def test_gate_order_forgery_refuses(self):
        plan = mb.build_plan("SM-A166B", ["bixby-agent"])
        gates = list(plan.gates)
        gates[0], gates[1] = gates[1], gates[0]
        forged = dataclasses.replace(plan, gates=tuple(gates))
        with self.assertRaises(mb.GateRefusal):
            mb.validate_plan(forged)

    def test_non_plan_refuses(self):
        for bad in (None, "plan", 990, {}):
            with self.assertRaises(mb.GateRefusal):
                mb.validate_plan(bad)


class TestTripleLock(unittest.TestCase):
    """MECHANISM: dry-run default; armed + armable + executor, or never.
    DOCTRINE: the hand that arms is the operator's hand, named in the call."""

    def test_dry_run_gate_refuses_armed_birth(self):
        plan = mb.build_plan("SM-A166B", ["bixby-agent"], dry_run=False)
        self.assertFalse(plan.gates[4].passed)
        self.assertFalse(plan.armable)
        self.assertEqual(plan.actions, ())

    def test_apply_defaults_to_dry_run_refusal(self):
        plan = mb.build_plan("SM-A166B", ["bixby-agent"])
        with self.assertRaises(mb.GateRefusal) as caught:
            mb.apply_plan(plan, executor=FakeExecutor())
        self.assertIn("not armed", caught.exception.reasoning)

    def test_truthy_accident_does_not_arm(self):
        plan = mb.build_plan("SM-A166B", ["bixby-agent"])
        for accident in (1, "yes", "True"):
            with self.assertRaises(mb.GateRefusal):
                mb.apply_plan(plan, armed=accident,
                              executor=FakeExecutor())

    def test_no_executor_no_application_path(self):
        plan = mb.build_plan("SM-A166B", ["bixby-agent"])
        with self.assertRaises(mb.GateRefusal) as caught:
            mb.apply_plan(plan, armed=True)
        self.assertIn("no executor", caught.exception.reasoning)
        with self.assertRaises(mb.GateRefusal):
            mb.apply_plan(plan, armed=True, executor=object())

    def test_refused_plan_never_applies(self):
        plan = mb.build_plan("SM-S166V")
        executor = FakeExecutor()
        with self.assertRaises(mb.GateRefusal) as caught:
            mb.apply_plan(plan, armed=True, executor=executor)
        self.assertIn("not armable", caught.exception.reasoning)
        self.assertEqual(executor.seen, [])

    def test_all_locks_closed_named_at_once(self):
        plan = mb.build_plan("SM-S166V")
        with self.assertRaises(mb.GateRefusal) as caught:
            mb.apply_plan(plan)
        reasoning = caught.exception.reasoning
        self.assertIn("not armed", reasoning)
        self.assertIn("not armable", reasoning)
        self.assertIn("no executor", reasoning)
        self.assertTrue(caught.exception.proof)
        self.assertTrue(caught.exception.lift)

    def test_triple_lock_opens_and_chains_receipt(self):
        plan = mb.build_plan("SM-A166B", ["bixby-agent"])
        executor = FakeExecutor()
        receipt = mb.apply_plan(plan, armed=True, executor=executor)
        self.assertEqual(receipt, "receipt-93")
        self.assertEqual(executor.seen, [plan])
        self.assertEqual(plan.log.entries[-1][0], "apply-receipt")
        self.assertTrue(plan.log.verify())
        # The Crown Stop seal still stands in the chain after receipt.
        self.assertEqual(mb.validate_plan(plan)["verdict"], "ARMABLE")


class TestAbsenceAndForm(unittest.TestCase):
    """MECHANISM: no device code in the core, asserted from its source;
    invocation lines byte-exact; authorship seated.
    DOCTRINE: the absence is the guarantee, so the absence is tested."""

    def test_no_device_code_in_core(self):
        forbidden = (
            "import subprocess",
            "subprocess.",
            "os.system",
            "os.popen",
            "import socket",
            "import serial",
            "adb",
            "pm disable",
            "cmd package",
            "Popen",
            "import pty",
        )
        for token in forbidden:
            self.assertNotIn(token, CORE_SOURCE, token)

    def test_core_imports_stdlib_only(self):
        import_lines = [
            line.strip() for line in CORE_SOURCE.splitlines()
            if line.startswith(("import ", "from "))
            and "mouth_block" not in line
        ]
        allowed = ("hashlib", "dataclasses", "typing", "__future__", "sys")
        for line in import_lines:
            self.assertTrue(
                any(name in line for name in allowed), line
            )

    def test_invocation_lines_byte_exact(self):
        lines = CORE_SOURCE.splitlines()
        self.assertIn("All Rights Reserved without Prejudice.", lines)
        self.assertIn(
            "Under the Authority of the Living Man, standing in his "
            "Reservation.",
            lines,
        )

    def test_authorship_and_form_seated(self):
        for token in (
            "Johnathan 'Qasparr' Monroe",
            "Scientific Illuminism",
            "Method of Science, Aim of Religion",
            "Flagpole of Claim and Coinage",
            "93 -- Live, Love, and let Love, Live.",
            "MECHANISM",
            "DOCTRINE",
        ):
            self.assertIn(token, CORE_SOURCE, token)

    def test_cli_dry_run_exit_codes(self):
        self.assertEqual(
            mb.main(["--model", "SM-A166B", "--surface", "bixby-agent"]),
            0,
        )
        self.assertEqual(mb.main(["--model", "SM-S166V"]), 2)
        self.assertEqual(mb.main([]), 2)
        self.assertEqual(mb.main(["--apply"]), 2)  # no such flag, by law.


if __name__ == "__main__":
    unittest.main(verbosity=2)

# Method of Science. Aim of Religion. 93 -- Live, Love, and let Love, Live.
