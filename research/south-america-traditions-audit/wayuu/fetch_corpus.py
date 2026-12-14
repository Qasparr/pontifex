#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# FETCH_CORPUS.PY — South America Source 7 (Wayuu). MECHANISM: MediaWiki
# API on guc.wikipedia.org (Wayuunaiki, CC BY-SA, created 2023-02-27 per
# Incubator log); random+search roster, plain-text extracts, hashed manifest.
# DOCTRINE: only openly licensed text seated whole; failures printed.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
import urllib.request, urllib.parse, json, hashlib, re
from pathlib import Path
HERE=Path(__file__).resolve().parent; OUT=HERE/"data/corpus/guc-witness"; OUT.mkdir(parents=True,exist_ok=True)
BASE="https://guc.wikipedia.org/w/api.php?"
def get(p):
    req=urllib.request.Request(BASE+urllib.parse.urlencode(p),headers={'User-Agent':'MuseAudit/1.0 (educational research)'})
    return json.loads(urllib.request.urlopen(req,timeout=30).read())
def main():
    stats=get({"action":"query","meta":"siteinfo","siprop":"statistics","format":"json"})["query"]["statistics"]
    print("stats",stats)
    titles=[]
    for q in ["Wayuu","Wayuunaiki","Wajiira","Mma","Juya","Maleiwa","eirruku","pütchipü"]:
        try:
            r=get({"action":"query","list":"search","srsearch":q,"srlimit":10,"format":"json"})
            titles += [x["title"] for x in r["query"]["search"]]
        except Exception as e: print("search fail",q,e)
    for _ in range(4):
        r=get({"action":"query","list":"random","rnnamespace":0,"rnlimit":50,"format":"json"})
        titles += [x["title"] for x in r["query"]["random"]]
    titles=list(dict.fromkeys(titles)); print("candidates",len(titles))
    manifest=[]; kept=0
    for i in range(0,len(titles),20):
        batch=titles[i:i+20]
        r=get({"action":"query","prop":"extracts","explaintext":1,"titles":"|".join(batch),"format":"json","formatversion":2})
        for pg in r["query"]["pages"]:
            txt=pg.get("extract","") or ""; title=pg["title"]
            if len(txt)>=1200 and kept<14:
                fn=re.sub(r"[^A-Za-z0-9]+","-",title).strip("-")[:60]+".txt"
                (OUT/fn).write_text(txt,encoding="utf-8")
                manifest.append({"title":title,"file":fn,"chars":len(txt),"sha256_12":hashlib.sha256(txt.encode()).hexdigest()[:12]})
                kept+=1; print("KEEP",title,len(txt))
            else:
                print("skip",title,len(txt))
    (OUT/"manifest.json").write_text(json.dumps({"stats":stats,"articles":manifest},indent=2,ensure_ascii=False))
    print("kept",kept,"total chars",sum(m["chars"] for m in manifest))
if __name__=="__main__": main()
# --- second seat pass (appended mechanism): revisions wikitext for units
# the extracts API returned empty; markup stripped, text only seated.
