#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
#
# FETCH_CORPUS.PY — Europe Source 8 (FINAL), Andersen and
# Kierkegaard. MECHANISM: Wikisource DA API (parse prop=text,
# rendered proofread transclusion expanded server-side) for the
# Andersen subset and Enten-Eller both Deele entire; HTML stripped
# to text with the strip printed; every file hashed SHA-256.
# DOCTRINE: edition/scope law frozen in CLAIMS-FROZEN — PD texts
# only; subset never called the 156 entire; witness dress printed
# as what it is; adl.dk / sks.dk / kb.dk roads probed and their
# failures printed at coordinates, never silently substituted.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 41' Sagittarius, Luna in 23° 47' Aquarius,
# dies Lunae, Moon 10 / Day 18, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================

import hashlib, html, json, re, urllib.parse, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "data" / "corpus"
CORPUS.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "PontifexAudit/1.0 (research; Europe Source 8)"}

# DOCTRINE: the Andersen subset — 18 named seats spanning the
# first booklet (1835) to the late tales; remainder of the 156
# queues entire as a number (CLAIMS-FROZEN scope law).
ANDERSEN = [
    "Fyrtøiet", "Lille Claus og store Claus",
    "Prindsessen paa Ærten", "Den lille Idas blomster",
    "Tommelise", "Den uartige Dreng", "Den lille Havfrue",
    "Keiserens nye Klæder", "Den standhaftige Tinsoldat",
    "De vilde Svaner", "Nattergalen", "Den grimme Ælling",
    "Sneedronningen", "Den lille Pige med Svovlstikkerne",
    "De røde Skoe", "Grantræet", "Klods-Hans", "Flaskehalsen",
]
# DOCTRINE: Enten-Eller entire — title seats + Deel I subpages
# 1-8 + Deel II subpages 1-3 (proofread djvu transclusions,
# Reitzel 1878 witness dress as the index pages print).
KIERKEGAARD = (["Enten — Eller. Første Deel"] +
               [f"Enten — Eller. Første Deel/{i}" for i in range(1, 9)] +
               ["Enten — Eller. Anden Deel"] +
               [f"Enten — Eller. Anden Deel/{i}" for i in range(1, 4)])


def api(params):
    """MECHANISM: one Wikisource DA API call, UA seated (403
    without it — the road's own gate, printed in CORPUS-SEAT)."""
    url = "https://da.wikisource.org/w/api.php?" + \
        urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.load(r)


def strip_html(h):
    """MECHANISM: rendered HTML -> text. Style/script dropped,
    block tags to newlines, entities unescaped, edit-section
    furniture removed. The strip is printed so the census can
    be re-derived; RAW == RECONSTRUCTED downstream."""
    h = re.sub(r"<(style|script)[^>]*>.*?</\1>", " ", h, flags=re.S)
    h = re.sub(r'<span class="mw-editsection".*?</span>', " ", h,
               flags=re.S)
    h = re.sub(r"</(p|div|h[1-6]|li|tr)>", "\n", h)
    h = re.sub(r"<br[^>]*>", "\n", h)
    t = html.unescape(re.sub(r"<[^>]+>", " ", h))
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n\s*\n+", "\n\n", t)
    return t.strip() + "\n"


def slug(title):
    s = title.lower()
    for a, b in [("æ", "ae"), ("ø", "oe"), ("å", "aa")]:
        s = s.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def fetch(title, prefix):
    """MECHANISM: parse one page to text, seat it, hash it.
    Failure returns its coordinate, never a substitute."""
    try:
        d = api({"action": "parse", "page": title, "prop": "text",
                 "format": "json", "formatversion": 2})
        if "parse" not in d:
            return {"title": title, "status": "FAILED",
                    "coordinate": str(d)[:200]}
        text = strip_html(d["parse"]["text"])
        name = f"{prefix}-{slug(title)}.txt"
        p = CORPUS / name
        p.write_text(text, encoding="utf-8")
        raw = p.read_bytes()
        return {"title": title, "status": "SEATED", "file": name,
                "bytes": len(raw),
                "sha256": hashlib.sha256(raw).hexdigest(),
                "words": len(text.split())}
    except Exception as e:  # failure prints at its coordinate
        return {"title": title, "status": "FAILED",
                "coordinate": f"{type(e).__name__}: {e}"}


def probe(url):
    """MECHANISM: road probe for adl.dk / sks.dk / kb.dk —
    status and size only; a 000 is a coordinate, not a verdict
    on the road's existence."""
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=25) as r:
            body = r.read(2000)
            return {"url": url, "status": r.status,
                    "head": body[:200].decode("utf-8", "replace")}
    except Exception as e:
        return {"url": url, "status": "FAILED",
                "coordinate": f"{type(e).__name__}: {e}"}


def main():
    manifest = {"andersen": [], "kierkegaard": [], "roads": []}
    for t in ANDERSEN:
        r = fetch(t, "andersen")
        print(r)
        manifest["andersen"].append(r)
    for t in KIERKEGAARD:
        r = fetch(t, "kierkegaard")
        print(r)
        manifest["kierkegaard"].append(r)
    for u in ["https://adl.dk", "https://sks.dk",
              "https://www.kb.dk"]:
        r = probe(u)
        print(r)
        manifest["roads"].append(r)
    (CORPUS / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=1),
        encoding="utf-8")
    print("manifest seated")


if __name__ == "__main__":
    main()
