#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
#
# VESTIGATOR_CHECKS.PY — Europe Source 8 (FINAL). MECHANISM: ten
# checks recomputed from the seated files entire (census, named
# seats, hashes, streams, battery legs, Pontifex, gate seats).
# The Vestigator proves, it does not praise. Failures print at
# their coordinates, marked never vanished.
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

import hashlib, json
from collections import Counter
from pathlib import Path

from danish_corpus import (AGRIPPA, CORPUS, ORDINAL, clean, fold,
                           load_manifest, load_units, words_of)

HERE = Path(__file__).resolve().parent
RESULTS, LINES = [], []


def check(name, ok, detail):
    RESULTS.append(ok)
    line = f"{name} {'PASS' if ok else 'FAIL'} {detail}"
    LINES.append(line)
    print(line)


def main():
    man = load_manifest()
    units = load_units()
    # C1 census Andersen subset
    a_words = sum(len(w) for label, segs in units
                  if label.startswith("Andersen")
                  for _, w in segs)
    check("C1 census Andersen", a_words == 54900,
          f"17 tales, {a_words} words, remainder 139 queued")
    k_words = sum(len(w) for label, segs in units
                  if label.startswith("Kierkegaard")
                  for _, w in segs)
    check("C2 census Kierkegaard", k_words == 288163,
          f"13 seats both Deele entire, {k_words} words")
    # C3 orthography seats
    letters = Counter()
    for key in ("andersen", "kierkegaard"):
        for r in man[key]:
            if r["status"] == "SEATED":
                text = clean((CORPUS / r["file"]).read_text(
                    encoding="utf-8"))
                for w in words_of(text):
                    letters.update(fold(w))
    check("C3 orthography", letters.get("Å", 0) == 0
          and letters.get("W", 0) == 64,
          f"å glyph {letters.get('Å',0)}, w {letters.get('W',0)}, "
          f"æ {letters.get('Æ',0)}, ø {letters.get('Ø',0)}")
    # C4 named seats
    folded = Counter()
    for r in man["kierkegaard"]:
        if r["status"] == "SEATED":
            text = clean((CORPUS / r["file"]).read_text(
                encoding="utf-8"))
            folded.update(fold(w) for w in words_of(text))
    check("C4 named seats", folded["ELLER"] == 999
          and folded["ENTEN"] == 149 and folded["ANGEST"] == 0,
          f"ELLER {folded['ELLER']}, ENTEN {folded['ENTEN']}, "
          f"ANGEST {folded['ANGEST']} in Enten-Eller")
    # C5 hashes entire
    ok = True
    for key in ("andersen", "kierkegaard"):
        for r in man[key]:
            if r["status"] == "SEATED":
                raw = (CORPUS / r["file"]).read_bytes()
                ok &= hashlib.sha256(raw).hexdigest() == r["sha256"]
    check("C5 hashes", ok, "30 seated files SHA-256 entire")
    # C6 battery legs
    legs = {}
    for n in ("latin_filter", "arm1_order", "arm2_value",
              "ordinal_value"):
        d = json.load(open(HERE / f"abc_results_{n}.json"))
        legs[n] = d
    check("C6 battery UNBUILT x4",
          all(not d["built_units"] and not d["notfreq_units"]
              for d in legs.values()),
          "built 0, not-frequency 0 in all four readings")
    check("C7 arms part by w-chair",
          sum(u["notes"] for u in legs["arm1_order"]["units"])
          - sum(u["notes"] for u in legs["arm2_value"]["units"])
          == 64,
          "ORDER-VALUE notes differ by exactly 64 w-letters")
    check("C8 ordinal identity",
          legs["arm1_order"]["units"][0]["notes"]
          == legs["ordinal_value"]["units"][0]["notes"]
          and len(list((HERE / "data/streams").glob("*.txt")))
          == 120,
          "ordinal == ORDER measured; 120 streams seated")
    # C9 Pontifex finds
    def ordw(w):
        return sum(ORDINAL[c] for c in fold(w))
    check("C9 Pontifex", ordw("ÆLLING") == ordw("HAVFRUE") == 81
          and ordw("ANGEST") == ordw("HJERTE") == 66
          and "W" not in AGRIPPA,
          "ÆLLING=HAVFRUE=81, ANGEST=HJERTE=66, W unseated")
    # C10 gate seats printed
    corpus = (HERE / "CORPUS-SEAT.md").read_text(encoding="utf-8")
    check("C10 gates with proof",
          "NOT-SEATED as corpus with gate proof" in corpus
          and "QUEUED" in corpus and "139" in corpus,
          "SKS gate proof, doors QUEUED, remainder counted")
    emit = f"VESTIGATOR {sum(RESULTS)}/10 PASS"
    LINES.append(emit)
    print(emit)
    (HERE / "vestigator_checks_output.txt").write_text(
        "\n".join(LINES) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
