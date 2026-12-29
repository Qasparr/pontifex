#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93 — Do what thou wilt shall be the whole of the Law.

STVB39 Standalone Sandbox — Slice B: Privilege by Lineage and Attestation
Python mirror instrument (attestation.py)
A Scientific Illuminist instrument of lineage, attestation, and denied privilege.

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice).
dies martis, Anno V:xii e.n. — civil coordinate 2026-12-29.
Sol/Luna face NOT-SEATED in this slice: the house ephemeris instrument
(doctrine_date.py, DE421 via skyfield) could not run in this shell
(ModuleNotFoundError: skyfield), and no longitude is guessed.
Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
Label: Source-Available, NOT Open-Source.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved and
coined under the authority of the Living Man.

REBIS note: where REBIS SINVSYSV is mentioned in house work, credit is
owed verbatim in substance — the system is built on the work of
Carl Gustav Jung, not Freud; simulations suggest, never prove.
This slice mentions REBIS only in this credit line and claims no
REBIS function.

FOUR-ELEMENT CONTENT TEST
  Inputs:     lineage.json (raw lineage entries, unsealed);
              a sealed manifest (entries + prev + hash, as embedded
              in index.html); an attestor name for export.
  Processes:  canonical JSON encoding; SHA-256 hash-chain sealing;
              chain verification against stored hashes AND a pinned
              head; deny-by-default privilege gate; attested export.
  Outputs:    verify verdict (bool + reasons); sealed manifest;
              attested export dict carrying export_sha256, or a
              refusal with reasoning, proof, and lift condition.
  Tolerances: exact byte equality of canonical form; any single-bit
              change to any sealed field breaks verification (zero
              tolerance). No network, no payload execution, ever.

