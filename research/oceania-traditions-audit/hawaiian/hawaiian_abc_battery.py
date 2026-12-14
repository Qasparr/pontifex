#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Maybe thats the problem ABC their OWN Tongue?
# Perhaps the Notations hit differently?" -- founder, 2026-12-08.
# HAWAIIAN_ABC_BATTERY.PY -- Oceania Source 2 native-tongue ABC:
# ORDER-13 (vowels first, okina seated last) and VALUE
# (Agrippa-on-Hawaiian, DERIVED, w and okina unseated -- Agrippa
# has neither chair; the empty chairs counted, never invented)
# over the 16 wa of the Kumulipo Hawaiian text; Latin-filter a-g
# of record beside them, arms never merged. MECHANISM identical
# in form to house precedent (Swahili battery): TVD floor 0.10
# vs pooled sibling wa, key modal stable >=2/3 segments share
# >=20% modal+fifth >=50% positive excess, phrase survivors
# repeated 12-note cores, shuffle controls seed 777; BUILT
# requires all three legs in one unit. Streams published.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n.
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import collections,json,os,random,re,unicodedata
HERE=os.path.dirname(os.path.abspath(__file__))
STREAMS=os.path.join(HERE,"data","streams"); os.makedirs(STREAMS,exist_ok=True)
SEATS="ABCDEFG"
# DOCTRINE: order is the tongue's own recitation a e i o u h k l
# m n p w okina; reasoning per seat in TABVLA (MAGVS-AUDIT).
ORDER13=list("aeiouhklmnpw")+["ʻ"]
AGRIPPA=dict(a=1,b=2,c=3,d=4,e=5,f=6,g=7,h=8,i=9,k=10,l=20,m=30,n=40,o=50,p=60,u=200)
VALUE={c:AGRIPPA[c] for c in ORDER13 if c in AGRIPPA}  # w, okina unseated
FOLD=str.maketrans("āēīōū","aeiou")
def tokens(text):
    t=unicodedata.normalize("NFC",text).lower().replace("‘","ʻ").replace("’","ʻ").replace("'","ʻ").translate(FOLD)
    out,foreign=[],collections.Counter()
    for ch in t:
        if ch in ORDER13: out.append(ch)
        elif ch.isalpha(): foreign[ch]+=1
    return out,foreign
def notes(toks,arm):
    if arm=="order": return "".join(SEATS[ORDER13.index(t)%7] for t in toks)
    if arm=="value": return "".join(SEATS[(VALUE[t]-1)%7] for t in toks if t in VALUE)
    if arm=="filter": return "".join(t.upper() for t in toks if t in "abcdefg")
    raise ValueError(arm)
def dist(s):
    c=collections.Counter(s); return [c.get(k,0)/len(s) if s else 0 for k in SEATS]
def tvd(a,b): return 0.5*sum(abs(x-y) for x,y in zip(a,b))
def key_test(s,ref):
    if len(s)<30: return False,None,0.0
    d=dist(s); modal=max(range(7),key=lambda i:d[i])
    segs=[s[i*len(s)//3:(i+1)*len(s)//3] for i in range(3)]
    stable=sum(1 for g in segs if g and collections.Counter(g).most_common(1)[0][0]==SEATS[modal])
    excess=[max(0.0,d[i]-ref[i]) for i in range(7)]; fifth=(modal+4)%7
    share=(excess[modal]+excess[fifth])/sum(excess) if sum(excess)>0 else 0.0
    return (stable>=2 and d[modal]>=0.20 and share>=0.50,SEATS[modal],round(d[modal],4))
def survivors(s):
    L=12
    if len(s)<2*L: return []
    cores=collections.Counter(s[i:i+L] for i in range(len(s)-L+1))
    rep={c:n for c,n in cores.items() if n>=2}
    if not rep: return []
    rng=random.Random(777); ctrl=0
    for _ in range(10):
        sh=list(s); rng.shuffle(sh); sh="".join(sh)
        cc=collections.Counter(sh[i:i+L] for i in range(len(sh)-L+1))
        ctrl=max(ctrl,sum(1 for n in cc.values() if n>=2))
    return [{"core":c,"count":n,"above_control":len(rep)>ctrl}
            for c,n in sorted(rep.items(),key=lambda kv:-kv[1])[:20]]
def units():
    text=open(os.path.join(HERE,"data","corpus","kumulipo.txt"),encoding="utf-8",errors="replace").read()
    parts=re.split(r"(?m)^\[(\d+)\] KA WA [A-Z]+\s*$",text)
    out=[]
    for i in range(1,len(parts)-1,2):
        body=parts[i+1]
        haw=" ".join(m.group(2) for m in re.finditer(r"(?m)^(\d{4})\.\s+(.+)$",body))
        out.append((f"wa-{int(parts[i]):02d}","kumulipo",haw))
    return out
def main():
    us=units(); print("units",[(u[0],len(u[2].split())) for u in us])
    results={}
    for arm in ("filter","order","value"):
        streams={}
        for name,tag,text in us:
            toks,_=tokens(text); s=notes(toks,arm); streams[name]=s
            open(os.path.join(STREAMS,f"{arm}-{name}.txt"),"w").write(s+"\n")
        rows=[]
        for name,tag,text in us:
            s=streams[name]
            sib="".join(streams[n] for n,t,_ in us if n!=name)
            ref=dist(sib); d=dist(s); key,modal,share=key_test(s,ref)
            surv=survivors(s)
            rows.append({"unit":name,"notes":len(s),"tvd":round(tvd(d,ref),4),
                "not_frequency":tvd(d,ref)>=0.10,"key":key,"modal":modal,
                "modal_share":share,"survivors":len(surv),
                "survivor_cores":surv[:5],
                "built":bool(tvd(d,ref)>=0.10 and key and surv)})
        built=[r for r in rows if r["built"]]
        results[arm]={"notes":sum(r["notes"] for r in rows),
            "max_tvd":max(r["tvd"] for r in rows),
            "keys":sum(r["key"] for r in rows),
            "not_frequency":sum(r["not_frequency"] for r in rows),
            "survivors":sum(r["survivors"] for r in rows),
            "built_units":[r["unit"] for r in built],
            "verdict":"BUILT" if built else "UNBUILT","rows":rows}
        print(arm,results[arm]["notes"],"maxTVD",results[arm]["max_tvd"],
              "keys",results[arm]["keys"],"notfreq",results[arm]["not_frequency"],
              "surv",results[arm]["survivors"],results[arm]["verdict"],results[arm]["built_units"])
    allt=" ".join(u[2] for u in us); toks,foreign=tokens(allt)
    results["census"]=dict(collections.Counter(toks)); results["foreign"]=dict(foreign)
    print("census",results["census"],"foreign",dict(foreign))
    json.dump(results,open(os.path.join(HERE,"abc_results.json"),"w"),indent=1,ensure_ascii=False)
    print("streams",len(os.listdir(STREAMS)))
if __name__=="__main__": main()
# 93 -- Live, Love, and let Love, Live.
