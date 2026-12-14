#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." -- house gematria doctrine, 2026-10-07.
#
# FETCH_CORPUS.PY -- Oceania Source 6, Aboriginal Australian.
# MECHANISM: seats the lawful PD tongue-witness: George Grey,
# Vocabulary of the Dialects of South-Western Australia (Perth
# 1839; London 1840/41), Trove OCR text layer, headwords only
# extracted by a frozen regex, grouped by initial letter as
# units, hashed SHA-256 entire. English glosses are NOT seated
# as stream; only the Nyungar headword forms Grey printed.
# DOCTRINE / GATE: restricted or sacred Indigenous material is
# NEVER reproduced or crossed in this strike. Spencer & Gillen,
# Howitt, Mathews and Berndt ride as apparatus/bibliography
# only; no ceremony, song, or restricted narrative is seated,
# quoted, or streamed. Grey's colonial orthography is printed
# as Grey's seat, never called a native orthography. Failures
# and OCR residue print at their coordinates.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# =====================================================================

import hashlib
import json
import re
import urllib.request
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "data" / "corpus"
ROAD = ("https://trove-books.s3.ap-southeast-2.amazonaws.com/"
        "a-vocabulary-of-the-dialects-of-south-western-aust-"
        "nla.obj-1167122556.txt")
UA = "PontifexAudit/1.0 (Oceania Traditions Audit, research)"

# DOCTRINE: frozen extraction. A headword is a capitalised form
# at line start, hyphen/space joints allowed, optional district
# mark in parentheses, then an em/en dash before the gloss.
# Plain-hyphen dashes are excluded: OCR hyphenation would seat
# gloss fragments as lexemes. The vocabulary body runs from the
# "VOCABULARY." heading to the last Y entry before the affinity
# TABLES; both coordinates are found by search, not assumed.
HEADWORD = re.compile(
    r"^([A-Z][A-Za-z]{1,}(?:[- ][A-Za-z]{1,})*)"
    r"\s*(?:\([^)]{0,12}\)\s*)?[—–]\s*\S")


def main():
    CORPUS.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(ROAD, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        raw = r.read()
    (CORPUS / "grey-vocabulary-1841-trove-ocr.txt").write_bytes(raw)
    text = raw.decode("utf-8", errors="replace")
    lines = text.splitlines()
    start = next(i for i, l in enumerate(lines)
                 if l.strip() == "VOCABULARY." and i > 100)
    end = next(i for i, l in enumerate(lines)
               if i > start and l.strip() == "TABLES")
    heads = []
    for line in lines[start:end]:
        m = HEADWORD.match(line.strip())
        if m:
            heads.append(m.group(1))
    by_initial = {}
    for h in heads:
        by_initial.setdefault(h[0].upper(), []).append(h)
    rows = []
    for initial in sorted(by_initial):
        words = by_initial[initial]
        fname = f"grey-headwords-{initial.lower()}.txt"
        payload = ("\n".join(words) + "\n").encode("utf-8")
        (CORPUS / fname).write_bytes(payload)
        rows.append({
            "title": f"Grey headwords {initial}",
            "initial": initial, "status": "SEATED",
            "headwords": len(words), "file": fname,
            "bytes": len(payload),
            "sha256": hashlib.sha256(payload).hexdigest(),
            "road": "Trove OCR text layer (NLA object), "
                    "headword extraction, frozen regex",
            "licence": "Public domain (1841); OCR layer via Trove",
        })
        print(f"SEATED {initial}: {len(words)} headwords {fname}")
    manifest = {
        "source": "Oceania Source 6 -- Aboriginal Australian "
                  "tongue-witness (Grey 1841 headwords; NOT a "
                  "sacred corpus, NOT restricted material)",
        "road": ROAD,
        "source_bytes": len(raw),
        "source_sha256": hashlib.sha256(raw).hexdigest(),
        "vocabulary_body_lines": [start, end],
        "headwords_total": len(heads),
        "initial_counts": dict(sorted(Counter(
            h[0].upper() for h in heads).items())),
        "witness": rows,
    }
    (CORPUS / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=1),
        encoding="utf-8")
    print(f"manifest: {len(heads)} headwords, "
          f"{len(rows)} initial-letter units, "
          f"source {len(raw)} bytes")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
