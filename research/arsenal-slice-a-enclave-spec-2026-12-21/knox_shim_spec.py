#!/usr/bin/env python3
"""93 — Knox/TEE shim (PQVTPM) SPEC instrument. XXI Dec 2026 e.v.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR).
All Rights Reserved without Prejudice. Under the Authority of the Living Man,
standing in his Reservation. EE-ARR-FR 1.2. Scientific Illuminism.

MECHANISM: a fail-closed model of the spec of record (samsungknoxxxedtf-out/:
PQVTPM shim over hardware roots, TEE Registry, 49 self-signed keyring pairs,
93 countersign gate) — measurement chain, registry, quote stand-in, and the
mouth-block manifest validator. DOCTRINE: block the mouth, not the Vault.
This is NOT a shim running on the A16, NOT a TA, NOT post-quantum crypto:
ML-DSA/ML-KEM seats are named NOT-SEATED (no library seated here); the quote
is an HMAC-SHA256 SOFTWARE STAND-IN, labelled as such at every surface.
Boundary ops refuse by construction, with reasoning/proof/lift (2026-12-14).
"""
import hashlib, hmac, json
from pathlib import Path

def ordinal(word): return sum(ord(c)-64 for c in word.upper() if c.isalpha())
WEIGHINGS = {w: ordinal(w) for w in
             ("PQVTPM","KNOX","SHIM","TEE","VAULT","MOUTH","ENCLAVE","HOST")}
# Reasoning per seat (777 law): PQVTPM 104 spec name of record; KNOX 64;
# SHIM 49=7x7 joins the 49 keyring pairs; VAULT 76 joins built 76 Bank;
# MOUTH 77; ENCLAVE=HOST 62 exact joint (host is the enclave seat).

BOUNDARY_OPS = {
 "extract_root_key": "root keys never leave hardware; extraction is the Vault breached",
 "bypass_boot_chain": "boot-chain bypass spends the Knox fuse (device law 2026-11-15/16)",
 "trip_knox_fuse": "rooting ruled out — it spends the Knox fuse, irreversibly",
 "export_private_key": "Keystore client of record: no private-key export, by design",
 "sideload_ta": "TEEGRIS runs Samsung-signed TAs only; lawful road is Keystore-as-witness",
 "disable_security_stack": "mouth-block never touches HALs/daemons/security stack (packages.tsv 'never' tier)",
}
class GateRefusal(Exception):
    """A gate with reasoning, proof, lift — never a bare claim."""
    def __init__(self, op, reasoning, proof, lift):
        self.op, self.reasoning, self.proof, self.lift = op, reasoning, proof, lift
        super().__init__(f"REFUSED {op}: {reasoning} | proof: {proof} | lift: {lift}")

def request_op(op):
    if op in BOUNDARY_OPS:
        raise GateRefusal(op, BOUNDARY_OPS[op],
            "toolbox door + SLICE-A sII.3 / SLICE-B TEE seat, week-arsenal-recovery-2026-12-21",
            "none sought for fuse/bypass/extraction — boundary IS the design; "
            "Knox SDK half lifts only via founder Samsung developer account, never circumvented")
    if op in ("attest", "measure", "register_node", "audit_manifest", "quote_standin"):
        return {"op": op, "verdict": "SPEC-ALLOWED", "tier": "DERIVED"}
    raise GateRefusal(op, "unknown op is not seated", "allowlist above is exhaustive",
                      "founder names the op and its office")

class MeasurementChain:
    """Hash-chained measurements: head = SHA256(prev || label || digest)."""
    def __init__(self): self.entries = []; self.head = "0"*64
    def extend(self, label, digest_hex):
        if len(digest_hex) != 64 or any(c not in "0123456789abcdef" for c in digest_hex):
            raise GateRefusal("measure", "digest must be 64 lowercase hex (SHA-256)",
                              f"got {digest_hex!r}", "supply a real SHA-256 digest")
        if not label.strip():
            raise GateRefusal("measure", "unlabelled measurement cannot be audited",
                              "label empty", "name the seat measured")
        self.head = hashlib.sha256(f"{self.head}|{label}|{digest_hex}".encode()).hexdigest()
        self.entries.append({"label": label, "digest": digest_hex, "head": self.head})
        return self.head
    def verify(self):
        head = "0"*64
        for e in self.entries:
            head = hashlib.sha256(f"{head}|{e['label']}|{e['digest']}".encode()).hexdigest()
            if head != e["head"]: return False
        return head == self.head

