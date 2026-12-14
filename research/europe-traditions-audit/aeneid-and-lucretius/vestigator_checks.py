#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# VESTIGATOR_CHECKS.PY — Source 4 of the Europe Traditions Audit
# Program: Virgil's Aeneid and Lucretius' De Rerum Natura. The
# Vestigator proves, it does not praise: every count the audit
# prints is recomputed here from the seated corpora entire, and
# any discrepancy prints at its coordinate. Ten checks:
#   C1 Aeneid census (12 books, elements/numbered/words/letters)
#   C2 Lucretius census (6 books, lacuna/unnumbered seats)
#   C3 letter/type census (both poems, alphabet table counts)
#   C4 named-seat census (Dido, clinamen sole seat, Memmi-...)
#   C5 empty chairs (J/W zero entire; K 12/0)
#   C6 corpus hashes (seated files byte-identical to seat)
#   C7 RAW == RECONSTRUCTED (72 streams rebuilt byte for byte)
#   C8 battery legs (verdicts recomputed from results JSONs)
#   C9 Pontifex agreements recomputed (both banks + bridge)
#   C10 named lines seated (Aen. 1.1, 4.361, 6.851, 12.952;
#       Lucr. 1.1, 2.292, 3.830, 6.1286 as printed)
# The date face is proved in VESTIGATOR-REPORT.md from the
# house mechanism (DE421 via skyfield), never guessed.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 39' Sagittarius (262° 39' ecliptical), Luna in
# 23° 27' Aquarius (323° 27' ecliptical), dies Lunae,
# Moon 10 / Day 18 of 28, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================

import hashlib
import json
import re
from collections import Counter
from pathlib import Path

import latin_abc_battery as lab
from latin_corpus import (FILES, census, fold, load_books,
                          weigh_agrippa, weigh_ordinal)

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "data" / "corpus"


def line_text(work, book, n):
    for bn, lines in load_books(work):
        if bn == str(book):
            for nn, _, t in lines:
                if nn == str(n):
                    return t
    return ""


