#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# CHEROKEE_ABC_BATTERY.PY — North America Source 3, Cherokee syllabary.
# MECHANISM: ABC both arms on chart order: ORDER-85 dealt mod7, VALUE Agrippa-on-transliteration DERIVED, Latin-filter, ordinal witness; 14 sequential NT units; TVD/key/phrase courts, controls seed 777.
# DOCTRINE: counts before claims; reasoning inline; tiers printed;
# NOT-SEATED over invention; gates carry proof and falsifier.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause

import json, random, re
from collections import Counter
from pathlib import Path
from cherokee_corpus import CHART, TRANS, AGRIPPA, load_nt, syllables
HERE=Path(__file__).resolve().parent
NOTES="ABCDEFG"; FIFTH=dict(zip(NOTES,"EFGABCD"))
ORDER={c:NOTES[i%7] for i,c in enumerate(CHART)}
# VALUE reasoning: syllable value = sum of Agrippa values of its
# transliteration letters (ga=7+1=8), dealt mod7. DERIVED tier.
VALUE={c:NOTES[(sum(AGRIPPA[x] for x in TRANS[c])-1)%7] for c in CHART}
def units():
    syl=[c for c in syllables(load_nt()) if c in ORDER]
    n=len(syl); U=[]
    for i in range(14):
        U.append((f"NT-chunk-{i+1:02d}", syl[i*n//14:(i+1)*n//14]))
    return U
def stream(syl,mode):
    if mode in ("order","ordinal"): return "".join(ORDER[c] for c in syl)
    if mode=="value": return "".join(VALUE[c] for c in syl)
    if mode=="latin":
        t="".join(TRANS[c] for c in syl)
        return "".join(x.upper() for x in t if x in "abcdefg")
    raise ValueError(mode)
def tvd(s,ref):
    c=Counter(s); n=len(s) or 1
    return sum(abs(c.get(L,0)/n-ref[L]) for L in NOTES)/2
def key_test(s,ref):
    c=Counter(s); mode,mn=c.most_common(1)[0]; share=mn/len(s)
    segs=[s[i*len(s)//4:(i+1)*len(s)//4] for i in range(4)]
    agree=sum(1 for seg in segs if seg and Counter(seg).most_common(1)[0][0]==mode)/4
    devs={L:c.get(L,0)/len(s)-ref[L] for L in NOTES}; pos=sum(max(0,d) for d in devs.values())
    tonal=(max(0,devs[mode])+max(0,devs[FIFTH[mode]]))/pos if pos else 0
    return bool(share>=0.20 and agree>=2/3 and tonal>=0.50 and tvd(s,ref)>=0.05),mode,round(100*share,1),round(100*agree,1),round(100*tonal,1)
def phrase_test(s):
    grams=Counter(s[i:i+8] for i in range(len(s)-7)); top=grams.most_common(1)[0] if grams else ("",0)
    return top[1]>=3,top
def main():
    U=units(); results={}
    for mode in ["latin","order","value","ordinal"]:
        streams=[stream(s,mode) for _,s in U]
        pooled=Counter("".join(streams)); total=sum(pooled.values())
        pct={L:round(100*pooled.get(L,0)/total,1) for L in NOTES}; rows=[]; built=[]
        for idx,((label,_),s) in enumerate(zip(U,streams)):
            other=Counter()
            for j,s2 in enumerate(streams):
                if j!=idx: other.update(s2)
            ot=sum(other.values()); ref={L:other.get(L,0)/ot for L in NOTES}
            d=tvd(s,ref); kh,mn,share,agree,tonal=key_test(s,ref); ph,top=phrase_test(s)
            if d>=0.10 and kh and ph: built.append(label)
            rows.append({"unit":label,"notes":len(s),"tvd":round(d,4),"not_frequency":d>=0.10,
              "key":kh,"modal":mn,"modal_pct":share,"seg_agree_pct":agree,"tonal_pct":tonal,
              "phrase":ph,"top8":top[0],"top8_n":top[1]})
        rng=random.Random(777); base=list("".join(streams))
        ref={L:pooled.get(L,0)/total for L in NOTES}; ctrl=[]
        for _ in range(10):
            rng.shuffle(base); ctrl.append(round(tvd("".join(base[:20000]),ref),4))
        results[mode]={"notes":total,"pct":pct,"max_tvd":max(r["tvd"] for r in rows),
          "not_frequency_units":sum(r["not_frequency"] for r in rows),
          "key_units":sum(r["key"] for r in rows),"phrase_units":sum(r["phrase"] for r in rows),
          "built_units":built,"verdict":"BUILT" if built else "UNBUILT","controls_tvd":ctrl,"rows":rows}
        print(mode,total,pct,"maxTVD",results[mode]["max_tvd"],"NOTfreq",results[mode]["not_frequency_units"],
              "keys",results[mode]["key_units"],"phrase",results[mode]["phrase_units"],results[mode]["verdict"],built)
        sd=HERE/"data/streams"; sd.mkdir(parents=True,exist_ok=True)
        for (label,_),s in zip(U,streams): (sd/f"{label}__{mode}.txt").write_text(s)
    (HERE/"abc_results.json").write_text(json.dumps(results,indent=2,ensure_ascii=False))
if __name__=="__main__": main()
