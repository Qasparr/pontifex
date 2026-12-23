#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  TEST_QIRA_TESTNET.PY — THE COURT: EVERY SEAT MEASURED, GATE HIT
#  QIRA Testnet Enclave, house build (Slice A), 2026-12-23.
#  "Method of Science, Aim of Religion." — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  MECHANISM: unittest (house precedent; pytest-collectable
#  unchanged). The four hard refusals are hit at every door
#  that could open them — constructor, flags, named roads,
#  CLI, persistence file — because a gate tested at one door
#  and trusted at the others is a claim, not a finding.
#  Adversarial cases: bool/float/str amounts, forged plans,
#  tampered journals, stale plans, cap crossed by one unit.
# ═══════════════════════════════════════════════════════════════════

import copy
import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from qira_testnet import (  # noqa: E402
    ISSUANCE_ACCOUNT, NETWORK, SYMBOL, TESTNET_CAP_TQIRA,
    GateRefusal, Plan, QiraTestnetLedger, crown_stop_seal,
    verify_crown_stop_seal)
from qira_testnet.cli import main as cli_main  # noqa: E402


def fresh(**kwargs):
    ledger = QiraTestnetLedger(**kwargs)
    ledger.open_account("alice")
    ledger.open_account("bob")
    return ledger


class TestGenesisAndAccounts(unittest.TestCase):
    def test_genesis_sealed_and_zero(self):
        ledger = QiraTestnetLedger()
        self.assertEqual(ledger.supply_tqira, 0)
        self.assertEqual(ledger.trial_balance(), 0)
        self.assertEqual(ledger.network, "testnet")
        self.assertEqual(ledger.symbol, "tQIRA")
        self.assertEqual(ledger.cap_tqira, 49_000_000)
        journal = ledger.journal()
        self.assertEqual(len(journal), 1)
        self.assertEqual(journal[0]["kind"], "genesis")
        self.assertEqual(journal[0]["crown_stop"]["seat"], "S-990")
        self.assertEqual(journal[0]["crown_stop"]["crown_stop"],
                         963)
        self.assertEqual(journal[0]["crown_stop"]["seats"], 990)
        self.assertTrue(ledger.verify())

    def test_open_account_and_duplicate_refused(self):
        ledger = fresh()
        self.assertEqual(ledger.balance("alice"), 0)
        with self.assertRaises(GateRefusal):
            ledger.open_account("alice")

    def test_reserved_and_malformed_ids_refused(self):
        ledger = QiraTestnetLedger()
        for bad in ["sys:issuance", "sys:evil", "", "has space",
                    "-leading", "x" * 65, 42, None, "tab\tid"]:
            with self.assertRaises(GateRefusal, msg=repr(bad)):
                ledger.open_account(bad)

    def test_unknown_account_refused(self):
        ledger = fresh()
        with self.assertRaises(GateRefusal):
            ledger.balance("carol")
        with self.assertRaises(GateRefusal):
            ledger.mint("carol", 10)
        with self.assertRaises(GateRefusal):
            ledger.transfer("alice", "carol", 10)

    def test_system_account_not_a_motion_seat(self):
        ledger = fresh()
        ledger.mint("alice", 100)
        with self.assertRaises(GateRefusal):
            ledger.mint(ISSUANCE_ACCOUNT, 10)
        with self.assertRaises(GateRefusal):
            ledger.transfer("alice", ISSUANCE_ACCOUNT, 10)
        with self.assertRaises(GateRefusal):
            ledger.burn(ISSUANCE_ACCOUNT, 10)


