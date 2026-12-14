#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# VESTIGATOR_CHECKS.PY — Source 3 of the Europe Traditions Audit
# Program: the Septuagint. The Vestigator proves, it does not
# praise: every count the audit prints is recomputed here from
# the seated corpora entire, and any discrepancy prints at its
# coordinate. Ten checks:
#   C1 shelf census (60 book-seats, verses/words per seat)
#   C2 core census (Pentateuch + Psalms + Isaiah scope seats)
#   C3 letter/type census (whole and core, alphabet table)
#   C4 named-seat census (kurios forms, parthenos, semeion,
#      egeneto, IAO counted zero)
#   C5 empty chairs (digamma/koppa/sampi counted zero)
#   C6 corpus hashes (seated files byte-identical to seat)
#   C7 RAW == RECONSTRUCTED (297 streams rebuilt byte for byte)
#   C8 battery legs (verdicts recomputed from results JSONs)
#   C9 Pontifex agreements recomputed (both banks + bridge)
#   C10 named verses seated (Gen 1:1, Gen 5:3, Ex 12:40,
#       Isa 7:14, Ps 151:1 openings as printed)
# The date face is proved in VESTIGATOR-REPORT.md from the
# house mechanism (DE421 via skyfield), never guessed.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 39' Sagittarius (262° 39' ecliptical), Luna in
# 23° 21' Aquarius (323° 21' ecliptical), dies Lunae,
# Moon 10 / Day 18 of 28, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================

import hashlib
import json
from collections import Counter
from pathlib import Path

import greek_abc_battery as gab
from lxx_corpus import (ALPHABET, CORE_BOOKS, book_seats, fold,
                        load_verses, load_words, weigh_greek,
                        weigh_hebrew)

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "data" / "corpus"


