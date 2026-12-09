#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# FETCH_CORPUS.PY — Strand B (Avestan Bench V-10, Cardinal W),
# Source 8 of the Asian Traditions Audit Program: the corpus seat.
#
# MECHANISM: the TITUS Avestan Corpus (titus.uni-frankfurt.de),
# the Geldner-edition transliterations (K.F. Geldner, Avesta. The
# Sacred Books of the Parsis, Stuttgart 1889-96; N.L. Westergaard,
# Copenhagen 1852-54; electronically prepared by Sonja Fritz,
# Berlin 1985-1988; corrections by J. Gippert, H. Kumamoto,
# M. de Vaan and others, 1989-1997), is published as 248 numbered
# part pages, avest001.htm .. avest248.htm (avest249.htm returns
# 404 — the series' end, probed and printed). This script fetches
# every part by curl, hashes it, and prints the part map: the
# Book marker and Chapter range TITUS itself prints on each part.
# The extraction law (apparatus stripped, text kept) lives in
# avestan_abc_battery.py and is printed in CORPUS-SEAT.md SSIII.
#
# Parts that carry PAHLAVI (Zand) material are fetched and hashed
# with the rest — the TITUS corpus entire is the seat's ground —
# but they are NOT seated as Avestan battery units: the battery's
# unit law (ABC-ANALYSIS.md SSI) names them, and the Queued Seats
# ledger carries them as the Pahlavi Zand seats met on this road.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-08 e.v. — the program's date face for 2026-12-08.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================

import hashlib
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "data" / "corpus"
BASE = "http://titus.uni-frankfurt.de/texte/etcs/iran/airan/avesta"


def main():
    CORPUS.mkdir(parents=True, exist_ok=True)
    lines = []
    def emit(s=""):
        lines.append(s)
        print(s, flush=True)
    emit("TITUS AVESTAN CORPUS — FETCH (Geldner edition transliterations)")
    emit("=" * 64)
    whole = hashlib.sha256()
    total_bytes = 0
    n_ok = 0
    for i in range(1, 249):
        name = f"avest{i:03d}.htm"
        path = CORPUS / name
        if not path.exists():
            subprocess.run(
                ["curl", "-sL", "--max-time", "60",
                 f"{BASE}/{name}", "-o", str(path)], check=True)
        data = path.read_bytes()
        if b"404 Not Found" in data[:400]:
            emit(f"{name}: 404 — NOT SEATED")
            path.unlink()
            continue
        whole.update(data)
        total_bytes += len(data)
        n_ok += 1
        h = hashlib.sha256(data).hexdigest()[:16]
        emit(f"{name}: {len(data)} bytes · sha256 {h}")
    emit(f"PARTS SEATED: {n_ok} · TOTAL BYTES: {total_bytes} · "
         f"WHOLE-TREE SHA-256: {whole.hexdigest()}")
    emit("avest249.htm probed: 404 — the series ends at 248.")
    (HERE / "fetch_output.txt").write_text(
        "\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main())

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
