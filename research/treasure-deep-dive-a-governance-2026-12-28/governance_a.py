#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
TREASURE DEEP DIVE A — GOVERNANCE / ACCESS (Cluster A, findings 1-4)
XXVIII day of December, Dies Lunae, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

MECHANISM: stdlib-only instruments for the four governance troves of the
116-treasure audit (Plate 01 Governor, treasures 1, 2, 5, 11): exhaustive
capability matrix over three keyrings, adversarial route-graph reachability
for the AVF guest chamber, split-horizon DNS with typed ring answers, and
a Vestigator/Tabvla hash+HMAC audit chain courted under six tamper modes.
Every verdict in the MAGVS is computed here, not asserted.
DOCTRINE: deny-by-default; a gate without reasoning and proof is a claim;
chamber/design only — SM-S166V excluded, Knox unspent; analogy stays analogy.
93 — Live, Love, and let Love, Live.
"""
from __future__ import annotations
import copy, hashlib, hmac, itertools, json

# ---------------------------------------------------------- Tabvla (exact)
def ordinal(word):
    """MECHANISM: English ordinal bank A=1..Z=26, letters only.
    DOCTRINE: each word weighed in its own tongue; correspondence tier."""
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())

TABVLA = {w: ordinal(w) for w in
          ["KEYRING", "MASTER", "USER", "GUEST", "CHAMBER", "ACCESS",
           "GOVERNOR", "SPLIT", "HOUSE", "ROOT", "DNS", "TABVLA", "JANVS",
           "VESTIGATOR", "AUDIT", "CAPABILITY", "TRUST", "CLUSTER",
           "REACHABILITY", "KERBEROS", "GOVERNANCE"]}
assert TABVLA["MASTER"] == TABVLA["SPLIT"] == 76
assert TABVLA["HOUSE"] == TABVLA["ROOT"] == 68
assert TABVLA["CHAMBER"] == TABVLA["ACCESS"] == 50
assert TABVLA["CAPABILITY"] == TABVLA["TRUST"] == TABVLA["CLUSTER"] == 98
assert TABVLA["GOVERNOR"] == 114 and TABVLA["KERBEROS"] == 93
assert TABVLA["DNS"] == 37 and TABVLA["TABVLA"] == 58 and TABVLA["JANVS"] == 66

# ------------------------------------------- Finding 1: Three Keyrings
# MECHANISM: capability rings, disjoint by construction (MASTER is NOT a
# superset of USER — that literal claim FAILS, proofed in the court).
# Deny-by-default: unknown ring, unknown capability, missing/expired guest
# expiry all return False. Guest expiry is mandatory and exclusive at the
# boundary instant (now == expires is already dead: fail-closed reading).
KEYRINGS = {
    "MASTER": {"fabric", "dns_root", "audit", "policy"},
    "USER":   {"vpan", "house_services", "assigned_boards"},
    "GUEST":  {"avf_guest_chamber"},
}
ALL_CAPABILITIES = sorted(set().union(*KEYRINGS.values()))

def keyring_allows(ring, capability, *, now=None, expires=None):
    """MECHANISM: single decision point; no fall-through allow anywhere.
    DOCTRINE: JANVS twin-gate — the ring is the gate, expiry the second leaf."""
    if ring not in KEYRINGS or capability not in KEYRINGS[ring]:
        return False
    if ring == "GUEST":
        if expires is None or now is None or now >= expires:
            return False
    return True

def capability_matrix(now=100.0, expires=200.0):
    """MECHANISM: exhaustive ring x capability truth table (3 x 8 = 24 cells),
    counted by code. DOCTRINE: a matrix with an uncounted cell is a claim."""
    cells = {(r, c): keyring_allows(r, c, now=now, expires=expires)
             for r, c in itertools.product(KEYRINGS, ALL_CAPABILITIES)}
    return {"cells": len(cells), "allowed": sum(cells.values()),
            "denied": len(cells) - sum(cells.values()), "table": cells}

def escalation_attempts():
    """MECHANISM: every cross-ring reach (USER->MASTER caps, GUEST->all else,
    unknown ring, unknown capability, guest without expiry, guest at/past
    expiry) must deny. Returns (attempts, denied)."""
    tries = []
    for cap in KEYRINGS["MASTER"]:
        tries.append(keyring_allows("USER", cap, now=1, expires=2))
    for cap in ALL_CAPABILITIES:
        if cap != "avf_guest_chamber":
            tries.append(keyring_allows("GUEST", cap, now=1, expires=2))
    tries += [keyring_allows("ROOT", "policy"),               # unknown ring
              keyring_allows("MASTER", "root_shell"),          # unknown cap
              keyring_allows("GUEST", "avf_guest_chamber"),    # no expiry
              keyring_allows("GUEST", "avf_guest_chamber", now=200, expires=200),
              keyring_allows("GUEST", "avf_guest_chamber", now=201, expires=200),
              keyring_allows("", "policy"), keyring_allows(None, None)]
    return len(tries), sum(1 for t in tries if t is False)

# --------------------------------- Finding 2: Isolated AVF Guest Chamber
# MECHANISM: directed route graph; isolation = guest reachable set disjoint
# from every governed node. Adversarial seat: inject each possible single
# edge out of the chamber and confirm the checker catches every leak —
# a checker that cannot catch a planted leak proves nothing.
GOVERNED = {"fabric", "dns_root", "audit", "vpan", "house_services", "policy"}
ROUTES = {"guest": {"avf_guest_chamber"}, "avf_guest_chamber": set(),
          "user": {"vpan", "house_services"},
          "master": {"fabric", "dns_root", "audit", "policy"}}

def reachable(start, graph):
    seen, stack = set(), [start]
    while stack:
        n = stack.pop()
        if n not in seen:
            seen.add(n); stack.extend(graph.get(n, ()))
    return seen

def guest_isolated(graph=ROUTES):
    return not (reachable("guest", graph) & GOVERNED)

def adversarial_edge_audit():
    """MECHANISM: for each governed node, plant avf_guest_chamber -> node and
    require guest_isolated() to flip False; also plant a two-hop leak via a
    relay node. Returns (planted, caught)."""
    planted = caught = 0
    for node in sorted(GOVERNED):
        g = copy.deepcopy(ROUTES); g["avf_guest_chamber"] = {node}
        planted += 1; caught += 0 if guest_isolated(g) else 1
    g = copy.deepcopy(ROUTES)                      # two-hop relay leak
    g["avf_guest_chamber"] = {"relay"}; g["relay"] = {"audit"}
    planted += 1; caught += 0 if guest_isolated(g) else 1
    return planted, caught

# One-way audit mailbox: the repair for the literal "no route to audit"
# claim, which FAILS auditability (treasure 6 governed query requires an
# audit append). Guest may deposit; guest may not read, list, or reach the
# ledger. Deposit is a write-only edge, modelled separately from ROUTES.
class AuditMailbox:
    """MECHANISM: append-only deposit slot; drain is MASTER-ring only.
    DOCTRINE: Vestigator hears the guest without opening the Tabvla to him."""
    def __init__(self): self._box = []
    def deposit(self, ring, event, *, now=None, expires=None):
        if ring == "GUEST" and not keyring_allows(ring, "avf_guest_chamber",
                                                  now=now, expires=expires):
            return False
        self._box.append(event); return True
    def drain(self, ring):
        if not keyring_allows(ring, "audit"):
            return None
        out, self._box = self._box, []; return out

# -------------------------------- Finding 3: Split-horizon House DNS Root
# MECHANISM: same name, answer by ring. Typed outcomes repair the prior
# probe's bare None, which conflated REFUSED with NXDOMAIN (literal FAIL):
# GUEST -> REFUSED (no route to root, existence neither confirmed nor
# denied beyond policy), unknown name in-ring -> NXDOMAIN, known -> answer.
# Every governed query appends to the audit chain (treasure 6).
class SplitHorizonDNS:
    def __init__(self, audit=None):
        self.zones = {"MASTER": {}, "USER": {}}
        self.audit = audit
    def add(self, ring, name, answer):
        if ring not in self.zones:
            raise ValueError(f"no zone for ring {ring!r} (guest zone is a leak)")
        self.zones[ring][name] = answer
    def query(self, ring, name):
        if ring == "GUEST" or ring not in self.zones:
            result = ("REFUSED", None)
        elif name in self.zones[ring]:
            result = ("OK", self.zones[ring][name])
        else:
            result = ("NXDOMAIN", None)
        if self.audit is not None:
            self.audit.append({"dns_query": name, "ring": ring,
                               "outcome": result[0]})
        return result

def dns_court():
    """MECHANISM: seated zone, six queries counted: master hit, user hit with
    a DIFFERENT answer (split proven), user miss, guest known-name, guest
    unknown-name (identical REFUSED = no existence oracle), unknown ring."""
    dns = SplitHorizonDNS()
    dns.add("MASTER", "vault.house", "10.0.0.2")
    dns.add("USER", "vault.house", "10.0.1.2")
    got = [dns.query("MASTER", "vault.house"), dns.query("USER", "vault.house"),
           dns.query("USER", "nope.house"), dns.query("GUEST", "vault.house"),
           dns.query("GUEST", "nope.house"), dns.query("ROOT", "vault.house")]
    return got

# ------------------------------ Finding 4: Vestigator/Tabvla audit chain
# MECHANISM: hash-chained rows, HMAC-signed (Vestigator signs, Tabvla
# records). Courted under six tamper modes. Tail truncation is the honest
# FAIL: a shortened chain verifies clean without an external checkpoint —
# "tamper-proof / continuous attestation" read literally FAILS; the repair
# is a signed checkpoint (row count + head hash) held outside the ledger.
class AuditChain:
    def __init__(self, key=b"house"):
        self.key, self.rows = key, []
    def _body(self, prev, event):
        return json.dumps({"prev": prev, "event": event},
                          sort_keys=True).encode()
    def append(self, event):
        prev = self.rows[-1]["hash"] if self.rows else "0" * 64
        body = self._body(prev, event)
        self.rows.append({"prev": prev, "event": event,
                          "hash": hashlib.sha256(body).hexdigest(),
                          "sig": hmac.new(self.key, body,
                                          hashlib.sha256).hexdigest()})
        return self.rows[-1]
    def verify(self, rows=None):
        prev = "0" * 64
        for r in (self.rows if rows is None else rows):
            body = self._body(prev, r["event"])
            if r["prev"] != prev: return False
            if r["hash"] != hashlib.sha256(body).hexdigest(): return False
            if not hmac.compare_digest(
                    r["sig"], hmac.new(self.key, body,
                                       hashlib.sha256).hexdigest()):
                return False
            prev = r["hash"]
        return True
    def checkpoint(self):
        """MECHANISM: signed (count, head) anchor held OUTSIDE the ledger;
        truncation then fails against the anchor. DOCTRINE: the Tabvla is
        witnessed, not merely self-consistent."""
        head = self.rows[-1]["hash"] if self.rows else "0" * 64
        msg = f"{len(self.rows)}:{head}".encode()
        return {"count": len(self.rows), "head": head,
                "sig": hmac.new(self.key, msg, hashlib.sha256).hexdigest()}
    def verify_against(self, rows, checkpoint):
        if not self.verify(rows): return False
        head = rows[-1]["hash"] if rows else "0" * 64
        msg = f"{len(rows)}:{head}".encode()
        return (len(rows) == checkpoint["count"] and head == checkpoint["head"]
                and hmac.compare_digest(
                    checkpoint["sig"],
                    hmac.new(self.key, msg, hashlib.sha256).hexdigest()))

def tamper_court(n=8):
    """MECHANISM: build n rows, then six attacks on copies: edit event,
    delete middle row, reorder two rows, forge signature, break prev link,
    truncate tail. Returns dict attack -> verify() result (True = attack
    SUCCEEDED, i.e. chain failed to catch it) plus checkpoint results."""
    chain = AuditChain()
    for i in range(n):
        chain.append({"seat": i, "event": f"finding-{i}"})
    cp = chain.checkpoint()
    attacks = {}
    rows = copy.deepcopy(chain.rows); rows[3]["event"] = {"seat": 3, "event": "forged"}
    attacks["edit_event"] = chain.verify(rows)
    rows = copy.deepcopy(chain.rows); del rows[4]
    attacks["delete_middle"] = chain.verify(rows)
    rows = copy.deepcopy(chain.rows); rows[2], rows[5] = rows[5], rows[2]
    attacks["reorder"] = chain.verify(rows)
    rows = copy.deepcopy(chain.rows); rows[1]["sig"] = "f" * 64
    attacks["forge_sig"] = chain.verify(rows)
    rows = copy.deepcopy(chain.rows); rows[6]["prev"] = "a" * 64
    attacks["break_prev"] = chain.verify(rows)
    rows = copy.deepcopy(chain.rows)[:-2]          # tail truncation
    attacks["truncate_tail"] = chain.verify(rows)
    attacks["truncate_vs_checkpoint"] = chain.verify_against(rows, cp)
    attacks["honest_vs_checkpoint"] = chain.verify_against(
        copy.deepcopy(chain.rows), cp)
    attacks["honest_verify"] = chain.verify()
    return attacks

def court_summary():
    """MECHANISM: every count the MAGVS prints, computed in one seat."""
    m = capability_matrix(); att, den = escalation_attempts()
    planted, caught = adversarial_edge_audit()
    return {"matrix_cells": m["cells"], "matrix_allowed": m["allowed"],
            "matrix_denied": m["denied"],
            "escalation_attempts": att, "escalation_denied": den,
            "guest_reachable": sorted(reachable("guest", ROUTES)),
            "guest_isolated": guest_isolated(),
            "planted_leaks": planted, "leaks_caught": caught,
            "dns": dns_court(), "tamper": tamper_court(),
            "tabvla": TABVLA}

if __name__ == "__main__":
    print(json.dumps(court_summary(), indent=2, default=str))
# 93 — Live, Love, and let Love, Live.
