#!/usr/bin/env python3
# 93
# THE QURAN / N IRAQ MIRROR — second-look instrument
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# MECHANISM: imports the seated Denunciation Calibration transform
# (../pig_latin_test.py, rules R1-R10), never re-implements it;
# measures the Latin-dress mirror seat by seat (QURAN reversed =
# NARUQ against NIRAQ), the Arabic-script seat (قرآن reversed
# against عراق, exact and alif-folded), multiset overlaps, English
# ordinal bridge weights, Arabic abjad weights (Mashriqi order;
# آ seated at alif's 1, reasoning printed in the dossier), and
# denunciation transforms with collision check against the
# 13,145-row table's reference forms.
# DOCTRINE: correspondence tier, respectful register. The founder's
# observation is weighed, not promoted; where the mirror parts is
# printed at the same size as where it holds. No 93 manufactured.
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

SET = ["QURAN", "QUR'AN", "NARUQ", "N IRAQ", "NIRAQ", "IRAQ"]

# Mashriqi abjad order, values of record.
ABJAD = {
    "ا": 1, "آ": 1, "أ": 1, "إ": 1, "ب": 2, "ج": 3, "د": 4, "ه": 5,
    "و": 6, "ز": 7, "ح": 8, "ط": 9, "ي": 10, "ك": 20, "ل": 30,
    "م": 40, "ن": 50, "س": 60, "ع": 70, "ف": 80, "ص": 90, "ق": 100,
    "ر": 200, "ش": 300, "ت": 400, "ث": 500, "خ": 600, "ذ": 700,
    "ض": 800, "ظ": 900, "غ": 1000, "ء": 1,
}


def abjad(word):
    return sum(ABJAD[ch] for ch in word)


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
            "ordinal": ordinal(term.replace("'", "").replace(" ", "")),
            "initial_letter_changed": term[0] != out[0],
            "apostrophe_in": "'" in term,
            "apostrophe_out": "'" in out,
            "length_delta": len(out.replace(" ", "")) - len(term.replace(" ", "")),
        })

    table_forms = set()
    with open(os.path.join(PARENT, "denunciation-table.csv"),
              newline="", encoding="utf-8") as fh:
        for rec in csv.DictReader(fh):
            if rec.get("transformed"):
                table_forms.add(rec["transformed"].strip().upper())
    for r in rows:
        r["collides_with_blacks_table"] = r["denunciation"].upper() in table_forms

    quran_ar = "قرآن"          # Qur'ān
    iraq_ar = "عراق"           # ʿIrāq
    al_iraq_ar = "العراق"      # al-ʿIrāq
    fold = lambda s: s.replace("آ", "ا")  # noqa: E731

    result = {
        "set": rows,
        "within_set_uniquely_decodable":
            len(set(r["denunciation"] for r in rows)) / len(rows),
        "table_reference_forms_indexed": len(table_forms),
        "english_calibration_universal_program": 0.9841,
        "latin_mirror": {
            "quran_reversed": "QURAN"[::-1],
            "seat_matches_naruq_vs_niraq": seat_matches("NARUQ", "NIRAQ"),
            "seats": 5,
            "multiset_overlap_quran_niraq": multiset_overlap("QURAN", "NIRAQ"),
        },
        "arabic_mirror": {
            "quran": quran_ar,
            "quran_reversed": quran_ar[::-1],
            "iraq": iraq_ar,
            "seat_matches_exact": seat_matches(quran_ar[::-1], iraq_ar),
            "seat_matches_alif_folded":
                seat_matches(fold(quran_ar[::-1]), fold(iraq_ar)),
            "seats": 4,
            "multiset_overlap_exact": multiset_overlap(quran_ar, iraq_ar),
            "multiset_overlap_alif_folded":
                multiset_overlap(fold(quran_ar), fold(iraq_ar)),
        },
        "abjad": {
            "قرآن": abjad(quran_ar),
            "عراق": abjad(iraq_ar),
            "العراق": abjad(al_iraq_ar),
            "breakdown_قرآن": {ch: ABJAD[ch] for ch in quran_ar},
            "breakdown_عراق": {ch: ABJAD[ch] for ch in iraq_ar},
            "breakdown_العراق": {ch: ABJAD[ch] for ch in al_iraq_ar},
        },
    }
    with open(os.path.join(HERE, "quran-iraq-results.json"), "w",
              encoding="utf-8") as fh:
        json.dump(result, fh, indent=1, ensure_ascii=False)
    print(json.dumps(result, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
# 93 — Live, Love, and let Love, Live.
