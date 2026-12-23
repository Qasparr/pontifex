#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════════════
#  CORE.PY — GATE REFUSALS, FAIL-CLOSED VALIDATORS, CROWN STOP SEAL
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
#  MECHANISM: every boundary in this package validates through
#  the require_* functions here, and every refusal is a
#  GateRefusal carrying reasoning + proof + lift inline. The
#  Crown Stop S-990 seal is a SHA-256 digest over the canonical
#  JSON of a plan/transaction payload plus the seat coordinates
#  (S-990, Crown Stop 963, 990 seats — the house 963x990 plate:
#  960 codons + 3 Crown Stops, S-990 seated at codon #963).
#  The seal binds content to seat; it is an integrity mark,
#  NOT a signature and NOT authentication — anyone holding the
#  payload can recompute it, and this file says so plainly so
#  no reader upgrades a seal into an authority claim.
#
#  DOCTRINE: founder's ruling 2026-12-23 — "$QIRA isnt exactly
#  a thing yet but still want the enclave to run it, testnet
#  style until we can get whats needed to make it real."
#  Hence tQIRA testnet units only, $0 token-revenue doctrine,
#  licensed professionals before any real value (Slice B court,
#  seat 12: sealed real-value accounting FAILS house law as
#  seated; this package is the testnet re-seating). Full
#  inquiry — Who: the Living Man's house; What: a double-entry
#  testnet ledger core; Where: enclave/chamber-side, no
#  network, no external transfer; When: 2026-12-23; Why: run
#  QIRA testnet-style until what is needed to make it real is
#  seated; How: fail-closed gates, hash-chained TABVLA
#  (journal table; inscriptional V in infrastructure/Latin
#  dress only, ordinary prose never respelled).
#
#  FOUR-ELEMENT CONTENT TEST:
#    Inputs:     candidate values at any package boundary;
#                plan/transaction payloads to be sealed.
#    Processes:  type/range/shape validation; canonical JSON;
#                SHA-256 Crown Stop S-990 sealing.
#    Outputs:    the value unchanged, a seal dict, or a
#                GateRefusal with reasoning/proof/lift.
#    Tolerances: zero coercion (bool/float/str amounts die at
#                the gate); seal verify is exact (SHA-256).
# ═══════════════════════════════════════════════════════════════════

import hashlib
import json
import re

# ── Seat coordinates ───────────────────────────────────────────────
# MECHANISM: constants, not magic numbers scattered through the
# ledger. DOCTRINE: 963 codons x 990 seats is a seated house
# plate; S-990 is its Crown Stop seat (codon #963). The seal
# prints the coordinates it stands on, every time.
CROWN_STOP_SEAT = "S-990"
CROWN_STOP_CODON = 963
CROWN_STOP_SEATS = 990
GENESIS_HASH = "0" * 64  # zero point of the chain; 0 = {0, 2, 1-1}

# The one network this enclave will ever name. Anything else is
# refused at the gate, not negotiated with.
NETWORK = "testnet"
SYMBOL = "tQIRA"  # testnet units; the t is load-bearing, never dropped


class GateRefusal(ValueError):
    """A refusal with reasoning, proof, and lift attached.

    MECHANISM: subclasses ValueError so callers catching
    ValueError keep working, while seat/reasoning/proof/lift
    make the gate auditable. DOCTRINE: "Named but no reasoning
    and no proofs just claims. I am not playing that game
    anymore, period." (founder, 2026-12-14). A gate that
    cannot produce these three prints as a CLAIM, not a
    finding — so every gate in this package produces them.
    """

    def __init__(self, seat, reasoning, proof, lift):
        self.seat = seat
        self.reasoning = reasoning
        self.proof = proof
        self.lift = lift
        super().__init__(
            f"{seat}: reasoning: {reasoning}; proof: {proof}; "
            f"lift: {lift}")


# ── Fail-closed validators ─────────────────────────────────────────
# MECHANISM: bool is an int subclass in Python, float 100.0 is
# not 100 testnet units, and "100" is a string wearing a number
# costume. All three die here. A validator that coerces is a
# gate that lies; this one fails closed (house core precedent,
# tritonal_enclave_house/core.py, Slice C).

