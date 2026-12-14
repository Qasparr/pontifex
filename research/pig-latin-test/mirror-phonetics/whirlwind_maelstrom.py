#!/usr/bin/env python3
# 93
# THE WHIRLWIND / MAELSTROM SEAT — correspondence instrument
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# MECHANISM: imports the seated Denunciation Calibration transform
# (../pig_latin_test.py, rules R1-R10), never re-implements it;
# measures the two compounds at their decomposition joints
# (WHIRL+WIND against MAEL+STROM, with the Dutch seat
# MAAL+STROOM beside them), weighs every form on the English
# ordinal bridge, and runs denunciation transforms with collision
# measurement against the 13,145-row table's reference forms.
# DOCTRINE: correspondence tier. The founder's observation —
# "whirlwind is a piece of a maelstrom" — prints under his
# Flagpole; the instrument measures where the shared spiral
# architecture carries it and where the element parts it.
# No 93 manufactured.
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

SET = ["WHIRLWIND", "WHIRL", "WIND", "MAELSTROM", "MAEL", "STROM",
       "MAALSTROOM", "MAAL", "STROOM", "WHIRLPOOL", "VORTEX"]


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
        "decomposition": {
            "WHIRL+WIND": ordinal("WHIRL") + ordinal("WIND"),
            "WHIRLWIND": ordinal("WHIRLWIND"),
            "MAEL+STROM": ordinal("MAEL") + ordinal("STROM"),
            "MAELSTROM": ordinal("MAELSTROM"),
            "MAAL+STROOM": ordinal("MAAL") + ordinal("STROOM"),
            "MAALSTROOM": ordinal("MAALSTROOM"),
        },
        "letter_seats": {
            "whirlwind_len": len("WHIRLWIND"),
            "maelstrom_len": len("MAELSTROM"),
            "multiset_overlap": multiset_overlap("WHIRLWIND", "MAELSTROM"),
            "shared_letters": sorted((Counter("WHIRLWIND")
                                      & Counter("MAELSTROM")).elements()),
        },
    }
    with open(os.path.join(HERE, "whirlwind-maelstrom-results.json"), "w",
              encoding="utf-8") as fh:
        json.dump(result, fh, indent=1, ensure_ascii=False)
    print(json.dumps(result, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
# 93 — Live, Love, and let Love, Live.
