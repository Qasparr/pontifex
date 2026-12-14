#!/usr/bin/env python3
# 93
# THE BABALON / BABYLON THE GREAT SEAT — correspondence instrument
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# MECHANISM: imports the seated Denunciation Calibration transform
# (../pig_latin_test.py), never re-implements it; weighs both
# names in their own banks — Greek isopsephy (Βαβυλών, ἡ μεγάλη,
# ΒΑΒΑΛΟΝ), Hebrew mispar hechrechi (בבל and the transliteration
# seat), English ordinal bridge — and runs denunciation with
# collision measurement against the table's reference forms.
# DOCTRINE: correspondence tier. The founder's observation —
# "So its a Babalon the Great reference" — prints under his
# Flagpole; the instrument measures the name-chains (Akkadian
# Bāb-ili, Hebrew בבל, Greek Βαβυλών, Revelation's Βαβυλὼν ἡ
# μεγάλη, Crowley's respelled BABALON, the house Supernal
# Mother) and where reference, derivation, or correspondence
# holds or parts. No 93 manufactured; flanks printed.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
import csv
import json
import os
import sys
import unicodedata
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
PARENT = os.path.dirname(HERE)
sys.path.insert(0, PARENT)
from pig_latin_test import transform_text, ordinal  # noqa: E402

# Greek isopsephy bank (Milesian numerals).
GREEK = {"α": 1, "β": 2, "γ": 3, "δ": 4, "ε": 5, "ϛ": 6, "ζ": 7,
         "η": 8, "θ": 9, "ι": 10, "κ": 20, "λ": 30, "μ": 40,
         "ν": 50, "ξ": 60, "ο": 70, "π": 80, "ϟ": 90, "ρ": 100,
         "σ": 200, "ς": 200, "τ": 300, "υ": 400, "φ": 500,
         "χ": 600, "ψ": 700, "ω": 800, "ϡ": 900}
# Hebrew mispar hechrechi bank (finals at standard values).
HEBREW = {"א": 1, "ב": 2, "ג": 3, "ד": 4, "ה": 5, "ו": 6, "ז": 7,
          "ח": 8, "ט": 9, "י": 10, "כ": 20, "ך": 20, "ל": 30,
          "מ": 40, "ם": 40, "נ": 50, "ן": 50, "ס": 60, "ע": 70,
          "פ": 80, "ף": 80, "צ": 90, "ץ": 90, "ק": 100, "ר": 200,
          "ש": 300, "ת": 400}


def weigh(word, bank):
    """Weigh a word letter by letter in its own bank.

    Diacritics (breathings, accents, niqqud) weigh nothing.
    """
    total = 0
    for ch in unicodedata.normalize("NFD", word):
        if unicodedata.combining(ch):
            continue
        total += bank.get(ch.lower(), 0)
    return total


SET = ["BABALON", "BABYLON", "BABEL", "GREAT", "HERA", "HEROD"]


def main():
    rows = []
    for term in SET:
        out = transform_text(term)
        rows.append({
            "term": term,
            "denunciation": out,
            "ordinal": ordinal(term),
            "initial_letter_changed": term[0] != out[0],
        })

    table_forms = set()
    with open(os.path.join(PARENT, "denunciation-table.csv"),
              newline="", encoding="utf-8") as fh:
        for rec in csv.DictReader(fh):
            if rec.get("transformed"):
                table_forms.add(rec["transformed"].strip().upper())
    for r in rows:
        r["collides_with_blacks_table"] = \
            r["denunciation"].upper() in table_forms

    result = {
        "set": rows,
        "within_set_uniquely_decodable":
            len(set(r["denunciation"] for r in rows)) / len(rows),
        "table_reference_forms_indexed": len(table_forms),
        "greek_isopsephy": {
            "Βαβυλών": weigh("Βαβυλών", GREEK),
            "ἡ": weigh("ἡ", GREEK),
            "μεγάλη": weigh("μεγάλη", GREEK),
            "Βαβυλὼν_ἡ_μεγάλη": weigh("Βαβυλών", GREEK)
                + weigh("ἡ", GREEK) + weigh("μεγάλη", GREEK),
            "ΒΑΒΑΛΟΝ": weigh("ΒΑΒΑΛΟΝ", GREEK),
            "πόρνη": weigh("πόρνη", GREEK),
            "μήτηρ": weigh("μήτηρ", GREEK),
            "Ἥρα": weigh("Ἥρα", GREEK),
        },
        "hebrew_hechrechi": {
            "בבל": weigh("בבל", HEBREW),
            "באבלון_transliteration_seat": weigh("באבלון", HEBREW),
            "בלל": weigh("בלל", HEBREW),
        },
        "letter_seats": {
            "BABALON_len": len("BABALON"),
            "BABYLON_len": len("BABYLON"),
            "shared_prefix": "BAB",
            "seat_matches": sum(
                1 for a, b in zip("BABALON", "BABYLON") if a == b),
            "multiset_overlap": sum(
                (Counter("BABALON") & Counter("BABYLON")).values()),
        },
    }
    with open(os.path.join(HERE, "babalon-babylon-results.json"), "w",
              encoding="utf-8") as fh:
        json.dump(result, fh, indent=1, ensure_ascii=False)
    print(json.dumps(result, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
# 93 — Live, Love, and let Love, Live.
