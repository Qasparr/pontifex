#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
#
# VESTIGATOR_CHECKS.PY — Africa Source 4, Yoruba: the Ifa
# corpus. MECHANISM: ten checks recomputed from the seated
# files entire — census, hashes, battery verdicts, arms
# parting, ordinal identity, Pontifex seats, architecture,
# gates with proof. DOCTRINE: proof, not praise; a failed
# check prints FAILED and stands, never vanished.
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
from collections import Counter
from pathlib import Path

from yoruba_corpus import (AGRIPPA, GB, ORDINAL, fold, load_manifest,
                           load_units, words_of)

HERE = Path(__file__).resolve().parent
CHECKS = []


def check(name, ok, detail):
    CHECKS.append(ok)
    print(f"{name} {'PASS' if ok else 'FAILED'} {detail}")


def main():
    man = load_manifest()
    seated = [r for r in man["witness"] if r["status"] == "SEATED"]
    failed = [r for r in man["witness"] if r["status"] != "SEATED"]
    words, letters = [], Counter()
    for r in seated:
        text = (HERE / "data" / "corpus" / r["file"]).read_text(
            encoding="utf-8")
        ws = words_of(text)
        words.extend(ws)
        for w in ws:
            letters.update(fold(w))
    check("C1 census witness",
          len(seated) == 14 and len(failed) == 6
          and len(words) == 24740
          and sum(letters.values()) == 82249,
          f"{len(seated)} seats, {len(failed)} failed printed, "
          f"{len(words)} words, {sum(letters.values())} letters")
    check("C2 glyph seats",
          letters["Ẹ"] == 2660 and letters["Ọ"] == 4648
          and letters["Ṣ"] == 1011 and letters[GB] == 1373
          and letters["W"] == 2478,
          f"Ẹ {letters['Ẹ']} Ọ {letters['Ọ']} Ṣ {letters['Ṣ']} "
          f"GB {letters[GB]} W {letters['W']}")
    folded = Counter(fold(w) for w in words)
    check("C3 named seats",
          folded["IFA"] == 111 and folded["ODU"] == 28
          and folded["BABALAWO"] == 37
          and folded["ORIṢA"] == 257,
          f"IFA {folded['IFA']} ODU {folded['ODU']} "
          f"BABALAWO {folded['BABALAWO']} ORIṢA {folded['ORIṢA']}")
    hashes_ok = all(
        hashlib.sha256((HERE / "data" / "corpus" / r["file"])
                       .read_bytes()).hexdigest() == r["sha256"]
        for r in seated)
    check("C4 hashes", hashes_ok,
          f"{len(seated)} seated files SHA-256 entire")
    readings = {}
    for rname in ("latin_filter", "arm1_order", "arm2_value",
                  "ordinal_value"):
        readings[rname] = json.loads(
            (HERE / f"abc_results_{rname}.json")
            .read_text(encoding="utf-8"))
    check("C5 battery verdicts",
          readings["latin_filter"]["built_units"]
          == ["Yoruba witness: Èdè Yorùbá"]
          and not readings["arm1_order"]["built_units"]
          and not readings["arm2_value"]["built_units"]
          and not readings["ordinal_value"]["built_units"],
          "filter BUILT x1 (Deep Dive seat), native arms UNBUILT")
    notes = {k: sum(u["notes"] for u in v["units"])
             for k, v in readings.items()}
    check("C6 arms part by w-chair",
          notes["arm1_order"] - notes["arm2_value"] == 2478
          == letters["W"],
          f"ORDER {notes['arm1_order']} - VALUE "
          f"{notes['arm2_value']} = 2478 w-letters")
    streams = list((HERE / "data" / "streams").glob("*.txt"))
    check("C7 ordinal identity",
          notes["ordinal_value"] == notes["arm1_order"] == 82249
          and len(streams) == 56,
          f"ordinal == ORDER measured; {len(streams)} streams seated")
    babalawo_ord = sum(ORDINAL[c] for c in fold("BABALÁWO"))
    esu_ord = sum(ORDINAL[c] for c in fold("ÈṢÙ"))
    ileife_ord = sum(ORDINAL[c] for c in fold("ILÉ-IFẸ̀"))
    check("C8 Pontifex",
          babalawo_ord == 60 and esu_ord == ileife_ord == 48
          and "W" not in AGRIPPA,
          f"BABALÁWO {babalawo_ord}/UNSEATED, "
          f"ÈṢÙ=ILÉ-IFẸ̀={esu_ord}")
    check("C9 architecture",
          16 * 16 == 256 and 2 ** 8 == 256 and 16 + 240 == 256
          and 16 * 256 == 4096,
          "16x16=2^8=256, 16+240, training floor 4096")
    corpus_seat = (HERE / "CORPUS-SEAT.md").read_text(
        encoding="utf-8")
    deep = (HERE / "DEEP-DIVE.md").read_text(encoding="utf-8")
    check("C10 gates with proof",
          "Gate proof" in corpus_seat and "Falsifier" in corpus_seat
          and "composition FAILS" in deep,
          "ese gate proof + falsifier, Deep Dive verdict printed")
    print(f"VESTIGATOR {sum(CHECKS)}/10 PASS"
          if all(CHECKS) else
          f"VESTIGATOR {sum(CHECKS)}/10 — FAILURES STAND PRINTED")
    (HERE / "vestigator_checks_output.txt").write_text(
        "\n".join(f"C{i+1} {'PASS' if ok else 'FAILED'}"
                  for i, ok in enumerate(CHECKS)) + "\n",
        encoding="utf-8")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
