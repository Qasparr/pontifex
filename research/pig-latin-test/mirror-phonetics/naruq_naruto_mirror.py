#!/usr/bin/env python3
# 93
# THE NARUQ / NARUTO MIRROR — reference-question instrument
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# MECHANISM: imports the seated Denunciation Calibration transform
# (../pig_latin_test.py, rules R1-R10), never re-implements it;
# measures NARUQ (QURAN reversed) against NARUTO seat by seat and
# by multiset, weighs both on the English ordinal bridge, weighs
# ナルト in the house gojuon mint (positional bank, PROPOSED at
# bank level: na=21, ru=41, to=20 — read row-major a-i-u-e-o),
# seats the nearest kana dress of NARUQ (naruku) as CONSTRUCTED,
# and runs denunciation transforms with collision check against
# the 13,145-row table's reference forms.
# DOCTRINE: correspondence tier. The founder asked whether NARUQ
# is a Naruto reference; the instrument measures the resemblance
# and the dossier prints the documented name-chain beside it.
# No reference is claimed without evidence. No 93 manufactured.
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

SET = ["QURAN", "NARUQ", "NARUTO", "NARUTOMAKI"]

# House gojuon mint (Phase III, G1): gojuon positional, row-major
# a-i-u-e-o, holes seat no ghosts, hiragana/katakana one sign.
# Seats needed here, with their row reasoning:
GOJUON = {
    "な": 21, "ナ": 21,   # na-row head: a5 ka5 sa5 ta5 = 20, na = 21
    "る": 41, "ル": 41,   # ra-row: ya row ends 38, ra39 ri40 ru41
    "と": 20, "ト": 20,   # ta-row foot: ta16 chi17 tsu18 te19 to20
    "く": 8, "ク": 8,     # ka-row: ka6 ki7 ku8
}


def gojuon(word):
    return sum(GOJUON[ch] for ch in word)


def seat_matches(a, b):
    return sum(1 for x, y in zip(a, b) if x == y)


def multiset_overlap(a, b):
    return sum((Counter(a) & Counter(b)).values())


def main():
    rows = []
    for term in SET:
        out = transform_text(term)
        rows.append({
            "term": term,
            "denunciation": out,
            "ordinal": ordinal(term),
            "initial_letter_changed": term[0] != out[0],
            "length_delta": len(out) - len(term),
        })

    table_forms = set()
    with open(os.path.join(PARENT, "denunciation-table.csv"),
              newline="", encoding="utf-8") as fh:
        for rec in csv.DictReader(fh):
            if rec.get("transformed"):
                table_forms.add(rec["transformed"].strip().upper())
    for r in rows:
        r["collides_with_blacks_table"] = r["denunciation"].upper() in table_forms

    result = {
        "set": rows,
        "within_set_uniquely_decodable":
            len(set(r["denunciation"] for r in rows)) / len(rows),
        "table_reference_forms_indexed": len(table_forms),
        "english_calibration_universal_program": 0.9841,
        "latin_mirror": {
            "quran_reversed": "QURAN"[::-1],
            "seat_matches_naruq_vs_naruto": seat_matches("NARUQ", "NARUTO"),
            "seats_shorter": 5,
            "seats_longer": 6,
            "shared_prefix": "NARU",
            "multiset_overlap": multiset_overlap("NARUQ", "NARUTO"),
        },
        "ordinal_bridge": {
            "NARUQ": ordinal("NARUQ"),
            "NARUTO": ordinal("NARUTO"),
            "shared_prefix_NARU": ordinal("NARU"),
            "Q_seat": ordinal("Q"),
            "TO_seats": ordinal("TO"),
        },
        "gojuon_mint": {
            "ナルト": gojuon("ナルト"),
            "breakdown_ナルト": {ch: GOJUON[ch] for ch in "ナルト"},
            "ナルク_constructed_nearest_dress_of_NARUQ": gojuon("ナルク"),
            "breakdown_ナルク": {ch: GOJUON[ch] for ch in "ナルク"},
        },
    }
    with open(os.path.join(HERE, "naruq-naruto-results.json"), "w",
              encoding="utf-8") as fh:
        json.dump(result, fh, indent=1, ensure_ascii=False)
    print(json.dumps(result, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
# 93 — Live, Love, and let Love, Live.
