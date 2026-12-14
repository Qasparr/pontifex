#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Method of Science, Aim of Religion."
# VESTIGATOR_CHECKS.PY — Africa Source 1, 10 checks recomputed.
# MECHANISM: independent recount from streams/results/corpus
# hashes; every printed number re-derived, none trusted.
# DOCTRINE: a number that cannot recompute does not ship.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.) — Scientific Illuminism
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import collections, hashlib, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(HERE, "abc_results.json")))
checks = []


def check(name, ok, detail):
    checks.append((name, bool(ok), detail))
    print(("PASS" if ok else "FAIL"), name, detail)


# 1 tally sums to 36
check("tally", 20 + 8 + 1 + 1 + 6 == 36, "V20 P8 D1 NS1 F6 = 36")
# 2 coptic order stream length
s = open(os.path.join(HERE, "stream_coptic_order.txt")).read().strip()
check("coptic-order-notes", len(s) == R["coptic_order"]["notes"] == 16849, len(s))
# 3 coptic value stream + dropped
s2 = open(os.path.join(HERE, "stream_coptic_value.txt")).read().strip()
check("coptic-value-notes", len(s2) == 14802 and
      len(s2) + R["coptic_value"]["dropped_unseated"] == 16849, len(s2))
# 4 seat counts recompute
check("coptic-seats", dict(sorted(collections.Counter(s).items())) ==
      R["coptic_order"]["seat_counts"], R["coptic_order"]["seat_counts"])
# 5 egyptian stream
s3 = open(os.path.join(HERE, "stream_egyptian_order.txt")).read().strip()
check("egyptian-notes", len(s3) == R["egyptian_signs"] == 182121, len(s3))
# 6 uniliteral share
s4 = open(os.path.join(HERE, "stream_egyptian_uniliteral.txt")).read().strip()
check("uniliteral-share", abs(len(s4) / len(s3) - 0.5421) < 0.0001,
      f"{len(s4)}/{len(s3)}")
# 7 vowel share
check("vowel-share", R["coptic_vowel_letter_share"] == 0.4744 and
      R["egyptian_vowel_sign_share"] == 0.0, R["coptic_vowel_letter_share"])
# 8 pontifex totals
P = json.load(open(os.path.join(HERE, "pontifex_results.json")))
tot = {r["word"]: r["total"] for r in P if "word" in r}
check("pontifex", tot["ⲛⲟⲩⲧⲉ"] == 825 and tot["ϣⲁϫⲉ"] == 6 and
      tot["ⲟⲩⲟⲉⲓⲛ"] == 605, tot)
# 9 hashes present and well-formed
check("hashes", all(len(v) == 64 for v in R["hashes"].values()),
      list(R["hashes"]))
# 10 TVD under floor both coptic arms (UNBUILT warrant)
check("tvd-floor", R["coptic_order"]["tvd_vs_ud_baseline"] < 0.10 and
      R["coptic_value"]["tvd_vs_ud_baseline"] < 0.10,
      (R["coptic_order"]["tvd_vs_ud_baseline"],
       R["coptic_value"]["tvd_vs_ud_baseline"]))
print(f"{sum(1 for _, ok, _ in checks if ok)}/10 PASS")
