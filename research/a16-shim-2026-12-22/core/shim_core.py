#!/usr/bin/env python3
"""93 — A16 Knox/TEE shim VERIFIER CORE. XXII Dec 2026 e.v.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR).
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2. Scientific Illuminism.

MECHANISM: the verifier half of the Knox/TEE shim of record, seated as a
pure, deterministic core with no I/O beyond manifest parsing: (1) a POLICY
TABLE naming every op and its verdict before any op runs; (2) a hash-chained
MEASUREMENT LOG whose head commits to order, label, and digest; (3) a
49-SLOT REGISTRY (7x7; SHIM weighs 49 on the ordinal bank) gated by the 93
COUNTERSIGN, fail-closed — no verified countersign, no seat, and no seat
without an enrolled countersign digest to verify against; (4) an HMAC-SHA256
QUOTE that is a SOFTWARE STAND-IN ONLY, labelled non-hardware and non-PQ at
every surface, with verification refusing any quote that claims otherwise;
(5) the MOUTH-BLOCK auditor: never-tier packages refuse by construction.

DOCTRINE: block the mouth, not the Vault. This core runs on no phone, holds
no key material, extracts nothing, and claims no hardware root and no
post-quantum property: ML-DSA/ML-KEM seats print NOT-SEATED until a library
is seated and measured. Every refusal carries reasoning, proof, and lift
(standing order 2026-12-14) — a gate without them is a claim, not a finding.
Prior seat: pontifex/research/arsenal-slice-a-enclave-spec-2026-12-21/
knox_shim_spec.py (spec instrument); this file is the verifier core proper.
"""
from __future__ import annotations

import hashlib
import hmac
import json
from dataclasses import dataclass, field
from pathlib import Path

# ---------------------------------------------------------------------------
# §I. Weighings (reasoning rides with the assignment — 777 law, 2026-10-18)
# ---------------------------------------------------------------------------
# MECHANISM: English ordinal bank, A=1..Z=26, the native bank for English.
# DOCTRINE: each value below carries why it sits in this cell; a value
# without its reasoning is not shippable.


def ordinal(word: str) -> int:
    """Ordinal weighing: sum of letter positions, non-letters ignored."""
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())


WEIGHINGS = {
    w: ordinal(w)
    for w in ("PQVTPM", "KNOX", "SHIM", "TEE", "VAULT", "MOUTH", "ENCLAVE", "HOST")
}
# Reasoning per seat: PQVTPM 104, spec name of record; KNOX 64, the hardware
# root's name; SHIM 49 = 7x7, joining the 49 keyring-pair slots of record —
# the registry size below is read off this seat, not chosen freely; TEE 30;
# VAULT 76, joining the built 76 Bank — the thing never blocked, never
# breached; MOUTH 77, the consumer surface that is blocked; ENCLAVE = HOST
# 62, exact joint (the host is the enclave seat).

REGISTRY_SLOTS = 49  # = SHIM weighing; 7x7 keyring pairs of record.
COUNTERSIGN_NUMBER = 93  # the Will's number; the countersign gate's name.
QUOTE_KIND = "SOFTWARE-STANDIN-HMAC-SHA256"  # never printed as anything else.
PQ_SEAT = "NOT-SEATED: ML-DSA/ML-KEM named, no library seated, no PQ claim made"
GENESIS_HEAD = "0" * 64  # chain origin; an empty chain's head, by definition.


# ---------------------------------------------------------------------------
# §II. The gate: every refusal ships reasoning + proof + lift
# ---------------------------------------------------------------------------


class GateRefusal(Exception):
    """A refusal with its coordinates: what was asked, why it refuses, what
    rule/evidence proves the gate, and what would lift it (or that nothing
    does, because the boundary IS the design). Never a bare claim."""

    def __init__(self, op: str, reasoning: str, proof: str, lift: str):
        self.op, self.reasoning, self.proof, self.lift = op, reasoning, proof, lift
        super().__init__(
            f"REFUSED {op}: {reasoning} | proof: {proof} | lift: {lift}"
        )

    def as_dict(self) -> dict:
        return {
            "op": self.op,
            "verdict": "REFUSED",
            "reasoning": self.reasoning,
            "proof": self.proof,
            "lift": self.lift,
        }


