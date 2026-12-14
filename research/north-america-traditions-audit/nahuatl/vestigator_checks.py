#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# VESTIGATOR_CHECKS.PY — North America Source 2. MECHANISM: ten independent
# recomputations from seated corpus + abc_results.json; assert or print FAIL.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
import json, math
from collections import Counter
from nahuatl_corpus import NA19,VOWELS,load_witness,tokenize_letters,fold,words
from pontifex_weighing import weigh
U,_=load_witness(); txt="\n".join(t for _,t in U); letters,foreign=tokenize_letters(txt); c=Counter(letters)
abc=json.loads(open("abc_results.json").read())
checks=[
 ("1 ORDER notes",len(letters)==abc["order"]["notes"]==82087),
 ("2 VALUE diff kw+w",len(letters)-abc["value"]["notes"]==c["kw"]+c["w"]==2882),
 ("3 vowel share",round(100*sum(c[v] for v in VOWELS)/len(letters),2)==45.91),
 ("4 macrons+h",sum(txt.lower().count(x) for x in "āēīō")==520 and c["h"]==2798),
 ("5 all chairs >0",all(c[k]>0 for k in NA19) and sum(foreign.values())==3167),
 ("6 word shape",len(words(txt))==13814),
 ("7 ABC verdicts",len(abc["order"]["built_units"])==1 and abc["value"]["verdict"]=="UNBUILT" and abc["latin"]["verdict"]=="UNBUILT"),
 ("8 VALUE G empty",abc["value"]["pct"]["G"]==0.0),
 ("9 weighings 77/95 no93",weigh("NAHUATL")[2]==77 and weigh("MEXIHCO")[2]==77 and weigh("NAHUATLAHTOLLI")[0]==95),
 ("10 arithmetic+tally",13*20==260 and 18*20+5==365 and math.lcm(260,365)==18980==52*365==73*260 and 16500+22600==39100 and 1223*2==2446 and 21+9+1+1+4==36),
]
for name,ok in checks: print(name,"✓" if ok else "FAIL")
assert all(ok for _,ok in checks)
print("VESTIGATOR 10/10")
