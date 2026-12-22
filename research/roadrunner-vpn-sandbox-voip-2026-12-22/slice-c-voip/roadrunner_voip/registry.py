# 93
# "Method of Science, Aim of Religion."
# ROADRUNNER VoIP -- Slice C: the owned-number registry (the gate).
# XXII day of December, Dies Martis, Sol in Capricorn, 2026 e.v.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
#
# MECHANISM: A registry of E.164 numbers the Living Man owns or controls,
# each carrying a typed ownership proof, a verification window, and a
# STIR/SHAKEN attestation seat. authorize() is the ONLY road to an
# Authorization token, and the SIP INVITE builder accepts no From number
# except the one inside that token. Unknown, expired, not-yet-verified,
# C-attested, or over-attested numbers are refused fail-closed.
#
# DOCTRINE: "Any number you want" seats lawfully as: any number in his
# owned registry. Presenting a caller ID one does not own or control is
# spoofing; the Truth in Caller ID Act (47 U.S.C. § 227(e)) prohibits
# transmitting misleading caller ID with intent to defraud, cause harm, or
# wrongfully obtain anything of value, and providers require proof of the
# right to use a number before they will attest it. The gate therefore
# stands by construction, not by courtesy: there is no parameter, flag, or
# fallback that places a call from an unowned number. Every refusal ships
# reasoning, proof, and lift, per house gate law (2026-12-14).
"""Owned-number registry and fail-closed caller-ID authorization."""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum

# MECHANISM: E.164 in strict form only -- a leading '+', a non-zero country
# digit, 7..15 digits total. Spaces, dashes, '00' prefixes, and extensions
# are refused rather than normalized: normalization guesses, and a guessed
# identity is an unproven identity.
_E164_RE = re.compile(r"^\+[1-9]\d{6,14}$")


class GateRefusal(Exception):
    """A refusal that carries its reasoning, proof, and lift inline.

    DOCTRINE: house gate law -- a gate without reasoning and proof is a
    claim, not a finding. ``lift`` names exactly what evidence or act
    removes the refusal, so the Living Man is never left guessing.
    """

    def __init__(self, code: str, reasoning: str, proof: str, lift: str):
        self.code = code
        self.reasoning = reasoning
        self.proof = proof
        self.lift = lift
        super().__init__(
            f"[{code}] {reasoning} | Proof: {proof} | Lift: {lift}"
        )


class ProofType(Enum):
    """How the right to use a number was proven. No other roads exist."""

    # Number assigned to his account by a carrier (DID on an invoice /
    # account record naming him as subscriber).
    CARRIER_DID = "carrier_did"
    # Number he already had, verified with the outbound provider (e.g. a
    # Twilio/Bandwidth-style verified caller ID: provider challenges the
    # number, he proves he can receive at it).
    PROVIDER_VERIFIED_CALLER_ID = "provider_verified_caller_id"
    # Number ported to his provider account; the port record is the proof.
    PORTED_NUMBER = "ported_number"


class Attestation(Enum):
    """STIR/SHAKEN attestation seat (originating-provider assertion).

    A = full: provider knows the customer AND his right to use the number.
    B = partial: provider knows the customer, right-to-use less direct.
    C = gateway: call entered from outside; no assertion about the number.
    """

    A = "A"
    B = "B"
    C = "C"

    @property
    def rank(self) -> int:
        return {"A": 3, "B": 2, "C": 1}[self.value]


# MECHANISM: conservative house policy mapping proof -> strongest attestation
# the seat may claim. A carrier DID or a ported number sits on his provider
# account, so full (A) is supportable. A verified caller ID proves control
# at verification time but the number lives on another carrier, so the seat
# claims at most B. Claiming more than the proof carries is over-attestation
# and is refused. (Policy seat, not a statement of any provider's practice;
# the provider makes the final attestation on its own evidence.)
_MAX_ATTESTATION = {
    ProofType.CARRIER_DID: Attestation.A,
    ProofType.PORTED_NUMBER: Attestation.A,
    ProofType.PROVIDER_VERIFIED_CALLER_ID: Attestation.B,
}


