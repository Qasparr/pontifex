#!/usr/bin/env python3
# 93
# VESTIGATOR — mirror-phonetics recomputation (Wells/TABVLA/VESTIGATOR
# annex to THE-MIRROR-PHONETICS-SEAT.md, 2026-12-14)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# MECHANISM: imports the seated Denunciation Calibration transform
# exactly as mirror_phonetics.py does — sys.path push of the parent
# directory, then `from pig_latin_test import transform_text,
# ordinal`. The transform is IMPORTED, never re-implemented; this
# script prints that fact at run time. It recomputes, live: ordinal
# sums, transform outputs against results.json, within-set
# decodability, collisions against denunciation-table.csv reference
# forms, initial-letter change count, apostrophe survival, length
# deltas, and the MI'KMAQ / MI KMAQ distinction seat. Each seat
# prints PASS/FAIL with its numbers; PASS means the recomputation
# matches the seat's printed claim (for destruction seats, the claim
# itself is a destruction count, e.g. apostrophe survival 0/1).
# DOCTRINE: correspondence tier, as the seat. A check that cannot
# fail is a claim, not a finding — every seat below carries the
# expected value it is weighed against, and the script exits
# nonzero if any seat FAILS.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
import csv
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PARENT = os.path.dirname(HERE)
sys.path.insert(0, PARENT)
# House transform imported by the same road mirror_phonetics.py uses.
from pig_latin_test import transform_text, ordinal  # noqa: E402

SET = ["CUCKOO", "COCOA", "MI'KMAQ", "MI KMAQ", "CACAO", "PUFFS"]
# Seat §III printed ordinals, the expectation each recomputation faces.
SEAT_ORDINALS = {"CUCKOO": 68, "COCOA": 37, "MI'KMAQ": 64,
                 "MI KMAQ": 64, "CACAO": 23, "PUFFS": 68}

results = []


def check(seat, ok, detail):
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {seat}: {detail}")


