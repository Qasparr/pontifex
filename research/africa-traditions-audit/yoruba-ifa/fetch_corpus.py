#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
#
# FETCH_CORPUS.PY — Africa Source 4, Yoruba: the Ifa corpus.
# MECHANISM: seats the lawful native tongue-witness corpus —
# Yoruba Wikipedia articles (CC BY-SA; edition identity and
# licence stated by the road itself) fetched as plain-text
# extracts through the MediaWiki API, one article one unit,
# hashed SHA-256 entire into data/corpus/manifest.json.
# DOCTRINE: the ese Ifa corpus itself is NOT seated here and
# never called seated — Bascom (1969) / Abimbola (1975-77) are
# modern apparatus, exhibits only (charter SIII; YI-32 gate).
# This witness answers the notation question for Yoruba; the
# verse seat stays open under its own gate. Failures print at
# their coordinates; nothing is filled from English.
#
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
import re
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "data" / "corpus"
API = "https://yo.wikipedia.org/w/api.php"
UA = "PontifexAudit/1.0 (Africa Traditions Audit, research)"

# DOCTRINE: the witness seats, spanning the Ifa / orisa /
# Yoruba-language / place coordinates of the source. A title
# that fails on the road prints FAILED with its coordinate;
# the roster is frozen here so a failure cannot be quietly
# swapped for a longer article after the fact.
TITLES = [
    "Ifá", "Ọ̀rúnmìlà", "Yorùbá", "Èdè Yorùbá", "Ilé-Ifẹ̀",
    "Ògún", "Ṣàngó", "Ọ̀ṣun", "Èṣù", "Ọbàtálá", "Yemoja",
    "Babaláwo", "Àṣẹ", "Òrìṣà", "Ìbàdàn", "Èkó", "Ọ̀yọ́",
    "Abẹ́òkúta", "Òṣogbo", "Olódùmarè",
]
MIN_CHARS = 1200  # a unit must carry a battery; stubs print FAILED


def slug(title):
    """MECHANISM: ASCII file slug from the title's folded base,
    hash-suffixed so subdot neighbours cannot collide."""
    import unicodedata
    base = "".join(c for c in unicodedata.normalize("NFD", title)
                   if unicodedata.category(c) != "Mn")
    base = re.sub(r"[^A-Za-z0-9]+", "-", base).strip("-").lower()
    return base + "-" + hashlib.sha256(
        title.encode("utf-8")).hexdigest()[:6]


def fetch(title):
    """MECHANISM: one MediaWiki extract query; returns
    (status, text-or-coordinate). The road's own answer is
    the evidence; no retry dressing, no substitution."""
    q = urllib.parse.urlencode({
        "action": "query", "prop": "extracts",
        "explaintext": "1", "titles": title, "format": "json"})
    req = urllib.request.Request(API + "?" + q,
                                 headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.loads(r.read().decode("utf-8"))
    except Exception as e:  # coordinate, not verdict
        return "FAILED", f"road error: {type(e).__name__}: {e}"
    pages = data.get("query", {}).get("pages", {})
    for page in pages.values():
        if "missing" in page:
            return "FAILED", "missingtitle on yo.wikipedia"
        text = page.get("extract", "").strip()
        if len(text) < MIN_CHARS:
            return "FAILED", (f"stub seat: {len(text)} chars "
                              f"< {MIN_CHARS} floor")
        return "SEATED", text
    return "FAILED", "empty API answer"


def main():
    CORPUS.mkdir(parents=True, exist_ok=True)
    rows = []
    for title in TITLES:
        status, payload = fetch(title)
        row = {"title": title, "status": status,
               "road": "yo.wikipedia.org MediaWiki API extract",
               "licence": "CC BY-SA (Wikipedia)"}
        if status == "SEATED":
            fname = slug(title) + ".txt"
            raw = (payload + "\n").encode("utf-8")
            (CORPUS / fname).write_bytes(raw)
            row.update({"file": fname, "bytes": len(raw),
                        "sha256": hashlib.sha256(raw).hexdigest()})
            print(f"SEATED {title}: {len(raw)} bytes {fname}")
        else:
            row["coordinate"] = payload
            print(f"FAILED {title}: {payload}")
        rows.append(row)
    manifest = {"source": "Africa Source 4 — Yoruba Ifa "
                          "tongue-witness (NOT ese)",
                "witness": rows}
    (CORPUS / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=1),
        encoding="utf-8")
    seated = sum(1 for r in rows if r["status"] == "SEATED")
    print(f"manifest: {seated} seated / {len(rows)} rostered")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
