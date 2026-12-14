#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# FETCH_CORPUS.PY — North America Source 2 (Nahuatl). MECHANISM: MediaWiki
# API on nah.wikipedia.org (Nahuatl, CC BY-SA); extracts API returns empty
# for most units (measured, printed), so wikitext revision pass strips
# markup and seats text only; plus Molina 1571 djvu OCR text from
# archive.org (PD print) seated whole as second witness, mixed printed.
# DOCTRINE: only PD/openly licensed text seated whole; failures printed.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
import urllib.request, urllib.parse, json, hashlib, re
from pathlib import Path
HERE=Path(__file__).resolve().parent
OUT=HERE/"data/corpus/nah-witness"; OUT.mkdir(parents=True,exist_ok=True)
BASE="https://nah.wikipedia.org/w/api.php?"
def get(p):
    req=urllib.request.Request(BASE+urllib.parse.urlencode(p),headers={'User-Agent':'MuseAudit/1.0 (educational research)'})
    return json.loads(urllib.request.urlopen(req,timeout=30).read())
def strip_wiki(t):
    # MECHANISM: drop templates/tables/link markup, keep readable words.
    t=re.sub(r"\{\{.*?\}\}"," ",t,flags=re.S)
    t=re.sub(r"\{\|.*?\|\}"," ",t,flags=re.S)
    t=re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]",r"\1",t)
    t=re.sub(r"\[https?://\S+ ([^\]]*)\]",r"\1",t)
    t=re.sub(r"<[^>]+>"," ",t)
    t=t.replace("'''","").replace("''","")
    t=re.sub(r"^=+\s*(.*?)\s*=+$",r"\1",t,flags=re.M)
    t=re.sub(r"^\*+\s*","",t,flags=re.M)
    return re.sub(r"[ \t]+"," ",t).strip()
def main():
    stats=get({"action":"query","meta":"siteinfo","siprop":"statistics","format":"json"})["query"]["statistics"]
    print("stats",stats)
    titles=[]
    for q in ["Mexihco","Nahuatl","Tenochtitlan","cuicatl","xochitl","atl","Tonatiuh","metztli","tlacatl","calli"]:
        try:
            r=get({"action":"query","list":"search","srsearch":q,"srlimit":10,"format":"json"})
            titles += [x["title"] for x in r["query"]["search"]]
        except Exception as e: print("search fail",q,e)
    for _ in range(6):
        r=get({"action":"query","list":"random","rnnamespace":0,"rnlimit":50,"format":"json"})
        titles += [x["title"] for x in r["query"]["random"]]
    titles=list(dict.fromkeys(titles)); print("candidates",len(titles))
    manifest=[]; kept=0
    for title in titles:
        if kept>=14: break
        try:
            r=get({"action":"query","prop":"revisions","rvprop":"content","rvslots":"main","titles":title,"format":"json","formatversion":2})
            pg=r["query"]["pages"][0]
            raw=pg.get("revisions",[{}])[0].get("slots",{}).get("main",{}).get("content","") or ""
        except Exception as e:
            print("fail",title,e); continue
        txt=strip_wiki(raw)
        if len(txt)>=1200:
            fn=re.sub(r"[^A-Za-z0-9]+","-",title).strip("-")[:60]+".txt"
            if any(m["file"]==fn for m in manifest): fn=fn[:-4]+f"-{kept}.txt"
            (OUT/fn).write_text(txt,encoding="utf-8")
            manifest.append({"title":title,"file":fn,"chars":len(txt),"sha256_12":hashlib.sha256(txt.encode()).hexdigest()[:12]})
            kept+=1; print("KEEP",title,len(txt))
        else:
            print("skip",title,len(txt))
    (OUT/"manifest.json").write_text(json.dumps({"stats":stats,"articles":manifest},indent=2,ensure_ascii=False))
    print("kept",kept,"total chars",sum(m["chars"] for m in manifest))
    # Seat 2: Molina 1571 OCR (PD). Failure printed, never invented.
    mol=HERE/"data/corpus/molina-1571"; mol.mkdir(parents=True,exist_ok=True)
    url="https://archive.org/download/vocabulario-en-lengua-castellana-y-mexicana/Vocabulario%20en%20lengua%20castellana%20y%20mexicana_djvu.txt"
    try:
        req=urllib.request.Request(url,headers={'User-Agent':'MuseAudit/1.0 (educational research)'})
        data=urllib.request.urlopen(req,timeout=60).read()
        (mol/"molina_djvu.txt").write_bytes(data)
        print("MOLINA bytes",len(data),"sha",hashlib.sha256(data).hexdigest()[:12])
        (mol/"manifest.json").write_text(json.dumps({"identifier":"vocabulario-en-lengua-castellana-y-mexicana","bytes":len(data),"sha256_12":hashlib.sha256(data).hexdigest()[:12]},indent=2))
    except Exception as e:
        print("MOLINA FAIL",e)
if __name__=="__main__": main()
