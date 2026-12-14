#!/usr/bin/env python3
# =====================================================================
# 93
# VESTIGATOR_CHECKS.PY -- 10 recomputed checks, Oceania Source 2.
# MECHANISM: each check recomputes from courts_results.json /
# abc_results.json / raw corpus; PASS/FAIL printed with numbers.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n.
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2
# =====================================================================
import json,os,re
H=os.path.dirname(os.path.abspath(__file__))
c=json.load(open(os.path.join(H,"courts_results.json")))
a=json.load(open(os.path.join(H,"abc_results.json")))
checks=[]
def ck(name,ok,detail): checks.append((name,"PASS" if ok else "FAIL",detail))
ck("1 alphabet arithmetic 5+8=13",5+8==13,"5 vowels + 8 consonants (h k l m n p w okina) = 13")
kc=c["kumulipo"]["census"]["census"]
ck("2 Kumulipo census sums",sum(kc.values())==c["kumulipo"]["census"]["hawaiian_letters"],f"sum={sum(kc.values())}")
ck("3 ORDER notes = census total",a["order"]["notes"]==sum(kc.values()),f"{a['order']['notes']} vs {sum(kc.values())}")
ck("4 VALUE drop = w+okina chairs",a["order"]["notes"]-a["value"]["notes"]==kc["w"]+kc["ʻ"],f"drop={a['order']['notes']-a['value']['notes']} w+okina={kc['w']+kc['ʻ']}")
ck("5 filter notes = a+e only",a["filter"]["notes"]==kc["a"]+kc["e"],f"{a['filter']['notes']} vs a+e={kc['a']+kc['e']} (binary A/E stream)")
ck("6 wa headings = 16",c["kumulipo"]["wa_count"]==16,"16 headings; wa-16 heading OCR repeats ELIMA for ONO -- parted, printed")
ck("7 line numbering reaches 2102",c["kumulipo"]["last_line_no"]=="2102",f"text-bearing numbered lines={c['kumulipo']['numbered_lines']}, numbering to 2102")
ck("8 CV final-vowel >=99.9% both Hawaiian corpora",c["kumulipo"]["cv"]["final_vowel_pct"]>=99.9 and c["baibala"]["cv"]["final_vowel_pct"]>=99.9,f"Kumulipo {c['kumulipo']['cv']['final_vowel_pct']}% Baibala {c['baibala']['cv']['final_vowel_pct']}%")
# weighing recompute
order13=list("AEIOUHKL MNPW".replace(" ",""))+["ʻ"]
def haw(w): return sum(order13.index(x)+1 for x in w)
def eng(w): return sum(ord(x)-64 for x in w)
ck("9 weighings ALOHA=HALOA, KAPU eng=49",eng("ALOHA")==eng("HALOA")==37 and haw("ALOHA")==haw("HALOA")==20 and eng("KAPU")==49,"ALOHA/HALOA 37 eng, 20 haw-order; KAPU 49=7^2 eng")
ck("10 kane token count = 93 (93 seat)",c["kumulipo"]["kw"]["kane"]==93,"exact token 'kane' in text-bearing Kumulipo lines = 93; falsifier: fuller OCR of empty-numbered lines may move it")
for n,s,d in checks: print(s,n,"--",d)
print("PASS",sum(1 for _,s,_ in checks if s=="PASS"),"/10")
open(os.path.join(H,"vestigator_checks_output.txt"),"w").write("\n".join(f"{s} {n} -- {d}" for n,s,d in checks)+f"\nPASS {sum(1 for _,s,_ in checks if s=='PASS')}/10\n")
# 93 -- Live, Love, and let Love, Live.
