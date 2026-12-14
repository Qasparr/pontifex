#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# FETCH_CORPUS.PY — South America Source 1 (Quechua & khipu).
# MECHANISM: three lawful seats only. (1) Santo Tomas Lexicon 1560
# and (2) Gonzalez Holguin Gramatica 1607 and (3) Garcilaso/Markham
# Royal Commentaries 1869, all public domain, full text from the
# Internet Archive djvu.txt stream. (4) qu.wikipedia witness,
# CC BY-SA, via the MediaWiki extracts API, hashed in CORPUS-SEAT.
# DOCTRINE: PD/open only; restricted material is never fetched;
# a seat that fails to arrive prints as a failure, never invented.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import html
import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "data" / "corpus"


def get(url):
    """MECHANISM: one polite GET; identity declared, timeout bounded."""
    req = urllib.request.Request(
        url, headers={"User-Agent": "PontifexAudit/1.0"})
    return urllib.request.urlopen(req, timeout=90).read().decode(
        errors="ignore")


# PD Archive seats: identifier -> local filename. Reasoning for each
# seat is printed in CORPUS-SEAT.md section I, beside its counts.
ARCHIVE_SEATS = {
    "lexiconovocabula00domi": "santo-tomas-1560-lexicon.txt",
    "gramaticayartenu00gonz": "holguin-1607-gramatica.txt",
    "firstpartroyalc00markgoog": "garcilaso-markham-1869.txt",
}

# qu.wikipedia witness roster: longest reachable articles probed
# 2026-12-14; short/stub seats excluded and the exclusion printed.
WITNESS_TITLES = [
    "Piruw", "Wayna Qhapaq", "Qhichwa simi", "Aymara simi",
    "Pulipya", "Ikuathur", "Sara", "Wawa", "Kuka", "Arjintina",
    "Chilli llacta", "Apya Yala (Mulanpi)", "Qusqu", "Chuqiyapu",
    "Yachay wasi", "Tawantinsuyu", "Areqipa", "Inka ñan",
    "Machu Pikchu", "Mayu", "Yaku",
]


def main():
    CORPUS.mkdir(parents=True, exist_ok=True)
    for ident, fn in ARCHIVE_SEATS.items():
        url = (f"https://archive.org/stream/{ident}/"
               f"{ident}_djvu.txt")
        try:
            t = get(url)
            # MECHANISM: Archive wraps full text in <pre>; strip the
            # wrapper, keep the OCR body byte-honest, never cleaned.
            m = re.search(r"<pre[^>]*>(.*?)</pre>", t, re.S)
            body = (html.unescape(re.sub(r"<[^>]+>", "", m.group(1)))
                    if m else t)
            (CORPUS / fn).write_text(body)
            print(ident, "chars", len(body))
        except Exception as e:  # failure prints, never vanishes
            print(ident, "FAILED", repr(e))
    out = CORPUS / "qu-witness"
    out.mkdir(exist_ok=True)
    manifest = []
    for title in WITNESS_TITLES:
        q = urllib.parse.urlencode({
            "action": "query", "prop": "extracts", "explaintext": 1,
            "format": "json", "titles": title, "redirects": 1})
        try:
            d = json.loads(get("https://qu.wikipedia.org/w/api.php?"
                               + q))
            page = list(d["query"]["pages"].values())[0]
            txt = page.get("extract", "")
            fn = re.sub(r"[^A-Za-z0-9]+", "-",
                        page.get("title", title)).strip("-") + ".txt"
            (out / fn).write_text(txt)
            manifest.append({"title": page.get("title", title),
                             "file": fn, "chars": len(txt)})
            print("witness", page.get("title", title), len(txt))
        except Exception as e:
            print("witness", title, "FAILED", repr(e))
            manifest.append({"title": title, "file": None,
                             "chars": 0, "error": repr(e)})
    (out / "manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False))
    print("manifest units", len(manifest))


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