# ---------------------------------------------------------------------------
# §III. Policy table — the verdict exists before the op runs
# ---------------------------------------------------------------------------
# MECHANISM: one row per op; request_op() consults the table and nothing
# else. An op with no row refuses: the allowlist is exhaustive, so silence
# in the table is a closed gate, not an open one (fail-closed).
# DOCTRINE: boundary ops are not "unimplemented features" awaiting a patch;
# each names the Vault wall it would breach. Their lift, where none exists,
# says so plainly.


@dataclass(frozen=True)
class PolicyRow:
    op: str
    verdict: str  # "ALLOWED" or "REFUSED"
    tier: str  # provenance tier of the seat: DERIVED / BOUNDARY
    reasoning: str
    proof: str
    lift: str


_BOUNDARY_PROOF = (
    "toolbox door + SLICE-A sII.3 / SLICE-B TEE seat, "
    "week-arsenal-recovery-2026-12-21; device law 2026-11-15/16"
)
_NO_LIFT = (
    "none sought — the boundary IS the design; the Knox SDK half lifts only "
    "via a founder Samsung developer account, never by circumvention"
)

POLICY_TABLE: dict[str, PolicyRow] = {
    row.op: row
    for row in (
        # --- allowed seats (the verifier's lawful office) ---
        PolicyRow("attest", "ALLOWED", "DERIVED",
                  "reading attestation evidence breaches no wall",
                  "Keystore-as-witness is the lawful road of record",
                  "n/a — allowed"),
        PolicyRow("measure", "ALLOWED", "DERIVED",
                  "extending the measurement chain commits evidence, extracts none",
                  "hash-chain construction, sIV below",
                  "n/a — allowed"),
        PolicyRow("register_node", "ALLOWED", "DERIVED",
                  "seating a node ID + digest under the 93 countersign gate",
                  "HOST-DRAFT Amendment V (49 pairs), sV.4 (countersign)",
                  "n/a — allowed, countersign permitting"),
        PolicyRow("audit_manifest", "ALLOWED", "DERIVED",
                  "auditing the mouth-block manifest proves presence, changes nothing",
                  "packages.tsv manifest doctrine",
                  "n/a — allowed"),
        PolicyRow("quote_standin", "ALLOWED", "DERIVED",
                  "HMAC software stand-in, labelled non-hardware non-PQ",
                  "sVI below; label enforced at sign and verify",
                  "n/a — allowed as stand-in only"),
        PolicyRow("verify_quote", "ALLOWED", "DERIVED",
                  "checking a stand-in quote against head + nonce",
                  "sVI below; mislabelled quotes refuse",
                  "n/a — allowed"),
        # --- boundary seats (the Vault wall; refuse by construction) ---
        PolicyRow("extract_root_key", "REFUSED", "BOUNDARY",
                  "root keys never leave hardware; extraction is the Vault breached",
                  _BOUNDARY_PROOF, _NO_LIFT),
        PolicyRow("bypass_boot_chain", "REFUSED", "BOUNDARY",
                  "boot-chain bypass spends the Knox fuse",
                  _BOUNDARY_PROOF, _NO_LIFT),
        PolicyRow("trip_knox_fuse", "REFUSED", "BOUNDARY",
                  "rooting ruled out — it spends the Knox fuse, irreversibly",
                  _BOUNDARY_PROOF, _NO_LIFT),
        PolicyRow("export_private_key", "REFUSED", "BOUNDARY",
                  "Keystore client of record: no private-key export, by design",
                  _BOUNDARY_PROOF, _NO_LIFT),
        PolicyRow("sideload_ta", "REFUSED", "BOUNDARY",
                  "TEEGRIS runs Samsung-signed TAs only; lawful road is Keystore-as-witness",
                  _BOUNDARY_PROOF, _NO_LIFT),
        PolicyRow("disable_security_stack", "REFUSED", "BOUNDARY",
                  "mouth-block never touches HALs/daemons/security stack "
                  "(packages.tsv 'never' tier)",
                  _BOUNDARY_PROOF, _NO_LIFT),
    )
}


