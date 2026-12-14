#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# FETCH_CORPUS.PY — South America Source 5, Amazonian (Yanomami & Shipibo).
# MECHANISM: pulls ONLY open published record: ASJP CLDF (lexibank/asjp,
# CC-BY) forms for Yanomamic + Shipibo/Konibo doculects, and English
# Wiktionary Yanomamo lemma titles (CC-BY-SA). No sacred/restricted
# material is sought; shipi.bo robots Disallow:/ is honoured (not scraped).
# DOCTRINE: restricted gates absolute; a corpus that cannot be seated
# openly prints NOT-SEATED, never invention. Reasoning rides inline.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism - Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 - Free to Learn, Visible Credit, Billions Clause
import urllib.request, urllib.parse, csv, io, json
from pathlib import Path
HERE=Path(__file__).resolve().parent; OUT=HERE/"data"/"corpus"; OUT.mkdir(parents=True,exist_ok=True)
YAN={"NINAM","SANIMA","SANUMA","SHIRISHANA","YANAM","YANAM_2","YANOMAM","YANOMAME","YANOMAMI"}
SHI={"SHIPIBO","KONIBO"}
def get(url):
    req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0 pontifex-research"})
    return urllib.request.urlopen(req,timeout=90)
# ASJP forms: 40-item basic vocabulary, simplified transcription (ASJPcode).
rows=list(csv.DictReader(io.TextIOWrapper(get("https://raw.githubusercontent.com/lexibank/asjp/master/cldf/forms.csv"),encoding="utf-8")))
manifest={}
for lang in sorted(YAN|SHI):
    forms=[r["Form"] for r in rows if r["Language_ID"]==lang and r["Form"]]
    arm="yanomami" if lang in YAN else "shipibo"
    (OUT/f"asjp-{arm}-{lang.lower()}.txt").write_text("\n".join(forms)+"\n",encoding="utf-8")
    manifest[lang]={"arm":arm,"forms":len(forms),"chars":sum(len(f) for f in forms)}
    print(lang,arm,len(forms),forms[:8])
# Wiktionary Yanomamo lemmas (titles only, published dictionary headwords).
titles=[]; cont=None
while True:
    q={"action":"query","list":"categorymembers","cmlimit":"500","format":"json","cmtitle":"Category:Yanomamö_lemmas"}
    if cont: q["cmcontinue"]=cont
    url="https://en.wiktionary.org/w/api.php?"+urllib.parse.urlencode(q)
    d=json.load(get(url)); titles += [x["title"] for x in d["query"]["categorymembers"] if not x["title"].startswith("Category:")]
    cont=d.get("continue",{}).get("cmcontinue")
    if not cont: break
(OUT/"wiktionary-yanomamo-lemmas.txt").write_text("\n".join(titles)+"\n",encoding="utf-8")
manifest["WIKTIONARY_YANOMAMO"]={"arm":"yanomami","forms":len(titles),"chars":sum(len(t) for t in titles)}
print("WIKTIONARY",len(titles),titles[:8])
(OUT/"manifest.json").write_text(json.dumps(manifest,indent=1),encoding="utf-8")
print(json.dumps(manifest,indent=1))
# 93 - Live, Love, and let Love, Live.
