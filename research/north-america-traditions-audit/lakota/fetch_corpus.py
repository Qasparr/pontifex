#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# FETCH_CORPUS.PY — North America Source 5 (Lakota). MECHANISM: Wikimedia
# Incubator API, Wp/lkt prefix (Lakota test Wikipedia, CC BY-SA; no
# lkt.wikipedia.org stands — empty reply measured 2026-12-14), plain-text
# extracts, hashed manifest; archive.org PD texts fetched beside by curl
# (Riggs 1852 Ayer_6A_162, Riggs 1890 adakotaenglishd00rigggoog,
# Mallery 1893 picturewritingof00mall) and counted in lakota_corpus.py.
# DOCTRINE: only PD/openly licensed text seated whole; restricted
# ceremonial material published-record only, never fetched or performed.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
import urllib.request, urllib.parse, json, hashlib, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
OUT = HERE / "data/corpus/lkt-witness"; OUT.mkdir(parents=True, exist_ok=True)
BASE = "https://incubator.wikimedia.org/w/api.php?"
def get(p):
    req = urllib.request.Request(BASE + urllib.parse.urlencode(p),
        headers={'User-Agent': 'MuseAudit/1.0 (educational research)'})
    return json.loads(urllib.request.urlopen(req, timeout=30).read())
def main():
    # MECHANISM: enumerate every Wp/lkt/ page via allpages prefix walk.
    titles, cont = [], {}
    while True:
        r = get({"action": "query", "list": "allpages", "apprefix": "Wp/lkt/",
                 "apnamespace": 0, "aplimit": 500, "format": "json", **cont})
        titles += [x["title"] for x in r["query"]["allpages"]]
        if "continue" not in r: break
        cont = r["continue"]
    print("Wp/lkt pages", len(titles))
    manifest, kept = [], 0
    # Reasoning: units >=800 chars, capped 16, longest-first after a full
    # extract pass so the witness is the tongue's fullest open seat.
    extracts = []
    for i in range(0, len(titles), 20):
        batch = titles[i:i+20]
        r = get({"action": "query", "prop": "extracts", "explaintext": 1,
                 "titles": "|".join(batch), "format": "json", "formatversion": 2})
        for pg in r["query"]["pages"]:
            txt = (pg.get("extract") or "").strip()
            # strip incubator template residue lines
            txt = "\n".join(l for l in txt.splitlines()
                            if "Wp/lkt" not in l and not l.startswith("Template:"))
            if len(txt) >= 800:
                extracts.append((pg["title"].replace("Wp/lkt/", ""), txt))
    extracts.sort(key=lambda x: -len(x[1]))
    for title, txt in extracts[:16]:
        fn = re.sub(r"[^A-Za-z0-9]+", "-", title).strip("-")[:60] + ".txt"
        (OUT / fn).write_text(txt, encoding="utf-8")
        manifest.append({"title": title, "file": fn, "chars": len(txt),
                         "sha256_12": hashlib.sha256(txt.encode()).hexdigest()[:12]})
        kept += 1; print("KEEP", title, len(txt))
    (OUT / "manifest.json").write_text(json.dumps(
        {"source": "incubator.wikimedia.org Wp/lkt (CC BY-SA)",
         "pages_total": len(titles), "articles": manifest},
        indent=2, ensure_ascii=False))
    print("kept", kept, "total chars", sum(m["chars"] for m in manifest),
          "candidates>=800", len(extracts))
if __name__ == "__main__":
    main()

# --- second seat pass (appended mechanism): wikitext revisions, markup
# stripped, for the longest Wp/lkt units (extracts API returned ~empty);
# templates/Main Page excluded with reasoning printed in CORPUS-SEAT.
def strip_wikitext(t):
    t = re.sub(r"\{\{[^{}]*\}\}", " ", t)
    t = re.sub(r"\[\[(?:File|Image):[^\]]*\]\]", " ", t)
    t = re.sub(r"\[\[[^|\]]*\|([^\]]*)\]\]", r"\1", t)
    t = re.sub(r"\[\[([^\]]*)\]\]", r"\1", t)
    t = re.sub(r"\[https?://\S+ ([^\]]*)\]", r"\1", t)
    t = re.sub(r"https?://\S+", " ", t)
    t = re.sub(r"'{2,}", "", t); t = re.sub(r"={2,}([^=]+)={2,}", r"\1", t)
    t = re.sub(r"<[^>]+>", " ", t)
    return "\n".join(l.strip() for l in t.splitlines() if len(l.strip()) > 2)
def main2():
    titles, cont = [], {}
    while True:
        r = get({"action": "query", "list": "allpages", "apprefix": "Wp/lkt/",
                 "apnamespace": 0, "aplimit": 500, "format": "json", **cont})
        titles += [x["title"] for x in r["query"]["allpages"]]
        if "continue" not in r: break
        cont = r["continue"]
    sizes = []
    for i in range(0, len(titles), 50):
        r = get({"action": "query", "prop": "info",
                 "titles": "|".join(titles[i:i+50]), "format": "json", "formatversion": 2})
        sizes += [(p.get("length", 0), p["title"]) for p in r["query"]["pages"]]
    sizes = [s for s in sorted(sizes, reverse=True)
             if "Template:" not in s[1] and "Main Page" not in s[1]
             and "Wikipedia:" not in s[1]][:40]
    manifest = []
    for _, title in sizes:
        if len(manifest) >= 16: break
        r = get({"action": "query", "prop": "revisions", "rvprop": "content",
                 "rvslots": "main", "titles": title, "format": "json", "formatversion": 2})
        try:
            wt = r["query"]["pages"][0]["revisions"][0]["slots"]["main"]["content"]
        except Exception as e:
            print("fail", title, e); continue
        txt = strip_wikitext(wt)
        if len(txt) < 500:
            print("skip", title, len(txt)); continue
        short = title.replace("Wp/lkt/", "")
        fn = re.sub(r"[^A-Za-z0-9]+", "-", short).strip("-")[:60] + ".txt"
        (OUT / fn).write_text(txt, encoding="utf-8")
        manifest.append({"title": short, "file": fn, "chars": len(txt),
                         "sha256_12": hashlib.sha256(txt.encode()).hexdigest()[:12]})
        print("KEEP2", short, len(txt))
    (OUT / "manifest.json").write_text(json.dumps(
        {"source": "incubator.wikimedia.org Wp/lkt wikitext (CC BY-SA)",
         "pages_total": len(titles), "articles": manifest},
        indent=2, ensure_ascii=False))
    print("kept2", len(manifest), "chars", sum(m["chars"] for m in manifest))
if __name__ == "__main__":
    main2()