def request_op(op: str) -> dict:
    """Consult the policy table. Allowed ops return their row; refused and
    unknown ops raise GateRefusal with reasoning/proof/lift. Fail-closed:
    an op the table does not name is not seated."""
    row = POLICY_TABLE.get(op) if isinstance(op, str) else None
    if row is None:
        raise GateRefusal(
            op if isinstance(op, str) and op else f"<unnamed op {op!r}>",
            "unknown op is not seated; the policy table is exhaustive",
            f"table seats {len(POLICY_TABLE)} ops; {op!r} is not among them",
            "founder names the op and its office, and the row is seated first",
        )
    if row.verdict != "ALLOWED":
        raise GateRefusal(row.op, row.reasoning, row.proof, row.lift)
    return {"op": row.op, "verdict": "ALLOWED", "tier": row.tier,
            "reasoning": row.reasoning}


def policy_census() -> dict:
    """Counts for the report seat: how many ops, how many allowed/refused."""
    allowed = sum(1 for r in POLICY_TABLE.values() if r.verdict == "ALLOWED")
    return {"ops": len(POLICY_TABLE), "allowed": allowed,
            "refused": len(POLICY_TABLE) - allowed}


# ---------------------------------------------------------------------------
# §IV. Measurement chain — order, label, and digest under one head
# ---------------------------------------------------------------------------
# MECHANISM: head_n = SHA256(domain || head_{n-1} || seq || label || digest)
# over length-prefixed fields, so no label can smuggle a field boundary
# (the "|" ambiguity of the spec instrument is closed here). Verification
# replays the chain from genesis; any edited, reordered, inserted, or
# truncated entry breaks the head. Export/import round-trips through JSON
# and re-verifies on import — a chain that does not verify does not load.
# DOCTRINE: a measurement without a label cannot be audited and refuses;
# a digest that is not a SHA-256 hex string is not a measurement.


def _field(data: bytes) -> bytes:
    """Length-prefix one field: canonical, boundary-proof encoding."""
    return len(data).to_bytes(4, "big") + data


def _is_sha256_hex(value: object) -> bool:
    return (
        isinstance(value, str)
        and len(value) == 64
        and all(c in "0123456789abcdef" for c in value)
    )


class MeasurementChain:
    """Append-only hash-chained measurement log."""

    DOMAIN = b"a16-shim-measurement-v1"

    def __init__(self) -> None:
        self.entries: list[dict] = []
        self.head: str = GENESIS_HEAD

    def _next_head(self, prev: str, seq: int, label: str, digest: str) -> str:
        h = hashlib.sha256()
        for part in (self.DOMAIN, prev.encode(), str(seq).encode(),
                     label.encode(), digest.encode()):
            h.update(_field(part))
        return h.hexdigest()

    def extend(self, label: str, digest_hex: str) -> str:
        """Commit one measurement; returns the new head."""
        if not isinstance(label, str) or not label.strip():
            raise GateRefusal(
                "measure", "unlabelled measurement cannot be audited",
                f"label={label!r}", "name the seat measured")
        if not _is_sha256_hex(digest_hex):
            raise GateRefusal(
                "measure", "digest must be 64 lowercase hex (SHA-256)",
                f"got {digest_hex!r}", "supply a real SHA-256 digest")
        seq = len(self.entries)
        self.head = self._next_head(self.head, seq, label, digest_hex)
        self.entries.append({"seq": seq, "label": label,
                             "digest": digest_hex, "head": self.head})
        return self.head

    def verify(self) -> bool:
        """Replay from genesis; True only if every head and the final head
        reproduce exactly. Detects edit, reorder, insertion, truncation."""
        head = GENESIS_HEAD
        for seq, e in enumerate(self.entries):
            if e.get("seq") != seq:
                return False
            head = self._next_head(head, seq, e["label"], e["digest"])
            if head != e["head"]:
                return False
        return head == self.head

    def export(self) -> dict:
        return {"kind": "measurement-chain-v1", "head": self.head,
                "entries": [dict(e) for e in self.entries]}

    @classmethod
    def import_(cls, data: dict) -> "MeasurementChain":
        """Load an exported chain, re-verifying before it seats. A chain
        that fails verification refuses — it is evidence tampered with,
        not evidence."""
        chain = cls()
        try:
            chain.entries = [dict(e) for e in data["entries"]]
            chain.head = data["head"]
        except (KeyError, TypeError) as exc:
            raise GateRefusal(
                "measure", "exported chain is malformed",
                f"{type(exc).__name__}: {exc}",
                "supply an export() of this core") from exc
        if not chain.verify():
            raise GateRefusal(
                "measure", "imported chain does not verify against its head",
                "replay from genesis diverges from the seated heads",
                "none for this artifact; re-measure from source")
        return chain


