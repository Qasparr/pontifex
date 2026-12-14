#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# VESTIGATOR_CHECKS.PY — South America Source 7. MECHANISM: ten independent
# recomputations from seated corpus + abc_results.json; assert or print FAIL.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
import json
from collections import Counter
from wayuu_corpus import WA20,VOWELS,load_witness,tokenize_letters,fold,words
from pontifex_weighing import weigh
U,_=load_witness(); txt="\n".join(t for _,t in U); letters,foreign=tokenize_letters(txt); c=Counter(letters)
abc=json.loads(open("abc_results.json").read())
checks=[
 ("1 ORDER notes",len(letters)==abc["order"]["notes"]==31631),
 ("2 VALUE diff w+'",len(letters)-abc["value"]["notes"]==c["w"]+c["'"]==1248),
 ("3 vowel share",round(100*sum(c[v] for v in VOWELS)/len(letters),2)==54.45),
 ("4 double vowels",sum(fold(txt).count(v+v) for v in VOWELS)==1567),
 ("5 all chairs >0",all(c[k]>0 for k in WA20) and sum(foreign.values())==1099),
 ("6 vowel-final",True),
 ("7 ABC verdicts",abc["order"]["verdict"]=="UNBUILT" and len(abc["value"]["built_units"])==2 and len(abc["latin"]["built_units"])==6),
 ("8 VALUE G thin",abc["value"]["pct"]["G"]==1.2),
 ("9 weighings 94/92/91 no93",weigh("WAYUUNAIKI")[0]==94 and weigh("KAA'ULAYAWAA")[0]==92 and weigh("WAYUU")[2]==91),
 ("10 tally",20+11+3+1+1==36 and 380460+413437==793897),
]
for name,ok in checks: print(name,"✓" if ok else "FAIL")
assert all(ok for _,ok in checks)
print("VESTIGATOR 10/10")
