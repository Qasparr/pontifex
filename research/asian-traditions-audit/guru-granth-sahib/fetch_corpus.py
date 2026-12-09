#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# FETCH_CORPUS.PY — Strand B (Gurmukhi Bench V-09), Source 6 of
# the Asian Traditions Audit Program: seat the Guru Granth Sahib
# entire in Unicode Gurmukhi.
#
# ROAD OF RECORD: the BaniDB public API (api.banidb.com, v2),
# source "G" (Sri Guru Granth Sahib Ji), one call per ang,
# 1..1430 — the standard printed edition's fixed pagination.
# BaniDB's verse text is the Shabad OS / BaniDB database text
# (the community database of record for the standard edition).
# Each ang's verses are stored, in order, as one plain UTF-8
# text file per ang under data/corpus/ (verse unicode field
# only; translations and ASCII Gurmukhi are NOT seated).
#
# NOTE ON ROADS NOT TAKEN, printed: a git clone of the
# opengranth/open-granth repository was fetched to /tmp during
# scouting and was NOT used as the seat — this desk's seat is
# the API road above, fetched by this script alone, so the
# seated corpus derives from one road, printed.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-08 e.v. — the program's date face for 2026-12-08,
# carried from the assignment of record.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================

import json
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "data" / "corpus"
OUT.mkdir(parents=True, exist_ok=True)
API = "https://api.banidb.com/v2/angs/{}/G"


def fetch_ang(ang):
    """One ang -> its verse lines (unicode Gurmukhi), in order.
    MECHANISM: three attempts with a short pause; the verse
    'unicode' field is the seated text; every other field of
    the API record is dropped at the gate, printed above."""
    for attempt in range(3):
        try:
            req = urllib.request.Request(
                API.format(ang),
                headers={"User-Agent": "pontifex-audit/1.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                d = json.loads(r.read().decode("utf-8"))
            return [v["verse"]["unicode"] for v in d["page"]]
        except Exception:
            if attempt == 2:
                raise
            time.sleep(2 * (attempt + 1))


def main():
    # MECHANISM: angs already seated are skipped (the seat is
    # resumable); the remainder are fetched with a modest
    # 5-way concurrency — close to what a reader's own paging
    # through the API looks like, not a scrape flood.
    from concurrent.futures import ThreadPoolExecutor
    todo = [a for a in range(1, 1431)
            if not (OUT / f"ang-{a:04d}.txt").exists()
            or (OUT / f"ang-{a:04d}.txt").stat().st_size == 0]
    def grab(ang):
        lines = fetch_ang(ang)
        (OUT / f"ang-{ang:04d}.txt").write_text(
            "\n".join(lines) + "\n", encoding="utf-8")
        return ang
    done = 0
    with ThreadPoolExecutor(max_workers=5) as ex:
        for ang in ex.map(grab, todo):
            done += 1
            if done % 100 == 0:
                print(f"fetched {done}/{len(todo)}", flush=True)
    total_lines = total_words = total_bytes = 0
    for ang in range(1, 1431):
        f = OUT / f"ang-{ang:04d}.txt"
        data = f.read_bytes()
        total_bytes += len(data)
        lines = data.decode("utf-8").splitlines()
        total_lines += len(lines)
        total_words += sum(len(l.split()) for l in lines)
    print(f"DONE: 1430 angs, {total_lines} lines, "
          f"{total_words} words, {total_bytes} bytes")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