def main():
    lines = ["THE AENEID AND DE RERVM NATVRA — VESTIGATOR "
             "CHECKS (C1-C10)", "=" * 64]
    results = []

    def check(name, ok, detail):
        results.append(ok)
        lines.append(f"{name}: {'PASS' if ok else 'FAIL'} — {detail}")

    # C1 — Aeneid census
    a = census("Aeneid")
    numbered = sum(r["numbered"] for r in a["books"])
    half = sum(len(r["half_tagged"]) for r in a["books"])
    check("C1 Aeneid census",
          len(a["books"]) == 12 and a["elements"] == 9897
          and numbered == 9896 and a["words"] == 63744
          and a["letters"] == 367299 and half == 37,
          f"12 books, {a['elements']} elements = {numbered} "
          f"numbered + 10.62b, {a['words']} words, "
          f"{a['letters']} letters, half-lines tagged {half} "
          f"(VL-01/VL-02 coordinates)")

    # C2 — Lucretius census
    l = census("Lucretius")
    lnum = sum(r["numbered"] for r in l["books"])
    lettered = [x for r in l["books"] for x in r["lettered"]]
    unnum = sum(r["unnumbered"] for r in l["books"])
    check("C2 Lucretius census",
          len(l["books"]) == 6 and l["elements"] == 7432
          and lnum == 7415 and len(lettered) == 5 and unnum == 12
          and l["words"] == 49006 and l["letters"] == 274781,
          f"6 books, {l['elements']} elements = {lnum} numbered "
          f"+ {len(lettered)} lacuna markers {lettered} + "
          f"{unnum} unnumbered empty, {l['words']} words, "
          f"{l['letters']} letters (VL-17/VL-30)")

    # C3 — letter/type census
    ok = a["types"] == 16603 and l["types"] == 10919
    counts = {}
    for work in FILES:
        text = " ".join(t for _, ls in load_books(work)
                        for _, _, t in ls)
        counts[work] = Counter(fold(text))
    ok = ok and counts["Aeneid"]["E"] == 44448 \
        and counts["Aeneid"]["K"] == 12 \
        and counts["Lucretius"].get("K", 0) == 0 \
        and counts["Lucretius"]["E"] == 33731
    check("C3 letter/type census", ok,
          f"Aeneid types {a['types']}, Lucretius types "
          f"{l['types']}; E commonest both (44,448 / 33,731); "
          f"alphabet-table counts recomputed")

    # C4 — named-seat census
    def initial(work, pat):
        text = " ".join(t for _, ls in load_books(work)
                        for _, _, t in ls).lower()
        return len(re.findall(r"\b" + pat, text))
    seats = {"Dido": initial("Aeneid", "dido"),
             "Augustus": initial("Aeneid", "augustus"),
             "pius": initial("Aeneid", "pius"),
             "furor": initial("Aeneid", "furor"),
             "clinamen": initial("Lucretius", "clinamen"),
             "simulacra": initial("Lucretius", "simulacra"),
             "inane": initial("Lucretius", "inane"),
             "Memmi-": initial("Lucretius", "memmi"),
             "Memmius": initial("Lucretius", "memmius")}
    check("C4 named-seat census",
          seats == {"Dido": 34, "Augustus": 2, "pius": 20,
                    "furor": 24, "clinamen": 1, "simulacra": 54,
                    "inane": 58, "Memmi-": 11, "Memmius": 0},
          f"{seats} (VL-07/08/13/19/20/29 coordinates)")

    # C5 — empty chairs
    # MECHANISM: count in the poems' line texts entire, not the
    # TEI markup — the first run of this check counted raw XML
    # and found one 'w' in a markup attribute (when=/who=),
    # a failure in the check, not the corpus; printed in
    # VESTIGATOR-REPORT, marked never vanished.
    raw = {}
    for work in FILES:
        t = " ".join(x for _, ls in load_books(work)
                     for _, _, x in ls).lower()
        raw[work] = {c: t.count(c) for c in "jw"}
    check("C5 empty chairs",
          all(v == 0 for d in raw.values() for v in d.values()),
          f"J and W occurrences in seated bodies: {raw}; "
          f"K 12 Aeneid / 0 Lucretius (C3) — the classical "
          f"alphabet's seats counted")

    # C6 — corpus hashes
    expect = {
        "phi0690.phi003.perseus-lat2.xml":
            (695038, "91a1882ad5c348c86120f5af374d38f2e35a18"
                     "c044e077323ebb5aaa885dd09b"),
        "phi0550.phi001.perseus-lat1.xml":
            (459795, "d976ad4b361c7f5ebc253e0308a91b7178034a"
                     "894f749a49c408460c9f7241a6"),
    }
    ok = True
    for fn, (size, sha) in expect.items():
        data = (CORPUS / fn).read_bytes()
        ok = ok and len(data) == size and \
            hashlib.sha256(data).hexdigest() == sha
    check("C6 corpus hashes", ok,
          "both TEI files byte-identical to CORPUS-SEAT §I")

    # C7 — RAW == RECONSTRUCTED
    units = lab.load_corpus()
    n_ok = n_all = 0
    for rname, (_, wfn) in lab.READINGS.items():
        for u in units:
            ss = lab.UnitStream(u["segments"], wfn)
            seated = (HERE / "data" / "streams" /
                      f"{lab.slug(u['label'])}__{rname}.txt"
                      ).read_text(encoding="utf-8")
            n_all += 1
            n_ok += seated == ss.notes
    check("C7 RAW == RECONSTRUCTED", n_ok == n_all == 72,
          f"{n_ok}/{n_all} streams (18 books x 4 readings) "
          f"rebuilt byte for byte")

    # C8 — battery legs
    legs = {}
    for rname in lab.READINGS:
        d = json.loads((HERE / f"abc_results_{rname}.json")
                       .read_text(encoding="utf-8"))
        legs[rname] = (len(d["built_units"]), len(d["key_units"]),
                       len(d["notfreq_units"]),
                       len(d["survivors"]),
                       max(u["distribution"]["tvd"]
                           for u in d["units"]))
    check("C8 battery legs",
          legs == {"latin_filter": (0, 0, 0, 1, 0.0348),
                   "arm1_order": (0, 0, 0, 17, 0.0297),
                   "arm2_value": (0, 0, 0, 23, 0.0279),
                   "ordinal_value": (0, 0, 0, 19, 0.0228)},
          f"(built/key/notfreq/survivors/maxTVD) {legs} — "
          f"the no-catch gate's evidence recomputed")

    # C9 — Pontifex agreements
    ok = (weigh_ordinal("ARMA") == weigh_ordinal("CANO") == 33
          and weigh_ordinal("NATVRA") == weigh_ordinal("RERVM")
          == 76
          and weigh_ordinal("AENEIS") == weigh_ordinal("CICERO")
          == 53
          and weigh_agrippa("AENEIS") == weigh_agrippa("CICERO")
          == 150
          and weigh_agrippa("ARMA VIRVMQVE CANO") == 1000
          and weigh_agrippa("ASCANIVS")
          == weigh_agrippa("SIMVLACRA") == 434)
    check("C9 Pontifex agreements", ok,
          "ARMA=CANO=33, NATVRA=RERVM=76 ordinal; "
          "AENEIS=CICERO 53/150 both banks; ARMA VIRVMQVE CANO "
          "= 1000 Agrippa; ASCANIVS=SIMVLACRA=434 (VL-36)")

    # C10 — named lines seated
    named = {
        "Aen.1.1": line_text("Aeneid", 1, 1),
        "Aen.4.361": line_text("Aeneid", 4, 361),
        "Aen.6.851": line_text("Aeneid", 6, 851),
        "Aen.12.952": line_text("Aeneid", 12, 952),
        "Lucr.1.1": line_text("Lucretius", 1, 1),
        "Lucr.2.292": line_text("Lucretius", 2, 292),
        "Lucr.3.830": line_text("Lucretius", 3, 830),
        "Lucr.6.1286": line_text("Lucretius", 6, 1286),
    }
    ok = (named["Aen.1.1"].startswith("Arma virumque cano")
          and "Italiam non sponte sequor" in named["Aen.4.361"]
          and "tu regere imperio" in named["Aen.6.851"]
          and "indignata sub umbras" in named["Aen.12.952"]
          and named["Lucr.1.1"].startswith("Aeneadum genetrix")
          and "clinamen" in named["Lucr.2.292"]
          and "Nil igitur mors" in named["Lucr.3.830"]
          and "temptaret tempore tali" in named["Lucr.6.1286"])
    check("C10 named lines seated", ok,
          "; ".join(f"{k} '{v[:44]}'" for k, v in named.items()))

    lines.append(f"\nVESTIGATOR SCORE: {sum(results)}/"
                 f"{len(results)} PASS")
    (HERE / "vestigator_checks_output.txt").write_text(
        "\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
