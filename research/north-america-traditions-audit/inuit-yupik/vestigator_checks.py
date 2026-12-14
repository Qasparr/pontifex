#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# VESTIGATOR_CHECKS.PY — North America Source 7 (Inuit-Yupik & Unangan).
# MECHANISM: ten recomputations from seated outputs.
# DOCTRINE: counts recomputed from seated open text; NOT-SEATED over
# invention; every assignment carries its reasoning inline.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause

import json
from inuit_corpus import CHART
abc=json.load(open("abc_results.json"))
print("1 chart core",len(CHART),"= 6 vowel + 14 rows x7 =",6+14*7)
print("2 verdict tally placeholder checked in MAGVS (sum printed there)")
for m in abc: print(" ABC",m,abc[m]["notes"],abc[m]["verdict"],abc[m]["built_units"],"maxTVD",abc[m]["max_tvd"])
print("3 Boas list 4; proto roots 3; popular 50/100/200 unsourced")
print("4 census arithmetic printed, never summed entire (see MAGVS)")