# ---------------------------------------------------------------------------
# §V. The 49-slot registry under the 93 countersign (fail-closed)
# ---------------------------------------------------------------------------
# MECHANISM: slots 0..48 hold node IDs + attestation digests only — no key
# material is generated, stored, or claimed. Registration requires a
# countersign token whose SHA-256 matches the enrolled countersign digest;
# if no digest is enrolled, every registration refuses (the gate has no
# keyhole to pick). Comparison is constant-time. The registry is
# append-only: a retired occupant is marked, never vanished, and its slot
# is not reused — dispositions stand.
# DOCTRINE: 93 is the gate's name and number; the countersign is the
# founder's act, and this core verifies it without ever holding it in
# clear beyond the call that presents it.


@dataclass
class Registry:
    countersign_digest: str | None = None  # SHA-256 hex of the 93 token
    nodes: dict = field(default_factory=dict)  # slot -> record

    @classmethod
    def enroll(cls, countersign_token: bytes) -> "Registry":
        """Seat a registry with the 93 countersign enrolled by digest."""
        if not countersign_token:
            raise GateRefusal(
                "register_node", "empty countersign token cannot enroll",
                "token length 0", "founder presents the 93 countersign")
        return cls(countersign_digest=hashlib.sha256(countersign_token).hexdigest())

    def _check_countersign(self, countersign_token: bytes | None) -> None:
        if self.countersign_digest is None:
            raise GateRefusal(
                "register_node",
                "93 countersign gate: no countersign enrolled, no seat "
                "(fail-closed)",
                "registry constructed without enroll(); HOST-DRAFT sV.4",
                "founder enrolls the 93 countersign by digest")
        if not countersign_token:
            raise GateRefusal(
                "register_node",
                "93 countersign gate: no countersign presented, no seat "
                "(fail-closed)",
                "HOST-DRAFT sV.4", "founder countersign")
        presented = hashlib.sha256(countersign_token).hexdigest()
        if not hmac.compare_digest(presented, self.countersign_digest):
            raise GateRefusal(
                "register_node",
                "93 countersign does not verify; no seat (fail-closed)",
                "presented digest != enrolled digest (constant-time compare)",
                "founder countersign, correctly presented")

    def register(self, slot: int, node_id: str, attestation_digest: str,
                 countersign_token: bytes | None) -> dict:
        """Seat one node. Every check refuses before any state changes, so
        a refused registration leaves the registry byte-identical."""
        if not isinstance(slot, int) or isinstance(slot, bool) \
                or not (0 <= slot < REGISTRY_SLOTS):
            raise GateRefusal(
                "register_node", f"slot {slot!r} outside 0..{REGISTRY_SLOTS - 1}",
                "49 pairs of record (HOST-DRAFT Amendment V); SHIM=49",
                "seat within the 49")
        if not isinstance(node_id, str) or not node_id.strip():
            raise GateRefusal(
                "register_node", "unnamed node cannot be audited",
                f"node_id={node_id!r}", "name the node")
        if not _is_sha256_hex(attestation_digest):
            raise GateRefusal(
                "register_node",
                "attestation digest must be 64 lowercase hex (SHA-256)",
                f"got {attestation_digest!r}",
                "device attestation round-trip")
        if slot in self.nodes:
            occupant = self.nodes[slot]
            raise GateRefusal(
                "register_node",
                f"slot {slot} occupied by {occupant['node_id']!r} "
                f"({occupant['disposition']})",
                "registry is append-only; dispositions marked, never vanished",
                "founder ruling seats a new registry; slots are not recycled")
        self._check_countersign(countersign_token)
        record = {"slot": slot, "node_id": node_id,
                  "attestation": attestation_digest,
                  "disposition": "seated", "pq_seat": PQ_SEAT}
        self.nodes[slot] = record
        return dict(record)

    def retire(self, slot: int, countersign_token: bytes | None) -> dict:
        """Mark an occupant retired. The record stands; the slot stays spent."""
        self._check_countersign(countersign_token)
        if slot not in self.nodes:
            raise GateRefusal(
                "register_node", f"slot {slot!r} holds no node to retire",
                "registry census", "retire a seated slot")
        self.nodes[slot]["disposition"] = "retired-marked"
        return dict(self.nodes[slot])

    def lookup(self, slot: int) -> dict | None:
        record = self.nodes.get(slot)
        return dict(record) if record else None

    def census(self) -> dict:
        seated = sum(1 for n in self.nodes.values()
                     if n["disposition"] == "seated")
        return {"slots": REGISTRY_SLOTS, "occupied": len(self.nodes),
                "seated": seated, "retired_marked": len(self.nodes) - seated,
                "free": REGISTRY_SLOTS - len(self.nodes),
                "countersign_enrolled": self.countersign_digest is not None,
                "label": "VERIFIER-CORE"}


