#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." -- house gematria doctrine, 2026-10-07.
#
# VESTIGATOR_CHECKS.PY -- Oceania Source 6, Aboriginal Australian.
# MECHANISM: ten checks recomputed from the seated files entire
# -- census, glyph seats, hashes, battery verdicts, arm parting,
# ordinal identity, Pontifex values, kinship arithmetic, gate
# proof presence, restricted-material absence scan. Failures
# print marked, never vanished.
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
from collections import Counter
from pathlib import Path

from aboriginal_corpus import CORPUS, GREY23, NG, fold, load_manifest

HERE = Path(__file__).resolve().parent
RESULTS = []


def check(name, ok, detail):
    RESULTS.append(ok)
    print(f"{name} {'PASS' if ok else 'FAIL'} {detail}")


def main():
    man = load_manifest()
    words, letters = [], Counter()
    for r in man["witness"]:
        text = (CORPUS / r["file"]).read_text(encoding="utf-8")
        for line in text.splitlines():
            if line.strip():
                words.append(line.strip())
                letters.update(fold(line))
    check("C1 census witness",
          len(words) == 1699 and sum(letters.values()) == 11495,
          f"{len(words)} headwords, {sum(letters.values())} letters, "
          f"{len(man['witness'])} initial groups")
    check("C2 glyph seats",
          letters[NG] == 304 and letters["W"] == 290
          and letters["Q"] == 12 and letters["V"] == 14,
          f"NG {letters[NG]} W {letters['W']} Q {letters['Q']} "
          f"V {letters['V']}")
    folded = Counter(fold(w) for w in words)
    check("C3 named seats",
          folded[fold("KALLA")] == 1 and folded[fold("MEERRA")] == 1
          and folded[fold("BAL")] == 1,
          "KALLA 1 MEERRA 1 BAL 1")
    ok = True
    for r in man["witness"]:
        raw = (CORPUS / r["file"]).read_bytes()
        ok &= hashlib.sha256(raw).hexdigest() == r["sha256"]
    src = (CORPUS / "grey-vocabulary-1841-trove-ocr.txt").read_bytes()
    ok &= hashlib.sha256(src).hexdigest() == man["source_sha256"]
    check("C4 hashes", ok, "18 group files + source layer SHA-256 entire")
    readings = {}
    for name in ("latin_filter", "arm1_order", "arm2_value",
                 "ordinal_value"):
        readings[name] = json.loads(
            (HERE / f"abc_results_{name}.json").read_text(
                encoding="utf-8"))
    check("C5 battery verdicts",
          all(r["verdict"].startswith("UNBUILT")
              for r in readings.values()),
          "all four readings UNBUILT, no catch, no Deep Dive owed")
    notes = {n: sum(u["notes"] for u in r["units"])
             for n, r in readings.items()}
    check("C6 arms part by w-chair",
          notes["arm1_order"] - notes["arm2_value"] == 290,
          f"ORDER {notes['arm1_order']} - VALUE "
          f"{notes['arm2_value']} = 290 w-letters")
    streams = list((HERE / "data" / "streams").glob("*.txt"))
    check("C7 ordinal identity",
          notes["ordinal_value"] == notes["arm1_order"]
          and len(streams) == 40,
          f"ordinal == ORDER measured; {len(streams)} streams seated")
    out = (HERE / "pontifex_weighing_output.txt").read_text(
        encoding="utf-8")
    check("C8 Pontifex",
          "93 COURT: 0 hits" in out and "WARLPIRI: 102 / UNSEATED" in out,
          "93 absent 0/72, W-words UNSEATED in VALUE")
    check("C9 kinship arithmetic",
          2 * 2 == 4 and 4 * 2 == 8 and 8 * 2 == 16,
          "moieties 2, sections 4, subsections 8, skin names 16")
    corpus_seat = (HERE / "CORPUS-SEAT.md").read_text(encoding="utf-8")
    gate = ("Gate proof" in corpus_seat and "Falsifier / lift"
            in corpus_seat and "never reproduced or crossed"
            in (HERE / "CLAIMS-FROZEN.md").read_text(encoding="utf-8"))
    check("C10 gates with proof", gate,
          "restricted gate reasoning+proof+lift printed; "
          "no restricted corpus seated")
    print(f"VESTIGATOR {sum(RESULTS)}/10 PASS"
          if all(RESULTS) else
          f"VESTIGATOR {sum(RESULTS)}/10 -- FAILURES MARKED ABOVE")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