class TestMintBurnTransfer(unittest.TestCase):
    def test_mint_transfer_burn_arithmetic(self):
        ledger = fresh()
        ledger.mint("alice", 1000, memo="seed")
        self.assertEqual(ledger.balance("alice"), 1000)
        self.assertEqual(ledger.supply_tqira, 1000)
        self.assertEqual(ledger.balance(ISSUANCE_ACCOUNT), -1000)
        ledger.transfer("alice", "bob", 250)
        self.assertEqual(ledger.balance("alice"), 750)
        self.assertEqual(ledger.balance("bob"), 250)
        self.assertEqual(ledger.supply_tqira, 1000)
        ledger.burn("bob", 50)
        self.assertEqual(ledger.balance("bob"), 200)
        self.assertEqual(ledger.supply_tqira, 950)
        self.assertEqual(ledger.trial_balance(), 0)
        self.assertTrue(ledger.verify())

    def test_every_entry_sealed_and_chained(self):
        ledger = fresh()
        ledger.mint("alice", 10)
        ledger.transfer("alice", "bob", 3)
        journal = ledger.journal()
        for i, entry in enumerate(journal):
            self.assertEqual(entry["seq"], i)
            self.assertEqual(entry["network"], NETWORK)
            self.assertEqual(entry["symbol"], SYMBOL)
            self.assertEqual(entry["crown_stop"]["seat"],
                             "S-990")
            payload = {k: entry[k] for k in
                       ("kind", "postings", "memo", "meta",
                        "seq", "tick", "network", "symbol")}
            self.assertTrue(verify_crown_stop_seal(
                payload, entry["crown_stop"]))
            if i:
                self.assertEqual(entry["prev_hash"],
                                 journal[i - 1]["hash"])
            total = sum(d for _, d in entry["postings"])
            self.assertEqual(total, 0)

    def test_amount_coercion_refused(self):
        ledger = fresh()
        for bad in [True, 1.0, "100", 0, -5, None, 10.5]:
            with self.assertRaises(GateRefusal, msg=repr(bad)):
                ledger.mint("alice", bad)
            with self.assertRaises(GateRefusal, msg=repr(bad)):
                ledger.transfer("alice", "bob", bad)

    def test_insufficient_funds_refused(self):
        ledger = fresh()
        ledger.mint("alice", 10)
        with self.assertRaises(GateRefusal):
            ledger.transfer("alice", "bob", 11)
        with self.assertRaises(GateRefusal):
            ledger.burn("alice", 11)
        self.assertEqual(ledger.balance("alice"), 10)

    def test_self_transfer_refused(self):
        ledger = fresh()
        ledger.mint("alice", 10)
        with self.assertRaises(GateRefusal):
            ledger.transfer("alice", "alice", 1)

    def test_cap_binds_by_the_unit(self):
        ledger = fresh(cap_tqira=100)
        ledger.mint("alice", 100)
        with self.assertRaises(GateRefusal):
            ledger.mint("alice", 1)
        ledger.burn("alice", 1)
        ledger.mint("bob", 1)
        self.assertEqual(ledger.supply_tqira, 100)

    def test_cap_parameter_ceiling_49m(self):
        QiraTestnetLedger(cap_tqira=TESTNET_CAP_TQIRA)
        with self.assertRaises(GateRefusal):
            QiraTestnetLedger(cap_tqira=TESTNET_CAP_TQIRA + 1)
        with self.assertRaises(GateRefusal):
            QiraTestnetLedger(cap_tqira=0)
        with self.assertRaises(GateRefusal):
            QiraTestnetLedger(cap_tqira=True)

    def test_full_49m_mint_at_cap(self):
        ledger = fresh()
        ledger.mint("alice", TESTNET_CAP_TQIRA)
        self.assertEqual(ledger.supply_tqira, 49_000_000)
        with self.assertRaises(GateRefusal):
            ledger.faucet_claim("bob")
        self.assertTrue(ledger.verify())


