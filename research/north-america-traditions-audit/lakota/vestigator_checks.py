#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# VESTIGATOR_CHECKS.PY — North America Source 5. MECHANISM: ten independent
# recomputations from seated corpus + abc_results.json; assert or print FAIL.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
import json, re
from collections import Counter
from pathlib import Path
from lakota_corpus import CHAIRS, VOWELS, NASAL, EJECTIVES, load_witness, tokenize_letters
from pontifex_weighing import weigh
U, _ = load_witness(); txt = "\n".join(t for _, t in U)
letters, foreign = tokenize_letters(txt); c = Counter(letters)
abc = json.loads(open("abc_results.json").read())
mal = re.sub(r"\s+", " ", Path("data/corpus/mallery1893.txt").read_text(errors="ignore"))
r52 = re.sub(r"\s+", " ", Path("data/corpus/riggs1852.txt").read_text(errors="ignore"))
checks = [
 ("1 ORDER notes", len(letters) == abc["order"]["notes"] == 14709),
 ("2 VALUE diff nasal+ej+w+'", len(letters)-abc["value"]["notes"]
   == sum(c[x] for x in NASAL)+sum(c[x] for x in EJECTIVES)+c["w"]+c["'"] == 1977),
 ("3 vowel shares 5+3", round(100*sum(c[v] for v in VOWELS)/len(letters),2) == 40.90
   and round(100*sum(c[v] for v in NASAL)/len(letters),2) == 8.49),
 ("4 ejectives/aspirates", sum(c[x] for x in EJECTIVES) == 88),
 ("5 all 41 chairs >0, foreign 360", all(c[k] > 0 for k in CHAIRS)
   and sum(foreign.values()) == 360),
 ("6 Riggs >16,000 in-text", "more than sixteen thousand words" in r52),
 ("7 ABC verdicts", abc["order"]["verdict"] == "UNBUILT"
   and abc["value"]["verdict"] == "UNBUILT" and abc["latin"]["built_units"] == ["Pȟahíŋ"]),
 ("8 VALUE G thin", abc["value"]["pct"]["G"] == 2.0),
 ("9 weighings 91/93/d-unseated", weigh("LAKȞÓTA")[0] == 91
   and weigh("NAKȞÓTA")[0] == 93 and weigh("DAKȞÓTA")[0] is None),
 ("10 tally + Lone Dog 71", 16+14+2+1+3 == 36
   and "seventy-one years commencing with the winter of A. D. 1800" in mal),
]
for name, ok in checks: print(name, "✓" if ok else "FAIL")
assert all(ok for _, ok in checks)
print("VESTIGATOR 10/10")
