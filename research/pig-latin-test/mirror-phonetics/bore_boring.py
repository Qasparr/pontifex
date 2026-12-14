#!/usr/bin/env python3
# 93
# THE BORE / BORING SEAT — correspondence instrument
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# MECHANISM: imports the seated Denunciation Calibration transform
# (../pig_latin_test.py, rules R1-R10), never re-implements it;
# weighs the BORE/BORING set on the English ordinal bridge and
# runs denunciation transforms with collision measurement against
# the 13,145-row table's reference forms.
# DOCTRINE: correspondence tier. The founder's observation —
# "boring, is a misused word itself. As to bore a thing is to
# drill or penetrate its nucleus" — prints under his Flagpole;
# the instrument measures the offices' dates and where tedium
# parted from drilling. No 93 manufactured.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
import csv
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PARENT = os.path.dirname(HERE)
sys.path.insert(0, PARENT)
from pig_latin_test import transform_text, ordinal  # noqa: E402

SET = ["BORE", "BORING", "BOREDOM", "DRILL", "PIERCE", "AUGER",
       "CALIBER", "CALIBRE", "WAVE", "ENNUI", "TEDIUM", "NUCLEUS"]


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
        "offices": {
            "drill_pierce_verb": "Old English borian, before 12th c. (MW); PIE *bher- cut/pierce",
            "hole_noun": "14th c. (MW)",
            "boring_action_noun": "mid-15th c. action of piercing (Etymonline)",
            "tidal_wave_noun": "MW first known use 1601; ME bare < Old Norse bara wave (separate root)",
            "caliber": "inside diameter of tube/barrel, from the hole noun",
            "tedium_noun": "1766 (MW) / 1768 verb; vogue word c.1780-81; origin uncertain",
            "boring_adj_tedium": "1840 wearying, causing ennui (Etymonline)",
            "boring_animals": "1853 animals that bore (Etymonline)",
        },
    }
    out_path = os.path.join(HERE, "bore-boring-results.json")
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(result, fh, indent=2)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
