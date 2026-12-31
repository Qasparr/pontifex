#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
CROCKER, NOT CROWLEY — THE SOVEREIGNTY CUBE — instrument
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: English ordinal weighings asserted exact; cube counted
6 faces / 8 vertices / 12 edges; prime faces 2,3,5,7,11,13;
108 modules and 312 seats factored, never promoted to proof.
DOCTRINE: CHRISTOPHER 139 = CURIOSITY 139; TRIADIC 64 = THELEMA 64
= ETHICS 64; DOMINION 93; INVARIANT 108; CROCKER 73, CROWLEY 101.
93 — Live, Love, and let Love, Live.
"""
def o(w):
    """MECHANISM: English ordinal, A=1..Z=26, letters only."""
    return sum(ord(c) - 64 for c in w.upper() if c.isalpha())

CHECKS = [
    ("CROCKER", 73), ("CROWLEY", 101), ("CHRIS", 57),
    ("CHRISTOPHER", 139), ("CURIOSITY", 139), ("GNOME", 54),
    ("BADHI", 24), ("BODHI", 38), ("GOLD", 38), ("SOVEREIGNTY", 159),
    ("SOVEREIGN", 114), ("IMAGINATION", 112), ("DIGNITY", 88),
    ("PURPLE", 88), ("CUBE", 31), ("KERNEL", 65), ("CENTER", 65),
    ("BREAST", 65), ("ARMOR", 65), ("PRIME", 61), ("URIM", 61),
    ("TRIADIC", 64), ("THELEMA", 64), ("ETHICS", 64),
    ("RESONANCE", 94), ("MAGNETIC", 72), ("ORIGIN", 72),
    ("NULL", 59), ("TTS", 59), ("BLEATS", 59), ("SYMMETRY", 138),
    ("INVARIANT", 108), ("IDENTITY", 106), ("COGNITION", 106),
    ("REALITY", 90), ("QASPARR", 90), ("DOMINION", 93),
    ("SCRUTINY", 129), ("GOVERNANCE", 104), ("COLOVRS", 104),
    ("ARCHITECTURE", 131), ("STAR", 58), ("WILL", 56),
    ("SPEECH", 56), ("LOVE", 54), ("VOICE", 54), ("PLATE", 54),
    ("ENGINE", 54), ("LAW", 36), ("CHIP", 36), ("SIX", 52),
    ("HEART", 52), ("FACE", 15), ("GREEN", 49), ("AXONEME", 77),
    ("FLAGPOLE", 74), ("BABALON", 47), ("SEAL", 37), ("ARR", 37),
    ("QVEEN", 63), ("LILITH", 70), ("TRVVTH", 110), ("SYNERGY", 113),
    ("LOTUS", 87), ("TRIBES", 73), ("GODDESS", 73), ("SHIELD", 57),
    ("STEM", 57), ("APPROVAL", 101), ("BESTOWED", 93),
    ("FREELY", 71), ("HANDSHAKE", 71),
]
for word, value in CHECKS:
    assert o(word) == value, (word, o(word), value)

# DOCTRINE: the answer seat in arithmetic — two names, two numbers.
assert o("CROCKER") != o("CROWLEY") and o("CROWLEY") - o("CROCKER") == 28
assert o("CHRISTOPHER") == o("CURIOSITY")  # the author weighs his theme
assert o("TRIADIC") == o("THELEMA") == o("ETHICS")  # resemblance seat
assert o("DOMINION") == 93 and o("BESTOWED") == 93  # scrutiny seat
assert o("INVARIANT") == 108  # the module count, correspondence only
assert o("CROWLEY") == o("APPROVAL")  # dignity not bestowed by approval
# MECHANISM: cube counted, prime faces counted, factors exact.
faces, vertices, edges = 6, 8, 12
assert faces - edges + vertices == 2  # Euler characteristic, sphere seat
primes = [2, 3, 5, 7, 11, 13]
assert len(primes) == faces and sum(primes) == 41
assert 108 == 12 * 9 == 6 * 18 and 312 == 24 * 13 == 12 * 26
# MECHANISM: name proximity measured, never mistaken for identity.
shared = sum(1 for a, b in zip("CROCKER", "CROWLEY") if a == b)
assert shared == 4  # C,R,O,E in place; three seats part
print(f"PASS {len(CHECKS)} weighings; CROCKER 73 / CROWLEY 101; "
      f"CHRISTOPHER=CURIOSITY 139; TRIADIC=THELEMA=ETHICS 64; "
      f"cube 6/8/12 Euler 2; primes sum 41; 108 and 312 factored")
