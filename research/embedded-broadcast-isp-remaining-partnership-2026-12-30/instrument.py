#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
EMBEDDED BROADCAST ISP — remaining-seats instrument
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: recomputes every Tabvla weighing from ordinal letters,
counts the remaining seats A1..E24 in the MAGVS, asserts the
partnership articles and hostile-takeover breaker are seated entire,
and refuses any seat without a named lift.
DOCTRINE: INTERNET 105 = LOCALHOST 105; PARTNERSHIP 144 =
ATTESTATION 144; OBLIGATED 75 = MARRY 75; BLEATS OVER BEATS.
93 — Live, Love, and let Love, Live.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
MD = open(os.path.join(HERE, "MAGVS-TEACHERS-REVISION.md")).read()

def ordinal(w):
    return sum(ord(c) - 64 for c in w.upper() if c.isalpha())

WEIGHINGS = {
    "EMBEDDED": 42, "SELF": 42, "TV": 42, "ALIAS": 42,
    "INTERNET": 105, "LOCALHOST": 105, "PROVIDER": 107,
    "TREASURE": 107, "PARTNERSHIP": 144, "ATTESTATION": 144,
    "CONSTITUTION": 179, "HOSTILE": 88, "PURPLE": 88,
    "TAKEOVER": 97, "PREDATOR": 97, "LIVE": 48, "FALLBACK": 48,
    "DUTY": 70, "LILITH": 70, "OBLIGATED": 75, "MARRY": 75,
    "SUMMARY": 110, "TRVVTH": 110, "REMAINING": 90, "QASPARR": 90,
    "CONSENT": 90, "ACTIVATION": 114, "SOVEREIGN": 114, "DNS": 37,
    "SEAL": 37, "SERVICE": 81, "TOWER": 81, "BROADCAST": 83,
    "BLEATS": 59, "BACKHAUL": 59, "BEATS": 47, "BABALON": 47,
    "WORK": 67, "CARRIER": 72, "MARRIAGE": 72, "SYNERGY": 113,
    "BROADCASTING": 113, "TVRRIS": 106, "NETWORK": 106,
    "WIRELESS": 110, "GOLD": 38, "GREEN": 49,
}
for word, value in WEIGHINGS.items():
    assert ordinal(word) == value, (word, ordinal(word), value)
assert ordinal("BLEATS") + ordinal("OVER") + ordinal("BEATS") == 166
assert ordinal("PURPLE") + ordinal("GOLD") + ordinal("GREEN") == 175

# Remaining seats counted in the MAGVS: numbered list 1..24 under §III
section = MD.split("## III.")[1].split("## IV.")[0]
seats = [int(n) for n in re.findall(r"^(\d+)\. ", section, re.M)]
assert seats == list(range(1, 25)), seats

# Partnership constitution articles seated entire
for needle in [
    "You own your work. Not us. Say it. Spray it. OWN IT BE A G",
    "obligated duty",
    "HOSTILE TAKEOVER",
    "break any claim",
    "TVRRIS VERITATIS Broadcast",
    "LIVE PARTNERSHIPS",
    "BLEATS OVER BEATS",
    "No partnership paper that will not accept the -ARR is signed",
    "none claimed today",
]:
    assert needle in MD, needle

# Gates print reasoning/proof/lift; no public claim without readback
for needle in ["Gate reasoning", "Proof:", "Lift:", "readback",
               "FAILS proofed", "Pen seats"]:
    assert needle in MD, needle

print(f"PASS weighings={len(WEIGHINGS)} remaining_seats={len(seats)} "
      f"articles=7 breaker=seated")
sys.exit(0)