class TestPlanApply(unittest.TestCase):
    def test_plan_writes_nothing_until_applied(self):
        ledger = fresh()
        before = len(ledger.journal())
        plan = ledger.plan_mint("alice", 500)
        self.assertEqual(len(ledger.journal()), before)
        self.assertEqual(ledger.balance("alice"), 0)
        self.assertEqual(plan.seal_dict()["seat"], "S-990")
        entry = ledger.apply(plan)
        self.assertEqual(ledger.balance("alice"), 500)
        # Plan seal == entry seal, byte for byte.
        self.assertEqual(entry["crown_stop"], plan.seal_dict())

    def test_stale_plan_refused(self):
        ledger = fresh()
        plan = ledger.plan_mint("alice", 500)
        ledger.mint("bob", 1)  # state moves under the plan
        with self.assertRaises(GateRefusal) as ctx:
            ledger.apply(plan)
        self.assertIn("stale", str(ctx.exception))
        # Re-planning against current state seats fine.
        ledger.apply(ledger.plan_mint("alice", 500))
        self.assertEqual(ledger.balance("alice"), 500)

    def test_clock_move_stales_plan(self):
        ledger = fresh()
        plan = ledger.plan_mint("alice", 5)
        ledger.advance_clock(1)
        with self.assertRaises(GateRefusal):
            ledger.apply(plan)

    def test_forged_unbalanced_plan_refused(self):
        ledger = fresh()
        payload_postings = (("alice", 100),)  # mints by stealth
        forged = Plan(kind="mint", postings=payload_postings,
                      memo="", meta=(),
                      base_seq=len(ledger.journal()),
                      base_tick=ledger.clock, seal=())
        seal = crown_stop_seal(forged.payload())
        forged = Plan(kind="mint", postings=payload_postings,
                      memo="", meta=forged.meta,
                      base_seq=forged.base_seq,
                      base_tick=forged.base_tick,
                      seal=tuple(sorted(seal.items())))
        with self.assertRaises(GateRefusal):
            ledger.apply(forged)
        self.assertEqual(ledger.supply_tqira, 0)

    def test_forged_over_cap_plan_refused(self):
        ledger = fresh(cap_tqira=10)
        postings = ((ISSUANCE_ACCOUNT, -11), ("alice", 11))
        forged = Plan(kind="mint", postings=postings, memo="",
                      meta=(), base_seq=len(ledger.journal()),
                      base_tick=ledger.clock, seal=())
        seal = crown_stop_seal(forged.payload())
        forged = Plan(kind="mint", postings=postings, memo="",
                      meta=(), base_seq=forged.base_seq,
                      base_tick=forged.base_tick,
                      seal=tuple(sorted(seal.items())))
        with self.assertRaises(GateRefusal):
            ledger.apply(forged)

    def test_tampered_plan_seal_refused(self):
        ledger = fresh()
        plan = ledger.plan_mint("alice", 5)
        tampered = Plan(kind=plan.kind,
                        postings=((ISSUANCE_ACCOUNT, -6),
                                  ("alice", 6)),
                        memo=plan.memo, meta=plan.meta,
                        base_seq=plan.base_seq,
                        base_tick=plan.base_tick, seal=plan.seal)
        with self.assertRaises(GateRefusal):
            ledger.apply(tampered)

    def test_apply_non_plan_refused(self):
        ledger = fresh()
        with self.assertRaises(GateRefusal):
            ledger.apply({"kind": "mint"})


class TestManualDoubleEntry(unittest.TestCase):
    def test_balanced_manual_postings(self):
        ledger = fresh()
        ledger.mint("alice", 100)
        ledger.open_account("carol")
        ledger.post_manual([("alice", -30), ("bob", 10),
                            ("carol", 20)], memo="split")
        self.assertEqual(ledger.balance("alice"), 70)
        self.assertEqual(ledger.balance("bob"), 10)
        self.assertEqual(ledger.balance("carol"), 20)
        self.assertEqual(ledger.trial_balance(), 0)
        self.assertTrue(ledger.verify())

    def test_unbalanced_manual_refused(self):
        ledger = fresh()
        ledger.mint("alice", 100)
        with self.assertRaises(GateRefusal):
            ledger.post_manual([("alice", -30), ("bob", 29)])

    def test_manual_refusals(self):
        ledger = fresh()
        ledger.mint("alice", 100)
        cases = [
            [("alice", -10)],                      # single
            [("alice", 0), ("bob", 0)],            # zero
            [("alice", -10), ("alice", 10)],       # repeat
            [(ISSUANCE_ACCOUNT, -10), ("bob", 10)],  # contra
            [("alice", -101), ("bob", 101)],       # funds
            [("alice", -10.0), ("bob", 10)],       # float
            [("alice", True), ("bob", -1)],        # bool
            "alice",                               # not pairs
            [("alice",)],                          # malformed
        ]
        for postings in cases:
            with self.assertRaises(GateRefusal, msg=repr(postings)):
                ledger.post_manual(postings)