def require_int(seat, value):
    """Return value iff it is a plain int (bool refused)."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise GateRefusal(
            seat,
            "value must be a plain int; bool/float/str coercion "
            "is refused fail-closed",
            f"got {type(value).__name__} {value!r}",
            "supply a plain int")
    return value


def require_amount(seat, value):
    """A tQIRA amount: plain int, strictly positive.

    Reasoning: zero/negative postings are how ledgers learn to
    lie quietly; direction belongs to debit/credit placement,
    never to a signed amount at the API boundary.
    """
    require_int(seat, value)
    if value <= 0:
        raise GateRefusal(
            seat,
            "tQIRA amount must be strictly positive; direction "
            "is carried by the posting side, not the sign",
            f"got {value}",
            "supply a positive int amount of tQIRA")
    return value


def require_range(seat, value, lo, hi):
    """require_int plus lo <= value <= hi, else GateRefusal."""
    require_int(seat, value)
    if not lo <= value <= hi:
        raise GateRefusal(
            seat,
            f"value must lie in [{lo}, {hi}]",
            f"got {value}",
            f"supply an int in [{lo}, {hi}]")
    return value


_ACCOUNT_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9:_.\-]{0,63}$")
RESERVED_PREFIX = "sys:"


def require_account_id(seat, value, allow_reserved=False):
    """An account id: short, printable, no whitespace tricks.

    Reasoning: account ids enter the hash-chained TABVLA and
    the JSON persistence form; an id with whitespace, control
    characters, or unbounded length is an injection seat.
    Reserved sys: ids belong to the ledger itself (issuance
    contra account); users may not squat them. Proof: the
    regex is the whole law, printed here. Lift: pick an id
    matching [A-Za-z0-9][A-Za-z0-9:_.\\-]{0,63}.
    """
    if not isinstance(value, str) or not _ACCOUNT_RE.match(value):
        raise GateRefusal(
            seat,
            "account id must match "
            "[A-Za-z0-9][A-Za-z0-9:_.\\-]{0,63}",
            f"got {value!r}",
            "supply a short printable account id")
    if value.startswith(RESERVED_PREFIX) and not allow_reserved:
        raise GateRefusal(
            seat,
            "sys: account ids are reserved to the ledger "
            "(issuance contra seat); user accounts may not "
            "squat the system namespace",
            f"got {value!r}",
            "choose an account id outside the sys: namespace")
    return value


def require_memo(seat, value):
    """A memo: str, at most 256 chars, no control characters."""
    if not isinstance(value, str) or len(value) > 256 or \
            any(ord(c) < 0x20 for c in value):
        raise GateRefusal(
            seat,
            "memo must be a string of at most 256 chars with "
            "no control characters; it is sealed into the "
            "TABVLA verbatim",
            f"got {value!r:.80}",
            "supply a short plain-text memo")
    return value


def require_label(seat, value):
    """A descriptive label: same discipline as a memo, shorter."""
    if not isinstance(value, str) or not value or len(value) > 128 \
            or any(ord(c) < 0x20 for c in value):
        raise GateRefusal(
            seat,
            "label must be a non-empty string of at most 128 "
            "chars with no control characters",
            f"got {value!r:.80}",
            "supply a short descriptive label")
    return value


# ── Canonical form + Crown Stop S-990 seal ─────────────────────────
# MECHANISM: canonical JSON = sort_keys, tight separators,
# UTF-8. Same payload, same bytes, same digest — on any host,
# forever. That determinism is what makes the seal and the
# hash chain verifiable by a second pair of hands.

def canonical_bytes(record):
    """Canonical JSON bytes for a JSON-able record."""
    return json.dumps(record, sort_keys=True,
                      separators=(",", ":")).encode("utf-8")


def crown_stop_seal(payload):
    """Seal a plan/transaction payload at Crown Stop S-990.

    MECHANISM: digest = SHA-256(canonical({seat coordinates,
    payload})). The coordinates ride inside the digest, so a
    seal cannot be transplanted to another seat without
    breaking. DOCTRINE: every plan and every transaction in
    this enclave carries the Crown Stop — no unsealed motion.
    Honest limit, printed: this is integrity, not identity;
    it proves the payload is the payload that was sealed,
    never who sealed it. Authentication is a later seat and
    is NOT claimed here.
    """
    if not isinstance(payload, dict):
        raise GateRefusal(
            "crown_stop_seal",
            "seal payload must be a dict (the plan/transaction "
            "record); sealing opaque blobs would hide what the "
            "Crown Stop stands over",
            f"got {type(payload).__name__}",
            "supply the plan/transaction dict")
    body = {"seat": CROWN_STOP_SEAT,
            "crown_stop": CROWN_STOP_CODON,
            "seats": CROWN_STOP_SEATS,
            "payload": payload}
    return {"seat": CROWN_STOP_SEAT,
            "crown_stop": CROWN_STOP_CODON,
            "seats": CROWN_STOP_SEATS,
            "digest": hashlib.sha256(canonical_bytes(body)).hexdigest()}


def verify_crown_stop_seal(payload, seal):
    """True iff seal recomputes over payload; else GateRefusal.

    Reasoning: a seal that does not recompute means the
    payload was altered after sealing, or the seal was lifted
    from another payload/seat. Marked, never vanished: the
    refusal names both digests.
    """
    if not isinstance(seal, dict):
        raise GateRefusal(
            "verify_crown_stop_seal",
            "seal must be the dict crown_stop_seal issued",
            f"got {type(seal).__name__}",
            "supply the sealed record unchanged")
    expect = crown_stop_seal(payload)
    if seal != expect:
        raise GateRefusal(
            "verify_crown_stop_seal",
            "Crown Stop S-990 seal does not recompute over "
            "this payload; payload altered after sealing or "
            "seal transplanted",
            f"stored {seal!r}, recomputed {expect!r}",
            "restore the sealed payload; a broken seal is "
            "marked, never silently re-sealed")
    return True


# ── The four hard refusals ─────────────────────────────────────────
# MECHANISM: one function per forbidden road, so the refusal
# text lives in exactly one place and every entry point (API,
# CLI, persistence load) speaks the same gate. DOCTRINE: these
# are not policy preferences; they are house law seated by the
# founder — $0 token-revenue, testnet-first, licensed
# professionals before real value. Each carries reasoning +
# proof + lift; the lift names what would have to be seated
# (by the founder's pen, with licensed professionals) before
# the road could even be discussed. Code cannot lift these.

def refuse_real_value_redemption(seat, detail):
    """Hard refusal: redeeming tQIRA for real value."""
    raise GateRefusal(
        seat,
        "tQIRA are testnet units with no real value and no "
        "redemption road; $QIRA is not a thing yet (founder, "
        "2026-12-23) and real value is gated on licensed "
        "professionals before it may exist at all",
        f"attempted: {detail}",
        "no code lift exists; lift requires licensed "
        "professionals seated by name and the founder's pen "
        "re-seating QIRA beyond testnet — until then run "
        "testnet units as testnet units")


def refuse_external_transfer(seat, detail):
    """Hard refusal: moving tQIRA outside the enclave."""
    raise GateRefusal(
        seat,
        "tQIRA never leaves the enclave; there is no external "
        "address, bridge, exchange, or settlement road in a "
        "testnet ledger, and building one would seat the "
        "real-value claim the founder has not seated",
        f"attempted: {detail}",
        "no code lift exists; lift requires the same "
        "licensed-professional gate and founder ruling as "
        "real value — internal testnet transfers remain open")


def refuse_fees_as_revenue(seat, detail):
    """Hard refusal: fees taken as house revenue."""
    raise GateRefusal(
        seat,
        "$0 token-revenue doctrine: no house revenue from any "
        "token, ever; service income is prices in ordinary "
        "money. A fee skimmed in tQIRA is revenue wearing a "
        "testnet costume and is refused by construction",
        f"attempted: {detail}",
        "set the fee to exactly 0; any future fee seat "
        "requires the founder to amend the $0 doctrine by "
        "his own pen — code cannot amend it")


def refuse_mainnet(seat, detail):
    """Hard refusal: mainnet flag / non-testnet network."""
    raise GateRefusal(
        seat,
        "this enclave runs testnet style until what is "
        "needed to make QIRA real is seated (founder, "
        "2026-12-23); a mainnet flag would claim a network, "
        "a supply, and a value that do not exist",
        f"attempted: {detail}",
        "run network='testnet'; mainnet requires licensed "
        "professionals, real infrastructure seated and "
        "measured, and the founder's pen — none of which a "
        "flag can supply")


def refuse_forbidden_flags(seat, fee=0, external=False,
                           network=NETWORK, redeem=False):
    """Sweep the four forbidden flags at any entry point.

    MECHANISM: called by every motion (mint/burn/transfer/
    faucet/earmark) so no road forgets a gate. fee must be
    the plain int 0 — True is not 0 here, it is a bool trying
    to pass as one, and it dies like every other coercion.
    """
    if redeem:
        refuse_real_value_redemption(seat, "redeem=True")
    if external:
        refuse_external_transfer(seat, "external=True")
    if network != NETWORK:
        refuse_mainnet(seat, f"network={network!r}")
    require_int(seat + ".fee", fee)
    if fee != 0:
        refuse_fees_as_revenue(seat, f"fee={fee} tQIRA")
    return True


# ── Colophon ───────────────────────────────────────────────────────
# QIRA Testnet Enclave core, Slice A, 2026-12-23. Testnet
# units only; no real value claimed, seated, or implied.
# Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
