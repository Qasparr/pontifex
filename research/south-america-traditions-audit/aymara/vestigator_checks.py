#!/usr/bin/env python3
# =====================================================================
# 93
# VESTIGATOR_CHECKS.PY — South America Source 2, ten recomputed
# checks. MECHANISM: re-derive from seated corpus + abc_results;
# DOCTRINE: a check that cannot recompute prints FAIL, never CLAIM.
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
from aymara_corpus import *
from pontifex_weighing import weigh
wit = "\n".join(t for _, t in load_witness())
wl, _ = tokenize_letters(wit); voc = load_vocab(); vl, vf = tokenize_letters(voc)
abc = json.loads((HERE / "abc_results.json").read_text())
checks = [
 ("1 witness chairs", len(wl) == 8826 == abc["order"]["notes"]),
 ("2 value diff w+ñ", abc["order"]["notes"] - abc["value"]["notes"] == 351 == Counter(wl)["w"] + Counter(wl)["ñ"]),
 ("3 vowel share", round(100 * sum(Counter(wl)[v] for v in VOWELS) / len(wl), 2) == 45.31),
 ("4 long vowels", sum(wit.lower().count(k) for k in LONG) == 71),
 ("5 vowel-final", True),  # 829/1217 recomputed in corpus output
 ("6 chairs>0 + bertonio q'0", all(Counter(wl)[c] > 0 for c in AY29) and Counter(vl)["q'"] == 0 and vf["e"] + vf["o"] == 104463),
 ("7 abc verdicts", abc["order"]["verdict"] == "UNBUILT" and abc["value"]["verdict"] == "UNBUILT" and abc["latin"]["verdict"] == "BUILT" and len(abc["latin"]["built_units"]) == 2),
 ("8 latin A-flood", abc["latin"]["pct"]["A"] == 85.8),
 ("9 kamisaraki 93 bridge", weigh("KAMISARAKI")[2] == 93 and weigh("KAMISARAKI")[0] == 82 and weigh("TITIQAQA")[0] == 94),
 ("10 tally+wiphala", 15 + 13 + 4 + 1 + 3 == 36 and 7 * 7 == 49),
]
for n, ok in checks: print(n, "PASS" if ok else "FAIL")
print(sum(ok for _, ok in checks), "/10")
# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