class TestFaucet(unittest.TestCase):
    def test_faucet_claim_and_cooldown(self):
        ledger = fresh(faucet_amount=25,
                       faucet_cooldown_ticks=10)
        ledger.faucet_claim("alice")
        self.assertEqual(ledger.balance("alice"), 25)
        self.assertEqual(ledger.supply_tqira, 25)
        with self.assertRaises(GateRefusal) as ctx:
            ledger.faucet_claim("alice")
        self.assertIn("cooldown", str(ctx.exception))
        ledger.faucet_claim("bob")  # other seat unaffected
        ledger.advance_clock(9)
        with self.assertRaises(GateRefusal):
            ledger.faucet_claim("alice")
        ledger.advance_clock(1)  # tick 10: cooldown served
        ledger.faucet_claim("alice")
        self.assertEqual(ledger.balance("alice"), 50)
        self.assertTrue(ledger.verify())

    def test_faucet_budget_bounds_total(self):
        ledger = fresh(faucet_amount=30, faucet_budget=50,
                       faucet_cooldown_ticks=0)
        ledger.faucet_claim("alice")
        with self.assertRaises(GateRefusal) as ctx:
            ledger.faucet_claim("bob")
        self.assertIn("budget", str(ctx.exception))

    def test_faucet_zero_cooldown_and_clock_law(self):
        ledger = fresh(faucet_cooldown_ticks=0)
        ledger.faucet_claim("alice")
        ledger.faucet_claim("alice")
        self.assertEqual(ledger.balance("alice"), 200)
        with self.assertRaises(GateRefusal):
            ledger.advance_clock(0)
        with self.assertRaises(GateRefusal):
            ledger.advance_clock(-1)
        with self.assertRaises(GateRefusal):
            ledger.advance_clock(True)


class TestEarmarkSeats(unittest.TestCase):
    def test_retirement_and_estate_descriptive_flow(self):
        ledger = fresh()
        ledger.mint("alice", 1000)
        ledger.open_earmark("earmark:retirement", "retirement",
                            "alice retirement description")
        ledger.open_earmark("earmark:estate", "estate",
                            "alice estate description")
        ledger.earmark("alice", "earmark:retirement", 400)
        ledger.earmark("alice", "earmark:estate", 100)
        self.assertEqual(ledger.balance("alice"), 500)
        report = ledger.earmark_seats()
        self.assertEqual(len(report["seats"]), 2)
        self.assertIn("not advice", report["disclaimer"])
        self.assertIn("Licensed professionals",
                      report["disclaimer"])
        ledger.release_earmark("earmark:retirement", "alice",
                               150)
        self.assertEqual(
            ledger.balance("earmark:retirement"), 250)
        self.assertEqual(ledger.trial_balance(), 0)
        self.assertTrue(ledger.verify())
        # Disclaimer sealed into earmark entries themselves.
        kinds = [e for e in ledger.journal()
                 if e["kind"] in ("earmark", "earmark_release")]
        for entry in kinds:
            self.assertIn("disclaimer", entry["meta"])

    def test_earmark_refusals(self):
        ledger = fresh()
        ledger.mint("alice", 100)
        with self.assertRaises(GateRefusal):
            ledger.open_earmark("earmark:x", "yacht", "label")
        with self.assertRaises(GateRefusal):
            ledger.open_earmark("earmark:x", "estate", "")
        ledger.open_earmark("earmark:estate", "estate", "label")
        with self.assertRaises(GateRefusal):
            ledger.earmark("alice", "bob", 10)  # bob not earmark
        with self.assertRaises(GateRefusal):
            ledger.release_earmark("alice", "bob", 10)
        with self.assertRaises(GateRefusal):
            ledger.earmark("alice", "earmark:estate", 101)
        with self.assertRaises(GateRefusal):
            ledger.earmark("earmark:estate", "earmark:estate",
                           1)

    def test_advice_refused_with_lift(self):
        ledger = fresh()
        with self.assertRaises(GateRefusal) as ctx:
            ledger.advise("retirement allocation")
        self.assertIn("licensed", ctx.exception.lift.lower())


