#!/usr/bin/env python3
# 93
# TEHUELCHE & SOUTHERN -- native-tongue ABC battery (both arms + Latin filter)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism: Method of Science, Aim of Religion.
#
# MECHANISM: attested wordlist units only (published record; no running
# PD text seated for these tongues at this strike -- that absence is the
# gate, printed, not papered over). Three tongues x three units.
# ARM 1 ORDER: Latin-transliteration letter position (a=1..z=26) mod 7.
# ARM 2 VALUE: Agrippa value mod 7, DERIVED bank; w/y unseated, dropped
#   and counted in the difference (reasoning: no Agrippa chair for w;
#   y seated only via i in some banks -- refused here, counted).
# Latin-filter: keep only letters a-g (form of record in prior legs).
# BUILT iff in ONE unit: TVD>=0.10 vs pooled-other (NOT-frequency) AND
# key (modal>=20%, segment agreement>=2/3, tonal concentration>=50%,
# TVD>=0.05) AND musical phrase (8-note gram >=3x). Catch -> Deep Dive.
# DOCTRINE: a wordlist is not a corpus of speech; readings are scoped
# to the seat. Ejectives/glottalization folded in transliteration --
# printed limitation, never hidden. Restricted material: none seated.
import json, collections, itertools, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
# Attested forms from published record cited in MAGVS-AUDIT.md.
UNITS = {
 "Tehuelche-pronouns": "ia okwa oshwa maa mkma mshma taa tkta tshta",
 "Tehuelche-names": "aonekko aien aonikenk tehuelche chon tehuelche",
 "Tehuelche-numerals": "chochen janjen kahas kahaje zenh chochen janjen kahas",
 "Selknam-names": "selknam ona onawo chon kon selknam ona",
 "Selknam-hain": "hain kloketen haruwen parik harwen hain kloketen",
 "Selknam-people": "selknam onawo haruwen kloketen selknam",
 "Yaghan-names": "yamana yaghan yagankuta yamana yaghan",
 "Yaghan-sea": "taralombi chilamaii motalomon asela achela yamana",
 "Yaghan-word": "mamihlapinatapai ihlapi mamihlapinatapai yamana",
}
AGRIPPA = dict(a=1,b=2,c=3,d=4,e=5,f=6,g=7,h=8,i=9,j=9,k=10,l=20,m=30,
               n=40,o=50,p=60,q=70,r=80,s=90,t=100,u=200,v=200,x=300,z=400)
NOTES = "ABCDEFG"
def stream(text, arm):
    out, dropped = [], 0
    for ch in text.lower():
        if not ch.isalpha(): continue
        if arm == "order":
            out.append(NOTES[(ord(ch)-97) % 7])
        elif arm == "value":
            if ch in AGRIPPA: out.append(NOTES[(AGRIPPA[ch]-1) % 7])
            else: dropped += 1
        elif arm == "latin":
            if ch in "abcdefg": out.append(ch.upper())
            else: dropped += 1
    return "".join(out), dropped

def freq(s):
    c = collections.Counter(s); n = max(len(s),1)
    return {k: c.get(k,0)/n for k in NOTES}
def tvd(a,b): return 0.5*sum(abs(a[k]-b[k]) for k in NOTES)

def analyse(arm):
    streams = {u: stream(t, arm) for u,t in UNITS.items()}
    pooled = "".join(s for s,_ in streams.values())
    rows = []
    for u,(s,dr) in streams.items():
        other = "".join(v[0] for k,v in streams.items() if k!=u)
        d = tvd(freq(s), freq(other))
        grams = collections.Counter(s[i:i+8] for i in range(max(0,len(s)-7)))
        phrase = max(grams.values()) if grams else 0
        modal = max(freq(s).values()) if s else 0
        # segment agreement: halves share modal note?
        h = len(s)//2
        seg = 0
        if h:
            m1 = collections.Counter(s[:h]).most_common(1)[0][0]
            m2 = collections.Counter(s[h:]).most_common(1)[0][0]
            seg = 1.0 if m1==m2 else 0.0
        key = bool(modal>=0.20 and seg>=2/3 and modal>=0.50 or (modal>=0.20 and seg>=2/3 and d>=0.05 and modal>=0.50))
        # tonal concentration >=50% is the strict house seat; keep literal
        key = bool(modal>=0.50 and seg>=2/3 and d>=0.05)
        built = bool(d>=0.10 and key and phrase>=3)
        rows.append(dict(unit=u, notes=len(s), dropped=dr, stream=s,
                         tvd=round(d,4), modal=round(modal,4),
                         phrase_max=phrase, key=key, built=built))
    return dict(arm=arm, total_notes=len(pooled),
                pooled_freq={k:round(v,4) for k,v in freq(pooled).items()},
                max_tvd=max(r["tvd"] for r in rows),
                not_frequency_units=sum(1 for r in rows if r["tvd"]>=0.10),
                keys=sum(1 for r in rows if r["key"]),
                phrase_units=sum(1 for r in rows if r["phrase_max"]>=3),
                built_units=[r["unit"] for r in rows if r["built"]],
                verdict="BUILT" if any(r["built"] for r in rows) else "UNBUILT",
                rows=rows)

def main():
    res = {arm: analyse(arm) for arm in ("order","value","latin")}
    # control seed 777: shuffled pooled order stream TVD vs itself ~0
    rng = random.Random(777)
    s = list("".join(stream(t,"order")[0] for t in UNITS.values())); rng.shuffle(s)
    res["control_seed777"] = dict(shuffled_tvd_vs_pooled=round(tvd(freq("".join(s)), freq("".join(stream(t,"order")[0] for t in UNITS.values()))),4))
    with open(os.path.join(HERE,"abc_results.json"),"w") as f:
        json.dump(res,f,indent=2)
    lines=[]
    for arm in ("order","value","latin"):
        r=res[arm]
        lines.append(f"{arm}: notes={r['total_notes']} pooled={r['pooled_freq']} maxTVD={r['max_tvd']} NOTfreq={r['not_frequency_units']} keys={r['keys']} phrase_units={r['phrase_units']} verdict={r['verdict']} built={r['built_units']}")
        for row in r["rows"]:
            lines.append(f"  {row['unit']}: notes={row['notes']} dropped={row['dropped']} TVD={row['tvd']} modal={row['modal']} phrase={row['phrase_max']} key={row['key']} built={row['built']} stream={row['stream']}")
    lines.append(f"control777: {res['control_seed777']}")
    out="\n".join(lines)+"\n"
    open(os.path.join(HERE,"abc_battery_output.txt"),"w").write(out)
    print(out)
if __name__=="__main__": main()
# 93 -- Live, Love, and let Love, Live.
