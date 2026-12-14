#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Method of Science, Aim of Religion."
# VESTIGATOR_CHECKS.PY — recompute every number in THE PSYCHIC
# HEALING PATTERN MAGVS from letters and tallies; refuse on parting.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
"""MECHANISM: ordinal weighing re-summed letter by letter; tally and
transform checks asserted. DOCTRINE: PONTIFEX over every number —
independently recomputed in its own bank before issuance."""

def ordinal(word):
    # MECHANISM: English ordinal bank, A=1..Z=26, native for English.
    return sum(ord(c) - 64 for c in word)

def denunciate(word):
    # MECHANISM: seated Pig Latin transform — vowel-initial takes
    # -WAY and moves nothing; else initial cluster to tail + AY.
    if word[0] in "AEIOU":
        return word + "WAY"
    i = 0
    while i < len(word) and word[i] not in "AEIOU":
        i += 1
    return word[i:] + word[:i] + "AY"

CHECKS = []
def check(name, got, want):
    ok = got == want
    CHECKS.append((name, got, want, ok))
    print(f"{'PASS' if ok else 'FAIL'} {name}: {got} (want {want})")

for word, want in [("DESIRE",60),("IMAGE",35),("CONCENTRATION",151),
                   ("PATTERN",94),("HEALING",56),("WILL",56),
                   ("LIGHT",56),("INTENTION",120),("ASTRAL",71),
                   ("SECRET",70),("PSYCHIC",83),("FAITH",44),
                   ("BLUEPRINT",117),("BODY",46),("FORCE",47),
                   ("DIRECTION",97),("FOCUS",64)]:
    check(f"ordinal {word}", ordinal(word), want)

check("triad entire", ordinal("DESIRE")+ordinal("IMAGE")+ordinal("CONCENTRATION"), 246)
check("tally 5+3+2+3+1", 5+3+2+3+1, 14)
check("no 93 in set", 93 in [ordinal(w) for w in
      ["DESIRE","IMAGE","CONCENTRATION","PATTERN","HEALING","INTENTION"]], False)
for word, want in [("DESIRE","ESIREDAY"),("IMAGE","IMAGEWAY"),
                   ("CONCENTRATION","ONCENTRATIONCAY"),("PATTERN","ATTERNPAY")]:
    check(f"denunciation {word}", denunciate(word), want)

for word, want in [("CORPVS",93),("CORPUS",92),("HEALED",35),("HEAL",26),("MAGE",26)]:
    check(f"ordinal {word}", ordinal(word), want)
check("IMAGE=HEALED", ordinal("IMAGE"), ordinal("HEALED"))

passed = sum(1 for c in CHECKS if c[3])
print(f"VESTIGATOR {passed}/{len(CHECKS)}")
assert passed == len(CHECKS), "VESTIGATOR PARTED — issuance refused"
