#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# FETCH_CORPUS.PY — South America Source 2, AYMARA. MECHANISM:
# Seat 1 Bertonio Vocabulario 1612 PD djvu text from Internet
# Archive (vocabulariodela00bertgoog); Seat 2 Bertonio Arte 1612
# (artedelalenguaay00bert); Seat 3 ay.wikipedia witness (CC BY-SA)
# by named titles via API extracts. DOCTRINE: PD/open only;
# failures printed, never invented; Spanish dress in Bertonio is
# counted apart, never cleaned into the tongue.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import json, re, urllib.parse, urllib.request
from pathlib import Path
HERE = Path(__file__).resolve().parent
CORPUS = HERE / "data" / "corpus"

def get(url):
    # MECHANISM: single UA-identified GET; timeout bounds the gate.
    req = urllib.request.Request(url, headers={"User-Agent": "PontifexAudit/1.0"})
    return urllib.request.urlopen(req, timeout=90).read().decode(errors="ignore")

if __name__ == "__main__":
    CORPUS.mkdir(parents=True, exist_ok=True)
    seats = {
        "bertonio-1612-vocabulario.txt":
            "https://archive.org/download/vocabulariodela00bertgoog/"
            "vocabulariodela00bertgoog_djvu.txt",
        "bertonio-1612-arte.txt":
            "https://archive.org/download/artedelalenguaay00bert/"
            "artedelalenguaay00bert_djvu.txt",
    }
    for fn, url in seats.items():
        try:
            t = get(url); (CORPUS / fn).write_text(t)
            print(fn, len(t))
        except Exception as e:  # gate printed, not hidden
            print(fn, "FETCH-FAIL", repr(e))
    titles = ["Aymar aru", "Aymara", "Bolivia", "Wiphala", "Tiwanaku",
              "Chuqiyapu", "Piruw", "Qullasuyu", "Inka", "Titicaca",
              "Aymara aru", "Qhichwa aru", "Jach'a suyu", "Marka",
              "Suyu", "Aruna", "Yatiqaña", "Qillqaña", "Lima", "Chuqiyapu jach'a suyu", "Aru", "Pacha Kuti Uru", "Inlish aru", "Ispañäru"]
    out = CORPUS / "ay-witness"; out.mkdir(exist_ok=True); man = []
    for title in titles:
        q = urllib.parse.urlencode({"action": "query", "prop": "extracts",
            "explaintext": 1, "format": "json", "titles": title, "redirects": 1})
        try:
            d = json.loads(get("https://ay.wikipedia.org/w/api.php?" + q))
            page = list(d["query"]["pages"].values())[0]
            txt = page.get("extract", ""); real = page.get("title", title)
        except Exception as e:
            print(title, "FETCH-FAIL", repr(e)); continue
        print(title, "->", real, len(txt))
        if len(txt) >= 300 and not any(m["title"]==real for m in man):
            fn = re.sub(r"[^A-Za-z0-9]+", "-", real).strip("-") + ".txt"
            (out / fn).write_text(txt)
            man.append({"title": real, "file": fn, "chars": len(txt)})
    (out / "manifest.json").write_text(json.dumps(man, indent=2, ensure_ascii=False))
    print("witness units", len(man), man)
# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
