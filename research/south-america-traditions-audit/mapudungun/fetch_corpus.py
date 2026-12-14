#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# FETCH_CORPUS.PY — South America Source 4 (Mapudungun).
# MECHANISM: (1) PD seats already fetched from Internet Archive
# djvu.txt (Lenz Estudios araucanos XI-XII 1895-97, Augusta
# Gramatica araucana 1903, Febres Arte 1765) are hashed in place;
# (2) the modern witness is pulled from Wikimedia Incubator
# Wp/arn (CC BY-SA, Raguileo dress) via the MediaWiki API:
# list allpages under Wp/arn/, batch extracts, keep pages with
# >=700 chars of plain text, seat the longest 14, hash each.
# DOCTRINE: only PD / openly licensed text seats; roster failures
# print, never vanish; unreachable = NOT-SEATED with gate proof.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import hashlib
import json
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "data" / "corpus"
WITNESS = CORPUS / "arn-witness"
WITNESS.mkdir(parents=True, exist_ok=True)
API = "https://incubator.wikimedia.org/w/api.php"


def get(params):
    """One API call; UA named so the seat is attributable."""
    url = API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(
        url, headers={"User-Agent": "pontifex-audit/1.0 (house research)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


# --- PD seats hashed in place (fetched via curl, URLs in CORPUS-SEAT)
for name in ("estudiosaraucano12lenz.txt",
             "gramticaaraucan00augugoog.txt",
             "artedelalenguage00febr.txt"):
    p = CORPUS / name
    if p.exists():
        t = p.read_text(encoding="utf-8", errors="replace")
        print(f"PD {name}: {len(t)} chars sha256[:12]={sha(t)}")
    else:
        print(f"PD {name}: MISSING (NOT-SEATED, gate prints)")

# --- Witness roster by page length, then individual extracts.
# MECHANISM NOTE: batch extracts truncated the seat (2 pages >=700
# on first run); lengths first, one extract per title, is the fix.
pages, cont = [], None
while True:
    params = {"action": "query", "generator": "allpages",
              "gapprefix": "Wp/arn/", "gaplimit": "500",
              "prop": "info", "format": "json"}
    if cont:
        params["gapcontinue"] = cont
    d = get(params)
    pages += [(pg["title"], pg.get("length", 0))
              for pg in d["query"]["pages"].values()]
    cont = d.get("continue", {}).get("gapcontinue")
    if not cont:
        break
pages = [(t, l) for t, l in pages
         if "Wikipedia:" not in t and "Appendix:" not in t]
pages.sort(key=lambda kv: -kv[1])
print(f"Wp/arn roster: {len(pages)} article titles; longest:")
for t, l in pages[:15]:
    print(f"  {l:6d}  {t}")

kept = []
for title, _length in pages[:40]:
    d = get({"action": "query", "prop": "extracts",
             "explaintext": "1", "titles": title, "format": "json"})
    pg = list(d["query"]["pages"].values())[0]
    ex = pg.get("extract", "") or ""
    if len(ex) >= 900:
        kept.append((title, ex))
    if len(kept) >= 14:
        break
print(f"pages >=900 chars seated: {len(kept)}")

manifest = []
for title, ex in kept:
    slug = title.split("/", 2)[-1].replace("/", "-").replace(" ", "_")
    slug = slug.replace(",", "")
    (WITNESS / f"{slug}.txt").write_text(ex, encoding="utf-8")
    manifest.append({"title": title, "file": f"{slug}.txt",
                     "chars": len(ex), "sha256_12": sha(ex)})
    print(f"  {len(ex):6d}  {title}")
(WITNESS / "manifest.json").write_text(
    json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"seated {len(kept)} witness articles, "
      f"{sum(m['chars'] for m in manifest)} chars entire")

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
