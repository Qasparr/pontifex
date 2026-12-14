#!/usr/bin/env python3
# 93
# THE HEROD / HERCULES SEAT — correspondence instrument
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# MECHANISM: imports the seated Denunciation Calibration transform
# (../pig_latin_test.py), never re-implements it; weighs both
# names in their own banks — Greek isopsephy (iota subscript
# counted and uncounted, both printed), Hebrew mispar hechrechi,
# Arabic abjad (mashriqi), English ordinal bridge — and runs
# denunciation with collision measurement against the table's
# reference forms.
# DOCTRINE: correspondence tier. The founder's question — "Is
# Herod a Hercules parallel?" — prints under his Flagpole; the
# instrument measures the name-chains (Ἡρακλῆς Hera+kleos against
# Ἡρῴδης heros+patronymic) and where the parallel holds or parts.
# No 93 manufactured; flanks printed, never rounded.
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
# Arabic abjad bank (mashriqi order).
ABJAD = {"ا": 1, "ب": 2, "ج": 3, "د": 4, "ه": 5, "و": 6, "ز": 7,
         "ح": 8, "ط": 9, "ي": 10, "ك": 20, "ل": 30, "م": 40,
         "ن": 50, "س": 60, "ع": 70, "ف": 80, "ص": 90, "ق": 100,
         "ر": 200, "ش": 300, "ت": 400, "ث": 500, "خ": 600,
         "ذ": 700, "ض": 800, "ظ": 900, "غ": 1000}


def weigh(word, bank, count_subscript_iota=False):
    """Weigh a word letter by letter in its own bank.

    Diacritics (breathings, accents) weigh nothing. The iota
    subscript (U+0345) is a letter seat in the older spelling
    ἡρωίδης contracted to ῳ; both readings print, never merged.
    """
    total = 0
    for ch in unicodedata.normalize("NFD", word):
        if ch == "ͅ":  # combining iota subscript
            if count_subscript_iota:
                total += bank.get("ι", 0)
            continue
        if unicodedata.combining(ch):
            continue
        total += bank.get(ch.lower(), 0)
    return total


SET = ["HEROD", "HERODES", "HERCULES", "HERAKLES", "HERO", "HERA"]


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
            "Ἡρακλῆς": weigh("Ἡρακλῆς", GREEK),
            "Ἥρα": weigh("Ἥρα", GREEK),
            "κλῆς": weigh("κλῆς", GREEK),
            "κλέος": weigh("κλέος", GREEK),
            "ἥρως": weigh("ἥρως", GREEK),
            "Ἡρῴδης_subscript_uncounted": weigh("Ἡρῴδης", GREEK),
            "Ἡρῴδης_subscript_counted":
                weigh("Ἡρῴδης", GREEK, count_subscript_iota=True),
            "ἡρωίδης": weigh("ἡρωίδης", GREEK),
            "Ἡράκλειος": weigh("Ἡράκλειος", GREEK),
        },
        "hebrew_hechrechi": {
            "הורדוס": weigh("הורדוס", HEBREW),
            "הורודס": weigh("הורודס", HEBREW),
            "הרקולס": weigh("הרקולס", HEBREW),
        },
        "arabic_abjad_mashriqi": {
            "هيرودس": weigh("هيرودس", ABJAD),
            "هرقل": weigh("هرقل", ABJAD),
        },
        "letter_seats": {
            "HEROD_len": len("HEROD"),
            "HERCULES_len": len("HERCULES"),
            "shared_prefix": "HER",
            "multiset_overlap": sum(
                (Counter("HEROD") & Counter("HERCULES")).values()),
        },
    }
    with open(os.path.join(HERE, "herod-hercules-results.json"), "w",
              encoding="utf-8") as fh:
        json.dump(result, fh, indent=1, ensure_ascii=False)
    print(json.dumps(result, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
# 93 — Live, Love, and let Love, Live.