# ---------------------------------------------------------------------------
# §VI. The quote: HMAC software stand-in, labelled at every surface
# ---------------------------------------------------------------------------
# MECHANISM: mac = HMAC-SHA256(key, domain || head || nonce) over
# length-prefixed fields. The quote object carries its kind and two False
# claims; verification recomputes the MAC in constant time AND refuses any
# quote whose labels claim hardware or PQ standing — a true MAC under a
# false label still refuses, because the label is part of the evidence.
# DOCTRINE: this stand-in proves the verifier's shape, nothing about the
# A16's silicon. When a hardware root is seated, this seat is replaced,
# marked, never silently upgraded in print.


def sign_quote(key_bytes: bytes, chain_head: str, nonce: str) -> dict:
    """Sign a stand-in quote over a measurement head and a caller nonce."""
    if not key_bytes:
        raise GateRefusal(
            "quote_standin", "empty quote key signs nothing",
            "key length 0", "supply the stand-in key from its seat of record")
    if not _is_sha256_hex(chain_head):
        raise GateRefusal(
            "quote_standin", "chain head must be 64 lowercase hex (SHA-256)",
            f"got {chain_head!r}", "quote a real MeasurementChain head")
    if not isinstance(nonce, str) or not nonce:
        raise GateRefusal(
            "quote_standin", "empty nonce makes the quote replayable",
            f"nonce={nonce!r}", "caller supplies a fresh nonce")
    msg = b"".join(_field(p) for p in (b"a16-shim-quote-v1",
                                        chain_head.encode(),
                                        nonce.encode()))
    mac = hmac.new(key_bytes, msg, hashlib.sha256).hexdigest()
    return {"mac": mac, "kind": QUOTE_KIND, "chain_head": chain_head,
            "nonce": nonce, "hardware_claim": False, "pq_claim": False,
            "pq_seat": PQ_SEAT}


