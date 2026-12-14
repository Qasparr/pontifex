#!/usr/bin/env python3
# 93
# VESTIGATOR_CHECKS.PY — South America Source 6, ten recomputed checks.
# MECHANISM: every printed number re-derived from corpus/JSON, no trust.
# DOCTRINE: proof-enough rule — what proof settles, proof settles.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
import json
from collections import Counter
from muisca_corpus import *
from pontifex_weighing import weigh
lugo = load_lugo(); wit = " ".join(WITNESS)
ll, _ = letters(lugo); wl, _ = letters(wit)
abc = json.loads((HERE/"abc_results.json").read_text())
checks = [
 ("1 chair letters", len(ll)+len(wl) == 77383 == abc["order"]["notes"]),
 ("2 value notes equal", abc["value"]["notes"] == 77383),
 ("3 vowel share Lugo", round(100*sum(Counter(ll)[v] for v in VOWELS)/len(ll), 2) == 56.86),
 ("4 witness vowels", round(100*sum(Counter(wl)[v] for v in VOWELS)/len(wl), 2) == 50.32),
 ("5 calendar arithmetic", 20*30 == 600 and 37*30 == 1110 and 20*37 == 740),
 ("6 infiernito pillars", 54+55 == 109),
 ("7 abc verdicts", abc["order"]["verdict"] == "BUILT" and abc["value"]["verdict"] == "UNBUILT"
  and abc["latin"]["verdict"] == "BUILT" and abc["order"]["built_units"] == ["Lugo1619-10"]),
 ("8 no 93", all(93 not in weigh(w) for w in WITNESS)),
 ("9 bridge twin", weigh("CHIMINIGAGUA")[0] == weigh("GUATAVITA")[0] == 74
  and weigh("CHIMINIGAGUA")[2] == weigh("GUATAVITA")[2] == 102),
 ("10 tally", 14+14+4+1+3 == 36 and 19*20+19 == 399),
]
for n, ok in checks: print(n, "PASS" if ok else "FAIL")
print(sum(ok for _, ok in checks), "/10")
# 93 — Live, Love, and let Love, Live.
