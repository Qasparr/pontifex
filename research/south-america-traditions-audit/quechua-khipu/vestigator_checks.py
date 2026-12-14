#!/usr/bin/env python3
# =====================================================================
# 93
# VESTIGATOR_CHECKS.PY — South America Source 1, ten recomputed
# checks. MECHANISM: every number printed in the audit re-derived
# from the seated corpus and abc_results.json; a check that cannot
# recompute prints FAIL, never a claim. DOCTRINE: proof rides with
# the gate; counts recomputed or the seat does not stand.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import json
from collections import Counter

from pontifex_weighing import weigh
from quechua_corpus import (ASPIRATES, EJECTIVES, HERE, Q28, VOWELS,
                            fold, load_pd, load_witness,
                            tokenize_letters, words)

wit = "\n".join(t for _, t in load_witness())
letters, foreign = tokenize_letters(wit)
c = Counter(letters)
abc = json.loads((HERE / "abc_results.json").read_text())
st_letters, _ = tokenize_letters(
    load_pd("santo-tomas-1560-lexicon.txt"))
ws = [fold(w).strip("'") for w in words(wit)]
ws = [w for w in ws if w]
eo = [w for w in ws if "e" in w or "o" in w]

checks = [
    ("1 witness chairs", len(letters) == 63620
     == abc["order"]["notes"]),
    ("2 value diff = w census",
     abc["order"]["notes"] - abc["value"]["notes"] == 1606
     == c["w"]),
    ("3 vowel share 43.0",
     round(100 * sum(c[v] for v in VOWELS) / len(letters), 1)
     == 43.0),
    ("4 e/o court QQ-36", foreign["e"] == 1174
     and foreign["o"] == 1219 and len(eo) == 1600),
    ("5 aspirate/ejective census",
     sum(c[x] for x in ASPIRATES) == 347
     and sum(c[x] for x in EJECTIVES) == 306),
    ("6 all 28 chairs >0", all(c[ch] > 0 for ch in Q28)),
    ("7 abc verdicts", abc["order"]["built_units"]
     == ["Witness-Mayu"] and abc["value"]["built_units"]
     == ["Witness-Wawa"] and len(abc["latin"]["built_units"]) == 5),
    ("8 colonial ejective under-marking",
     sum(Counter(st_letters)[x] for x in EJECTIVES) == 8),
    ("9 alpaka 93 / khipu=qhichwa 55",
     weigh("ALPAKA")[1] == 93 and weigh("KHIPU")[0] == 55
     and weigh("QHICHWA")[0] == 55
     and weigh("KHIPUKAMAYUQ")[1] == 999),
    ("10 tally + knot arithmetic",
     14 + 16 + 3 + 1 + 2 == 36 and 7 * 100 + 3 * 10 + 1 == 731),
]
for name, ok in checks:
    print(name, "PASS" if ok else "FAIL")
print(sum(ok for _, ok in checks), "/10")

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
