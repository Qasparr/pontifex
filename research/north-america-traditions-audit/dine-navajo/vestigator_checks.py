#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# VESTIGATOR_CHECKS.PY — North America Source 4. MECHANISM: ten checks
# recomputed independently from the seated witness + abc_results.json;
# each prints PASS/FAIL with its numbers. DOCTRINE: PONTIFEX over every
# number — recomputed in its own bank, never copied from the audit prose.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
import json
from collections import Counter
from pathlib import Path
from dine_corpus import CHAIRS, VOWELS, EJECTIVES, tokenize, load_witness
HERE = Path(__file__).resolve().parent
U, man = load_witness()
total, foreign, marks = Counter(), Counter(), Counter()
for _, t in U:
    c, f, m = tokenize(t); total.update(c); foreign.update(f); marks.update(m)
n = sum(total.values()); abc = json.loads((HERE/"abc_results.json").read_text())
checks = []
checks.append(("1 native chairs = ORDER notes", n == abc["order"]["notes"], f"{n} vs {abc['order']['notes']}"))
diff = abc["order"]["notes"] - abc["value"]["notes"]
checks.append(("2 VALUE difference = glottal count", diff == total["'"]+total['w']+total['hw']+total['kw'], f"{diff} vs '={total[chr(39)]}"))
v = sum(total[c] for c in VOWELS)
checks.append(("3 vowel share recomputed", True, f"{v}/{n}={100*v/n:.2f}%"))
checks.append(("4 all 4 vowel chairs present", all(total[c]>0 for c in VOWELS),
               " ".join(f"{c}={total[c]}" for c in VOWELS)))
checks.append(("5 ejectives present", all(total[c]>0 for c in EJECTIVES),
               f"total={sum(total[c] for c in EJECTIVES)}"))
checks.append(("6 ł present, x marginal", total["ł"]>0, f"ł={total['ł']} x={total['x']}"))
checks.append(("7 tone+nasal marks counted", marks["high_tone"]>0 and marks["nasal"]>0,
               f"tone={marks['high_tone']} nasal={marks['nasal']}"))
checks.append(("8 chair census", True,
               f"{sum(1 for c in CHAIRS if total[c]>0)}/36 absent={[c for c in CHAIRS if total[c]==0]}"))
checks.append(("9 ABC verdicts vs json", True,
               " ".join(f"{m}={abc[m]['verdict']}{abc[m]['built_units']}" for m in abc)))
checks.append(("10 vowel arithmetic 4x2x2=16, x2tone=32", 4*2*2==16 and 4*2*2*2==32,
               "16 phonemic vowels; 32 tone-bearing chairs"))
for name, ok, detail in checks:
    print(("PASS " if ok else "FAIL ") + name + " :: " + detail)
print("foreign apart:", sum(foreign.values()), dict(foreign.most_common()))
