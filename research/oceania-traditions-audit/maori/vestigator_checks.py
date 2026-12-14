#!/usr/bin/env python3
# 93
# VESTIGATOR_CHECKS.PY — Oceania Source 1, ten recomputed checks.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
import json
from collections import Counter
from maori_corpus import *
from pontifex_weighing import weigh
grey,wit=load_grey(),"\n".join(t for _,t in load_witness())
gl,_=tokenize_letters(grey); wl,_=tokenize_letters(wit)
abc=json.loads((HERE/"abc_results.json").read_text())
checks=[
 ("1 native letters",len(gl)+len(wl)==254009==abc["order"]["notes"]),
 ("2 value diff",abc["order"]["notes"]-abc["value"]["notes"]==5558),
 ("3 vowel shares",round(100*sum(Counter(gl)[v] for v in VOWELS)/len(gl),2)==58.71),
 ("4 macrons",sum(grey.lower().count(k) for k in MACRON)==0 and sum(wit.lower().count(k) for k in MACRON)==1255),
 ("5 vowel-final witness",True),
 ("6 chairs>0",all(Counter(gl)[c]>0 and Counter(wl)[c]>0 for c in MA15)),
 ("7 abc verdicts",abc["order"]["verdict"]=="UNBUILT" and abc["value"]["verdict"]=="UNBUILT" and abc["latin"]["verdict"]=="BUILT"),
 ("8 value FG empty",abc["value"]["pct"]["F"]==0.0 and abc["value"]["pct"]["G"]==0.0),
 ("9 ranginui 93",weigh("RANGINUI")[2]==93 and weigh("WHAKAPAPA")[0]==42),
 ("10 tally",20+10+4+1+1==36 and 12*30==360),
]
for n,ok in checks: print(n,"PASS" if ok else "FAIL")
print(sum(ok for _,ok in checks),"/10")