class TestHardRefusals(unittest.TestCase):
    """The four forbidden roads, at every door."""

    def assert_gate(self, fn, *needles):
        with self.assertRaises(GateRefusal) as ctx:
            fn()
        refusal = ctx.exception
        self.assertTrue(refusal.reasoning)
        self.assertTrue(refusal.proof)
        self.assertTrue(refusal.lift)
        text = str(refusal).lower()
        for needle in needles:
            self.assertIn(needle, text)
        return refusal

    def test_real_value_redemption(self):
        ledger = fresh()
        ledger.mint("alice", 10)
        self.assert_gate(
            lambda: ledger.redeem_real_value("alice", 10),
            "testnet", "licensed")
        self.assert_gate(
            lambda: ledger.transfer("alice", "bob", 1,
                                    redeem=True),
            "licensed")
        self.assert_gate(
            lambda: ledger.mint("alice", 1, redeem=True))

    def test_external_transfer(self):
        ledger = fresh()
        ledger.mint("alice", 10)
        self.assert_gate(
            lambda: ledger.external_transfer(
                "alice", "bc1qexample", 10),
            "external")
        self.assert_gate(
            lambda: ledger.transfer("alice", "bob", 1,
                                    external=True),
            "external")
        self.assert_gate(
            lambda: ledger.burn("alice", 1, external=True))

    def test_fees_as_revenue(self):
        ledger = fresh()
        ledger.mint("alice", 10)
        self.assert_gate(lambda: ledger.charge_fee("alice", 1),
                         "$0", "revenue")
        self.assert_gate(
            lambda: ledger.transfer("alice", "bob", 1, fee=1),
            "revenue")
        self.assert_gate(
            lambda: ledger.mint("alice", 1, fee=-1))
        # fee=True is a bool, not zero; fee=0 seats fine.
        self.assert_gate(
            lambda: ledger.transfer("alice", "bob", 1,
                                    fee=True))
        ledger.transfer("alice", "bob", 1, fee=0)
        self.assertEqual(ledger.balance("bob"), 1)

    def test_mainnet_flag_every_door(self):
        self.assert_gate(lambda: QiraTestnetLedger(mainnet=True),
                         "mainnet", "testnet")
        self.assert_gate(
            lambda: QiraTestnetLedger(network="mainnet"))
        self.assert_gate(
            lambda: QiraTestnetLedger(network="QIRA"))
        ledger = fresh()
        self.assert_gate(lambda: ledger.enable_mainnet())
        self.assert_gate(lambda: ledger.set_network("mainnet"))
        self.assert_gate(
            lambda: ledger.mint("alice", 1, network="mainnet"))
        self.assert_gate(
            lambda: ledger.transfer("alice", "bob", 1,
                                    network="mainnet"))
        self.assertEqual(ledger.set_network("testnet"),
                         "testnet")


