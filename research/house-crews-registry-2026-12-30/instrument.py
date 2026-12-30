#!/usr/bin/env python3
# 93
# HOUSE CREWS REGISTRY — instrument of record, D² seated to D■ 2026-12-30.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# Scientific Illuminism: Method of Science, Aim of Religion.
#
# MECHANISM: counts the crew census by crew (never a bare total typed by
# hand) and recomputes every printed weighing letter by letter on the
# English ordinal bank (A=1..Z=26), the bank the registry prints. A
# weighing that does not recompute fails the build; a census that does
# not sum fails the build. Correspondence tier only — a shared number
# is a bridge to court, never proof of intent.
# DOCTRINE: D²'s seat exists because the founder ordered it after the
# desk missed his feature once. The instrument guards the seat so the
# registry cannot silently lose him again: remove D■ and the census
# breaks; rename the feature and FEATURE 76 breaks.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.


def w(word: str) -> int:
    """English ordinal weighing: letters only, A=1 .. Z=26."""
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())


# Census by crew: Crown Fire, Undercurrent, Featured Voices,
# Mugetsu-Gumi, Sorrors of the Straight, D■ (D-BLOK + D²).
CREWS = {
    "Crown Fire": ["Sol Rey", "Ari Sparkz", "Sage Archer"],
    "Undercurrent": ["Noir", "Lullaby Lux", "Harbor June"],
    "Featured Voices": ["Qveen Bee", "Lady Lilith", "BANSHEE"],
    "Mugetsu-Gumi": ["Kurogane", "Yami", "Shion"],
    "Sorrors of the Straight": ["Sorror Center", "Sorror Left", "Sorror Right"],
    "D■": ["D-BLOK", "D²"],
}
ASSETS = ["Qasparr", "Lilith (featured)", "House Choir"]

checks = 0


def check(condition: bool, label: str) -> None:
    global checks
    assert condition, label
    checks += 1


check(len(CREWS) == 6, "six crews")
check(sum(len(m) for m in CREWS.values()) == 17, "17 crew seats")
check([len(m) for m in CREWS.values()] == [3, 3, 3, 3, 3, 2], "3+3+3+3+3+2")
check(CREWS["D■"] == ["D-BLOK", "D²"], "D² seated to D■, second member")
check(len(ASSETS) == 3, "three house assets beside the crews")
check(w("CREW") == 49 and w("HOOK") == 49 and w("YES") == 49, "CREW=HOOK=YES 49")
check(w("VOICE") == 54 and w("FRENCH") == 54 and w("DIALECT") == 54, "VOICE 54")
check(w("HOUSE") == 68, "HOUSE 68")
check(w("MEMBER") == 56 and w("WILL") == 56, "MEMBER=WILL 56")
check(w("FEATURE") == 76 and w("MASTER") == 76 and w("INVOKE") == 76, "FEATURE 76")
check(w("DBLOK") == 44 and w("BLOK") == 40, "D-BLOK 44, BLOK 40")
check(w("DSQUARED") == 89, "D SQUARED 89")

print(f"registry instrument {checks}/{checks} — D² seated to D■, 17 seats, 6 crews")

# 93 — Live, Love, and let Love, Live.