def main():
    lines = ["THE SEPTUAGINT — VESTIGATOR CHECKS (C1-C10)",
             "=" * 64]
    results = []

    def check(name, ok, detail):
        results.append(ok)
        lines.append(f"{name} {'PASS' if ok else 'FAIL'} — {detail}")

    words = load_words()
    verses = load_verses(words)
    seats = book_seats(verses)
    by_code = dict(seats)
    by_ref = {v[0]: v for v in verses}

    # C1 — shelf census
    ok = (len(seats) == 60 and len(verses) == 30533
          and len(words) == 609522
          and len(by_code["Psa"]) == 2534
          and len({v[2] for v in by_code["Psa"]}) == 151
          and len(by_code["Est"]) == 166
          and sum(len(v[4]) for v in by_code["Jer"]) == 28828
          and sum(len(v[4]) for v in by_code["Tob"]) == 5449
          and sum(len(v[4]) for v in by_code["Tbs"]) == 7247)
    check("C1 shelf census", ok,
          f"{len(seats)} book-seats, {len(verses)} verses, "
          f"{len(words)} words; Psalms 151 chapter-seats; "
          f"Esther 166 verses; Jeremiah 28,828 words; Tobit "
          f"doublets 5,449 / 7,247 words (LX-06/07/09/10/32)")

    # C2 — core census
    core = [v for c in CORE_BOOKS for v in by_code[c]]
    pent = [v for c in CORE_BOOKS[:5] for v in by_code[c]]
    ok = (len(core) == 9633
          and sum(len(v[4]) for v in core) == 185593
          and len(pent) == 5809
          and sum(len(v[4]) for v in pent) == 123955)
    check("C2 core census", ok,
          f"core {len(core)} verses / "
          f"{sum(len(v[4]) for v in core)} words; Pentateuch "
          f"{len(pent)} / {sum(len(v[4]) for v in pent)}; "
          f"remainder 53 seats / 423,929 words queued QB3-1")

    # C3 — letter/type census
    whole = Counter()
    types = set()
    for w in words:
        f = fold(w)
        whole.update(f)
        if f:
            types.add(f)
    core_c = Counter()
    for v in core:
        for w in v[4]:
            core_c.update(fold(w))
    ok = (sum(whole.values()) == 3006858
          and sum(core_c.values()) == 895170
          and len(types) == 46260
          and whole["α"] == 366936 and whole["ψ"] == 6382)
    check("C3 letter/type census", ok,
          f"whole {sum(whole.values())} letters, "
          f"{len(types)} folded types; core "
          f"{sum(core_c.values())} letters; alphabet table "
          f"counts recomputed (alpha 366,936; psi 6,382)")

    # C4 — named-seat census
    folded = [fold(w) for w in words]
    fc = Counter(folded)
    ok = (fc["κυριοσ"] == 3570 and fc["κυριου"] == 2457
          and fc["θεοσ"] == 1755 and fc["παρθενοσ"] == 19
          and sum(1 for f in folded
                  if f.startswith("παρθεν")) == 78
          and fc["σημειον"] == 61 and fc["εγενετο"] == 831
          and fc["ιαω"] == 0)
    check("C4 named-seat census", ok,
          "kurios 3,570 / kuriou 2,457 / theos 1,755; "
          "parthenos 19 of 78 parthen- forms; semeion 61; "
          "egeneto 831; IAO 0 (LX-17/18/27/36)")

    # C5 — empty chairs
    raw = {ch: sum(w.count(ch) for w in words)
           for ch in "ϝϜϟϡ"}
    check("C5 empty chairs", all(v == 0 for v in raw.values()),
          f"digamma/koppa/sampi counts {raw} in seated files "
          f"entire — fourth corpus running")

    # C6 — corpus hashes
    expect = {
        "00-Swete_versification.csv":
            "39f71aabe259e3878a6d98df02f56eca8d62b1712491601f3812c81c9a1d3c6b",
        "01-Swete_word_with_punctuations.csv":
            "5cdeb6c993ff2883485b5c2006340bfd711a5d67b84f59aafac4e1caa4f6fbf4",
    }
    ok = True
    for name, sha in expect.items():
        data = (CORPUS / name).read_bytes()
        ok = ok and hashlib.sha256(data).hexdigest() == sha
    check("C6 corpus hashes", ok,
          "both seated files byte-identical to CORPUS-SEAT "
          "hashes (492,973 + 11,660,409 bytes)")

    # C7 — RAW == RECONSTRUCTED
    units = gab.load_corpus()
    stream_dir = HERE / "data" / "streams"
    n_ok = n_all = 0
    for rname, (_t, wfn) in gab.READINGS.items():
        for u in units:
            ss = gab.UnitStream(u["segments"], wfn)
            path = stream_dir / f"{gab.slug(u['label'])}__{rname}.txt"
            n_all += 1
            if path.read_text(encoding="utf-8") == ss.notes:
                n_ok += 1
    check("C7 RAW == RECONSTRUCTED", n_ok == n_all == 297,
          f"{n_ok}/{n_all} streams (99 units x 3 readings) "
          f"rebuilt byte for byte")

    # C8 — battery legs
    legs = {}
    for rname in gab.READINGS:
        d = json.loads((HERE / f"abc_results_{rname}.json")
                       .read_text(encoding="utf-8"))
        legs[rname] = (len(d["built_units"]), len(d["key_units"]),
                       len(d["notfreq_units"]),
                       len(d["survivors"]),
                       max(u["distribution"]["tvd"]
                           for u in d["units"]))
    ok = (legs["latin_filter"][:4] == (0, 17, 0, 73)
          and legs["arm1_order"][:4] == (0, 1, 0, 170)
          and legs["arm2_value"][:4] == (0, 3, 0, 169))
    check("C8 battery legs", ok,
          f"latin (built/key/notfreq/survivors/maxTVD) "
          f"{legs['latin_filter']}; ORDER {legs['arm1_order']}; "
          f"VALUE {legs['arm2_value']} — no-catch gate evidence")

    # C9 — Pontifex agreements
    ok = (weigh_greek("ἀγάπη") == 93
          and weigh_greek("κύριος") == weigh_greek("πίστις") == 800
          and weigh_greek("νόμος") == weigh_greek("ἀριθμός") == 430
          and weigh_greek("σημεῖον") == 383
          and weigh_hebrew("שבועה") == 383
          and weigh_greek("Ἀβραάμ") == weigh_hebrew("עלמה") == 145
          and weigh_greek("παρθένος") == 515
          and weigh_hebrew("יהוה") == 26)
    check("C9 Pontifex agreements", ok,
          "agape = 93; kurios = pistis = 800; nomos = "
          "arithmos = 430; semeion = shevuah = 383 (LX-36); "
          "Abraam = almah = 145; parthenos 515; Tetragrammaton 26")

    # C10 — named verses seated
    # Folded comparison: the digitisation seats oxia accents
    # where a typed key seats tonos — the first run of this
    # check FAILED on that encoding seat (the failure was in
    # the check, not the corpus; printed in VESTIGATOR-REPORT,
    # marked never vanished), so the keys compare folded.
    def txt(ref):
        return " ".join(fold(w) for w in by_ref[ref][4])
    ok = (txt("Gen.1:1").startswith("εν αρχη εποιησεν ο θεοσ")
          and "διακοσια και τριακοντα ετη" in txt("Gen.5:3")
          and "καιναν" in txt("Gen.11:12")
          and "και εν γη χανααν" in txt("Exo.12:40")
          and "τετρακοσια τριακοντα πεντε" in txt("Exo.12:40")
          and "η παρθενοσ" in txt("Isa.7:14")
          and "σημειον" in txt("Isa.7:14")
          and "εξωθεν του αριθμου" in txt("Psa.151:1"))
    check("C10 named verses", ok,
          "Gen 1:1 EN ARCHE; Gen 5:3 Adam 230; Gen 11:12 "
          "second Cainan; Ex 12:40 Egypt-and-Canaan 435; "
          "Isa 7:14 semeion + parthenos; Ps 151:1 outside "
          "the number (LX-10/18/19/33/36)")

    score = sum(results)
    lines.append(f"\nVESTIGATOR SCORE: {score}/10 PASS")
    out = "\n".join(lines) + "\n"
    (HERE / "vestigator_checks_output.txt").write_text(
        out, encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
