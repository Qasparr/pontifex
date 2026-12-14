#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# FETCH_CORPUS.PY — North America Source 8 (Tlingit, Haida & Mi'kmaq).
# MECHANISM: (1) en.wiktionary lemma titles for the three tongues
# (CC BY-SA wordlist seats, paginated categorymembers, hashed);
# (2) UDHR in Mi'kmaq (udhr.de posting of the 1991 Sylliboy et al.
# translation) split into article units for the ABC prose court;
# (3) Le Clercq, Nouvelle relation de la Gaspesie (Paris 1691) in the
# Ganong/Champlain Society 1910 English edition, PD, full text from
# Internet Archive, hashed — the hieroglyph court's primary seat.
# DOCTRINE: only PD/openly licensed or publicly posted texts seated;
# crest/ceremonial material is never fetched — published record only.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
import hashlib, html, json, re, urllib.parse, urllib.request
from pathlib import Path
HERE = Path(__file__).resolve().parent
OUT = HERE / "data/corpus"; OUT.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "MuseAudit/1.0 (educational research)"}

def get(url):
    return urllib.request.urlopen(
        urllib.request.Request(url, headers=UA), timeout=60).read()

def sha(b): return hashlib.sha256(b).hexdigest()[:12]

def wiktionary_lemmas(cat):
    titles, cont = [], None
    while True:
        p = {"action": "query", "list": "categorymembers",
             "cmtitle": cat, "cmtype": "page", "cmlimit": 500,
             "format": "json"}
        if cont: p["cmcontinue"] = cont
        r = json.loads(get("https://en.wiktionary.org/w/api.php?"
                           + urllib.parse.urlencode(p)))
        titles += [x["title"] for x in r["query"]["categorymembers"]]
        cont = r.get("continue", {}).get("cmcontinue")
        if not cont: break
    # drop unsupported-title and index artifacts, printed not hidden
    kept = [t for t in titles if "/" not in t and not t.startswith("-")]
    return titles, kept

def main():
    manifest = {}
    for name, cat in [("tlingit", "Category:Tlingit lemmas"),
                      ("haida", "Category:Haida lemmas"),
                      ("mikmaq", "Category:Mi'kmaq lemmas")]:
        all_t, kept = wiktionary_lemmas(cat)
        blob = ("\n".join(sorted(kept)) + "\n").encode()
        (OUT / f"{name}-lemmas.txt").write_bytes(blob)
        manifest[name] = {"category": cat, "returned": len(all_t),
                          "kept": len(kept), "sha256_12": sha(blob)}
        print(name, manifest[name])
    # UDHR Mi'kmaq prose witness, article units
    raw = get("https://www.udhr.de/mic.html").decode("utf-8", "replace")
    text = re.sub(r"<[^>]+>", "\n", raw)
    text = html.unescape(text)
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    body = "\n".join(lines)
    (OUT / "mikmaq-udhr.txt").write_text(body, encoding="utf-8")
    manifest["mikmaq_udhr"] = {"chars": len(body),
                               "sha256_12": sha(body.encode())}
    print("udhr", manifest["mikmaq_udhr"])
    # Le Clercq 1691 / Ganong 1910 PD full text
    lc = get("https://archive.org/download/newrelationofgas05lecl_0/"
             "newrelationofgas05lecl_0_djvu.txt")
    (OUT / "leclercq-1691-ganong1910.txt").write_bytes(lc)
    manifest["leclercq"] = {"bytes": len(lc), "sha256_12": sha(lc)}
    print("leclercq", manifest["leclercq"])
    (OUT / "manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False))
    print("manifest seated")

if __name__ == "__main__":
    main()
# 93 — Live, Love, and let Love, Live.