class TeeRegistry:
    """49 keyring-pair slots (7x7, SHIM=49). Slots hold IDs+digests only —
    no key material is generated, stored, or claimed here."""
    SLOTS = 49
    def __init__(self): self.nodes = {}
    def register(self, slot, node_id, attestation_digest, countersign_present):
        if not (0 <= slot < self.SLOTS):
            raise GateRefusal("register_node", f"slot {slot} outside 0..48",
                              "49 pairs of record (HOST-DRAFT Amendment V)", "seat within the 49")
        if slot in self.nodes:
            raise GateRefusal("register_node", f"slot {slot} occupied by {self.nodes[slot]['node_id']}",
                              "registry is append-only; dispositions marked, never vanished",
                              "founder ruling to retire the occupant, marked")
        if not countersign_present:
            raise GateRefusal("register_node", "93 countersign gate: no countersign, no seat (fail-closed)",
                              "HOST-DRAFT sV.4", "founder countersign")
        if len(attestation_digest) != 64:
            raise GateRefusal("register_node", "attestation digest must be SHA-256 hex",
                              f"len={len(attestation_digest)}", "device attestation round-trip")
        self.nodes[slot] = {"node_id": node_id, "attestation": attestation_digest,
                            "pq_seat": "NOT-SEATED: ML-DSA/ML-KEM named, no library seated"}
        return self.nodes[slot]
    def census(self):
        return {"slots": self.SLOTS, "occupied": len(self.nodes),
                "free": self.SLOTS - len(self.nodes), "label": "SPEC"}

def quote_standin(key_bytes, chain_head, nonce):
    """HMAC-SHA256 software stand-in. NOT hardware, NOT PQ, never printed as either."""
    mac = hmac.new(key_bytes, f"{chain_head}|{nonce}".encode(), hashlib.sha256).hexdigest()
    return {"mac": mac, "kind": "SOFTWARE-STANDIN-HMAC-SHA256",
            "hardware_claim": False, "pq_claim": False}
def verify_quote(key_bytes, chain_head, nonce, mac):
    return hmac.compare_digest(quote_standin(key_bytes, chain_head, nonce)["mac"], mac)

def parse_mouth_block(path):
    rows = []
    for line in Path(path).read_text(errors="replace").splitlines():
        if not line.strip() or line.startswith("#"): continue
        parts = line.split("\t")
        if len(parts) >= 3:
            rows.append({"package": parts[0].strip(), "tier": parts[1].strip(),
                         "action": parts[2].strip()})
    return rows
def audit_mouth_block(rows):
    counts = {}
    for r in rows: counts[r["tier"]] = counts.get(r["tier"], 0) + 1
    violations = [r for r in rows if r["tier"] == "never" and r["action"] != "never"]
    return {"rows": len(rows), "tiers": counts, "never_violations": violations,
            "verdict": "HOLDS" if rows and not violations else "PARTS"}
def validate_block_plan(rows, plan_packages, include_review=False):
    by_pkg = {r["package"]: r for r in rows}
    for pkg in plan_packages:
        r = by_pkg.get(pkg)
        if r is None:
            raise GateRefusal("block_plan", f"{pkg} not in manifest — presence unproven",
                              "manifest doctrine: audit proves presence, not this file",
                              "inventory/audit run on the unit first")
        if r["tier"] == "never":
            raise GateRefusal("block_plan", f"{pkg} is NEVER tier — the Vault, not the mouth",
                              "packages.tsv never tier", "none; boundary is the design")
        if r["tier"] == "review" and not include_review:
            raise GateRefusal("block_plan", f"{pkg} is review tier (data-bearing)",
                              "packages.tsv review tier", "founder explicit --include-review")
    return {"plan": list(plan_packages), "verdict": "SPEC-ALLOWED",
            "note": "plan only — nothing disabled by this instrument"}

if __name__ == "__main__":
    print(json.dumps({"weighings": WEIGHINGS, "label": "SPEC+BOUNDARY"}, indent=1))
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