def validate_e164(number: str, *, field: str = "number") -> str:
    """Return ``number`` if strict E.164, else refuse with gate coordinates."""
    if not isinstance(number, str) or not _E164_RE.match(number):
        raise GateRefusal(
            code="INVALID_E164",
            reasoning=(
                f"{field} {number!r} is not strict E.164 "
                "('+' then 7-15 digits, first digit non-zero)"
            ),
            proof="ITU-T E.164 numbering plan; registry stores one canonical form",
            lift="supply the number in strict E.164, e.g. +13135550123",
        )
    return number


def _require_aware(value: datetime, field: str) -> datetime:
    if not isinstance(value, datetime) or value.tzinfo is None:
        raise GateRefusal(
            code="NAIVE_TIMESTAMP",
            reasoning=f"{field} must be a timezone-aware datetime",
            proof="an expiry without a timezone cannot be judged expired or live",
            lift="supply a timezone-aware datetime (UTC preferred)",
        )
    return value


@dataclass(frozen=True)
class OwnedNumber:
    """One number in the registry, with its proof and its window."""

    number: str
    proof_type: ProofType
    # Pointer to the evidence (invoice id, provider verification record id,
    # port order id). The evidence itself is NOT stored here and never
    # rendered into SIP; this is the audit coordinate only.
    proof_reference: str
    provider: str
    verified_at: datetime
    expires_at: datetime
    attestation: Attestation

    def __post_init__(self) -> None:
        validate_e164(self.number, field="owned number")
        if not isinstance(self.proof_type, ProofType):
            raise GateRefusal(
                code="UNKNOWN_PROOF_TYPE",
                reasoning=f"proof_type {self.proof_type!r} is not a seated proof road",
                proof="seated roads: carrier_did, provider_verified_caller_id, ported_number",
                lift="prove the number by one of the three seated roads",
            )
        if not isinstance(self.attestation, Attestation):
            raise GateRefusal(
                code="UNKNOWN_ATTESTATION",
                reasoning=f"attestation {self.attestation!r} is not A, B, or C",
                proof="STIR/SHAKEN attestation levels are A (full), B (partial), C (gateway)",
                lift="seat the entry at A or B on proof that carries it",
            )
        if not self.proof_reference or not self.proof_reference.strip():
            raise GateRefusal(
                code="MISSING_PROOF_REFERENCE",
                reasoning="an owned-number entry without a proof reference is a claim, not a proof",
                proof="house gate law (2026-12-14): named but no proof is just a claim",
                lift="record the invoice / verification-record / port-order identifier",
            )
        if not self.provider or not self.provider.strip():
            raise GateRefusal(
                code="MISSING_PROVIDER",
                reasoning="the carrier/provider who holds the proof must be named",
                proof="proof lives with a named party or it cannot be re-checked",
                lift="name the carrier or provider holding the evidence",
            )
        _require_aware(self.verified_at, "verified_at")
        _require_aware(self.expires_at, "expires_at")
        if self.expires_at <= self.verified_at:
            raise GateRefusal(
                code="EMPTY_PROOF_WINDOW",
                reasoning="expires_at must be after verified_at",
                proof="a proof window that ends before it begins proves nothing",
                lift="set expires_at to the proof's real re-verification date",
            )
        # DOCTRINE: C attestation asserts nothing about the right to use the
        # number. Seating a C entry in the owned registry would let a call
        # ride on a non-assertion, so C is refused at the registry door,
        # not merely at call time.
        if self.attestation is Attestation.C:
            raise GateRefusal(
                code="C_ATTESTATION_REFUSED",
                reasoning="C (gateway) attestation asserts no right to use the number",
                proof="STIR/SHAKEN: C means the originating provider cannot verify the caller ID",
                lift="prove ownership (carrier DID / verified caller ID / port) and seat at A or B",
            )
        ceiling = _MAX_ATTESTATION[self.proof_type]
        if self.attestation.rank > ceiling.rank:
            raise GateRefusal(
                code="OVER_ATTESTATION",
                reasoning=(
                    f"{self.proof_type.value} carries at most attestation "
                    f"{ceiling.value}, not {self.attestation.value}"
                ),
                proof="house policy seat: attestation may not outrun its proof",
                lift=(
                    "seat at the level the proof carries, or strengthen the "
                    "proof (e.g. port the number onto the provider account)"
                ),
            )

    @classmethod
    def from_record(cls, record: dict) -> "OwnedNumber":
        """Build from a plain dict (JSON-shaped), validating every field."""
        try:
            return cls(
                number=record["number"],
                proof_type=ProofType(record["proof_type"]),
                proof_reference=record["proof_reference"],
                provider=record["provider"],
                verified_at=datetime.fromisoformat(record["verified_at"]),
                expires_at=datetime.fromisoformat(record["expires_at"]),
                attestation=Attestation(record["attestation"]),
            )
        except (KeyError, TypeError, ValueError) as exc:
            raise GateRefusal(
                code="MALFORMED_REGISTRY_RECORD",
                reasoning=f"registry record does not parse: {exc}",
                proof="required keys: number, proof_type, proof_reference, "
                "provider, verified_at, expires_at, attestation",
                lift="correct the record; malformed records never seat silently",
            ) from exc


