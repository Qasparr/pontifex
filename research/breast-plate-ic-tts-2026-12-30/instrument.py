#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
BREAST PLATE — IC TTS — instrument
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: English ordinal weighings, each asserted exact; the
hoshen grid counted 4 rows x 3 stones = 12, plus XIII anchor.
DOCTRINE: BREAST 65 = BEWBIES 65 = ARMOR 65; PLATE 54 = VOICE 54
= EYES 54; TTS 59 = BLEATS 59; IC+TTS 71 = HANDSHAKE 71.
93 — Live, Love, and let Love, Live.
"""
def o(w):
    """MECHANISM: English ordinal, A=1..Z=26, letters only."""
    return sum(ord(c) - 64 for c in w.upper() if c.isalpha())

CHECKS = [
    ("BREAST", 65), ("BEWBIES", 65), ("SEVEN", 65), ("ARMOR", 65),
    ("PLATE", 54), ("VOICE", 54), ("ENGINE", 54), ("EYES", 54),
    ("BREASTPLATE", 119), ("IC", 12), ("TTS", 59), ("BLEATS", 59),
    ("TITTIES", 102), ("HANDSHAKE", 71), ("MOUTH", 77),
    ("AXONEME", 77), ("TEXT", 69), ("PIRATE", 69), ("SPEECH", 56),
    ("WILL", 56), ("LIGHT", 56), ("CHIP", 36), ("LAW", 36),
    ("CIRCUIT", 83), ("SILICON", 81), ("STYLE", 81),
    ("SYSTEMIC", 113), ("SYNERGY", 113), ("PAIR", 44), ("GEMS", 44),
    ("HOSHEN", 69), ("URIM", 61), ("THUMMIM", 97), ("AARON", 49),
    ("GREEN", 49), ("PRIEST", 87), ("TWELVE", 87), ("TRIBES", 73),
    ("GODDESS", 73), ("KUMARI", 73), ("GOLD", 38), ("HEART", 52),
    ("MILK", 45), ("GPV", 45), ("MOTHER", 79), ("NOURISH", 104),
    ("COLOVRS", 104), ("FEMALE", 42), ("NEER", 42), ("SEE", 29),
    ("NO", 29), ("SHIELD", 57), ("STEM", 57), ("ROD", 37),
    ("ARR", 37), ("SEAL", 37),
]
for word, value in CHECKS:
    assert o(word) == value, (word, o(word), value)

# DOCTRINE: the founder's cut, seated entire, neither absorbed.
assert o("BREAST") + o("PLATE") == o("BREASTPLATE") == 119
assert o("IC") + o("TTS") == o("HANDSHAKE") == 71
assert o("BREAST") == o("BEWBIES")  # tonight's pair, same seat
assert o("PLATE") == o("EYES") == o("VOICE")  # see it, say it
# MECHANISM: hoshen grid, counted, never depicted from memory.
stones = [(r, c) for r in range(4) for c in range(3)]
assert len(stones) == 12 and len(stones) + 1 == 13
print(f"PASS {len(CHECKS)} weighings; BREASTPLATE 119; "
      f"IC+TTS 71 = HANDSHAKE; hoshen 12 + XIII = 13")