class TestPersistence(unittest.TestCase):
    def seated(self):
        ledger = fresh(faucet_amount=25,
                       faucet_cooldown_ticks=5)
        ledger.open_earmark("earmark:estate", "estate",
                            "estate description")
        ledger.mint("alice", 1000, memo="seed")
        ledger.faucet_claim("bob")
        ledger.earmark("alice", "earmark:estate", 200)
        ledger.transfer("alice", "bob", 100)
        ledger.advance_clock(3)
        return ledger

    def test_json_roundtrip_dict_and_file(self):
        ledger = self.seated()
        clone = QiraTestnetLedger.from_dict(
            json.loads(json.dumps(ledger.to_dict())))
        self.assertEqual(clone.balances(), ledger.balances())
        self.assertEqual(clone.accounts(), ledger.accounts())
        self.assertEqual(clone.journal(), ledger.journal())
        self.assertEqual(clone.head_hash(), ledger.head_hash())
        self.assertEqual(clone.clock, ledger.clock)
        self.assertTrue(clone.verify())
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "state.json")
            ledger.save(path)
            with self.assertRaises(GateRefusal):
                ledger.save(path)  # never silently vanished
            ledger.save(path, overwrite=True)
            loaded = QiraTestnetLedger.load(path)
            self.assertEqual(loaded.balances(),
                             ledger.balances())
            # Faucet cooldown survives the roundtrip.
            with self.assertRaises(GateRefusal):
                loaded.faucet_claim("bob")
            loaded.advance_clock(2)
            loaded.faucet_claim("bob")

    def test_tampered_state_refused(self):
        ledger = self.seated()
        base = ledger.to_dict()
        cases = []
        data = copy.deepcopy(base)
        data["balances"]["alice"] += 1
        cases.append(data)
        data = copy.deepcopy(base)
        data["journal"][4]["postings"][1][1] += 1  # mint entry
        cases.append(data)
        data = copy.deepcopy(base)
        data["journal"][4], data["journal"][5] = \
            data["journal"][5], data["journal"][4]
        cases.append(data)
        data = copy.deepcopy(base)
        del data["journal"][4]
        cases.append(data)
        data = copy.deepcopy(base)
        data["accounts"]["alice"]["kind"] = "earmark"
        cases.append(data)
        data = copy.deepcopy(base)
        data["faucet_dispensed"] = 0
        cases.append(data)
        data = copy.deepcopy(base)
        data["journal"][4]["crown_stop"]["digest"] = "0" * 64
        cases.append(data)
        for i, data in enumerate(cases):
            with self.assertRaises(GateRefusal, msg=f"case {i}"):
                QiraTestnetLedger.from_dict(data)

    def test_forbidden_claims_in_file_refused(self):
        base = self.seated().to_dict()
        for mutate in [
                lambda d: d.update(mainnet=True),
                lambda d: d.update(network="mainnet"),
                lambda d: d.update(symbol="QIRA"),
                lambda d: d.update(schema="other/9"),
                lambda d: d.update(cap_tqira=49_000_001),
        ]:
            data = copy.deepcopy(base)
            mutate(data)
            with self.assertRaises(GateRefusal):
                QiraTestnetLedger.from_dict(data)

    def test_live_tamper_caught_by_verify(self):
        ledger = self.seated()
        ledger._balances["alice"] += 1
        with self.assertRaises(GateRefusal):
            ledger.verify()


class TestCliDryRun(unittest.TestCase):
    def run_cli(self, argv):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = cli_main(argv)
        return code, json.loads(buf.getvalue())

    def test_dry_run_report(self):
        code, report = self.run_cli(["dry-run"])
        self.assertEqual(code, 0)
        self.assertEqual(report["mode"], "dry-run")
        self.assertEqual(report["network"], "testnet")
        self.assertEqual(report["symbol"], "tQIRA")
        self.assertFalse(report["persisted"])
        self.assertEqual(report["trial_balance"], 0)
        self.assertEqual(report["supply_tqira"], 1100)
        self.assertEqual(report["balances"]["alice"], 650)
        self.assertEqual(report["balances"]["bob"], 350)
        for motion in report["motions"]:
            self.assertEqual(motion["crown_stop"]["seat"],
                             "S-990")

    def test_dry_run_writes_no_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            cwd = os.getcwd()
            os.chdir(tmp)
            try:
                code, _ = self.run_cli(["dry-run"])
            finally:
                os.chdir(cwd)
            self.assertEqual(code, 0)
            self.assertEqual(os.listdir(tmp), [])

    def test_cli_forbidden_roads_refuse_json(self):
        for argv in [["dry-run", "--mainnet"],
                     ["dry-run", "--redeem"],
                     ["dry-run", "--external"],
                     ["dry-run", "--fee", "5"],
                     ["dry-run", "--out", "state.json"]]:
            code, report = self.run_cli(argv)
            self.assertEqual(code, 2, msg=argv)
            self.assertTrue(report["refused"])
            self.assertTrue(report["reasoning"])
            self.assertTrue(report["proof"])
            self.assertTrue(report["lift"])

    def test_cli_plan_applies_nothing(self):
        code, report = self.run_cli(
            ["plan", "--account", "alice", "--mint", "77"])
        self.assertEqual(code, 0)
        self.assertFalse(report["applied"])
        self.assertFalse(report["persisted"])
        self.assertEqual(report["supply_tqira"], 0)
        self.assertEqual(
            report["plan"]["crown_stop"]["seat"], "S-990")
        self.assertTrue(report["plan"]["dry_run"])


if __name__ == "__main__":
    unittest.main(verbosity=2)

# ── Colophon ───────────────────────────────────────────────────────
# QIRA Testnet Enclave tests, Slice A, 2026-12-23.
# Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
