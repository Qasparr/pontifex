#!/usr/bin/env python3
# =====================================================================
# 93 — Do what thou wilt shall be the whole of the Law.
#
# THE SURAH 32 MORE-PARTS DEEP DIVE — a MAGVS weighing of the
# Counter-Intuitive Arms' second catch: Surah 32 as-Sajda BUILT
# under all three MORE PARTS ORDER paths at twelve seats
# (ST9-MP12-O · ST10-MP12R-O · ST11-MP12I-O) and under no seven-
# seat path of any program. Fired by the founder's standing
# conditional order (2026-12-08 15:42-15:43 EST): a scoped BUILT
# fires a Deep Dive + full MAGVS, pushed and announced, without
# returning to the founder.
#
# Authorship attributed exclusively to Johnathan "Qasparr" Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026 e.v. — the Counter-Intuitive Arms strike.
# Scientific Illuminism: Method of Science, Aim of Religion.
#
# MECHANISM — the claims are frozen in this head before the dive
# runs (the precedent's discipline):
#   DD-1  Surah 32 is BUILT under all three 12-seat ORDER paths
#         and under no 7-seat path (native arms included).
#   DD-2  THE FINER-CUT MECHANISM: all three legs move between
#         the 7-seat and 12-seat ORDER projections (distribution
#         crosses the floor; the key seats; the phrases turn
#         musical) — printed as two tables, leg by leg.
#   DD-3  LOCALIZATION: the survivor's two occurrences seat at
#         named ayahs.
#   DD-4  HYBRID DECOMPOSITION (the founder's law, 18:33 EST):
#         verbatim frame share · formula-family share · residue,
#         each weighed; the residue quantified in notes — how
#         many of the phrase's 11 notes the differing words
#         actually contribute.
#   DD-5  THE FORMULA COLLISION CENSUS: every corpus seat of
#         the survivor's formula family is projected at ORDER-12
#         and its 11-note window censused — does the family
#         manufacture collisions of this length elsewhere?
#   DD-6  THE MULTIPLICITY LEDGER: the conjunction's rarity
#         printed leg by leg at MP12-O (distribution 22 · key 75
#         · stage-B 13 · built 1, of 114).
#   DD-7  COMPOSITION: the recurrence is composition only if it
#         survives DD-4/DD-5 entire — recurrence + residue +
#         named seat, conjunctively, or it parts.
# Verdicts: VERIFIED · PARTED · DESCRIBED · NOT-SEATED · FAILS.
#
# Love is the law, love under will. — 93 93/93
# =====================================================================
"""Surah 32 MORE PARTS Deep Dive battery. Educational +
thelemic annotated per the standing order of 2026-10-05."""
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import counter_intuitive_arms as cia  # noqa: E402

nt = cia.nt
RESULTS = HERE / "results"
OUT = RESULTS / "surah32_dd_results.json"


def main():
    corpus = nt.LOADERS["quran"]()
    units = {u["label"]: u for u in corpus["units"]}
    u = units["Surah 32 السجدة"]
    mO12 = cia.order_map_k(cia.ORDERS["arabic"], cia.SEATS12)
    ss = nt.UnitStream(u["segments"], mO12)
    notes = ss.notes
    phrase = "AFGFADAABAL"
    idx = [i for i in range(len(notes) - len(phrase) + 1)
           if notes[i:i + len(phrase)] == phrase]

    # DD-3 localization + DD-4 word accounting
    seg_words = {si: w for si, (r, w) in enumerate(u["segments"])}
    seg_refs = {si: r for si, (r, w) in enumerate(u["segments"])}
    occ = []
    for i in idx:
        touched = ss.words_touched(i, len(phrase))
        ws = [seg_words[si][wi] for si, wi in touched]
        # notes contributed per touched word
        spans = []
        for si, wi in touched:
            a, b = ss.word_spans[(si, wi)]
            lo, hi = max(a, i), min(b, i + len(phrase) - 1)
            spans.append((seg_words[si][wi], hi - lo + 1))
        occ.append({"note_index": i,
                    "ayahs": sorted({seg_refs[si] for si, _ in touched}),
                    "words": ws, "word_note_spans": spans})
    shared = set(occ[0]["words"]) & set(occ[1]["words"])

    # DD-5: the formula census — every [dhwqwa + 'dhAb] seat in
    # the corpus, its 11-note window from the formula's first word
    windows = []
    for label, unit in units.items():
        ssx = nt.UnitStream(unit["segments"], mO12)
        segw = {si: w for si, (r, w) in enumerate(unit["segments"])}
        segr = {si: r for si, (r, w) in enumerate(unit["segments"])}
        for si, (ref, words) in enumerate(unit["segments"]):
            for wi in range(len(words) - 1):
                if "ذوقوا" in words[wi] and "عذاب" in words[wi + 1]:
                    a, _ = ssx.word_spans[(si, wi)]
                    win = ssx.notes[a:a + 11]
                    windows.append({"unit": label, "ref": ref,
                                    "window": win,
                                    "text": " ".join(
                                        words[wi:wi + 3])})
    win_counts = Counter(w["window"] for w in windows)
    collisions = {w: c for w, c in win_counts.items() if c > 1}

    # DD-1/DD-2/DD-6 from the seated results
    cia_res = json.loads((RESULTS / "quran_cia_results.json")
                         .read_text(encoding="utf-8"))
    nat = json.loads((HERE.parent / "native-tongue-abc" / "results"
                      / "quran_native_results.json")
                     .read_text(encoding="utf-8"))
    legs = {}
    for pid in ("ST9-MP12-O", "ST10-MP12R-O", "ST11-MP12I-O"):
        arm = cia_res["paths"][pid]
        dg = [x for x in arm["units"]
              if x["unit"].startswith("Surah 32")][0]
        legs[pid] = {"verdict": arm["verdict"], "built": dg["built"],
                     "test3": dg["distribution"]["test3"],
                     "tvd": dg["distribution"]["tvd"],
                     "key": dg["key_verdict"],
                     "phrases": dg["phrases_verdict"]}
    legs7 = {}
    for a in ("arm1", "arm2"):
        dg = [x for x in nat["arms"][a]["units"]
              if x["unit"].startswith("Surah 32")][0]
        legs7[a] = {"test3": dg["distribution"]["test3"],
                    "tvd": dg["distribution"]["tvd"],
                    "key": dg["key_verdict"],
                    "phrases": dg["phrases_verdict"],
                    "built": dg["built"]}
    mp = cia_res["paths"]["ST9-MP12-O"]
    ledger = {"distribution_passing":
              len([x for x in mp["units"]
                   if x["distribution"]["test3"]
                   == "NOT ARABIC FREQUENCY"]),
              "key_units": len(mp["key_units"]),
              "stage_b_units": len(mp["stage_b_units"]),
              "built_units": mp["built_units"], "units": 114}

    out = {"catch": "Surah 32 as-Sajda — BUILT at MORE PARTS "
                    "(ORDER, 12 seats), three paths",
           "phrase": phrase, "occurrences": occ,
           "shared_words": sorted(shared),
           "formula_windows": windows,
           "formula_collisions": collisions,
           "legs12": legs, "legs7": legs7, "ledger": ledger}
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1),
                   encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
