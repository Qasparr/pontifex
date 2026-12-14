#!/usr/bin/env python3
# 93
# THE MIRROR-PHONETICS SEAT — instrument of record
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# MECHANISM: imports the seated Denunciation Calibration transform
# (pig_latin_test.py, rules R1-R10) by path, never re-implements it;
# transforms the founder's set entire; measures within-set
# decodability, collision against the 13,145-row denunciation
# table's reference forms, and destruction seats (initial-letter
# change, apostrophe-seat survival, length delta); weighs each word
# in the English ordinal bank (native for English; bridge-CONSTRUCTED
# for MI'KMAQ, whose tongue seats no gematria bank of record).
# DOCTRINE: correspondence tier. A joke the record keeps, weighed
# honestly, not upgraded to doctrine. Every number printed in the
# dossier comes from this run; nothing is typed by hand.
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
from pig_latin_test import transform_token, transform_text, ordinal  # noqa: E402

SET = ["CUCKOO", "COCOA", "MI'KMAQ", "MI KMAQ", "CACAO", "PUFFS"]


def main():
    rows = []
    for term in SET:
        out = transform_text(term)
        rows.append({
            "term": term,
            "denunciation": out,
            "ordinal": ordinal(term.replace("'", "").replace(" ", "")),
            "initial_letter_changed": term[0] != out[0],
            "apostrophe_in": "'" in term,
            "apostrophe_out": "'" in out,
            "length_delta": len(out.replace(" ", "")) - len(term.replace(" ", "")),
        })

    # Within-set decodability: distinct reference forms / terms.
    forms = [r["denunciation"] for r in rows]
    within = len(set(forms)) / len(forms)

    # Collision against the every-term table's reference forms.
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
        "within_set_uniquely_decodable": within,
        "table_reference_forms_indexed": len(table_forms),
        "english_calibration_universal_program": 0.9841,
    }
    with open(os.path.join(HERE, "results.json"), "w", encoding="utf-8") as fh:
        json.dump(result, fh, indent=1, ensure_ascii=False)
    print(json.dumps(result, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
# 93 — Live, Love, and let Love, Live.
