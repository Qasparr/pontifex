#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
#
# VESTIGATOR_CHECKS.PY — Europe Source 6. MECHANISM: recompute
# census, hashes, streams, battery legs, weighings, and gate
# seats from the seated files; print PASS/FAIL per check, never
# praise. DOCTRINE: the Vestigator proves, it does not praise;
# a failed check prints at its coordinate, marked never
# vanished.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 40' Sagittarius, Luna in 23° 34' Aquarius,
# dies Lunae, Moon 10 / Day 18, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import hashlib
import json
import pathlib
import re
from collections import Counter

from roland_villon_corpus import (AGRIPPA, ORDINAL, fold, headings,
                                  poem_lines, verse_lines, words_of)

HERE = pathlib.Path(__file__).resolve().parent


def main():
    out, ok = [], 0

    def check(name, cond, detail):
        nonlocal ok
        ok += bool(cond)
        out.append(f"{name} {'PASS' if cond else 'FAIL'} — {detail}")

    def census(key):
        vl = verse_lines(key)
        words = [w for l in vl for w in words_of(l)]
        return len(vl), len(words), sum(len(fold(w)) for w in words)

    check("C1 census Roland", census("roland") == (3997, 29318, 118281)
          and len(poem_lines("roland")) == 4006,
          f"poem lines {len(poem_lines('roland'))}, verse/words/"
          f"letters {census('roland')} (4002 numbering parts, RV-01)")
    check("C2 census Villon", census("testament") == (2023, 12333, 51530)
          and census("lais") == (320, 1806, 7808),
          f"Testament {census('testament')}, Lais {census('lais')}")
    r, v = verse_lines("roland"), verse_lines("testament")
    check("C3 signature/refrain seats",
          sum("Turoldus" in l for l in r) == 1
          and r[-1] == "Ci falt la geste que Turoldus declinet."
          and sum("neiges d’antan" in l for l in v) == 4
          and sum("pendus" in l.lower() for l in v) == 0,
          "Turoldus once, final line; neiges refrain x4; pendus 0")
    heads = headings("testament")
    roman = [h for h in heads if re.fullmatch(r"[IVXLCDM]+\.", h)]
    tt = (HERE / "data/corpus/villon_testament_jannet1876_pages.txt"
          ).read_text(encoding="utf-8")
    ballades = (len(re.findall(r"ancre\|Ballade", tt)) + 1
                + tt.count("Double ballade"))
    check("C4 form seats", len(roman) == 171 and ballades == 16
          and heads.count("ENVOI.") == 15,
          f"huitain headings {len(roman)} (I-CLXXIII, CLI/CLXV "
          f"unseated), ballade title seats {ballades}, envois 15")
    hs = {f: hashlib.sha256(
        (HERE / "data/corpus" / f).read_bytes()).hexdigest()
        for f in ("roland_bedier1922_pages.txt",
                  "roland_oxford_transcription_pages.txt",
                  "villon_testament_jannet1876_pages.txt",
                  "villon_lais_jannet1876_pages.txt")}
    check("C5 hashes",
          hs["roland_bedier1922_pages.txt"].startswith("68846c62")
          and hs["villon_testament_jannet1876_pages.txt"]
          .startswith("d7870822"),
          " ".join(f"{k} {v_}" for k, v_ in hs.items()))
    streams = list((HERE / "data/streams").glob("*.txt"))
    check("C6 streams", len(streams) == 48,
          f"{len(streams)} stream files (12 blocks x 4 readings)")
    d = json.load(open(HERE / "abc_results_arm1_order.json"))
    check("C7 battery legs", not d["built_units"]
          and not d["key_units"] and not d["notfreq_units"]
          and len(d["survivors"]) == 12,
          "ORDER UNBUILT 0/0/0 survivors 12")
    mx = max(u["distribution"]["tvd"] for u in d["units"])
    check("C8 max TVD", abs(mx - 0.0223) < 1e-9,
          f"ORDER max TVD {mx}")
    def weigh(w):
        return (sum(ORDINAL[c] for c in w),
                sum(AGRIPPA[c] or 0 for c in w))
    check("C9 pontifex", weigh("OLIFANT")[0] == 77
          and weigh("ROLLANT")[0] == weigh("BLANCANDRIN")[0] == 92
          and weigh("RENCESVALS")[0] == weigh("SEIGNEVRS")[0] == 118,
          "OLIFANT 77, ROLLANT=BLANCANDRIN 92, "
          "RENCESVALS=SEIGNEVRS 118 (DERIVED)")
    check("C10 gate seats",
          not list((HERE / "data/corpus").glob("*olivetan*"))
          and not list((HERE / "data/corpus").glob("*longnon*")),
          "no Olivetan corpus seated (QUEUED door); no Longnon "
          "corpus seated (apparatus only) — gates structural")
    out.append(f"VESTIGATOR {ok}/10 PASS")
    s = "\n".join(out) + "\n"
    open(HERE / "vestigator_checks_output.txt", "w").write(s)
    print(s)


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
