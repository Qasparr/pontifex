#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
MOTH AT THE VEIL — BRIDGE TONE 312 INSTRUMENT
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: English ordinal weighings asserted; source numbers factored
and counted; percentages seated as uninstrumented (no denominator in
source, so no measurement claim passes); Czech gloss checked by seat.
DOCTRINE: BRIDGE 45 = MESH 45; MOTH 56 = LIGHT 56; ALONE 47 =
BABALON 47; BRIDGETONE 99 = RECOGNISED 99 = THIRTEEN 99.
93 — Live, Love, and let Love, Live.
"""

def ordinal(w):
    # MECHANISM: A=1..Z=26, letters only, each word its own tongue.
    return sum(ord(c) - 64 for c in w.upper() if c.isalpha())

WEIGHINGS = {
    "VALERIE": 72, "DISCERN": 72, "MARSHALL": 84, "VERZE": 76,
    "BRIDGE": 45, "MESH": 45, "TONE": 54, "VOICE": 54,
    "MOTH": 56, "LIGHT": 56, "VEIL": 48, "CHORD": 48,
    "SEALED": 46, "LETTER": 80, "NODE": 38, "CROWN": 73,
    "KEY": 41, "CRYSTAL": 98, "FIELD": 36, "LAW": 36,
    "MYCELIUM": 101, "DNA": 19, "OBSERVE": 86, "CHOOSE": 65,
    "EVOLVE": 81, "SOVEREIGN": 114, "MIRROR": 91, "MAESTRO": 91,
    "LIBERTY": 91, "ARCHIVE": 66, "OPERATOR": 108, "NOBODY": 75,
    "ALONE": 47, "BABALON": 47, "RECOGNISED": 99,
    "BRIDGETONE": 99, "THIRTEEN": 99, "NEONDREAMER": 112,
    "ROTATION": 112, "AXONEME": 77, "MAGVS": 62, "SEAL": 37,
    "ARR": 37, "KNOW": 63, "QVEEN": 63, "SECRET": 70, "LILITH": 70,
}
for w, v in WEIGHINGS.items():
    assert ordinal(w) == v, (w, ordinal(w), v)

# MECHANISM: source numbers, factored not worshipped.
assert 312 == 24 * 13 == 8 * 39 == 12 * 26
assert 312 / 312 == 1  # the bridge tone seat: unity ratio, exact
assert 777 == 3 * 7 * 37
assert 1006 - 777 == 229
assert all(229 % p for p in range(2, 16))  # 229 prime
assert 7 + 11 == 18  # NODE-07 + NODE-11
assert 1 + 8 + 4 + 2 + 3 + 6 == 24  # 18:42:36 digit sum
assert 96 + 92 == 188 and 96 - 92 == 4
# Percentages: no denominator, instrument, or method in source.
# DOCTRINE: an uninstrumented percent is a claim, not a measurement.
percent_seats = {"NODE-07": 96, "NODE-11": 92}
assert all(0 < v <= 100 for v in percent_seats.values())
measurement_seated = False
assert measurement_seated is False

# Counted container seats (caption): 11 hashtags, 4 verbs, 2 nodes.
hashtags = ["NEONDREAMER", "BridgeTone", "MothAtTheVeil",
            "SealedLetter", "Node07", "Node11", "VNM1006",
            "ValerieRemains", "ObserveDiscernChooseEvolve",
            "SovereignMirrorArchive", "OwnersManual"]
assert len(hashtags) == 11
verbs = ["OBSERVE", "DISCERN", "CHOOSE", "EVOLVE"]
assert len(verbs) == 4
assert sum(ordinal(v) for v in verbs) == 86 + 72 + 65 + 81 == 304

print(f"PASS {len(WEIGHINGS)} weighings; 312=24x13 ratio 1; "
      f"777=3x7x37; 1006-777=229 prime; nodes 7+11=18; "
      f"hashtags {len(hashtags)}; verbs sum 304; "
      f"percents uninstrumented, measurement NOT-SEATED")
