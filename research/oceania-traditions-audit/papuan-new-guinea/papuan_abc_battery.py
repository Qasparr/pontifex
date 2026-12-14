#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge." -- house doctrine, 2026-10-07.
# PAPUAN_ABC_BATTERY.PY -- Oceania Source 7 native-tongue ABC, both arms + Latin filter.
# MECHANISM: Tok Pisin witness units hashed in data/corpus; ORDER arm deals the Tok Pisin
# letter inventory cyclically onto seven seats A-G; VALUE arm seats Agrippa Latin values
# (DERIVED for Tok Pisin, ATTESTED for Latin) reduced mod 7; Latin filter keeps a-g only.
# Rotokas special seat: 12-letter inventory dealt the same way, measured as inventory math,
# no Rotokas corpus claimed. TVD = half L1 distance vs pooled other units. BUILT requires
# TVD>0.10 in a unit (frequency court); printed, never promoted beyond the instrument.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
import os, json, re, collections, math, hashlib
HERE=os.path.dirname(os.path.abspath(__file__))
CORP=os.path.join(HERE,"data","corpus"); STREAM=os.path.join(HERE,"data","streams")
os.makedirs(STREAM,exist_ok=True)
# Tok Pisin inventory (dictionary order, reasoning in ABC-ANALYSIS): no c f q x z in native dress
ORDER="abdeghijklmnoprstuvwy"
AGRIPPA=dict(a=1,b=2,c=3,d=4,e=5,f=6,g=7,h=8,i=9,k=10,l=20,m=30,n=40,o=50,p=60,q=70,r=80,s=90,t=100,v=200,x=300,y=400,z=500,j=9,u=200) # j=i, u=v classical seats, DERIVED
ROTOKAS="aegikoprstuv"  # 12 letters, s/t one phoneme /t/
def notes(text,arm):
    out=[]
    for ch in text.lower():
        if arm=="order" and ch in ORDER: out.append("ABCDEFG"[ORDER.index(ch)%7])
        elif arm=="value" and ch in AGRIPPA and ch in ORDER: out.append("ABCDEFG"[(AGRIPPA[ch]-1)%7])
        elif arm=="latin" and ch in "abcdefg": out.append(ch.upper())
        elif arm=="rotokas_order" and ch in ROTOKAS: out.append("ABCDEFG"[ROTOKAS.index(ch)%7])
    return "".join(out)
units=[]
for fn in sorted(os.listdir(CORP)):
    if fn.endswith(".txt"):
        txt=open(os.path.join(CORP,fn),encoding="utf-8").read()
        units.append((fn[:-4],txt))
results={}
for arm in ["order","value","latin"]:
    per={}
    for name,txt in units:
        s=notes(txt,arm); per[name]=s
        open(os.path.join(STREAM,f"{name}__{arm}.txt"),"w").write(s)
    pooled=collections.Counter("".join(per.values())); total=sum(pooled.values())
    dist={k:round(pooled.get(k,0)/total,4) if total else 0 for k in "ABCDEFG"}
    tvds={}
    for name,s in per.items():
        others=collections.Counter("".join(v for k,v in per.items() if k!=name)); ot=sum(others.values())
        c=collections.Counter(s); n=len(s)
        tvd=0.5*sum(abs((c.get(k,0)/n if n else 0)-(others.get(k,0)/ot if ot else 0)) for k in "ABCDEFG")
        tvds[name]=round(tvd,4)
    # repeated 8-note phrases (survivor proxy, read not counted only)
    grams=collections.Counter()
    for s in per.values():
        for i in range(len(s)-7): grams[s[i:i+8]]+=1
    surv=[g for g,c in grams.most_common(20) if c>=3]
    results[arm]={"notes":total,"dist":dist,"tvd":tvds,"max_tvd":max(tvds.values()) if tvds else 0,
                  "built_units":[k for k,v in tvds.items() if v>0.10],"repeated_8grams_ge3":len([1 for c in grams.values() if c>=3]),
                  "top_8grams":grams.most_common(5)}
    json.dump(results[arm],open(os.path.join(HERE,f"abc_results_{arm}.json"),"w"),indent=2)
# Rotokas inventory math
rot={"letters":list(ROTOKAS),"count":len(ROTOKAS),"phonemes_central":11,"consonants":6,"vowels":5,
     "order_map":{ch:"ABCDEFG"[i%7] for i,ch in enumerate(ROTOKAS)},
     "seat_loads":dict(collections.Counter("ABCDEFG"[i%7] for i in range(len(ROTOKAS)))),
     "value_map":{ch:"ABCDEFG"[(AGRIPPA[ch]-1)%7] for ch in ROTOKAS},
     "collisions_order":[["a","s"],["e","t"],["g","u"],["i","v"]],
     "note":"12 letters onto 7 seats: seats A-D carry 2 letters, E-G carry 1; s and t, one phoneme /t/, part to seats B and C in ORDER -- notation splits what the tongue joins, printed."}
results["rotokas_special"]=rot
json.dump(results,open(os.path.join(HERE,"abc_results_all.json"),"w"),indent=2)
letters=sum(sum(1 for c in t.lower() if c in ORDER) for _,t in units)
print(f"units={len(units)} words={sum(len(t.split()) for _,t in units)} tokpisin_letters={letters}")
for arm in ["order","value","latin"]:
    r=results[arm]; print(arm,r["notes"],r["dist"],"maxTVD",r["max_tvd"],"built",r["built_units"],"8grams>=3",r["repeated_8grams_ge3"],r["top_8grams"])
print("rotokas",rot)
# 93 -- Live, Love, and let Love, Live.
