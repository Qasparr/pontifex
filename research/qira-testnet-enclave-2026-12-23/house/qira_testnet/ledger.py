#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  LEDGER.PY — DOUBLE-ENTRY tQIRA TESTNET LEDGER, HASH-CHAINED TABVLA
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
#  MECHANISM: classic double-entry, kept honest by construction.
#  Every motion is a set of signed postings summing to exactly
#  zero; balances are the sum of postings; the trial balance
#  over all accounts is therefore always zero, and any code
#  path that would break that identity dies at a gate before
#  it writes. Mint credits the sys:issuance contra account
#  negative (supply = -issuance balance); burn reverses it;
#  transfer moves between user seats; the FAVCET (inscriptional
#  V, infrastructure dress) mints under a rate limit; earmark
#  seats are labelled sub-accounts for retirement/estate
#  DESCRIPTION only. Every plan and every journal entry
#  carries a Crown Stop S-990 seal, and the TABVLA (journal)
#  is hash-chained: each entry digests its predecessor, so
#  alteration or reordering breaks verification at the first
#  broken link, named by sequence number.
#
#  DOCTRINE: founder, 2026-12-23 — "$QIRA isnt exactly a thing
#  yet but still want the enclave to run it, testnet style
#  until we can get whats needed to make it real." QIRA is
#  seated in house law as the first nonprofit token for
#  retirement/estate planning, testnet-first, licensed
#  professionals before real value, under the $0
#  token-revenue doctrine (no house revenue from any token;
#  service income is prices in ordinary money). Slice B court
#  seat 12 found the sealed bundle's real-value fee/settlement
#  accounting in CONFLICT with that law; this ledger is the
#  re-seating: tQIRA testnet units only, 49M as a testnet cap
#  PARAMETER (a rehearsal bound, not a supply promise), and
#  hard refusals — reasoning + proof + lift inline — on
#  real-value redemption, external transfer, fees-as-revenue,
#  and any mainnet flag. Earmark seats describe intent; they
#  give no retirement, estate, tax, or investment advice,
#  because advice is a licensed seat this code does not hold.
#
#  FOUR-ELEMENT CONTENT TEST:
#    Inputs:     account ids, positive int tQIRA amounts,
#                memos/labels, logical clock ticks, JSON state.
#    Processes:  plan (validate + seal, no write) then apply
#                (revalidate + append hash-chained entry);
#                faucet rate limiting; cap enforcement;
#                replay verification; JSON roundtrip.
#    Outputs:    sealed plans, sealed journal entries,
#                balances, supply, trial balance, refusals.
#    Tolerances: zero — postings sum to exactly 0, supply
#                never exceeds the cap by one unit, chain and
#                seal verification are exact SHA-256.
# ═══════════════════════════════════════════════════════════════════

import hashlib
import json
import os
from dataclasses import dataclass

from .core import (
    GENESIS_HASH, NETWORK, SYMBOL, GateRefusal, canonical_bytes,
    crown_stop_seal, refuse_external_transfer,
    refuse_fees_as_revenue, refuse_forbidden_flags, refuse_mainnet,
    refuse_real_value_redemption, require_account_id,
    require_amount, require_int, require_label, require_memo,
    require_range, verify_crown_stop_seal)

# ── Parameters of the rehearsal ────────────────────────────────────
# MECHANISM: 49M arrives from the sealed spec's cap seat; here
# it is demoted to what house law allows it to be — a testnet
# cap parameter, the ceiling a rehearsal may not cross, with
# no promise attached. A smaller cap may be seated for a
# smaller rehearsal; a larger one is refused, because raising
# the ceiling is a founder-pen act, not a constructor argument.
TESTNET_CAP_TQIRA = 49_000_000
ISSUANCE_ACCOUNT = "sys:issuance"   # contra seat; balance = -supply
SCHEMA = "qira-testnet-ledger/1"

ACCOUNT_KINDS = ("user", "earmark")
EARMARK_PURPOSES = ("retirement", "estate")
EARMARK_DISCLAIMER = (
    "Descriptive testnet label only. An earmark seat records "
    "that tQIRA testnet units were set aside under a "
    "retirement/estate description inside this enclave; it "
    "is not a retirement account, not an estate instrument, "
    "not advice, and holds no real asset. Licensed "
    "professionals are required before any real retirement "
    "or estate value may exist.")

# FAVCET defaults: small, slow, bounded — a rehearsal tap, not
# a distribution. All three are parameters; none can mint past
# the cap, and the budget bounds total faucet issuance.
FAVCET_DEFAULT_AMOUNT = 100
FAVCET_DEFAULT_COOLDOWN_TICKS = 10
FAVCET_DEFAULT_BUDGET = 1_000_000


@dataclass(frozen=True)
class Plan:
    """A sealed, not-yet-applied motion.

    MECHANISM: plan/apply split — planning validates and
    seals without writing, so a caller (or the CLI dry-run)
    can inspect exactly what would enter the TABVLA before
    anything does. base_seq/base_tick pin the plan to the
    ledger state it was validated against; applying a stale
    plan is refused, because balances it was checked against
    no longer stand. DOCTRINE: the Crown Stop seals the plan
    itself, not only the applied entry — intention is marked
    before motion, never reconstructed after it.
    """

    kind: str
    postings: tuple          # tuple[tuple[account, delta], ...]
    memo: str
    meta: tuple              # tuple[tuple[key, value], ...] sorted
    base_seq: int
    base_tick: int
    seal: tuple              # tuple[tuple[key, value], ...] sorted

    def payload(self):
        """The exact dict the Crown Stop seal stands over."""
        return {"kind": self.kind,
                "postings": [list(p) for p in self.postings],
                "memo": self.memo,
                "meta": dict(self.meta),
                "seq": self.base_seq,
                "tick": self.base_tick,
                "network": NETWORK,
                "symbol": SYMBOL}

    def seal_dict(self):
        return dict(self.seal)

    def to_dict(self):
        out = self.payload()
        out["crown_stop"] = self.seal_dict()
        out["dry_run"] = True
        return out