Love is the law, love under will. — 93
"""

# MECHANISM: stdlib only. No imports that can reach a network, spawn a
# process, or execute payload text. The instrument hashes and compares;
# it never runs what it attests.
# DOCTRINE: privilege is not granted by presence in the sandbox. It is
# preserved by lineage (where a thing came from, hash-chained) and by
# attestation (a named witness sealing an export). Everything else is
# denied by default, and every denial prints its lift.

from __future__ import annotations

import hashlib
import json
import sys
from copy import deepcopy
from pathlib import Path

HERE = Path(__file__).resolve().parent
GENESIS_PREV = "0" * 64

# MECHANISM: the pinned head is the seal of the whole chain as built.
# Re-sealing a tampered lineage produces a different head and fails
# against this pin, so silent re-sealing cannot launder a change.
# DOCTRINE: the pin is the Flagpole coordinate of this slice — one
# number, stated up front, against which every later claim is weighed.
PINNED_HEAD = "0faa6871b82800f5c60b9b73668648eaa2b9efff5383fd730e1497c1851c7290"

# MECHANISM: deny-by-default capability table. A capability not listed
# as ALLOW is denied; there is no implicit grant and no escalation path
# in code. Export is ALLOW only through make_attested_export(), which
# re-verifies the chain and requires a named attestor.
# DOCTRINE: Oz x Duty — a right travels multiplied by its duty. The
# duty here is attestation; without it, the right of export does not
# travel at all.
PRIVILEGE_POLICY = {
    "network": "DENY",
    "external_load": "DENY",
    "auto_exec": "DENY",
    "payload_exec": "DENY",
    "privilege_escalation": "DENY",
    "export_unsigned": "DENY",
    "inspect_manifest": "ALLOW",
    "verify_chain": "ALLOW",
    "export_attested": "ALLOW_AFTER_VERIFY_AND_NAMED_ATTESTOR",
}


def canonical(obj) -> bytes:
    """MECHANISM: one canonical byte form — sorted keys, tight
    separators, UTF-8, non-ASCII preserved. The JS mirror implements
    the identical form; parity is tested, not assumed.
    DOCTRINE: two banks, one bridge — Python and JS must weigh the
    same bytes or the attestation is two claims, not one proof."""
    return json.dumps(
        obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def seal_entries(raw_entries: list[dict]) -> list[dict]:
    """MECHANISM: hash-chain sealing. Entry hash covers every field of
    the entry plus prev, so editing any field, reordering entries, or
    splicing a foreign entry breaks every downstream hash.
    DOCTRINE: lineage is a chain, not a list — each link answers for
    the one before it."""
    sealed = []
    prev = GENESIS_PREV
    for raw in raw_entries:
        entry = deepcopy(raw)
        entry.pop("hash", None)
        entry["prev"] = prev
        entry["hash"] = sha256_hex(canonical(entry))
        prev = entry["hash"]
        sealed.append(entry)
    return sealed


def verify_sealed(sealed: list[dict], pinned_head: str | None = PINNED_HEAD):
    """MECHANISM: recompute every hash from the sealed fields, check
    prev linkage and seq order, and (unless pinned_head is None)
    check the head against the pin. Returns (ok, reasons); reasons
    name the exact coordinate of each break.
    DOCTRINE: a FAIL must provide its proof or it is merely an
    objection — so every failure here prints seq, id, expected, got."""
    reasons: list[str] = []
    if not sealed:
        return False, ["empty chain: no entries to verify"]
    prev = GENESIS_PREV
    for i, entry in enumerate(sealed):
        label = f"seq={entry.get('seq')} id={entry.get('id')}"
        if entry.get("seq") != i:
            reasons.append(f"{label}: seq out of order, expected {i}")
        if entry.get("prev") != prev:
            reasons.append(
                f"{label}: prev break, expected {prev}, got {entry.get('prev')}"
            )
        body = {k: v for k, v in entry.items() if k != "hash"}
        recomputed = sha256_hex(canonical(body))
        if recomputed != entry.get("hash"):
            reasons.append(
                f"{label}: hash break, stored {entry.get('hash')}, "
                f"recomputed {recomputed} (tamper or corruption)"
            )
        prev = entry.get("hash", prev)
    if pinned_head is not None and sealed[-1].get("hash") != pinned_head:
        reasons.append(
            f"head break: chain head {sealed[-1].get('hash')} != "
            f"pinned head {pinned_head} (re-sealed or foreign chain)"
        )
    return (not reasons), reasons


def load_lineage(path: Path | None = None) -> dict:
    path = path or (HERE / "lineage.json")
    return json.loads(path.read_text(encoding="utf-8"))


def sealed_manifest(path: Path | None = None) -> dict:
    doc = load_lineage(path)
    return {
        "schema": doc["schema"],
        "title": doc["title"],
        "privilege_policy": PRIVILEGE_POLICY,
        "pinned_head": PINNED_HEAD,
        "entries": seal_entries(doc["entries"]),
    }


def gate(capability: str):
    """MECHANISM: the privilege gate. Unknown capability = DENY.
    Returns (allowed, reasoning, proof, lift).
    DOCTRINE: every gate ships with reasoning and proof — what rule,
    whose rule, what evidence, what would lift it (ordered 2026-12-14)."""
    verdict = PRIVILEGE_POLICY.get(capability, "DENY")
    if verdict == "ALLOW":
        return True, f"{capability} is read-only inspection/verification.", \
            "PRIVILEGE_POLICY table in attestation.py / index.html.", \
            "n/a — allowed."
    if verdict.startswith("ALLOW_AFTER"):
        return False, (
            f"{capability} is not a standing grant; it opens only "
            "through make_attested_export() after verification."
        ), "PRIVILEGE_POLICY: ALLOW_AFTER_VERIFY_AND_NAMED_ATTESTOR.", \
            "Verify the chain, name an attestor, export through the gate."
    return False, (
        f"{capability} is denied by default. The sandbox preserves "
        "privilege by lineage and attestation; it does not execute, "
        "load, connect, or escalate."
    ), f"PRIVILEGE_POLICY[{capability!r}] = {verdict!r} (deny-by-default).", \
        "No lift inside this slice. A new slice, separately attested, " \
        "would be required — this gate does not open by request alone."


def make_attested_export(sealed: list[dict], attestor: str, note: str = ""):
    """MECHANISM: export exists only as an attested object. The chain
    must verify against the pin and the attestor must be named; the
    export carries export_sha256 over its canonical body so any later
    edit to the export is itself detectable. This is an attestation
    hash, honestly labeled — NOT a PKI signature; no key exists in
    this slice and none is pretended.
    DOCTRINE: unsigned export is privilege leaking without lineage.
    Denied. Signed/attested export carries its chain with it."""
    attestor = (attestor or "").strip()
    if not attestor:
        return None, [
            "export refused: attestor unnamed. Reasoning: export "
            "without a named witness severs duty from right. Proof: "
            "PRIVILEGE_POLICY export_unsigned=DENY. Lift: name the attestor."
        ]
    ok, reasons = verify_sealed(sealed)
    if not ok:
        return None, [
            "export refused: chain does not verify. Reasoning: a broken "
            "chain cannot attest lineage. Proof: " + "; ".join(reasons)
            + ". Lift: restore the sealed manifest byte-for-byte; "
            "re-sealing a changed lineage does not lift this gate "
            "(pinned head)."
        ]
    body = {
        "schema": "stub39-slice-b-attested-export/1",
        "attestor": attestor,
        "note": note,
        "chain_head": sealed[-1]["hash"],
        "pinned_head": PINNED_HEAD,
        "entries": sealed,
        "signature_kind": "attestation-hash (SHA-256 over canonical body); "
                          "not a PKI signature — no key in this slice",
    }
    body["export_sha256"] = sha256_hex(canonical(body))
    return body, []


def verify_export(export: dict):
    """MECHANISM: re-verify an export object end to end — its own
    hash, its chain, and the pin."""
    reasons = []
    body = {k: v for k, v in export.items() if k != "export_sha256"}
    if sha256_hex(canonical(body)) != export.get("export_sha256"):
        reasons.append("export_sha256 break: export body was edited after attestation")
    ok, chain_reasons = verify_sealed(export.get("entries", []))
    reasons.extend(chain_reasons)
    if export.get("chain_head") != PINNED_HEAD:
        reasons.append("chain_head != pinned head")
    return (not reasons), reasons


def main(argv: list[str]) -> int:
    # MECHANISM: CLI is read-only verification/inspection. It has no
    # exec, network, or write path except printing an attested export
    # to stdout when explicitly asked with a named attestor.
    cmd = argv[1] if len(argv) > 1 else "verify"
    manifest = sealed_manifest()
    if cmd == "verify":
        ok, reasons = verify_sealed(manifest["entries"])
        print(f"entries: {len(manifest['entries'])}")
        print(f"head: {manifest['entries'][-1]['hash']}")
        print(f"pinned: {PINNED_HEAD}")
        print("VERIFY:", "PASS" if ok else "FAIL")
        for r in reasons:
            print(" -", r)
        return 0 if ok else 1
    if cmd == "manifest":
        print(json.dumps(manifest, indent=2, ensure_ascii=False, sort_keys=True))
        return 0
    if cmd == "export":
        attestor = argv[2] if len(argv) > 2 else ""
        export, reasons = make_attested_export(manifest["entries"], attestor)
        if export is None:
            for r in reasons:
                print(r, file=sys.stderr)
            return 1
        print(json.dumps(export, indent=2, ensure_ascii=False, sort_keys=True))
        return 0
    if cmd == "gate":
        cap = argv[2] if len(argv) > 2 else ""
        allowed, reasoning, proof, lift = gate(cap)
        print(f"{cap}: {'ALLOW' if allowed else 'DENY'}")
        print("reasoning:", reasoning)
        print("proof:", proof)
        print("lift:", lift)
        return 0 if allowed else 1
    print(__doc__)
    print("usage: attestation.py [verify|manifest|export <attestor>|gate <capability>]")
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
# Rights Reserved, Without Prejudice. Right of claim hereby reserved and
# coined under the authority of the Living Man.
# Method of Science. Aim of Religion. — 93
