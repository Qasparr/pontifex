#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# FETCH_CORPUS.PY — South America Source 3, Guarani & Tupi.
# MECHANISM: gn.wikipedia witness (CC BY-SA) via API extracts;
# Anchieta Platzmann 1874 reprint of 1595 and Montoya Platzmann
# 1876 reprint of 1639/1640 (both PD) via Internet Archive djvu
# text. DOCTRINE: only PD/open seats are seated whole; Ayvu
# Rapyta (1959, in copyright, sacred Mbya register) is apparatus
# only, never fetched whole — gate proof in CORPUS-SEAT.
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

# Witness roster: thematic seats first (language, land, creator,
# manioc, sun, jaguar, terere, Tupã, Aña, Cadogan, Tupi, Guaira),
# sizes verified at fetch; failures printed, never vanished.
TITLES = ["Avañe'ẽ", "Guarani", "Paraguái", "Paraguay", "Ñamandu",
          "Mandi'o", "Kuarahy", "Ñe'ẽ", "Jagua", "Terere", "Tupã",
          "Aña", "León Cadogan", "Tupi ñeꞌẽaty",
          "Tetãvore Guaira", "Uruguái"]
# PD seats: (archive identifier, local filename, seat note)
PD = [("artedegrammatic00platgoog", "anchieta-1595-platzmann1874.txt"),
      ("artebocabulario00platgoog", "montoya-1639-40-platzmann1876-t1.txt")]


def get(url):
    """One honest GET with a named agent; no silent retries."""
    req = urllib.request.Request(url, headers={"User-Agent": "PontifexAudit/1.0"})
    return urllib.request.urlopen(req, timeout=90).read().decode(errors="ignore")


if __name__ == "__main__":
    CORPUS.mkdir(parents=True, exist_ok=True)
    for ident, fn in PD:
        txt = get(f"https://archive.org/download/{ident}/{ident}_djvu.txt")
        (CORPUS / fn).write_text(txt)
        print("PD", ident, len(txt), "chars ->", fn)
    out = CORPUS / "gn-witness"; out.mkdir(exist_ok=True); man = []
    for title in TITLES:
        q = urllib.parse.urlencode({"action": "query", "prop": "extracts",
                                    "explaintext": 1, "format": "json",
                                    "titles": title, "redirects": 1})
        d = json.loads(get("https://gn.wikipedia.org/w/api.php?" + q))
        page = list(d["query"]["pages"].values())[0]
        txt = page.get("extract", "")
        fn = re.sub(r"[^A-Za-z0-9]+", "-", page.get("title", title)).strip("-") + ".txt"
        (out / fn).write_text(txt)
        man.append({"title": page.get("title", title), "file": fn, "chars": len(txt)})
        print("gn", page.get("title", title), len(txt))
    (out / "manifest.json").write_text(json.dumps(man, indent=2, ensure_ascii=False))
    print("manifest", len(man), "units")

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