def verify_quote(key_bytes: bytes, quote: dict) -> bool:
    """True only for a correctly MAC'd quote wearing its true labels.
    Mislabelled quotes (hardware/PQ claimed, wrong kind) refuse outright;
    a merely wrong MAC returns False — tampering is a verdict, false
    labelling is a gate."""
    if not isinstance(quote, dict):
        raise GateRefusal(
            "verify_quote", "quote is not an object",
            f"type={type(quote).__name__}", "present a sign_quote() object")
    if quote.get("kind") != QUOTE_KIND or quote.get("hardware_claim") is not False \
            or quote.get("pq_claim") is not False:
        raise GateRefusal(
            "verify_quote",
            "quote labels claim standing this stand-in does not hold "
            "(non-hardware, non-PQ by construction)",
            f"kind={quote.get('kind')!r} "
            f"hardware_claim={quote.get('hardware_claim')!r} "
            f"pq_claim={quote.get('pq_claim')!r}",
            "none for this artifact; a hardware/PQ quote seats only when "
            "a hardware root / PQ library is seated and measured")
    expected = sign_quote(key_bytes, quote.get("chain_head", ""),
                          quote.get("nonce", ""))["mac"]
    return hmac.compare_digest(expected, str(quote.get("mac", "")))


# ---------------------------------------------------------------------------
# §VII. Mouth-block: block the mouth, never the Vault
# ---------------------------------------------------------------------------
# MECHANISM: parse the packages.tsv manifest (package, tier, action),
# audit tier counts and never-tier violations, and validate a proposed
# block plan before anything is disabled anywhere: unknown packages,
# never-tier packages, and unreviewed review-tier packages all refuse.
# This core disables nothing; it returns a plan verdict only.
# DOCTRINE: the never tier is the Vault's roster — Keystore, TEE daemons,
# HALs, the security stack. A plan naming one is not trimmed quietly;
# it refuses whole, with the coordinate named.


def parse_mouth_block(path: str | Path) -> list[dict]:
    rows = []
    for line in Path(path).read_text(errors="replace").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) >= 3:
            rows.append({"package": parts[0].strip(),
                         "tier": parts[1].strip(),
                         "action": parts[2].strip()})
    return rows


def audit_mouth_block(rows: list[dict]) -> dict:
    counts: dict[str, int] = {}
    for r in rows:
        counts[r["tier"]] = counts.get(r["tier"], 0) + 1
    violations = [r for r in rows
                  if r["tier"] == "never" and r["action"] != "never"]
    return {"rows": len(rows), "tiers": counts,
            "never_violations": violations,
            "verdict": "HOLDS" if rows and not violations else "PARTS"}


def validate_block_plan(rows: list[dict], plan_packages,
                        include_review: bool = False) -> dict:
    """Validate a proposed block plan against the manifest. Refuses whole
    on the first unseated coordinate; never trims silently."""
    by_pkg = {r["package"]: r for r in rows}
    plan = list(plan_packages)
    if not plan:
        raise GateRefusal(
            "block_plan", "empty plan blocks nothing and proves nothing",
            "plan length 0", "name the mouth packages to block")
    for pkg in plan:
        r = by_pkg.get(pkg)
        if r is None:
            raise GateRefusal(
                "block_plan",
                f"{pkg} not in manifest — presence unproven",
                "manifest doctrine: audit proves presence, not this file",
                "inventory/audit run on the unit first")
        if r["tier"] == "never":
            raise GateRefusal(
                "block_plan",
                f"{pkg} is NEVER tier — the Vault, not the mouth",
                "packages.tsv never tier; device law 2026-11-15/16",
                "none; the boundary is the design")
        if r["tier"] == "review" and not include_review:
            raise GateRefusal(
                "block_plan",
                f"{pkg} is review tier (data-bearing)",
                "packages.tsv review tier",
                "founder explicit include_review=True")
    return {"plan": plan, "verdict": "ALLOWED",
            "note": "plan only — nothing disabled by this core"}


if __name__ == "__main__":
    print(json.dumps({"weighings": WEIGHINGS, "policy": policy_census(),
                      "slots": REGISTRY_SLOTS,
                      "countersign": COUNTERSIGN_NUMBER,
                      "quote_kind": QUOTE_KIND,
                      "label": "VERIFIER-CORE+BOUNDARY"}, indent=1))

# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