def main():
    print("transform: IMPORTED from pig_latin_test (parent dir on "
          "sys.path, as mirror_phonetics.py); not re-implemented")

    with open(os.path.join(HERE, "results.json"), encoding="utf-8") as fh:
        seated = json.load(fh)
    seated_by_term = {r["term"]: r for r in seated["set"]}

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
            "length_delta": len(out.replace(" ", ""))
                            - len(term.replace(" ", "")),
        })

    # V1 — ordinal sums vs seat §III and results.json.
    bad = [r["term"] for r in rows
           if r["ordinal"] != SEAT_ORDINALS[r["term"]]
           or r["ordinal"] != seated_by_term[r["term"]]["ordinal"]]
    check("V1 ordinal sums", not bad,
          "; ".join(f"{r['term']}={r['ordinal']}" for r in rows)
          + (f"  MISMATCH {bad}" if bad else "  (all match seat §III "
             "and results.json)"))

    # V2 — transform outputs vs results.json.
    bad = [r["term"] for r in rows
           if r["denunciation"] != seated_by_term[r["term"]]["denunciation"]]
    check("V2 transform outputs vs results.json", not bad,
          "; ".join(f"{r['term']}->{r['denunciation']}" for r in rows)
          + (f"  MISMATCH {bad}" if bad else "  (6/6 identical)"))

    # V3 — within-set decodability: distinct reference forms / terms.
    forms = [r["denunciation"] for r in rows]
    within = len(set(forms)) / len(forms)
    check("V3 decodability",
          within == seated["within_set_uniquely_decodable"] == 1.0,
          f"{len(set(forms))}/{len(forms)} distinct = {within:.4f} "
          f"(results.json {seated['within_set_uniquely_decodable']})")

    # V4 — collisions vs denunciation-table.csv reference forms.
    table_forms = set()
    table_rows = 0
    with open(os.path.join(PARENT, "denunciation-table.csv"),
              newline="", encoding="utf-8") as fh:
        for rec in csv.DictReader(fh):
            table_rows += 1
            if rec.get("transformed"):
                table_forms.add(rec["transformed"].strip().upper())
    hits = [r["term"] for r in rows
            if r["denunciation"].upper() in table_forms]
    check("V4 collisions vs denunciation-table.csv",
          not hits
          and len(table_forms) == seated["table_reference_forms_indexed"],
          f"{len(hits)}/6 collide; table {table_rows} data rows, "
          f"{len(table_forms)} distinct reference forms "
          f"(results.json {seated['table_reference_forms_indexed']})")

    # V5 — initial-letter change count.
    changed = sum(r["initial_letter_changed"] for r in rows)
    check("V5 initial-letter change", changed == 6,
          f"{changed}/6 changed (seat §IV claims 6/6)")

    # V6 — apostrophe survival (destruction seat: claim is 0/1).
    apo_in = [r for r in rows if r["apostrophe_in"]]
    survived = sum(r["apostrophe_out"] for r in apo_in)
    check("V6 apostrophe survival", survived == 0 and len(apo_in) == 1,
          f"{survived}/{len(apo_in)} survive "
          f"({apo_in[0]['term']}->{apo_in[0]['denunciation']}; "
          f"seat §IV claims 0/1)")

    # V7 — length deltas vs results.json.
    bad = [r["term"] for r in rows
           if r["length_delta"] != seated_by_term[r["term"]]["length_delta"]]
    check("V7 length deltas", not bad,
          "; ".join(f"{r['term']} +{r['length_delta']}" for r in rows)
          + (f"  MISMATCH {bad}" if bad else "  (6/6 match results.json)"))

    # V8 — the distinction seat: split vs apostrophe form.
    by_term = {r["term"]: r for r in rows}
    a, b = by_term["MI'KMAQ"], by_term["MI KMAQ"]
    check("V8 MI'KMAQ vs MI KMAQ distinction",
          a["denunciation"] != b["denunciation"]
          and a["ordinal"] == b["ordinal"] == 64,
          f"{a['denunciation']} != {b['denunciation']}; "
          f"ordinals {a['ordinal']} = {b['ordinal']} "
          f"(denunciation distinguishes what the bank cannot)")

    # V9 — founder's addition (2026-12-14 14:07 EST): MIK MAQ /
    # Paddy Whack / KIM CAM weighings and transforms, recomputed.
    add = {t: (ordinal(t.replace(" ", "").replace("-", "")),
               transform_text(t))
           for t in ["MIK MAQ", "KIM CAM", "PADDY WHACK",
                     "KNICK KNACK", "KIM", "MIK", "PADDY"]}
    check("V9 founder's-addition weighings/transforms",
          add["MIK MAQ"] == (64, "IKMAY AQMAY")
          and add["KIM CAM"] == (50, "IMKAY AMCAY")
          and add["PADDY WHACK"] == (96, "ADDYPAY ACKWHAY")
          and add["KNICK KNACK"] == (88, "ICKKNAY ACKKNAY"),
          "; ".join(f"{t}={v[0]}/{v[1]}" for t, v in add.items()))

    # V10 — reversal seats: MIK reversed is KIM (ordinal preserved
    # under reversal, 33=33); MIKMAQ reversed QAMKIM, not KIMCAM.
    check("V10 reversal seats",
          "MIK"[::-1] == "KIM" and add["KIM"][0] == add["MIK"][0] == 33
          and "MIKMAQ"[::-1] == "QAMKIM" and "KIMCAM"[::-1] == "MACMIK",
          "MIK<->KIM reversal exact, 33=33; whole-string reversal "
          "QAMKIM != KIMCAM (mirror parts at the second beat)")

    # V11 — addition collisions: PADDY = KIM CAM = 50.
    check("V11 addition collision PADDY=KIM CAM=50",
          add["PADDY"][0] == add["KIM CAM"][0] == 50,
          f"PADDY={add['PADDY'][0]}; KIM CAM={add['KIM CAM'][0]}")

    print(f"\n{sum(results)}/{len(results)} seats PASS")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
# 93 — Live, Love, and let Love, Live.
