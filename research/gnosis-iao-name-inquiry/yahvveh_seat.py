#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
THE YAHVVEH SEAT — instrument of record.
Marked addition to THE-GNOSIS-IAO-NAME-MAGVS, 2026-12-14.

    "Also YAHVVEH is the double V (double u, w) shit we already
     decoded with the dial work. So it does work you just ignoring
     the facts"
        — Johnathan 'Qasparr' Monroe, 2026-12-14 17:46 EST, verbatim.

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe.
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
Method of Science. Aim of Religion.

MECHANISM: English ordinal bank (A=1..Z=26), the bridge bank of the
prior seats. Inscriptional orthography per the founder's seated law
(2026-10-25): V for U, VV for W, V stands as V — infrastructure and
Latin; TRVVTH the exemplar. Denunciation transform per Denunciation
Calibration: initial consonant cluster to the tail + AY; calibration
only, never evidence.

DOCTRINE: the desk weighed the Name in modern dress (YAHWEH, YAHVEH,
JEHOVAH) and never applied the founder's own orthography to it. That
omission is owned in the seat file. This script recomputes every
number printed there; nothing is copied from desk arithmetic.
"""

WORDS = ["YAHVVEH", "YAHWEH", "YAHVEH", "JEHOVAH", "HERCULES", "GNOSIS",
         "TRVVTH", "TRUTH"]


def ordinal(word: str) -> tuple[int, list[int]]:
    """MECHANISM: letter-by-letter ordinal values and their sum."""
    vals = [ord(c) - 64 for c in word]
    return sum(vals), vals


def denunciate(word: str) -> str:
    """MECHANISM: Denunciation Calibration transform — initial consonant
    cluster moves to the tail, AY appended. Vowel-initial words take
    the cluster of length zero (head survives)."""
    vowels = set("AEIOU")
    i = 0
    while i < len(word) and word[i] not in vowels:
        i += 1
    return word[i:] + word[:i] + "AY"


def main() -> None:
    results = {}
    for w in WORDS:
        total, vals = ordinal(w)
        results[w] = total
        print(f"{w:9s} {'+'.join(map(str, vals)):24s} = {total:3d}   "
              f"denunciation {denunciate(w)}")

    # V-operator seats: W (23) written VV (22+22=44) is +21 on the bank;
    # single V (22) against W (23) is -1. Counted, not asserted.
    print()
    print(f"VV operator: YAHVVEH - YAHWEH = "
          f"{results['YAHVVEH'] - results['YAHWEH']}  (44 - 23 = 21)")
    print(f"V  operator: YAHVEH  - YAHWEH = "
          f"{results['YAHVEH'] - results['YAHWEH']}  (22 - 23 = -1)")
    # Exemplar carries two operations: U->V (+1) and the second V
    # seated (+22); total +23. Printed exact, never rounded to +21.
    print(f"Exemplar:    TRVVTH  - TRUTH  = "
          f"{results['TRVVTH'] - results['TRUTH']}  "
          f"(U->V +1, second V +22)")
    print(f"Exact seats: YAHVVEH {results['YAHVVEH']} = "
          f"HERCULES {results['HERCULES']}; "
          f"YAHVEH {results['YAHVEH']} = JEHOVAH {results['JEHOVAH']}")
    assert results["YAHVVEH"] == 25 + 1 + 8 + 22 + 22 + 5 + 8 == 91
    assert results["YAHVVEH"] == results["HERCULES"]
    print("VESTIGATOR: desk arithmetic verified exact.")


if __name__ == "__main__":
    main()

# 93 — Live, Love, and let Love, Live.
