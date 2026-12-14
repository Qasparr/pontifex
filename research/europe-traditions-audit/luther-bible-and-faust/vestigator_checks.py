#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
#
# VESTIGATOR_CHECKS.PY — Europe Source 7. MECHANISM: ten checks
# recomputed from the seated files entire (census, named seats,
# hashes, streams, battery legs, Pontifex, gate seats). The
# Vestigator proves, it does not praise. Failures print at
# their coordinates, marked never vanished.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 40' Sagittarius, Luna in 23° 41' Aquarius,
# dies Lunae, Moon 10 / Day 18, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================

import hashlib
import json
from pathlib import Path

from luther_faust_corpus import (AGRIPPA, CORPUS, LUTHER_BOOKS,
                                 NT_START, ORDINAL, PSALMS_IDX,
                                 fold, load_faust, load_luther,
                                 load_units, luther_census,
                                 witness_census, words_of)

HERE = Path(__file__).resolve().parent
RESULTS = []


LINES = []


def check(name, ok, detail):
    RESULTS.append(ok)
    line = f"{name} {'PASS' if ok else 'FAIL'} {detail}"
    LINES.append(line)
    print(line)


def main():
    books = load_luther()
    rows = luther_census(books)
    tot_v = sum(r["verses"] for r in rows)
    tot_w = sum(r["words"] for r in rows)
    check("C1 census Luther shelf",
          len(rows) == 66 and tot_v == 31168 and tot_w == 697863,
          f"66 books, {tot_v} verses, {tot_w} words")
    core = [rows[PSALMS_IDX]] + rows[NT_START:]
    rem = [r for i, r in enumerate(rows)
           if i != PSALMS_IDX and i < NT_START]
    check("C2 scope core/remainder",
          sum(r["words"] for r in core) == 207459
          and len(rem) == 38
          and sum(r["words"] for r in rem) == 490404,
          "core Psalms+NT 207,459 words; remainder 38 books "
          "490,404 words queued QB7-1")
    scenes1, cen1 = load_faust(1)
    scenes2, cen2 = load_faust(2)
    check("C3 census Faust",
          cen1["words"] == 28621 and cen2["words"] == 44788
          and cen1["scenes"] == 28 and cen2["scenes"] == 26,
          f"I {cen1['words']} words/28 scenes, "
          f"II {cen2['words']} words/26 scenes")
    wit = witness_census()
    luther_text = " ".join(t for vs in books.values()
                           for _, _, t in vs)
    check("C4 named seats",
          wit["septembertestament"]["stroern"] == 1
          and luther_text.count("allein durch den Glauben") == 1,
          "stroern x1 in 1522 preface; allein durch den "
          "Glauben x1 on shelf")
    expect = {
        "faust1_dta_1808.xml":
            "a2d5e0d1e13540731accbe96282dd980cfb78dc979172738defb19539b41fe83",
        "faust2_dta_1832.xml":
            "133ec3cec4571dbf53de4e4ae91ab8d9d197f78559641c50f31f08561421f4bb",
        "septembertestament_dta_1522.xml":
            "293a7b39cb5e11a5daa3494b84d00e15786ce8db55ac60160f2ecc5214e92f29",
        "luther1545_sermon_online.pdf":
            "e9e5cfdf57271ec4aa7e40b0fe4462d3ca3c11d6ea92f1c3fab8a5729016eb28",
        "luther1545_sermon_online.txt":
            "7cf66fdd00d3d71501cade9b425d1718bf453ed25fdb04604726f00f1b2dcf81",
        "luther1545_archive_ocr.txt":
            "758a30fac34710fc9f1e7b82b4bf0c7ab2da9a7fd0970e1ce5d7dfdd1aa2c6aa",
    }
    ok = all(hashlib.sha256((CORPUS / n).read_bytes()).hexdigest()
             == h for n, h in expect.items())
    check("C5 hashes", ok, "six corpus files sha256 entire")
    streams = list((HERE / "data" / "streams").glob("*.txt"))
    units = load_units()
    check("C6 streams",
          len(streams) == 4 * len(units) == 124,
          f"{len(streams)} files (31 units x 4 readings)")
    order = json.load(open(HERE / "abc_results_arm1_order.json"))
    check("C7 battery legs ORDER",
          not order["built_units"] and not order["key_units"]
          and not order["notfreq_units"]
          and len(order["survivors"]) == 98,
          "ORDER UNBUILT, built/key/notfreq 0, survivors 98")
    maxtvd = max(u["distribution"]["tvd"] for u in order["units"])
    check("C8 max TVD ORDER", maxtvd == 0.0326,
          f"ORDER max TVD {maxtvd}")

    def weigh(w):
        f = fold(w)
        return (sum(ORDINAL[c] for c in f),
                sum(AGRIPPA[c] for c in f)
                if all(c in AGRIPPA for c in f) else None)
    check("C9 Pontifex",
          weigh("BIBEL") == (30, 38)
          and weigh("GLAUBEN")[0] == weigh("GOTT")[0] == 62
          and weigh("LICHT") == (52, 140)
          and weigh("WORT")[1] is None,
          "BIBEL 30, GLAUBEN=GOTT 62, LICHT 52, WORT Agrippa "
          "unseated recomputed independently")
    corpus_names = {p.name for p in CORPUS.iterdir()}
    check("C10 gate seats",
          not any("grimm" in n or "nibelung" in n
                  for n in corpus_names),
          "no Grimm corpus seated (L14 QUEUED), no "
          "Nibelungenlied corpus seated (L15 QUEUED)")
    score = sum(RESULTS)
    line = f"VESTIGATOR SCORE: {score}/10 PASS"
    LINES.append(line)
    print(line)
    (HERE / "vestigator_checks_output.txt").write_text(
        "\n".join(LINES) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
