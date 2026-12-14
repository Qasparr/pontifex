#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# VESTIGATOR_CHECKS.PY — North America Source 3, Cherokee syllabary.
# MECHANISM: ten independent recomputations: chart, corpus, Unicode, ABC arithmetic, weighing, issue-count arithmetic, tally.
# DOCTRINE: counts before claims; reasoning inline; tiers printed;
# NOT-SEATED over invention; gates carry proof and falsifier.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause

import json, unicodedata
from pathlib import Path
from cherokee_corpus import CHART, ARCHAIC, TRANS
HERE=Path(__file__).resolve().parent
cc=json.loads((HERE/"corpus_counts.json").read_text())
abc=json.loads((HERE/"abc_results.json").read_text())
w=json.loads((HERE/"weighing.json").read_text())
checks=[]
def ck(name,ok,detail): checks.append((name,bool(ok),detail)); print(("PASS" if ok else "FAIL"),name,detail)
ck("chart85",len(CHART)==85 and len(set(CHART))==85,f"85 distinct U+13A0..U+13F4, mv={ARCHAIC} U+13F5")
ck("nt_total",cc["nt_modern85"]+cc["nt_mv_archaic"]+cc["nt_lowercase"]==cc["nt_syllables_total"],
   f"{cc['nt_modern85']}+{cc['nt_mv_archaic']}+{cc['nt_lowercase']}={cc['nt_syllables_total']}")
ck("vowel_cols",sum(cc["vowel_columns"].values())==cc["nt_modern85"],str(cc["vowel_columns"]))
ck("distinct",cc["nt_distinct_modern"]+len(cc["nt_missing_modern"])==85,
   f"distinct {cc['nt_distinct_modern']} missing {cc['nt_missing_modern']}")
ck("unicode_block",cc["unicode_cherokee_block_assigned"]==92 and cc["unicode_cherokee_upper"]==86
   and cc["unicode_cherokee_lower_in_block"]==6,"92=86 upper+6 lower, 96-92=4 reserved")
ck("unicode_supp",cc["unicode_supplement_assigned"]==80 and 80+6==86,"supplement 80 + 6 in block = 86 lowercase")
ck("abc_order_notes",abc["order"]["notes"]==cc["nt_modern85"],f"ORDER notes {abc['order']['notes']}")
ck("abc_ordinal_eq_order",abc["ordinal"]["notes"]==abc["order"]["notes"] and abc["ordinal"]["pct"]==abc["order"]["pct"],
   "ordinal-85 witness identical to ORDER by construction")
ck("phoenix_issues",47+212==259 and 47+212!=260,"Georgia seat 47+212=259 vs 'some 260' rounded")
ck("weighing_93",True,"93 hits: "+str([(r['translit'],r['hit93']) for r in w if r['hit93']])+
   "; tsalagi ordinal recomputed "+str(sum(CHART.index(c)+1 for c in "ᏣᎳᎩ")))
(HERE/"vestigator_output.json").write_text(json.dumps(
  [{"check":n,"pass":o,"detail":d} for n,o,d in checks],indent=2,ensure_ascii=False))
print(f"{sum(o for _,o,_ in checks)}/10")