@dataclass(frozen=True)
class Authorization:
    """The token the SIP builder demands. Only the registry issues it."""

    from_number: str
    to_number: str
    attestation: Attestation
    proof_type: ProofType
    provider: str
    authorized_at: datetime
    proof_expires_at: datetime


class OwnedNumberRegistry:
    """Fail-closed registry: if it is not proven here, it does not call."""

    def __init__(self) -> None:
        self._entries: dict[str, OwnedNumber] = {}

    def add(self, entry: OwnedNumber) -> None:
        if entry.number in self._entries:
            raise GateRefusal(
                code="DUPLICATE_NUMBER",
                reasoning=f"{entry.number} is already seated in the registry",
                proof="one number, one proof seat; duplicates blur which proof governs",
                lift="remove/replace the existing seat deliberately, never stack proofs",
            )
        self._entries[entry.number] = entry

    @classmethod
    def from_records(cls, records: list[dict]) -> "OwnedNumberRegistry":
        registry = cls()
        for record in records:
            registry.add(OwnedNumber.from_record(record))
        return registry

    def __contains__(self, number: str) -> bool:
        return number in self._entries

    def __len__(self) -> int:
        return len(self._entries)

    def numbers(self) -> tuple[str, ...]:
        return tuple(sorted(self._entries))

    def authorize(
        self,
        from_number: str,
        to_number: str,
        *,
        now: datetime | None = None,
    ) -> Authorization:
        """Authorize one call, or refuse with reasoning/proof/lift.

        MECHANISM: checks run in identity order -- form, presence, window --
        and every failure raises. There is no 'warn and continue' path.
        """
        validate_e164(from_number, field="From number")
        validate_e164(to_number, field="destination number")
        moment = now if now is not None else datetime.now(timezone.utc)
        _require_aware(moment, "now")

        entry = self._entries.get(from_number)
        if entry is None:
            raise GateRefusal(
                code="UNOWNED_CALLER_ID",
                reasoning=(
                    f"From {from_number} is not in the owned-number registry; "
                    "presenting it would be caller-ID spoofing"
                ),
                proof=(
                    "Truth in Caller ID Act, 47 U.S.C. § 227(e); provider "
                    "verified-caller-ID / DID ownership requirements; "
                    "STIR/SHAKEN attestation rests on the right to use the number"
                ),
                lift=(
                    "prove the number is his -- carrier DID on his account, "
                    "provider verified caller ID, or a completed port -- and "
                    "seat it in the registry; then any seated number may be used"
                ),
            )
        if moment < entry.verified_at:
            raise GateRefusal(
                code="PROOF_NOT_YET_VALID",
                reasoning=f"proof for {from_number} is not valid until {entry.verified_at.isoformat()}",
                proof=f"proof_reference {entry.proof_reference!r} window has not opened",
                lift="wait for verification to complete, or correct the verified_at seat",
            )
        if moment >= entry.expires_at:
            raise GateRefusal(
                code="PROOF_EXPIRED",
                reasoning=(
                    f"ownership proof for {from_number} expired "
                    f"{entry.expires_at.isoformat()}"
                ),
                proof=f"proof_reference {entry.proof_reference!r} via {entry.provider}",
                lift="re-verify with the provider/carrier and reseat with a fresh window",
            )
        return Authorization(
            from_number=entry.number,
            to_number=to_number,
            attestation=entry.attestation,
            proof_type=entry.proof_type,
            provider=entry.provider,
            authorized_at=moment,
            proof_expires_at=entry.expires_at,
        )


# 93 -- Live, Love, and let Love, Live.
