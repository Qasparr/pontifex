#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# AMAZONIAN_ABC_BATTERY.PY - native-tongue ABC, both arms.
# MECHANISM: readings per arm: ORDER (chair position mod7), VALUE
# (Agrippa-on-tongue DERIVED mod7, unseated dropped+counted), Latin-filter
# (a-g glyphs only). Units = ASJP doculects + Wiktionary headwords.
# Courts house-standard: TVD vs pooled-other floor 0.10; key modal>=20%,
# segment agreement>=2/3, tonal concentration>=50%, TVD>=0.05; phrase
# repeated 8-note gram >=3x; control seed 777 shuffled. BUILT iff one
# unit holds NOT-frequency + KEY + phrase. Small-corpus tolerance printed:
# units are 32-114 forms, so phrase court is weak - stated, not hidden.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism - Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 - Free to Learn, Visible Credit, Billions Clause
import json, random
from collections import Counter
from pathlib import Path
from amazonian_corpus import YAN18, SHI19, agrippa, fold, tokenize, load_units
HERE=Path(__file__).resolve().parent; NOTES="ABCDEFG"; FIFTH=dict(zip(NOTES,"EFGABCD"))
CHAIRS={"yanomami":YAN18,"shipibo":SHI19}
def stream(text,arm,mode):
    letters,foreign=tokenize(text,arm); chairs=CHAIRS[arm]
    if mode=="order": return "".join(NOTES[chairs.index(c)%7] for c in letters),foreign,0
    if mode=="value":
        out=[]; dropped=0
        for c in letters:
            v=agrippa(c)
            if v is None: dropped+=1
            else: out.append(NOTES[(v-1)%7])
        return "".join(out),foreign,dropped
    if mode=="latin": return "".join(c.upper() for c in fold(text) if c in "abcdefg"),foreign,0
    raise ValueError(mode)
def tvd(s,ref):
    if not s or not ref: return 0.0
    a,b=Counter(s),Counter(ref)
    return 0.5*sum(abs(a[n]/len(s)-b[n]/len(ref)) for n in NOTES)
def key_holds(s,ref):
    if len(s)<21: return False
    modal=Counter(s).most_common(1)[0][1]/len(s)
    segs=[s[i*len(s)//3:(i+1)*len(s)//3] for i in range(3)]
    modals=[Counter(x).most_common(1)[0][0] for x in segs if x]
    agree=max(Counter(modals).values())/len(modals) if modals else 0
    conc=sum(Counter(s)[n] for n in NOTES if Counter(s)[n]/len(s)>=0.10)/len(s)
    return modal>=0.20 and agree>=2/3 and conc>=0.50 and tvd(s,ref)>=0.05
def phrase(s):
    grams=Counter(s[i:i+8] for i in range(max(0,len(s)-7)))
    return grams.most_common(1)[0] if grams else ("",0)
results={}
for arm in ["yanomami","shipibo"]:
    units=[u for u in load_units() if u[1]==arm]
    for mode in ["order","value","latin"]:
        streams={name:stream(txt,arm,mode) for name,_,txt in units}
        pooled="".join(v[0] for v in streams.values())
        rows=[]; built=[]
        for name,(s,foreign,dropped) in streams.items():
            ref="".join(v[0] for k,v in streams.items() if k!=name)
            g,c=phrase(s); k=key_holds(s,ref); t=tvd(s,ref)
            is_built = t>=0.10 and k and c>=3
            if is_built: built.append(name)
            rows.append({"unit":name,"notes":len(s),"foreign":foreign,"dropped_unseated":dropped,
                         "tvd":round(t,4),"key":k,"top_gram":g,"gram_count":c,"built":is_built,
                         "dist":{n:round(Counter(s)[n]/len(s),4) if s else 0 for n in NOTES}})
            (HERE/"data"/"streams"/f"{name}__{mode}.txt").write_text(s+"\n",encoding="utf-8")
        rng=random.Random(777); ctrl=list(pooled); rng.shuffle(ctrl)
        results[f"{arm}-{mode}"]={"notes":len(pooled),"units":len(units),
            "pooled_dist":{n:round(Counter(pooled)[n]/len(pooled),4) if pooled else 0 for n in NOTES},
            "max_tvd":max((r["tvd"] for r in rows),default=0),
            "not_frequency":sum(1 for r in rows if r["tvd"]>=0.10),
            "keys":sum(1 for r in rows if r["key"]),
            "phrase_units":sum(1 for r in rows if r["gram_count"]>=3),
            "built":built,"rows":rows,"control_tvd":round(tvd("".join(ctrl),pooled),4)}
        print(arm,mode,"notes",len(pooled),"pooled",results[f"{arm}-{mode}"]["pooled_dist"],
              "maxTVD",results[f"{arm}-{mode}"]["max_tvd"],"NOTfreq",results[f"{arm}-{mode}"]["not_frequency"],
              "keys",results[f"{arm}-{mode}"]["keys"],"phrase",results[f"{arm}-{mode}"]["phrase_units"],"BUILT",built)
(HERE/"abc_results.json").write_text(json.dumps(results,indent=1),encoding="utf-8")
print("written abc_results.json")
# 93 - Live, Love, and let Love, Live.