class QiraTestnetLedger:
    """Double-entry tQIRA testnet ledger for the enclave.

    MECHANISM: in-memory state (accounts, balances, TABVLA)
    with JSON persistence; deterministic logical clock (ticks,
    never wall time) so seals and chains reproduce byte-for-
    byte on any host. DOCTRINE: testnet style, by the
    founder's ruling, until what is needed to make QIRA real
    is seated — licensed professionals first. Nothing in this
    class can name a price, a fee, an external address, or a
    mainnet; those roads are refused, with lifts printed.
    """

    def __init__(self, cap_tqira=TESTNET_CAP_TQIRA,
                 network=NETWORK, mainnet=False,
                 faucet_amount=FAVCET_DEFAULT_AMOUNT,
                 faucet_cooldown_ticks=FAVCET_DEFAULT_COOLDOWN_TICKS,
                 faucet_budget=FAVCET_DEFAULT_BUDGET):
        # The mainnet gate stands at the constructor: a ledger
        # that cannot be born mainnet cannot drift there.
        if mainnet:
            refuse_mainnet("QiraTestnetLedger",
                           "mainnet=True at construction")
        if network != NETWORK:
            refuse_mainnet("QiraTestnetLedger",
                           f"network={network!r} at construction")
        require_range("QiraTestnetLedger.cap_tqira", cap_tqira,
                      1, TESTNET_CAP_TQIRA)
        require_amount("QiraTestnetLedger.faucet_amount",
                       faucet_amount)
        require_range("QiraTestnetLedger.faucet_cooldown_ticks",
                      faucet_cooldown_ticks, 0, 10 ** 9)
        require_range("QiraTestnetLedger.faucet_budget",
                      faucet_budget, 0, TESTNET_CAP_TQIRA)
        self.cap_tqira = cap_tqira
        self.network = NETWORK
        self.symbol = SYMBOL
        self.faucet_amount = faucet_amount
        self.faucet_cooldown_ticks = faucet_cooldown_ticks
        self.faucet_budget = faucet_budget
        self.clock = 0
        self._accounts = {}   # id -> {kind, purpose, label}
        self._balances = {}   # id -> int tQIRA (signed postings sum)
        self._journal = []    # list of entry dicts, hash-chained
        self._faucet_dispensed = 0
        self._faucet_last_claim = {}  # account -> tick
        # Genesis: the issuance contra seat opens, sealed and
        # chained from the zero point. Supply starts at zero;
        # nothing exists until a mint motion seats it.
        self._accounts[ISSUANCE_ACCOUNT] = {
            "kind": "system", "purpose": None,
            "label": "issuance contra (balance = -supply)"}
        self._balances[ISSUANCE_ACCOUNT] = 0
        self._append_entry("genesis", (), "tQIRA testnet genesis",
                           {"cap_tqira": cap_tqira})

    # ── Read seats ─────────────────────────────────────────────────
    @property
    def supply_tqira(self):
        """tQIRA in existence: the negated issuance balance."""
        return -self._balances[ISSUANCE_ACCOUNT]

    def balance(self, account):
        self._require_account("balance", account)
        return self._balances[account]

    def balances(self):
        return dict(self._balances)

    def accounts(self):
        return {k: dict(v) for k, v in self._accounts.items()}

    def trial_balance(self):
        """Sum of all balances. Double-entry identity: always 0."""
        return sum(self._balances.values())

    def journal(self):
        """Deep-enough copy: callers cannot rewrite the TABVLA."""
        return json.loads(json.dumps(self._journal))

    def head_hash(self):
        return self._journal[-1]["hash"] if self._journal \
            else GENESIS_HASH

    def earmark_seats(self):
        """Descriptive earmark seats, disclaimer attached.

        MECHANISM: read-only report. DOCTRINE: description,
        never advice — the disclaimer rides in the output so
        it cannot be separated from the numbers downstream.
        """
        seats = [{"account": acct,
                  "purpose": info["purpose"],
                  "label": info["label"],
                  "balance_tqira": self._balances[acct]}
                 for acct, info in sorted(self._accounts.items())
                 if info["kind"] == "earmark"]
        return {"seats": seats, "disclaimer": EARMARK_DISCLAIMER,
                "network": NETWORK, "symbol": SYMBOL}

    # ── Clock ──────────────────────────────────────────────────────
    def advance_clock(self, ticks=1):
        """Advance the logical clock (faucet cooldowns read it).

        MECHANISM: ticks are caller-seated and monotonic; the
        ledger never reads wall time, so a rehearsal replays
        identically anywhere. Refuses zero/negative travel:
        time in the TABVLA does not run backwards.
        """
        require_amount("advance_clock.ticks", ticks)
        self.clock += ticks
        return self.clock

    # ── Account seats ──────────────────────────────────────────────
    def open_account(self, account, label=None):
        """Open a user account; sealed into the TABVLA."""
        require_account_id("open_account", account)
        label = require_label("open_account.label", label) \
            if label is not None else account
        self._require_fresh("open_account", account)
        self._accounts[account] = {"kind": "user",
                                   "purpose": None, "label": label}
        self._balances[account] = 0
        return self._append_entry(
            "account_open", (), f"open user account {account}",
            {"account": account, "kind": "user",
             "purpose": None, "label": label})

    def open_earmark(self, account, purpose, label):
        """Open a descriptive retirement/estate earmark seat.

        MECHANISM: an earmark is an account with kind=earmark
        and a purpose word; motions into/out of it are
        ordinary balanced postings, so the trial balance
        never blinks. DOCTRINE: QIRA's seated purpose is
        retirement/estate planning — rehearsed here as
        description only. No advice, no instrument, no real
        asset; the disclaimer is sealed into the opening
        entry's meta so the record carries its own limit.
        """
        require_account_id("open_earmark", account)
        if purpose not in EARMARK_PURPOSES:
            raise GateRefusal(
                "open_earmark.purpose",
                "earmark purpose must be one of the seated "
                "descriptive seats: retirement, estate",
                f"got {purpose!r}",
                "supply purpose='retirement' or 'estate'")
        require_label("open_earmark.label", label)
        self._require_fresh("open_earmark", account)
        self._accounts[account] = {"kind": "earmark",
                                   "purpose": purpose,
                                   "label": label}
        self._balances[account] = 0
        return self._append_entry(
            "account_open", (),
            f"open {purpose} earmark seat {account}",
            {"account": account, "kind": "earmark",
             "purpose": purpose, "label": label,
             "disclaimer": EARMARK_DISCLAIMER})

    # ── Planning seats (validate + seal, no write) ─────────────────
    def plan_mint(self, account, amount, memo="", **flags):
        """Plan a mint: issuance contra -> account, cap-checked."""
        refuse_forbidden_flags("plan_mint", **flags)
        self._require_user_or_earmark("plan_mint", account)
        require_amount("plan_mint.amount", amount)
        require_memo("plan_mint.memo", memo)
        self._require_cap_room("plan_mint", amount)
        return self._make_plan(
            "mint",
            ((ISSUANCE_ACCOUNT, -amount), (account, amount)),
            memo, {"account": account, "amount_tqira": amount})

    def plan_burn(self, account, amount, memo="", **flags):
        """Plan a burn: account -> issuance contra, supply falls."""
        refuse_forbidden_flags("plan_burn", **flags)
        self._require_user_or_earmark("plan_burn", account)
        require_amount("plan_burn.amount", amount)
        require_memo("plan_burn.memo", memo)
        self._require_funds("plan_burn", account, amount)
        return self._make_plan(
            "burn",
            ((account, -amount), (ISSUANCE_ACCOUNT, amount)),
            memo, {"account": account, "amount_tqira": amount})

    def plan_transfer(self, source, destination, amount,
                      memo="", **flags):
        """Plan an internal transfer. External roads refuse."""
        refuse_forbidden_flags("plan_transfer", **flags)
        self._require_user_or_earmark("plan_transfer.source",
                                      source)
        self._require_user_or_earmark(
            "plan_transfer.destination", destination)
        require_amount("plan_transfer.amount", amount)
        require_memo("plan_transfer.memo", memo)
        if source == destination:
            raise GateRefusal(
                "plan_transfer",
                "self-transfer seats motion without meaning "
                "and would pad the TABVLA with noise",
                f"source == destination == {source!r}",
                "name two distinct accounts")
        self._require_funds("plan_transfer", source, amount)
        return self._make_plan(
            "transfer",
            ((source, -amount), (destination, amount)),
            memo, {"source": source, "destination": destination,
                   "amount_tqira": amount})

    def plan_faucet_claim(self, account, memo="", **flags):
        """Plan a FAVCET claim under amount/cooldown/budget law.

        MECHANISM: fixed amount per claim, per-account
        cooldown in logical ticks, global dispensed budget,
        and the cap still binds above all three. Rate limits
        are rehearsal discipline: they teach the shape of a
        bounded tap without seating any distribution claim.
        """
        refuse_forbidden_flags("plan_faucet_claim", **flags)
        self._require_user_or_earmark("plan_faucet_claim",
                                      account)
        require_memo("plan_faucet_claim.memo", memo)
        last = self._faucet_last_claim.get(account)
        if last is not None and \
                self.clock - last < self.faucet_cooldown_ticks:
            raise GateRefusal(
                "plan_faucet_claim.rate_limit",
                "faucet cooldown: one claim per account per "
                f"{self.faucet_cooldown_ticks} ticks",
                f"account {account!r} claimed at tick {last}, "
                f"clock now {self.clock}",
                f"advance the clock to tick "
                f"{last + self.faucet_cooldown_ticks} or later")
        if self._faucet_dispensed + self.faucet_amount > \
                self.faucet_budget:
            raise GateRefusal(
                "plan_faucet_claim.budget",
                "faucet budget exhausted; the tap is bounded "
                "by construction, not by goodwill",
                f"dispensed {self._faucet_dispensed} + "
                f"{self.faucet_amount} > budget "
                f"{self.faucet_budget} tQIRA",
                "seat a larger faucet_budget at construction "
                "(still under the cap), or mint by motion")
        self._require_cap_room("plan_faucet_claim",
                               self.faucet_amount)
        return self._make_plan(
            "faucet",
            ((ISSUANCE_ACCOUNT, -self.faucet_amount),
             (account, self.faucet_amount)),
            memo, {"account": account,
                   "amount_tqira": self.faucet_amount})

    def plan_earmark(self, source, earmark_account, amount,
                     memo="", **flags):
        """Plan setting tQIRA aside into an earmark seat."""
        refuse_forbidden_flags("plan_earmark", **flags)
        self._require_user_or_earmark("plan_earmark.source",
                                      source)
        self._require_earmark("plan_earmark.earmark_account",
                              earmark_account)
        require_amount("plan_earmark.amount", amount)
        require_memo("plan_earmark.memo", memo)
        if source == earmark_account:
            raise GateRefusal(
                "plan_earmark",
                "earmarking a seat into itself is motion "
                "without meaning",
                f"source == earmark_account == {source!r}",
                "name a distinct source account")
        self._require_funds("plan_earmark", source, amount)
        info = self._accounts[earmark_account]
        return self._make_plan(
            "earmark",
            ((source, -amount), (earmark_account, amount)),
            memo, {"source": source,
                   "earmark_account": earmark_account,
                   "purpose": info["purpose"],
                   "amount_tqira": amount,
                   "disclaimer": EARMARK_DISCLAIMER})

    def plan_release_earmark(self, earmark_account, destination,
                             amount, memo="", **flags):
        """Plan releasing tQIRA from an earmark seat back out.

        MECHANISM: rehearsal seats are reversible by design —
        a testnet earmark that could not release would be
        rehearsing a lock-in nobody seated. Any real lock,
        vesting, or estate condition is a licensed seat,
        NOT-SEATED here.
        """
        refuse_forbidden_flags("plan_release_earmark", **flags)
        self._require_earmark(
            "plan_release_earmark.earmark_account",
            earmark_account)
        self._require_user_or_earmark(
            "plan_release_earmark.destination", destination)
        require_amount("plan_release_earmark.amount", amount)
        require_memo("plan_release_earmark.memo", memo)
        if earmark_account == destination:
            raise GateRefusal(
                "plan_release_earmark",
                "releasing a seat into itself is motion "
                "without meaning",
                f"earmark_account == destination == "
                f"{earmark_account!r}",
                "name a distinct destination account")
        self._require_funds("plan_release_earmark",
                            earmark_account, amount)
        info = self._accounts[earmark_account]
        return self._make_plan(
            "earmark_release",
            ((earmark_account, -amount), (destination, amount)),
            memo, {"earmark_account": earmark_account,
                   "destination": destination,
                   "purpose": info["purpose"],
                   "amount_tqira": amount,
                   "disclaimer": EARMARK_DISCLAIMER})

    def plan_manual(self, postings, memo="", **flags):
        """Plan a raw balanced posting set (the double-entry door).

        MECHANISM: postings = [(account, signed delta), ...];
        deltas are plain nonzero ints summing to exactly
        zero; no account repeats; the issuance contra seat is
        refused here — supply moves only through mint/burn/
        faucet motions where the cap gate stands. This door
        exists so the double-entry identity is exercised
        directly, not only through convenience motions.
        """
        refuse_forbidden_flags("plan_manual", **flags)
        require_memo("plan_manual.memo", memo)
        if isinstance(postings, (str, bytes)) or \
                not hasattr(postings, "__iter__"):
            raise GateRefusal(
                "plan_manual.postings",
                "postings must be an iterable of "
                "(account, delta) pairs",
                f"got {type(postings).__name__}",
                "supply [(account, delta), ...]")
        cleaned = []
        seen = set()
        for item in postings:
            if not isinstance(item, (tuple, list)) or \
                    len(item) != 2:
                raise GateRefusal(
                    "plan_manual.postings",
                    "each posting is an (account, delta) pair",
                    f"got {item!r}",
                    "supply (account, delta) pairs")
            account, delta = item
            self._require_user_or_earmark(
                "plan_manual.postings", account)
            require_int("plan_manual.postings.delta", delta)
            if delta == 0:
                raise GateRefusal(
                    "plan_manual.postings",
                    "zero postings pad the TABVLA without "
                    "moving value; refused",
                    f"account {account!r} delta 0",
                    "drop the zero posting")
            if account in seen:
                raise GateRefusal(
                    "plan_manual.postings",
                    "an account may appear once per motion; "
                    "combine its deltas first so the record "
                    "reads plainly",
                    f"account {account!r} repeats",
                    "combine repeated accounts into one delta")
            seen.add(account)
            cleaned.append((account, delta))
        if len(cleaned) < 2:
            raise GateRefusal(
                "plan_manual.postings",
                "double-entry needs at least two postings; a "
                "single posting is a claim, not a motion",
                f"got {len(cleaned)} posting(s)",
                "supply at least two balanced postings")
        total = sum(d for _, d in cleaned)
        if total != 0:
            raise GateRefusal(
                "plan_manual.postings",
                "postings must sum to exactly zero; an "
                "unbalanced motion would mint or burn by "
                "stealth, outside the cap gate",
                f"postings sum to {total} tQIRA",
                "balance the postings to zero")
        for account, delta in cleaned:
            if delta < 0:
                self._require_funds("plan_manual", account,
                                    -delta)
        return self._make_plan("manual", tuple(cleaned), memo,
                               {"postings_count": len(cleaned)})

    # ── Apply seat ─────────────────────────────────────────────────
    def apply(self, plan):
        """Apply a sealed plan: revalidate, append, return entry.

        MECHANISM: staleness (seq/tick moved), seal, balance,
        funds, and cap are all re-checked at apply time —
        planning is advice, applying is law, and law re-reads
        the record. A forged Plan with a recomputed seal
        still cannot unbalance the books or cross the cap;
        the seal is integrity, these gates are the walls.
        """
        if not isinstance(plan, Plan):
            raise GateRefusal(
                "apply",
                "apply takes a Plan issued by a plan_* seat",
                f"got {type(plan).__name__}",
                "plan the motion first, then apply the plan")
        verify_crown_stop_seal(plan.payload(), plan.seal_dict())
        if plan.base_seq != len(self._journal) or \
                plan.base_tick != self.clock:
            raise GateRefusal(
                "apply.stale_plan",
                "plan was validated against an earlier ledger "
                "state; balances it was checked against no "
                "longer stand",
                f"plan base_seq {plan.base_seq}/tick "
                f"{plan.base_tick}, ledger now seq "
                f"{len(self._journal)}/tick {self.clock}",
                "re-plan the motion against current state")
        total = sum(d for _, d in plan.postings)
        if total != 0:
            raise GateRefusal(
                "apply",
                "plan postings do not sum to zero",
                f"sum {total} tQIRA",
                "re-plan through a plan_* seat")
        for account, delta in plan.postings:
            self._require_account("apply", account)
            if account != ISSUANCE_ACCOUNT and \
                    self._balances[account] + delta < 0:
                raise GateRefusal(
                    "apply.insufficient_funds",
                    "no user/earmark seat may go negative; "
                    "tQIRA cannot be spent before it is seated",
                    f"account {account!r} balance "
                    f"{self._balances[account]}, delta {delta}",
                    "reduce the amount or seat funds first")
        new_supply = self.supply_tqira - sum(
            d for a, d in plan.postings if a == ISSUANCE_ACCOUNT)
        if new_supply < 0 or new_supply > self.cap_tqira:
            raise GateRefusal(
                "apply.cap",
                "supply must stay within [0, cap]; the 49M "
                "testnet cap parameter binds every motion",
                f"supply would become {new_supply}, cap "
                f"{self.cap_tqira}",
                "reduce the mint, or burn before minting")
        if plan.kind == "faucet":
            meta = dict(plan.meta)
            account = meta.get("account")
            last = self._faucet_last_claim.get(account)
            if last is not None and self.clock - last < \
                    self.faucet_cooldown_ticks:
                raise GateRefusal(
                    "apply.faucet_rate_limit",
                    "faucet cooldown binds at apply time too",
                    f"account {account!r} claimed at tick "
                    f"{last}, clock {self.clock}",
                    "wait out the cooldown, then re-plan")
            if self._faucet_dispensed + self.faucet_amount > \
                    self.faucet_budget:
                raise GateRefusal(
                    "apply.faucet_budget",
                    "faucet budget binds at apply time too",
                    f"dispensed {self._faucet_dispensed}, "
                    f"budget {self.faucet_budget}",
                    "seat a larger budget at construction")
        entry = self._append_entry(plan.kind, plan.postings,
                                   plan.memo, dict(plan.meta),
                                   seal=plan.seal_dict())
        if plan.kind == "faucet":
            account = dict(plan.meta)["account"]
            self._faucet_dispensed += self.faucet_amount
            self._faucet_last_claim[account] = self.clock
        return entry

    # ── Convenience motions: plan + apply in one breath ────────────
    def mint(self, account, amount, memo="", **flags):
        return self.apply(self.plan_mint(account, amount, memo,
                                         **flags))

    def burn(self, account, amount, memo="", **flags):
        return self.apply(self.plan_burn(account, amount, memo,
                                         **flags))

    def transfer(self, source, destination, amount, memo="",
                 **flags):
        return self.apply(self.plan_transfer(
            source, destination, amount, memo, **flags))

    def faucet_claim(self, account, memo="", **flags):
        return self.apply(self.plan_faucet_claim(account, memo,
                                                 **flags))

    def earmark(self, source, earmark_account, amount, memo="",
                **flags):
        return self.apply(self.plan_earmark(
            source, earmark_account, amount, memo, **flags))

    def release_earmark(self, earmark_account, destination,
                        amount, memo="", **flags):
        return self.apply(self.plan_release_earmark(
            earmark_account, destination, amount, memo, **flags))

    def post_manual(self, postings, memo="", **flags):
        return self.apply(self.plan_manual(postings, memo,
                                           **flags))

    # ── The four hard refusals, named as roads ─────────────────────
    # MECHANISM: explicit methods so a caller reaching for the
    # forbidden road meets the gate by name, with reasoning +
    # proof + lift, instead of an AttributeError that teaches
    # nothing. DOCTRINE: a gate without reasoning and proof is
    # a claim (founder, 2026-12-14); these print theirs.
    def redeem_real_value(self, account, amount):
        refuse_real_value_redemption(
            "redeem_real_value",
            f"redeem {amount!r} tQIRA from {account!r} for "
            "real value")

    def external_transfer(self, account, external_address,
                          amount):
        refuse_external_transfer(
            "external_transfer",
            f"send {amount!r} tQIRA from {account!r} to "
            f"external address {external_address!r}")

    def charge_fee(self, account, amount):
        refuse_fees_as_revenue(
            "charge_fee",
            f"charge {amount!r} tQIRA fee to {account!r}")

    def enable_mainnet(self):
        refuse_mainnet("enable_mainnet", "enable_mainnet()")

    def set_network(self, network):
        if network != NETWORK:
            refuse_mainnet("set_network",
                           f"set_network({network!r})")
        return self.network  # testnet naming itself is no motion

    def advise(self, topic):
        """Refuse advice: descriptive seats only, by law.

        Reasoning: retirement/estate advice is a licensed
        professional seat; this enclave rehearses accounting
        shape, it does not counsel. Proof: earmark disclaimer
        sealed in every earmark entry. Lift: licensed
        professionals seated by name.
        """
        raise GateRefusal(
            "advise",
            "this testnet enclave describes seats; it gives "
            "no retirement, estate, tax, or investment advice",
            f"advice requested on {topic!r}",
            "seat licensed professionals for advice; use "
            "earmark_seats() for description")

    # ── Verification: chain, seals, replay ─────────────────────────
    def verify(self):
        """Verify chain + seals + replayed state. True or refusal.

        MECHANISM: three independent reads of the same record
        must agree — (1) each entry hash recomputes over its
        predecessor, (2) each Crown Stop seal recomputes over
        its payload, (3) replaying postings from genesis
        reproduces accounts, balances, supply, and faucet
        state exactly. Any disagreement names its seat.
        """
        replayed = self._replay(self._journal, self.cap_tqira,
                                self.faucet_amount)
        if replayed["balances"] != self._balances:
            raise GateRefusal(
                "verify.replay",
                "replayed balances disagree with live "
                "balances; state was altered outside motions",
                f"replayed {replayed['balances']}, live "
                f"{self._balances}",
                "restore state from the TABVLA; marked, "
                "never silently repaired")
        if replayed["accounts"] != self._accounts:
            raise GateRefusal(
                "verify.replay",
                "replayed accounts disagree with live accounts",
                f"replayed {sorted(replayed['accounts'])}, "
                f"live {sorted(self._accounts)}",
                "restore state from the TABVLA")
        if replayed["faucet_dispensed"] != self._faucet_dispensed \
                or replayed["faucet_last_claim"] != \
                self._faucet_last_claim:
            raise GateRefusal(
                "verify.replay",
                "replayed faucet state disagrees with live "
                "faucet state",
                f"replayed dispensed "
                f"{replayed['faucet_dispensed']}, live "
                f"{self._faucet_dispensed}",
                "restore state from the TABVLA")
        if self.trial_balance() != 0:
            raise GateRefusal(
                "verify.trial_balance",
                "trial balance must be exactly zero under "
                "double-entry",
                f"trial balance {self.trial_balance()}",
                "find the unbalanced motion in the TABVLA")
        return True

    # ── Persistence: JSON roundtrip ────────────────────────────────
    def to_dict(self):
        """The whole ledger as one JSON-able dict."""
        return {
            "schema": SCHEMA,
            "network": NETWORK,
            "symbol": SYMBOL,
            "mainnet": False,
            "cap_tqira": self.cap_tqira,
            "faucet_amount": self.faucet_amount,
            "faucet_cooldown_ticks": self.faucet_cooldown_ticks,
            "faucet_budget": self.faucet_budget,
            "clock": self.clock,
            "accounts": self.accounts(),
            "balances": self.balances(),
            "faucet_dispensed": self._faucet_dispensed,
            "faucet_last_claim": dict(self._faucet_last_claim),
            "journal": self.journal(),
        }

    @classmethod
    def from_dict(cls, data):
        """Rebuild from to_dict() output, verifying everything.

        MECHANISM: the file is treated as a claimant, not an
        authority — schema, network, symbol, and mainnet flag
        are gated first (a persistence file claiming mainnet
        or real value meets the same hard refusals as the
        API), then chain, seals, cap, and replay must all
        recompute before any state is seated. Stored balances
        that disagree with replay are refused, named.
        """
        if not isinstance(data, dict):
            raise GateRefusal(
                "from_dict", "ledger state must be a JSON object",
                f"got {type(data).__name__}",
                "supply the dict to_dict() issued")
        if data.get("mainnet"):
            refuse_mainnet("from_dict",
                           "persisted state claims mainnet=True")
        if data.get("network") != NETWORK:
            refuse_mainnet(
                "from_dict",
                f"persisted network={data.get('network')!r}")
        if data.get("symbol") != SYMBOL:
            raise GateRefusal(
                "from_dict.symbol",
                "persisted symbol must be tQIRA; any other "
                "symbol claims units this enclave never seated",
                f"got {data.get('symbol')!r}",
                "restore a tQIRA testnet state file")
        if data.get("schema") != SCHEMA:
            raise GateRefusal(
                "from_dict.schema",
                f"schema must be {SCHEMA!r}",
                f"got {data.get('schema')!r}",
                "restore a state file this build issued")
        ledger = cls.__new__(cls)
        ledger.cap_tqira = require_range(
            "from_dict.cap_tqira", data.get("cap_tqira"),
            1, TESTNET_CAP_TQIRA)
        ledger.network = NETWORK
        ledger.symbol = SYMBOL
        ledger.faucet_amount = require_amount(
            "from_dict.faucet_amount", data.get("faucet_amount"))
        ledger.faucet_cooldown_ticks = require_range(
            "from_dict.faucet_cooldown_ticks",
            data.get("faucet_cooldown_ticks"), 0, 10 ** 9)
        ledger.faucet_budget = require_range(
            "from_dict.faucet_budget", data.get("faucet_budget"),
            0, TESTNET_CAP_TQIRA)
        ledger.clock = require_range(
            "from_dict.clock", data.get("clock"), 0, 10 ** 18)
        journal = data.get("journal")
        if not isinstance(journal, list) or not journal:
            raise GateRefusal(
                "from_dict.journal",
                "journal must be a non-empty list beginning "
                "at genesis",
                f"got {type(journal).__name__}",
                "restore the full TABVLA")
        replayed = cls._replay(journal, ledger.cap_tqira,
                               ledger.faucet_amount)
        if data.get("balances") != replayed["balances"]:
            raise GateRefusal(
                "from_dict.balances",
                "stored balances disagree with TABVLA replay; "
                "the file was altered after sealing",
                f"stored {data.get('balances')}, replayed "
                f"{replayed['balances']}",
                "restore the sealed state file")
        if data.get("accounts") != replayed["accounts"]:
            raise GateRefusal(
                "from_dict.accounts",
                "stored accounts disagree with TABVLA replay",
                f"stored {sorted(data.get('accounts') or {})}, "
                f"replayed {sorted(replayed['accounts'])}",
                "restore the sealed state file")
        if data.get("faucet_dispensed") != \
                replayed["faucet_dispensed"] or \
                data.get("faucet_last_claim") != \
                replayed["faucet_last_claim"]:
            raise GateRefusal(
                "from_dict.faucet",
                "stored faucet state disagrees with replay",
                f"stored dispensed "
                f"{data.get('faucet_dispensed')}, replayed "
                f"{replayed['faucet_dispensed']}",
                "restore the sealed state file")
        ledger._accounts = replayed["accounts"]
        ledger._balances = replayed["balances"]
        ledger._journal = json.loads(json.dumps(journal))
        ledger._faucet_dispensed = replayed["faucet_dispensed"]
        ledger._faucet_last_claim = replayed["faucet_last_claim"]
        ledger.verify()
        return ledger

    def save(self, path, overwrite=False):
        """Write JSON state. Refuses silent overwrite.

        DOCTRINE: marked, never vanished — an existing state
        file is a record; replacing it takes an explicit
        overwrite=True from the caller, never a default.
        """
        if os.path.exists(path) and not overwrite:
            raise GateRefusal(
                "save",
                "state file already exists; records are "
                "marked, never silently vanished",
                f"path {path!r} exists",
                "choose a new path or pass overwrite=True")
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(self.to_dict(), fh, indent=2,
                      sort_keys=True)
            fh.write("\n")
        return path

    @classmethod
    def load(cls, path):
        with open(path, "r", encoding="utf-8") as fh:
            return cls.from_dict(json.load(fh))

    # ── Internals ──────────────────────────────────────────────────
    def _require_fresh(self, seat, account):
        if account in self._accounts:
            raise GateRefusal(
                seat,
                "account already exists; re-opening would "
                "rewrite its seat in the record",
                f"account {account!r} kind "
                f"{self._accounts[account]['kind']}",
                "choose a fresh account id")

    def _require_account(self, seat, account):
        require_account_id(seat, account, allow_reserved=True)
        if account not in self._accounts:
            raise GateRefusal(
                seat,
                "account does not exist in this enclave; "
                "motions seat only on opened accounts",
                f"account {account!r} unknown",
                "open the account first")
        return account

    def _require_user_or_earmark(self, seat, account):
        self._require_account(seat, account)
        if self._accounts[account]["kind"] not in ACCOUNT_KINDS:
            raise GateRefusal(
                seat,
                "motion seats on user/earmark accounts only; "
                "the issuance contra seat moves solely as "
                "the other side of mint/burn/faucet",
                f"account {account!r} kind "
                f"{self._accounts[account]['kind']}",
                "name a user or earmark account")
        return account

    def _require_earmark(self, seat, account):
        self._require_account(seat, account)
        if self._accounts[account]["kind"] != "earmark":
            raise GateRefusal(
                seat,
                "seat is not an earmark account",
                f"account {account!r} kind "
                f"{self._accounts[account]['kind']}",
                "open an earmark seat with open_earmark()")
        return account

    def _require_funds(self, seat, account, amount):
        if self._balances[account] < amount:
            raise GateRefusal(
                seat + ".insufficient_funds",
                "no seat may spend tQIRA it does not hold; "
                "negative user balances are unseated by "
                "construction",
                f"account {account!r} balance "
                f"{self._balances[account]}, amount {amount}",
                "reduce the amount or seat funds first")

    def _require_cap_room(self, seat, amount):
        if self.supply_tqira + amount > self.cap_tqira:
            raise GateRefusal(
                seat + ".cap",
                "mint would cross the testnet cap parameter; "
                "49M is the rehearsal ceiling and binds by "
                "the unit",
                f"supply {self.supply_tqira} + {amount} > "
                f"cap {self.cap_tqira}",
                "mint less, burn first, or seat a larger cap "
                "at construction (never above 49M)")

    def _make_plan(self, kind, postings, memo, meta):
        plan = Plan(kind=kind, postings=tuple(postings),
                    memo=memo, meta=tuple(sorted(meta.items())),
                    base_seq=len(self._journal),
                    base_tick=self.clock, seal=())
        seal = crown_stop_seal(plan.payload())
        return Plan(kind=kind, postings=plan.postings, memo=memo,
                    meta=plan.meta, base_seq=plan.base_seq,
                    base_tick=plan.base_tick,
                    seal=tuple(sorted(seal.items())))

    def _append_entry(self, kind, postings, memo, meta,
                      seal=None):
        """Append one hash-chained, Crown-Stop-sealed entry.

        MECHANISM: entry hash = SHA-256(prev_hash ||
        canonical(entry sans hash)); the seal payload is the
        same shape a Plan seals, so plan seal == entry seal
        for applied plans, byte for byte.
        """
        seq = len(self._journal)
        payload = {"kind": kind,
                   "postings": [list(p) for p in postings],
                   "memo": memo, "meta": meta, "seq": seq,
                   "tick": self.clock, "network": NETWORK,
                   "symbol": SYMBOL}
        if seal is None:
            seal = crown_stop_seal(payload)
        else:
            verify_crown_stop_seal(payload, seal)
        entry = dict(payload)
        entry["prev_hash"] = self.head_hash()
        entry["crown_stop"] = seal
        entry["hash"] = hashlib.sha256(
            entry["prev_hash"].encode("ascii") +
            canonical_bytes(entry)).hexdigest()
        for account, delta in postings:
            self._balances[account] += delta
        self._journal.append(entry)
        return json.loads(json.dumps(entry))

    @staticmethod
    def _replay(journal, cap_tqira, faucet_amount):
        """Replay a TABVLA from genesis; refuse any broken seat.

        MECHANISM: independent reconstruction — chain hashes,
        Crown Stop seals, sequence, balanced postings,
        non-negative user seats, cap, faucet accounting, and
        account openings are all re-derived, never trusted
        from stored state. This is the court the persistence
        form and verify() both stand before.
        """
        accounts = {}
        balances = {}
        faucet_dispensed = 0
        faucet_last_claim = {}
        prev_hash = GENESIS_HASH
        for seq, entry in enumerate(journal):
            seat = f"replay[{seq}]"
            if not isinstance(entry, dict):
                raise GateRefusal(
                    seat, "journal entry must be an object",
                    f"got {type(entry).__name__}",
                    "restore the sealed TABVLA")
            payload = {k: entry.get(k) for k in
                       ("kind", "postings", "memo", "meta",
                        "seq", "tick", "network", "symbol")}
            if payload["seq"] != seq:
                raise GateRefusal(
                    seat, "sequence broken; entries reordered "
                    "or removed",
                    f"entry seq {payload['seq']!r} at "
                    f"position {seq}",
                    "restore the sealed TABVLA in order")
            if payload["network"] != NETWORK or \
                    payload["symbol"] != SYMBOL:
                refuse_mainnet(
                    seat,
                    f"entry claims network="
                    f"{payload['network']!r} symbol="
                    f"{payload['symbol']!r}")
            verify_crown_stop_seal(payload,
                                   entry.get("crown_stop"))
            if entry.get("prev_hash") != prev_hash:
                raise GateRefusal(
                    seat, "hash chain broken; predecessor "
                    "digest does not match",
                    f"stored prev_hash "
                    f"{entry.get('prev_hash')!r}, chain head "
                    f"{prev_hash!r}",
                    "restore the sealed TABVLA")
            body = {k: v for k, v in entry.items()
                    if k != "hash"}
            expect = hashlib.sha256(
                prev_hash.encode("ascii") +
                canonical_bytes(body)).hexdigest()
            if entry.get("hash") != expect:
                raise GateRefusal(
                    seat, "entry hash does not recompute; "
                    "entry altered after sealing",
                    f"stored {entry.get('hash')!r}, "
                    f"recomputed {expect!r}",
                    "restore the sealed entry; marked, never "
                    "silently repaired")
            prev_hash = entry["hash"]
            kind = payload["kind"]
            meta = payload["meta"] or {}
            if seq == 0:
                if kind != "genesis":
                    raise GateRefusal(
                        seat, "TABVLA must open at genesis",
                        f"first kind {kind!r}",
                        "restore the sealed TABVLA")
                accounts[ISSUANCE_ACCOUNT] = {
                    "kind": "system", "purpose": None,
                    "label": "issuance contra "
                             "(balance = -supply)"}
                balances[ISSUANCE_ACCOUNT] = 0
            if kind == "account_open":
                account = meta.get("account")
                if account in accounts:
                    raise GateRefusal(
                        seat, "account opened twice in TABVLA",
                        f"account {account!r}",
                        "restore the sealed TABVLA")
                accounts[account] = {
                    "kind": meta.get("kind"),
                    "purpose": meta.get("purpose"),
                    "label": meta.get("label")}
                balances[account] = 0
            postings = payload["postings"] or []
            total = 0
            for posting in postings:
                if not isinstance(posting, list) or \
                        len(posting) != 2:
                    raise GateRefusal(
                        seat, "posting must be "
                        "[account, delta]",
                        f"got {posting!r}",
                        "restore the sealed TABVLA")
                account, delta = posting
                require_int(seat + ".delta", delta)
                if account not in balances:
                    raise GateRefusal(
                        seat, "posting seats on unopened "
                        "account",
                        f"account {account!r}",
                        "restore the sealed TABVLA")
                balances[account] += delta
                total += delta
                if account != ISSUANCE_ACCOUNT and \
                        balances[account] < 0:
                    raise GateRefusal(
                        seat, "user/earmark seat went "
                        "negative in replay",
                        f"account {account!r} balance "
                        f"{balances[account]}",
                        "restore the sealed TABVLA")
            if total != 0:
                raise GateRefusal(
                    seat, "postings do not sum to zero in "
                    "replay",
                    f"sum {total}",
                    "restore the sealed TABVLA")
            supply = -balances.get(ISSUANCE_ACCOUNT, 0)
            if supply < 0 or supply > cap_tqira:
                raise GateRefusal(
                    seat, "supply outside [0, cap] in replay",
                    f"supply {supply}, cap {cap_tqira}",
                    "restore the sealed TABVLA")
            if kind == "faucet":
                faucet_dispensed += faucet_amount
                faucet_last_claim[meta.get("account")] = \
                    payload["tick"]
        return {"accounts": accounts, "balances": balances,
                "faucet_dispensed": faucet_dispensed,
                "faucet_last_claim": faucet_last_claim}


# ── Colophon ───────────────────────────────────────────────────────
# QIRA Testnet Enclave ledger, Slice A, 2026-12-23. tQIRA
# testnet units only; 49M a rehearsal cap parameter; no real
# value, fee, external road, or mainnet seated or implied.
# Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
