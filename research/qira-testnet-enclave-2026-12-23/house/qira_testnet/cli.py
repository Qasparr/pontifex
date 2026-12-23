#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  CLI.PY — DRY-RUN COMMAND SEAT (EPHEMERAL, WRITES NOTHING)
#  QIRA Testnet Enclave, house build (Slice A), 2026-12-23.
#
#  "Method of Science, Aim of Religion."
#  XXIII day of December, Dies Mercurii, Sol in Capricorno,
#  Anno V:xii e.n. (2026 e.v.) — 93
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice).
#  Scientific Illuminism: Enterprise • Educational •
#  Research & Development.
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#  Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
#  Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR,
#  All Rights Reserved, Without Prejudice. Right of claim hereby
#  reserved and coined under the authority of the Living Man.
#
#  MECHANISM: argparse front door with exactly one road —
#  dry-run. A dry-run builds an ephemeral in-memory ledger,
#  seats a small rehearsal (open, mint, faucet, earmark,
#  transfer), verifies chain/seals/replay, prints one JSON
#  report, and exits. It writes no file, opens no socket,
#  and persists nothing; asking it to write (--out) or to
#  cross a forbidden road (--mainnet, --redeem, --external,
#  --fee) meets the same GateRefusal the API prints, as JSON,
#  exit code 2. Plan mode prints a sealed plan without
#  applying it even in memory.
#
#  DOCTRINE: testnet style, by the founder's 2026-12-23
#  ruling, until what is needed to make QIRA real is seated.
#  The CLI is a rehearsal instrument: it proves the enclave
#  can run QIRA motions under house law ($0 token-revenue,
#  licensed professionals before real value) while claiming
#  no value, no network beyond the word testnet, and no
#  persistence the caller did not seat through the API.
#
#  FOUR-ELEMENT CONTENT TEST:
#    Inputs:     argv flags (amounts, account ids, forbidden
#                road probes).
#    Processes:  ephemeral ledger rehearsal or single sealed
#                plan; verification; JSON report.
#    Outputs:    JSON on stdout; exit 0 on success, 2 on a
#                GateRefusal (refusal JSON on stdout).
#    Tolerances: zero file writes in dry-run; amounts are
#                plain ints through the same gates as the API.
# ═══════════════════════════════════════════════════════════════════

import argparse
import json
import sys

from .core import NETWORK, SYMBOL, GateRefusal
from .ledger import EARMARK_DISCLAIMER, QiraTestnetLedger


def _parser():
    parser = argparse.ArgumentParser(
        prog="qira-testnet",
        description="QIRA testnet enclave dry-run "
                    "(tQIRA units, ephemeral, writes nothing)")
    sub = parser.add_subparsers(dest="command")
    dry = sub.add_parser(
        "dry-run", help="ephemeral rehearsal, JSON report")
    dry.add_argument("--account", default="alice")
    dry.add_argument("--counterparty", default="bob")
    dry.add_argument("--mint", type=int, default=1000)
    dry.add_argument("--transfer", type=int, default=250)
    dry.add_argument("--earmark", type=int, default=100)
    dry.add_argument("--out", default=None,
                     help="refused: dry-run writes nothing")
    dry.add_argument("--mainnet", action="store_true",
                     help="refused: testnet only")
    dry.add_argument("--redeem", action="store_true",
                     help="refused: no real-value redemption")
    dry.add_argument("--external", action="store_true",
                     help="refused: no external transfer")
    dry.add_argument("--fee", type=int, default=0,
                     help="refused unless 0: $0 token-revenue")
    plan = sub.add_parser(
        "plan", help="print one sealed mint plan, apply nothing")
    plan.add_argument("--account", default="alice")
    plan.add_argument("--mint", type=int, default=1000)
    return parser


def _dry_run(args):
    # Forbidden roads are probed first, through the ledger's
    # own gates, so CLI and API refuse in one voice.
    ledger = QiraTestnetLedger(mainnet=args.mainnet)
    if args.out:
        raise GateRefusal(
            "cli.dry-run.out",
            "dry-run writes nothing; persistence is seated "
            "through the API save() seat by a caller who "
            "means it, never as a CLI side effect",
            f"--out {args.out!r} supplied",
            "drop --out, or use QiraTestnetLedger.save() "
            "in code")
    if args.redeem:
        ledger.redeem_real_value(args.account, args.mint)
    if args.external:
        ledger.external_transfer(args.account, "external",
                                 args.mint)
    if args.fee:
        ledger.charge_fee(args.account, args.fee)
    ledger.open_account(args.account, label="dry-run account")
    ledger.open_account(args.counterparty,
                        label="dry-run counterparty")
    ledger.open_earmark("earmark:retirement", "retirement",
                        "dry-run retirement description")
    entries = []
    entries.append(ledger.mint(args.account, args.mint,
                               memo="dry-run mint"))
    entries.append(ledger.faucet_claim(args.counterparty,
                                       memo="dry-run faucet"))
    entries.append(ledger.earmark(args.account,
                                  "earmark:retirement",
                                  args.earmark,
                                  memo="dry-run earmark"))
    entries.append(ledger.transfer(args.account,
                                   args.counterparty,
                                   args.transfer,
                                   memo="dry-run transfer"))
    ledger.verify()
    return {
        "mode": "dry-run",
        "network": NETWORK,
        "symbol": SYMBOL,
        "persisted": False,
        "supply_tqira": ledger.supply_tqira,
        "cap_tqira": ledger.cap_tqira,
        "trial_balance": ledger.trial_balance(),
        "balances": ledger.balances(),
        "journal_entries": len(ledger.journal()),
        "head_hash": ledger.head_hash(),
        "motions": [{"kind": e["kind"], "seq": e["seq"],
                     "crown_stop": e["crown_stop"],
                     "hash": e["hash"]} for e in entries],
        "earmark_seats": ledger.earmark_seats(),
        "disclaimer": EARMARK_DISCLAIMER,
    }


def _plan(args):
    ledger = QiraTestnetLedger()
    ledger.open_account(args.account, label="plan account")
    plan = ledger.plan_mint(args.account, args.mint,
                            memo="cli plan")
    return {"mode": "plan", "network": NETWORK,
            "symbol": SYMBOL, "persisted": False,
            "applied": False, "plan": plan.to_dict(),
            "supply_tqira": ledger.supply_tqira}


def main(argv=None):
    """CLI entry: JSON report, 0 success / 2 gate refusal."""
    args = _parser().parse_args(argv)
    try:
        if args.command == "plan":
            report = _plan(args)
        else:  # dry-run is the default road, named or not
            if args.command is None:
                args = _parser().parse_args(["dry-run"])
            report = _dry_run(args)
    except GateRefusal as refusal:
        print(json.dumps(
            {"refused": True, "seat": refusal.seat,
             "reasoning": refusal.reasoning,
             "proof": refusal.proof,
             "lift": refusal.lift,
             "network": NETWORK, "symbol": SYMBOL},
            indent=2, sort_keys=True))
        return 2
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())

# ── Colophon ───────────────────────────────────────────────────────
# QIRA Testnet Enclave CLI, Slice A, 2026-12-23. Dry-run
# only; nothing persisted, nothing sent, no value claimed.
# Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
