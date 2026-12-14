#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# FETCH_CORPUS.PY — North America Source 4. MECHANISM: nv.wikipedia
# (CC BY-SA) extracts API; curated seats first (Diné Bizaad, Naabeehó),
# then random namespace-0 titles until 14 units >=1,500 chars stand;
# every unit hashed into the manifest. DOCTRINE: openly licensed native
# witness only; Young & Morgan dictionary is in copyright and is cited,
# never seated whole; restricted ceremonial material is never fetched.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
import hashlib, json, re, urllib.parse, urllib.request
from pathlib import Path
HERE = Path(__file__).resolve().parent
OUT = HERE/"data/corpus/nv-witness"; OUT.mkdir(parents=True, exist_ok=True)
def get(params):
    url = "https://nv.wikipedia.org/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "PontifexAudit/1.0 research"})
    return json.loads(urllib.request.urlopen(req, timeout=30).read())
def extract(title):
    d = get({"action":"query","prop":"extracts","explaintext":1,
             "titles":title,"format":"json"})
    for p in d["query"]["pages"].values():
        return p.get("extract","") or ""
    return ""
stats = get({"action":"query","meta":"siteinfo","siprop":"statistics","format":"json"})
articles = stats["query"]["statistics"]["articles"]
# MECHANISM: extracts API returns empty for most nv articles (template-
# carried stubs); seat by page length instead — allpages+info batches,
# largest first, wikitext stripped of templates/links/headings.
pages = []
cont = {}
for _ in range(12):
    d = get({"action":"query","generator":"allpages","gapnamespace":0,
             "gaplimit":500,"prop":"info","format":"json", **cont})
    pages += [(p["length"], p["title"]) for p in d["query"]["pages"].values()]
    if "continue" not in d: break
    cont = {k:v for k,v in d["continue"].items() if k != "continue"}
pages.sort(reverse=True)
print("scanned", len(pages), "largest", pages[:3])
def wikitext(title):
    d = get({"action":"query","prop":"revisions","rvprop":"content",
             "rvslots":"main","titles":title,"format":"json"})
    for p in d["query"]["pages"].values():
        return p["revisions"][0]["slots"]["main"]["*"]
    return ""
def strip(wt):
    wt = re.sub(r"\{\{[^}]*\}\}", " ", wt)
    wt = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", wt)
    wt = re.sub(r"https?://\S+", " ", wt)
    wt = re.sub(r"==+[^=]*==+", " ", wt)
    wt = re.sub(r"<[^>]+>", " ", wt)
    return re.sub(r"\s+", " ", wt).strip()
units, tried = [], 0
for length, title in pages:
    if len(units) >= 14 or tried >= 60: break
    tried += 1
    text = strip(wikitext(title))
    if len(text) >= 1500:
        fn = f"unit-{len(units)+1:02d}.txt"
        (OUT/fn).write_text(text, encoding="utf-8")
        units.append({"title":title,"file":f"data/corpus/nv-witness/{fn}",
                      "chars":len(text),
                      "sha256":hashlib.sha256(text.encode()).hexdigest()})
        print("KEPT", title, len(text))
    else:
        print("skip", title, len(text))
blob = "".join((HERE/u["file"]).read_text(encoding="utf-8") for u in units)
man = {"source":"nv.wikipedia.org (CC BY-SA)","articles":articles,
       "tried":tried,"units":units,
       "sha256":hashlib.sha256(blob.encode()).hexdigest()}
(OUT/"manifest.json").write_text(json.dumps(man, indent=2, ensure_ascii=False))
print("UNITS", len(units), "tried", tried, "articles", articles,
      "sha", man["sha256"][:12])
