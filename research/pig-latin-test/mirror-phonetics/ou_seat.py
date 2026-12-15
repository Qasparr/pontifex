#!/usr/bin/env python3
# 93
# THE OU SEAT — instrument of record
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR,
# All Rights Reserved, Without Prejudice).
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# Scientific Illuminism — Method of Science, Aim of Religion.
#
# MECHANISM: ordinal bridge-bank weighings + denunciation transforms for the
# OU seat, recomputed entire. DOCTRINE: ou is seated — the court decides the
# kind of seat tongue by tongue; no number rounded, no 93 manufactured.

import json

def ordinal(word: str) -> int:
    """English ordinal bank: A=1 .. Z=26, summed. Reasoning: the bridge bank
    of record for English dress forms; each word weighed in its own tongue,
    the bridge printed as correspondence."""
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())

def denunciate(word: str) -> str:
    """Denunciation Calibration transform, house rule of record: initial
    consonant cluster moves to the end + AY; vowel-initial takes YAY.
    Reasoning: calibration standard, never an evidence arm."""
    w = word.upper()
    vowels = "AEIOU"
    if w[0] in vowels:
        return w + "YAY"
    i = 0
    while i < len(w) and w[i] not in vowels:
        i += 1
    return w[i:] + w[:i] + "AY"

words = ["OU", "OV", "COCOA", "CUCKOO", "CACAO", "MOTHER", "VOWEL",
         "DIPHTHONG", "GLIDE", "ANCHOR", "COURSE"]
results = {
    "weighings_ordinal": {w: ordinal(w) for w in words},
    "denunciation": {w: denunciate(w) for w in ["OU", "OV", "COCOA", "CUCKOO"]},
    "greek_ou_isopsephy": {"omicron": 70, "upsilon": 400, "ou_total": 470},
    "checks": {
        "OV_equals_COCOA_37": ordinal("OV") == ordinal("COCOA") == 37,
        "OU_36_flank": ordinal("OU") == 36,
        "CUCKOO_68": ordinal("CUCKOO") == 68,
        "V_operator_plus1": ordinal("OV") - ordinal("OU") == 1,
    },
}
assert all(results["checks"].values()), results["checks"]
print(json.dumps(results, indent=2, ensure_ascii=False))
# 93 — Live, Love, and let Love, Live.
