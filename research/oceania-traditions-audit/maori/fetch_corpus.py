#!/usr/bin/env python3
# 93
# FETCH_CORPUS.PY — Oceania Source 1. Grey 1854/1855 PD from Internet
# Archive; mi.wikipedia witness CC BY-SA via API. Reasoning in CORPUS-SEAT.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
import html, json, re, urllib.parse, urllib.request
from pathlib import Path
HERE=Path(__file__).resolve().parent; CORPUS=HERE/"data"/"corpus"
def get(url):
    req=urllib.request.Request(url,headers={"User-Agent":"PontifexAudit/1.0"})
    return urllib.request.urlopen(req,timeout=60).read().decode(errors="ignore")
if __name__=="__main__":
    CORPUS.mkdir(parents=True,exist_ok=True)
    t=get("https://archive.org/stream/kongamahingaang00greygoog/kongamahingaang00greygoog_djvu.txt")
    m=re.search(r"<pre[^>]*>(.*?)</pre>",t,re.S)
    (CORPUS/"grey-1854-maori-clean.txt").write_text(html.unescape(re.sub(r"<[^>]+>","",m.group(1))))
    (CORPUS/"grey-1855-english.txt").write_text(get("https://dn790009.ca.archive.org/0/items/polynesianmythol00grey/polynesianmythol00grey_djvu.txt"))
    titles=["Te reo Māori","Māori","Aotearoa","Māui","Matariki","Tapu","Marae"]
    out=CORPUS/"mi-witness"; out.mkdir(exist_ok=True); man=[]
    for title in titles:
        q=urllib.parse.urlencode({"action":"query","prop":"extracts","explaintext":1,"format":"json","titles":title,"redirects":1})
        d=json.loads(get("https://mi.wikipedia.org/w/api.php?"+q))
        txt=list(d["query"]["pages"].values())[0].get("extract","")
        fn=re.sub(r"[^A-Za-z0-9]+","-",title).strip("-")+".txt"
        (out/fn).write_text(txt); man.append({"title":title,"file":fn,"chars":len(txt)})
    (out/"manifest.json").write_text(json.dumps(man,indent=2,ensure_ascii=False))
    print(man)
