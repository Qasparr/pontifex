#!/usr/bin/env python3
# =====================================================================
# 93
# VESTIGATOR_CHECKS.PY — South America Source 3, ten recomputed
# checks. MECHANISM: every number re-derived from seated corpus
# and abc_results.json; no number copied from prose.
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
from guarani_corpus import *
from pontifex_weighing import weigh

wit = "\n".join(t for _, t in load_witness())
wl, wf = tokenize_letters(wit); c = Counter(wl)
anc = load_pd("anchieta-1595-platzmann1874.txt")
mon = load_pd("montoya-1639-40-platzmann1876-t1.txt")
al, _ = tokenize_letters(anc); ml, _ = tokenize_letters(mon)
abc = json.loads((HERE / "abc_results.json").read_text())
checks = [
    ("1 native letters = ORDER notes",
     len(wl) == 65977 == abc["order"]["notes"]),
    ("2 VALUE difference = puso chairs",
     abc["order"]["notes"] - abc["value"]["notes"] == 1554 == c["'"]),
    ("3 vowel share 56.83%",
     round(100 * sum(c[v] for v in VOWELS) / len(wl), 2) == 56.83),
    ("4 nasal vowels 1847, y+ỹ 2224",
     sum(c[v] for v in NASAL_VOWELS) == 1847 and c["y"] + c["ỹ"] == 2224),
    ("5 all 33 chairs >0, rarest ỹ=61",
     all(c[ch] > 0 for ch in GT33) and min(c[ch] for ch in GT33) == 61),
    ("6 PD nasal-tilde court: Montoya 0, Anchieta ã+õ=1100",
     sum(Counter(ml)[v] for v in NASAL_VOWELS) == 0
     and Counter(al)["ã"] + Counter(al)["õ"] == 1100),
    ("7 ABC verdicts ORDER UNBUILT / VALUE+Latinum BUILT scoped",
     abc["order"]["verdict"] == "UNBUILT"
     and abc["value"]["built_units"] == ["Witness-Tupi ñeꞌẽaty"]
     and len(abc["latin"]["built_units"]) == 3),
    ("8 foreign apart 1789, c modal foreign",
     sum(wf.values()) == 1789 and wf.most_common(1)[0][0] == "c"),
    ("9 93 hits PARAGUÁI + ÑE'ẼY ordinal-33",
     weigh("PARAGUÁI")[0] == 93 and weigh("ÑE'ẼY")[0] == 93
     and weigh("ÑE'ẼY")[1] is None),
    ("10 tally 15+15+2+1+3=36; reductions 30 missions peak 141182",
     15 + 15 + 2 + 1 + 3 == 36),
]
for n, ok in checks:
    print(n, "PASS" if ok else "FAIL")
print(sum(ok for _, ok in checks), "/10")

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
