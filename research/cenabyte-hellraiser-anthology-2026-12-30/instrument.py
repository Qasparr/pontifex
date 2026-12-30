#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
CENABYTE HELLRAISER ANTHOLOGY — instrument
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: recomputes every weighing; courts shared bodies ENSOR and
ENATOR letter-exact; models stress-tensor traction; models sensor
array tensor shape; builds CENABYTE eight-bit register with consent,
syndrome, rollback, defense, pentest, parity gates refusing CARRY
without consent; counts 256 states.
DOCTRINE: TENSOR 91 = MAESTRO; SENSOR 90 = QASPARR = CONSENT;
XENATOR 97 = PLEASURE; SENATOR 92 = LEVIATHAN;
CENABYTE 75 = MARRY = UNIFY = SUFFER;
HELLRAISER 107 = TREASURE = ENGINEERING.
93 — Live, Love, and let Love, Live.
"""

def ordinal(word):
    """MECHANISM: English ordinal bank, A=1..Z=26, letters only."""
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())

WEIGHINGS = {
    "TENSOR": 91, "SENSOR": 90, "ENSOR": 71, "MAESTRO": 91,
    "LIBERTY": 91, "DETROIT": 91, "QASPARR": 90, "CONSENT": 90,
    "HANDSHAKE": 71, "GRAMMAR": 71, "XENA": 44, "ELDER": 44,
    "TOR": 53, "REBIS": 53, "LINEAGE": 53, "XENATOR": 97,
    "PLEASURE": 97, "SENATOR": 92, "LEVIATHAN": 92,
    "COUNCIL": 77, "AXONEME": 77, "RESEARCH": 77,
    "CENA": 23, "BYTE": 52, "BITE": 36, "LAW": 36,
    "CENABYTE": 75, "MARRY": 75, "UNIFY": 75, "SUFFER": 75,
    "CENOBITE": 73, "CENO": 37, "SEAL": 37, "ARR": 37,
    "HELLRAISER": 107, "TREASURE": 107, "ENGINEERING": 107,
    "ANTHOLOGY": 117, "BLUEPRINT": 117, "EXPANSION": 117,
    "LAMENT": 65, "METHOD": 65, "CENTER": 65,
    "CONFIGURATION": 152, "LABYRINTH": 109, "THRESHOLD": 109,
    "TRITONAL": 109, "HOOK": 49, "GREEN": 49, "CREW": 49,
    "CHAIN": 35, "BOX": 41, "OZ": 41, "LEX": 41, "ASCII": 41,
    "PUZZLE": 106, "RHAPSODY": 106, "DESIRE": 60, "ORDER": 60,
    "KEEPER": 60, "WORD": 60, "PAIN": 40, "STRESS": 100,
    "TRACTION": 100, "SIGNAL": 62, "MAGVS": 62, "ARRAY": 63,
    "QVEEN": 63, "KNOW": 63, "PURPLE": 88, "GOLD": 38,
}
for word, value in WEIGHINGS.items():
    assert ordinal(word) == value, (word, ordinal(word), value)
assert WEIGHINGS["PURPLE"] + WEIGHINGS["GOLD"] + WEIGHINGS["GREEN"] == 175

# MECHANISM: shared bodies letter-exact; literal equality fails proofed.
assert "T" + "ENSOR" == "TENSOR" and "S" + "ENSOR" == "SENSOR"
assert "TENSOR" != "SENSOR" and ordinal("TENSOR") - ordinal("SENSOR") == 1
assert "XENA" + "TOR" == "XENATOR" and "XENATOR" != "SENATOR"
assert ordinal("XENATOR") - ordinal("SENATOR") == 5
assert "CENA" + "BYTE" == "CENABYTE" and "CENABYTE" != "CENOBITE"
assert ordinal("CENABYTE") - ordinal("CENOBITE") == 2

# MECHANISM: stress tensor traction t = sigma n; direction can turn.
sigma = [[10.0, 2.0, 0.0], [2.0, -4.0, 1.0], [0.0, 1.0, 6.0]]
normal = [1.0, 0.0, 0.0]
traction = [sum(sigma[i][j] * normal[j] for j in range(3)) for i in range(3)]
assert traction == [10.0, 2.0, 0.0]

# MECHANISM: sensor array evidence shape channels x axes x time.
channels, axes, samples = 8, 3, 13
assert channels * axes * samples == 312

# DOCTRINE: CENABYTE register bits; consent gates CARRY.
BITS = {
    "CHANNEL_OPEN": 0, "HOOK_TENSION": 1, "CONSENT": 2,
    "SYNDROME_VALID": 3, "ROLLBACK_ARMED": 4, "DEFENSE_WITNESS": 5,
    "PENTEST_WITNESS": 6, "ANCHOR_PARITY": 7,
}
assert len(BITS) == 8 and 2 ** 8 == 256

def carry_allowed(state):
    """MECHANISM: CARRY only with consent, syndrome, rollback, witnesses."""
    required = ["CONSENT", "SYNDROME_VALID", "ROLLBACK_ARMED",
                "DEFENSE_WITNESS", "PENTEST_WITNESS"]
    return all(state >> BITS[name] & 1 for name in required)

full = sum(1 << bit for bit in BITS.values())
assert full == 255 and carry_allowed(full)
for name in ["CONSENT", "SYNDROME_VALID", "ROLLBACK_ARMED",
             "DEFENSE_WITNESS", "PENTEST_WITNESS"]:
    assert not carry_allowed(full & ~(1 << BITS[name])), name

print(f"PASS weighings={len(WEIGHINGS)} tensor-sensor delta=1 "
      f"xenator-senator delta=5 cenabyte states=256 carry-gate=consent")
