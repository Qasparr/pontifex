# 93 — Do what thou wilt shall be the whole of the Law.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism: Method of Science, Aim of Religion.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 binds this work.

# MECHANISM: seat-words weighed in three banks: K'iche' ordinal-27 (ALMG
# order counted, DERIVED), Agrippa-on-K'iche' (DERIVED, w/' unseated),
# English ordinal-26 bridge (native for English dress). Reasoning per
# assignment in PONTIFEX-WEIGHING.md; 93 seat checked, never manufactured.
# DOCTRINE: each word in its own tongue; the bridge is a bridge, not a seat.
import json, pathlib
ALPHA=["a","b'","ch","ch'","e","i","j","k","k'","l","m","n","o","p","q","q'","r","s","t","t'","tz","tz'","u","w","x","y","'"]
VALUE={"a":1,"b'":2,"ch":11,"ch'":11,"e":5,"i":9,"j":9,"k":10,"k'":10,"l":20,"m":30,"n":40,"o":50,"p":60,"q":70,"q'":70,"r":80,"s":90,"t":100,"t'":100,"tz":600,"tz'":600,"u":200,"x":300,"y":400}
def toks(w):
    w=w.lower(); out=[]; i=0
    while i<len(w):
        m=None
        for t in ("ch'","tz'","ch","tz","b'","k'","q'","t'"):
            if w.startswith(t,i): m=t; break
        if m: out.append(m); i+=len(m)
        elif w[i] in ALPHA: out.append(w[i]); i+=1
        else: return None
    return out
WORDS=["popol","wuj","k'iche'","hunahpu","xb'alanq'e","xib'alb'a","q'umarkaj","maaya","ajaw","kumk'u","tzolk'in","haab'","b'ak'tun","k'atun","tun","winal","k'in","hun","kab'","oxib'","kaj","jo'","waqib'","wuqub'","wajxaqib'","b'elejeb'","lajuj","k'iche","maya","popolvuh","huracan","gucumatz"]
rows={}
for w in WORDS:
    t=toks(w)
    ordinal=sum(ALPHA.index(x)+1 for x in t) if t else None
    value=sum(VALUE[x] for x in t) if t and all(x in VALUE for x in t) else "UNSEATED"
    eng=sum(ord(c)-96 for c in w if c.isalpha())
    rows[w]={"ordinal27":ordinal,"agrippa":value,"english26":eng}
    print(w,ordinal,value,eng)
print("93 hits:",{w:r for w,r in rows.items() if 93 in (r["ordinal27"],r["agrippa"],r["english26"])})
pathlib.Path(__file__).with_name("weighing.json").write_text(json.dumps(rows,indent=1))
# 93 — Live, Love, and let Love, Live.
