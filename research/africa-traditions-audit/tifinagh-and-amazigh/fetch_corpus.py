#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# FETCH_CORPUS.PY — Africa Source 3 (Tifinagh and Amazigh): seats the
# modern native corpus, Standard Moroccan Tamazight Wikipedia (zgh,
# CC BY-SA) in IRCAM Tifinagh script, via the MediaWiki API; hashes
# every article and the corpus entire. MECHANISM: random-article
# generator with continuation tokens recorded (reproducible seat),
# wikitext revisions in batches, markup stripped at seat. The
# extracts road was measured first and returns one extract per
# request (475 of 500 empty) — printed in CORPUS-SEAT, not hidden.
# The ancient inscriptional arm has no open machine-readable seat
# and is NOT substituted here; its NOT-SEATED gate prints in
# CORPUS-SEAT.md with reasoning, proof, and falsifier.
# DOCTRINE: a modern revival witness is printed as exactly that.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 41' Sagittarius, Luna in 23° 47' Aquarius,
# dies Lunae, Moon 10 / Day 18, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import hashlib
import json
import os
import re
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
API = "https://zgh.wikipedia.org/w/api.php"
UA = {"User-Agent": "PontifexAudit/1.0 (research; contact via repo)"}
TARGET = 500  # articles sought; stubs counted and kept, printed


def api(params):
    """One API call; MECHANISM: query-string GET, JSON out."""
    url = API + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def strip_wiki(t):
    """MECHANISM: templates, refs, links, table/heading lines and
    emphasis markup out; the tongue's own letters stay entire.
    DOCTRINE: normalization published, never silent."""
    t = re.sub(r"\{\{[^{}]*\}\}", " ", t)
    t = re.sub(r"\{\{.*?\}\}", " ", t, flags=re.S)
    t = re.sub(r"<ref[^>]*>.*?</ref>", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", t)
    t = re.sub(r"\[[^\]]*\]", " ", t)
    t = re.sub(r"^[=|!#*:;].*$", " ", t, flags=re.M)
    t = t.replace("'", "")
    return re.sub(r"\s+", " ", t).strip()


def main():
    # Site census first: the corpus seat's size of record.
    stats = api({"action": "query", "meta": "siteinfo",
                 "siprop": "statistics", "format": "json"})
    census = stats["query"]["statistics"]
    print("census:", census)

    # Random generator + revisions: continuation tokens recorded,
    # so the seat is reproducible from the record, never memory.
    articles, tokens, cont = [], [], None
    while len(articles) < TARGET:
        p = {"action": "query", "generator": "random",
             "grnnamespace": 0, "grnlimit": 50,
             "prop": "revisions", "rvprop": "content",
             "rvslots": "main", "format": "json",
             "formatversion": 2}
        if cont:
            p["grncontinue"] = cont
            tokens.append(cont)
        d = api(p)
        for pg in d["query"]["pages"]:
            raw = pg["revisions"][0]["slots"]["main"]["content"]
            text = strip_wiki(raw)
            articles.append({
                "title": pg["title"], "chars": len(text),
                "sha256": hashlib.sha256(
                    text.encode("utf-8")).hexdigest(),
                "text": text})
        cont = d.get("continue", {}).get("grncontinue")
        print(f"seated {len(articles)}")
        if not cont:
            break
    articles = articles[:TARGET]

    corpus_hash = hashlib.sha256(
        "".join(a["sha256"] for a in articles).encode()).hexdigest()
    out = {"census": census, "continuation_tokens": tokens,
           "articles": articles, "corpus_sha256": corpus_hash}
    path = os.path.join(HERE, "data", "zgh_corpus.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False)
    total = sum(a["chars"] for a in articles)
    print(f"articles={len(articles)} chars={total} "
          f"corpus_sha256={corpus_hash}")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
