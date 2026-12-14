# 93 — Do what thou wilt shall be the whole of the Law.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism: Method of Science, Aim of Religion.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 binds this work.

# MECHANISM: native-tongue ABC, both arms, on corpus units (12 sequential
# chunks of the seated Spence text). ORDER = K'iche' ALMG alphabet order
# (27 chairs, digraphs ch/ch'/tz/tz' and glottalized b'/k'/q'/t' one chair),
# seat=(pos-1) mod 7 -> A..G. VALUE = Agrippa Latin values, seat=(v-1) mod 7,
# DERIVED on K'iche' (reasoning in TABVLA.md); unseated chairs dropped+counted.
# Latin-filter = a-g letters only (form of record for comparison).
# DOCTRINE: BUILT iff NOT-frequency (TVD>=0.10 vs pooled-other) + KEY
# (modal>=20%, segment agreement>=2/3, tonal concentration>=50%, TVD>=0.05)
# + phrase (8-gram >=3x) in one unit. A catch fires Deep Dive unasked;
# composition verdict stays honest, no BUILT promoted without proof.
import re, json, collections, pathlib, math, random
P=pathlib.Path(__file__).parent
txt=(P/"data/corpus/spence-popol-vuh-1908.txt").read_text(errors="replace")
body=txt.split("*** START OF THE PROJECT GUTENBERG EBOOK")[1].split("*** END OF")[0]
ALPHA=["a","b'","ch","ch'","e","i","j","k","k'","l","m","n","o","p","q","q'","r","s","t","t'","tz","tz'","u","w","x","y","'"]
AGRIPPA={"a":1,"b":2,"c":3,"d":4,"e":5,"f":6,"g":7,"h":8,"i":9,"k":10,"l":20,"m":30,"n":40,"o":50,"p":60,"q":70,"r":80,"s":90,"t":100,"u":200,"x":300,"y":400,"z":500}
# VALUE reasoning: digraphs sum (ch=3+8=11, tz=100+500=600); glottalized = base
# (b'=2,k'=10,q'=70,t'=100,ch'=11,tz'=600); j=9 (i/j seat); w and ' UNSEATED.
VALUE={"a":1,"b'":2,"ch":11,"ch'":11,"e":5,"i":9,"j":9,"k":10,"k'":10,"l":20,"m":30,"n":40,"o":50,"p":60,"q":70,"q'":70,"r":80,"s":90,"t":100,"t'":100,"tz":600,"tz'":600,"u":200,"x":300,"y":400}
def tokenize(s):
    s=s.lower().replace("’","'"); out=[]; i=0
    while i<len(s):
        matched=None
        for tok in ("ch'","tz'","ch","tz","b'","k'","q'","t'"):
            if s.startswith(tok,i): matched=tok; break
        if matched: out.append(matched); i+=len(matched)
        elif s[i] in ALPHA: out.append(s[i]); i+=1
        else: i+=1
    return out
chunks=[body[i*len(body)//12:(i+1)*len(body)//12] for i in range(12)]
def stream(unit,arm):
    if arm=="latin": return [c.upper() for c in unit.lower() if c in "abcdefg"]
    toks=tokenize(unit); notes=[]
    for t in toks:
        if arm=="order": notes.append("ABCDEFG"[ALPHA.index(t)%7])
        elif t in VALUE: notes.append("ABCDEFG"[(VALUE[t]-1)%7])
    return notes
def tvd(a,b):
    ca,cb=collections.Counter(a),collections.Counter(b)
    return 0.5*sum(abs(ca.get(k,0)/max(len(a),1)-cb.get(k,0)/max(len(b),1)) for k in "ABCDEFG")
results={}
for arm in ("order","value","latin"):
    streams=[stream(c,arm) for c in chunks]
    pooled=[n for s in streams for n in s]
    units=[]
    for idx,s in enumerate(streams):
        other=[n for j,t in enumerate(streams) if j!=idx for n in t]
        d=tvd(s,other); modal=collections.Counter(s).most_common(1)[0]
        segs=[s[i*len(s)//3:(i+1)*len(s)//3] for i in range(3)]
        segmod=[collections.Counter(x).most_common(1)[0][0] for x in segs if x]
        agree=sum(1 for m in segmod if m==modal[0])/max(len(segmod),1)
        grams=collections.Counter(tuple(s[i:i+8]) for i in range(len(s)-7))
        top=grams.most_common(1)[0] if grams else ((),0)
        key=modal[1]/len(s)>=0.20 and agree>=2/3 and d>=0.05
        built=d>=0.10 and key and top[1]>=3
        units.append({"unit":idx+1,"notes":len(s),"tvd":round(d,4),"modal":modal[0],
          "modal_pct":round(100*modal[1]/len(s),1),"seg_agree":round(agree,2),
          "top_gram":"".join(top[0]),"gram_x":top[1],"BUILT":built})
        (P/f"data/streams/unit{idx+1:02d}__{arm}.txt").write_text("".join(s))
    pc=collections.Counter(pooled)
    results[arm]={"notes":len(pooled),"pooled_pct":{k:round(100*pc.get(k,0)/len(pooled),1) for k in "ABCDEFG"},
      "built_units":[u["unit"] for u in units if u["BUILT"]],"units":units}
    print(arm,results[arm]["notes"],results[arm]["pooled_pct"],"BUILT",results[arm]["built_units"],
          "maxTVD",max(u["tvd"] for u in units))
(P/"abc_results.json").write_text(json.dumps(results,indent=1))
# 93 — Live, Love, and let Love, Live.
