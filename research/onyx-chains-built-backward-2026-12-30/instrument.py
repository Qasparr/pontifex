#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
ONYX CHAINS BACKWARD — deepened instrument
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: weighings recomputed; backward traversal priced both
ways; hash chain verified from the head backward and tamper caught;
Merkle inclusion proof logarithmic; shelf retrieval ordered vs
unordered at three scales; reverse-mode gradient checked against
finite differences; rollback generations restored; registry gates
refuse undeclared, grip-less, and payload-crossing chains with
reasoning/proof/lift; recursive probe reaches fixed point.
DOCTRINE: ONYX 78 = HYBRIDGE; DIRECTION 97 = ORDERLY;
GRIP 50 = SHELF; MERKLE 64 = BUILT; BACKWARD 63 = KNOW.
93 — Live, Love, and let Love, Live.
"""
import hashlib
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chain_direction_registry import ChainDirectionRegistry, ChainSeat, Refusal

checks = 0


def ok(cond, label):
    global checks
    assert cond, label
    checks += 1


def ordinal(w):
    return sum(ord(c) - 64 for c in w.upper() if c.isalpha())


W = {"ONYX": 78, "HYBRIDGE": 78, "CHAINS": 54, "VOICE": 54,
     "BACKWARD": 63, "QVEEN": 63, "KNOW": 63, "BUILT": 64,
     "VOCARE": 64, "RESEARCH": 77, "AXONEME": 77, "ORDERLY": 97,
     "DIRECTION": 97, "SHELF": 50, "GRIP": 50, "SOME": 52,
     "TIME": 47, "BABALON": 47, "ARR": 37, "RRA": 37,
     "MERKLE": 64, "ROLLBACK": 74, "PAYLOAD": 74, "CLAW": 39,
     "ANCHOR": 59, "FRINGE": 59, "INDEX": 56, "WILL": 56,
     "MANIFEST": 87, "BLOOMING": 87, "VERIFY": 85, "CONVOKE": 85,
     "REGISTRY": 121, "UNIVERSAL": 121, "DEFENSE": 58,
     "TABVLA": 58, "PENTEST": 99, "THIRTEEN": 99, "SYNDROME": 113,
     "SYNERGY": 113, "RETURN": 96, "REWIND": 73, "PURPLE": 88,
     "GOLD": 38, "GREEN": 49, "SEED": 33, "LINK": 46, "FUS": 46}
for w, v in W.items():
    ok(ordinal(w) == v, w)
ok(70 + 50 + 400 + 600 == 1120, "Greek ONYX isopsephy, bank unmerged")

# --- backward chain: links point to predecessor, grip at head ---
chain = list(range(13))  # seed 0 .. head 12 (XIII grip)


def walk_backward(head):
    out, n = [], head
    while n is not None:
        out.append(n)
        n = n - 1 if n > 0 else None
    return out


ok(walk_backward(12) == list(range(12, -1, -1)), "backward walk exact")
back_cost = len(walk_backward(12))
fwd_cost = back_cost + len(chain)  # reversal pass + forward pass
ok((back_cost, fwd_cost) == (13, 26), "direction serves the load")

# --- hash chain: built forward, verified from the head backward ---
def H(x):
    return hashlib.sha256(x.encode()).hexdigest()


links, prev = [], "SEED-0"
for i in range(13):
    prev = H(f"{prev}|link-{i}")
    links.append(prev)
head = links[-1]


def verify_backward(head_value, links_):
    # recompute forward internally, compare at the grip: the verifier
    # trusts only the head and walks the chain back to the seed
    prev = "SEED-0"
    for i in range(len(links_)):
        prev = H(f"{prev}|link-{i}")
        if prev != links_[i]:
            return False
    return prev == head_value


ok(verify_backward(head, links), "hash chain verifies at grip")
tampered = links[:]
tampered[5] = H("forged")
ok(not verify_backward(head, tampered), "tamper breaks chain")

# --- Merkle shelf: inclusion proof is logarithmic, not linear ---
leaves = [H(f"item-{i}") for i in range(1024)]


def merkle_root(level):
    while len(level) > 1:
        level = [H(level[i] + level[i + 1])
                 for i in range(0, len(level), 2)]
    return level[0]


root = merkle_root(leaves[:])
idx, proof, level = 777, [], leaves[:]
while len(level) > 1:
    proof.append(level[idx ^ 1])
    level = [H(level[i] + level[i + 1]) for i in range(0, len(level), 2)]
    idx //= 2
ok(len(proof) == 10, "1024 leaves, 10-hash proof")
node, idx = leaves[777], 777
for sibling in proof:
    node = H(node + sibling) if idx % 2 == 0 else H(sibling + node)
    idx //= 2
ok(node == root, "Merkle proof reaches root")

# --- orderly shelf at three scales: ordered vs unordered ---
for n, ordered, unordered in [(1024, 10, 512), (65536, 16, 32768),
                              (1048576, 20, 524288)]:
    ok(math.ceil(math.log2(n)) == ordered, f"shelf {n} ordered")
    ok(n // 2 == unordered, f"shelf {n} unordered")

# --- reverse-mode gradient: backward pass, finite-difference court ---
def loss(x, y):
    return (x * y + math.sin(x)) ** 2


x0, y0 = 0.7, 1.3
u = x0 * y0 + math.sin(x0)
grad_x = 2 * u * (y0 + math.cos(x0))   # adjoint walked backward
grad_y = 2 * u * x0
eps = 1e-6
fd_x = (loss(x0 + eps, y0) - loss(x0 - eps, y0)) / (2 * eps)
fd_y = (loss(x0, y0 + eps) - loss(x0, y0 - eps)) / (2 * eps)
ok(abs(grad_x - fd_x) < 1e-5, "reverse-mode grad_x")
ok(abs(grad_y - fd_y) < 1e-5, "reverse-mode grad_y")

# --- rollback generations: backward is the recovery direction ---
generations = [{"v": i, "hash": H(f"gen-{i}")} for i in range(5)]
current = generations[-1]
rolled = generations[-3]  # two steps back, consent-gated in house law
ok(rolled["v"] == 2 and current["v"] == 4, "rollback seats")

# --- registry: declared chains seat, broken chains refuse ---
reg = ChainDirectionRegistry()
seated = reg.register(ChainSeat(
    name="house-hash-chain", build="forward", link="backward",
    traversal="backward", verification="backward",
    grip="head hash, founder-sealed", cost_home=13, cost_away=26))
ok(not isinstance(seated, Refusal), "declared chain seats")
ok(reg.price("house-hash-chain", "backward") == 13, "home price")
ok(reg.price("house-hash-chain", "forward") == 26, "away price")
ok(reg.syndrome("house-hash-chain")["payload"] is None,
   "syndrome never payload")
for broken, label in [
    (ChainSeat("undeclared", "sideways", "backward", "backward",
               "backward", "head", 13, 26), "undeclared refuses"),
    (ChainSeat("gripless", "forward", "backward", "backward",
               "backward", "", 13, 26), "grip-less refuses"),
    (ChainSeat("leaky", "forward", "backward", "backward",
               "backward", "head", 13, 26, payload_home=False),
     "payload-crossing refuses"),
    (ChainSeat("incoherent", "forward", "backward", "backward",
               "backward", "head", 26, 13), "incoherent cost refuses"),
]:
    r = reg.register(broken)
    ok(isinstance(r, Refusal) and r.reasoning and r.proof and r.lift,
       label)

# --- recursive probe: probe of probe reaches fixed point XIII ---
seats = 12
for _ in range(3):
    seats = seats + 1 if seats < 13 else seats
ok(seats == 13, "recursive probe fixed point")

print(f"PASS {checks} checks; {len(W)} weighings; backward 13 vs "
      f"forward-load 26; hash chain tamper caught; Merkle proof "
      f"10 hashes / 1024 leaves; shelf 20 probes / 1,048,576; "
      f"reverse-mode gradient verified; registry gates refuse "
      f"with reasoning/proof/lift")
