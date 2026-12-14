#!/usr/bin/env python3
# 93
# THE N ANCHORAGE MIRROR — instrument
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# MECHANISM: imports the seated Denunciation Calibration transform
# (../pig_latin_test.py, rules R1-R10), never re-implements it;
# measures the reversal seat by seat (ANCHORAGE reversed =
# EGAROHCNA against the founder's "N ANCHORAGE" closed up,
# NANCHORAGE), the ANCHOR+AGE decomposition, English ordinal
# bridge weights, Agrippa Latin-bank weights (ANCHORA seat),
# and denunciation transforms with collision check against the
# 13,145-row table's reference forms.
# DOCTRINE: correspondence tier. Anchorage is the founder's
# office term (Zero-Trust Anchorage); the observation is
# weighed, not promoted. Where the mirror parts is printed at
# the same size as where it holds. No 93 manufactured.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
import csv
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
PARENT = os.path.dirname(HERE)
sys.path.insert(0, PARENT)
from pig_latin_test import transform_text, ordinal  # noqa: E402

SET = ["ANCHORAGE", "N ANCHORAGE", "NANCHORAGE", "EGAROHCNA",
       "ANCHOR", "AGE", "ANCHORA"]

# Agrippa Latin bank of record (house seat: W=0 silent, VV=44).
AGRIPPA = {
    "A": 1, "B": 2, "C": 3, "D": 4, "E": 5, "F": 6, "G": 7, "H": 8,
    "I": 9, "K": 10, "L": 20, "M": 30, "N": 40, "O": 50, "P": 60,
    "Q": 70, "R": 80, "S": 90, "T": 100, "V": 200, "X": 300,
    "Y": 400, "Z": 500, "J": 9, "U": 200, "W": 0,
}


def agrippa(word):
    return sum(AGRIPPA[ch] for ch in word if ch.isalpha())


def seat_matches(a, b):
    return sum(1 for x, y in zip(a, b) if x == y)


def multiset_overlap(a, b):
    return sum((Counter(a) & Counter(b)).values())


def main():
    # Reference forms from the denunciation table for collision check.
    refs = set()
    table = os.path.join(PARENT, "denunciation-table.csv")
    if os.path.exists(table):
        with open(table, newline="", encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                for v in row.values():
                    if v:
                        refs.add(v.strip().upper())

    rows = []
    for term in SET:
        t = transform_text(term)
        rows.append({
            "term": term,
            "ordinal": ordinal(term),
            "agrippa": agrippa(term.upper().replace(" ", "")),
            "transform": t,
            "collides_with_table": t.strip().upper() in refs,
        })

    rev = "ANCHORAGE"[::-1]
    mirror = {
        "reversal": rev,
        "reversal_vs_NANCHORAGE_seats": seat_matches(rev, "NANCHORAGE"),
        "reversal_vs_NANCHORAGE_len": max(len(rev), len("NANCHORAGE")),
        "multiset_overlap_rev_NANCHORAGE":
            multiset_overlap(rev, "NANCHORAGE"),
        "decomposition_exact": ("ANCHOR" + "AGE") == "ANCHORAGE",
        "anchor_plus_age_ordinal": ordinal("ANCHOR") + ordinal("AGE"),
        "anchorage_ordinal": ordinal("ANCHORAGE"),
        "n_anchorage_ordinal": ordinal("NANCHORAGE"),
    }
    out = {"rows": rows, "mirror": mirror,
           "table_reference_forms": len(refs)}
    print(json.dumps(out, indent=2))
    with open(os.path.join(HERE, "anchorage-results.json"), "w",
              encoding="utf-8") as fh:
        json.dump(out, fh, indent=2)


if __name__ == "__main__":
    main()
