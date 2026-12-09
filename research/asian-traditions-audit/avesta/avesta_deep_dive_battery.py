#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# AVESTA_DEEP_DIVE_BATTERY.PY — the Deep Dive battery for Source 8
# (the Avesta), fired by the Heart (V-01) under the founder's
# standing conditional order (2026-12-08 15:42 EST), clause (a):
# any scoped BUILT. The three BUILT unit-readings of Strand B's
# battery — Latin-filter FRAGMENTS; ARM 1 · ORDER MINOR TEXTS and
# FRAGMENTS — are weighed here at dive depth. Claims frozen first
# in CLAIMS-DD-FROZEN.md (DD-1..DD-12); verdicts enter against
# those texts exactly in THE-MINOR-TEXTS-FRAGMENTS-DEEP-DIVE.md.
#
# MECHANISM — the precedent's law (the Surah 56 dive): this
# battery IMPORTS Strand B's battery (avestan_abc_battery) as a
# module and uses its loaders, readings, tests and sieve machinery
# entire. A verification that re-implemented the law could pass
# by agreeing with its own copy; importing the law of record
# makes the reproduction a check on the FINDING.
#
# THE DIVE'S OWN ADDITIONS, printed before they run:
#   (1) REFERENCE SENSITIVITY — each BUILT unit-reading's TVD
#       against three references: the Old pool (the battery's
#       seat), the Young pool (its own stratum, the unit itself
#       included — the bias prints with the number), and the
#       whole-corpus pool.
#   (2) DIVE-DEPTH CONTROLS — 200 letter-shuffles + 200
#       word-shuffles per unit-reading (seed 777). A shuffle that
#       preserves the note multiset cannot move the distribution
#       leg (TVD is a function of the counts alone — printed as a
#       coordinate, not hidden); the controls therefore price the
#       legs a shuffle CAN move: the key leg (re-derived per trial
#       by the imported test_key) and the phrase leg, priced as a
#       printed analogue: a trial RE-DEALS a survivor if any
#       original survivor string occurs >= 2 times in the shuffled
#       stream, and MANUFACTURES A CONJUNCTION ANALOGUE if the
#       key holds AND at least one survivor is re-dealt (the
#       distribution leg standing invariant). The analogue is
#       named an analogue wherever it prints.
#   (3) THE SIZE CONTROL — random scrap units at the catch's own
#       word counts (3,423 and 4,657 words), built by shuffling
#       the paragraph segments of the eight WHOLE-BOOK units and
#       drawing until the target count is met (final segment
#       trimmed to the exact count — printed), 8 scraps per size,
#       seed 777. Each scrap runs the IDENTICAL battery (both
#       readings; distribution against the Old pool, the battery's
#       own seat; key; phrases with the battery's internal
#       10+10 controls). If scrap-shaped units BUILT at comparable
#       rates, BUILT is a property of scrap shape, at its numbers.
#   (4) RESIDUE AT SOURCE — every survivor of the three BUILT
#       unit-readings is re-read at its source entire: all its
#       occurrences' word-cores counted (distinct cores printed),
#       and the two mechanical residue-flags Strand B named (the
#       patronymic FADABFGEDAFF and the humata-triad
#       BADGEAABDCFGCCGEBEEAABD) printed occurrence by occurrence.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-08 e.v. — Dies Martis, Sol in Sagittario, Anno V:xii e.n.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================

import json
import random
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import avestan_abc_battery as B

SEED = 777
N_TRIALS = 200
N_SCRAPS = 8
TARGET_UNITS = ["Minor texts (H, Aog, AZ, Vyt)",
                "Fragments (Fr seats + scraps)"]
OUT = {"reproduction": [], "reference_sensitivity": [],
       "controls": [], "size_control": [], "residue_at_source": [],
       "residue_flags": []}
lines = []


def emit(s=""):
    lines.append(s)
    print(s, flush=True)


def count_occurrences(stream, phrase):
    """Overlapping occurrence count of phrase in stream."""
    n, i = 0, stream.find(phrase)
    while i != -1:
        n += 1
        i = stream.find(phrase, i + 1)
    return n


def positions_of(stream, phrase):
    out, i = [], stream.find(phrase)
    while i != -1:
        out.append(i)
        i = stream.find(phrase, i + 1)
    return out


def main():
    units = B.load_corpus()
    by_label = {u["label"]: u for u in units}
    emit("AVESTA DEEP DIVE BATTERY — the three scoped BUILTs at dive depth")
    emit("=" * 68)

    # Pooled references per reading (counters only, per stratum
    # and whole-corpus), built once from the seated corpus.
    refs = {}   # refs[rname] = {"old": ref, "young": ref, "all": ref}
    streams = {}  # streams[(rname, label)] = UnitStream (targets only)
    for rname, (rtitle, wfn) in B.READINGS.items():
        pooled = {"old": Counter(), "young": Counter()}
        for u in units:
            ss = B.UnitStream(u["segments"], wfn)
            pooled[u["group"]].update(ss.notes)
            if u["label"] in TARGET_UNITS:
                streams[(rname, u["label"])] = ss
            del ss
        refs[rname] = {}
        for name, c in [("old", pooled["old"]), ("young", pooled["young"]),
                        ("all", pooled["old"] + pooled["young"])]:
            tot = sum(c.values())
            refs[rname][name] = {L: c.get(L, 0) / tot for L in B.NOTES}

    # ---------------------------------------------------------------
    # (0) REPRODUCTION — the full imported battery on both units,
    # both readings; RAW == RECONSTRUCTED vs the published streams.
    # ---------------------------------------------------------------
    emit("\n## REPRODUCTION (DD-1..DD-3)")
    saved = {}
    for rname in B.READINGS:
        saved[rname] = json.loads(
            (HERE / f"abc_results_{rname}.json").read_text(encoding="utf-8"))
    for rname, (rtitle, wfn) in B.READINGS.items():
        ref_old = refs[rname]["old"]
        for label in TARGET_UNITS:
            ss = streams[(rname, label)]
            dist = B.distribution(ss.notes, ref_old, "AVESTAN", 0.05 / 10)
            key_v, key_d = B.test_key(ss.seg_streams, ss.notes, dist, ref_old)
            phr_v, phr_d = B.test_phrases(ss)
            built = (dist["test3"].startswith("NOT")
                     and key_v == "KEY HOLDS" and phr_v == "MUSICAL PHRASE")
            pub = (HERE / "data" / "streams" /
                   f"{B.slug(label)}__{rname}.txt").read_text(encoding="utf-8")
            raw_eq = (pub == ss.notes)
            sj = next(u for u in saved[rname]["units"] if u["unit"] == label)
            match = (dist["notes"] == sj["distribution"]["notes"]
                     and dist["tvd"] == sj["distribution"]["tvd"]
                     and dist["chi2"] == sj["distribution"]["chi2"]
                     and key_d["tonal_concentration_pct"]
                     == sj["key"]["tonal_concentration_pct"]
                     and len(phr_d["survivors"]) == len(sj["phrases"]["survivors"])
                     and built == sj["built"])
            rec = {"reading": rname, "unit": label, "notes": dist["notes"],
                   "tvd": dist["tvd"], "chi2": dist["chi2"],
                   "chi2_p": dist["chi2_p"], "test3": dist["test3"],
                   "key_verdict": key_v,
                   "tonal_concentration_pct": key_d["tonal_concentration_pct"],
                   "segment_agreement_pct": key_d["segment_agreement_pct"],
                   "modal_note": key_d["modal_note"],
                   "modal_share_pct": key_d["modal_share_pct"],
                   "phrases_verdict": phr_v,
                   "survivors": len(phr_d["survivors"]),
                   "built": built, "raw_eq_reconstructed": raw_eq,
                   "matches_saved_json": match}
            OUT["reproduction"].append(rec)
            emit(f"- {rname} / {label}: {dist['notes']} notes · TVD "
                 f"{dist['tvd']} {dist['test3']} · {key_v} (conc "
                 f"{key_d['tonal_concentration_pct']}%) · {phr_v} "
                 f"({len(phr_d['survivors'])} survivors) · BUILT={built} "
                 f"· RAW==RECON={raw_eq} · matches saved JSON={match}")

    # ---------------------------------------------------------------
    # (1) REFERENCE SENSITIVITY (DD-5)
    # ---------------------------------------------------------------
    emit("\n## REFERENCE SENSITIVITY (DD-5) — TVD by reference pool")
    for rname in B.READINGS:
        for label in TARGET_UNITS:
            ss = streams[(rname, label)]
            row = {"reading": rname, "unit": label}
            for refname in ("old", "young", "all"):
                d = B.distribution(ss.notes, refs[rname][refname],
                                   "AVESTAN", 0.05 / 10)
                row[f"tvd_vs_{refname}"] = d["tvd"]
                row[f"test3_vs_{refname}"] = d["test3"]
            OUT["reference_sensitivity"].append(row)
            emit(f"- {rname} / {label}: vs Old {row['tvd_vs_old']} "
                 f"({row['test3_vs_old']}) · vs Young {row['tvd_vs_young']} "
                 f"({row['test3_vs_young']}) · vs All {row['tvd_vs_all']} "
                 f"({row['test3_vs_all']})")

    # ---------------------------------------------------------------
    # (4a) RESIDUE AT SOURCE — every BUILT survivor's occurrences,
    # word-cores counted entire. (Run before the long controls so
    # its output seats even if a later stage is cut short.)
    # ---------------------------------------------------------------
    emit("\n## RESIDUE AT SOURCE (DD-7) — distinct word-cores per survivor")
    for rname in B.READINGS:
        for label in TARGET_UNITS:
            sj = next(u for u in saved[rname]["units"] if u["unit"] == label)
            if not sj["built"]:
                continue
            ss = streams[(rname, label)]
            for sv in sj["phrases"]["survivors"]:
                pos = positions_of(ss.notes, sv["phrase"])
                cores = Counter(tuple(ss.core_words(p, sv["length"]))
                                for p in pos)
                rec = {"reading": rname, "unit": label,
                       "phrase": sv["phrase"], "length": sv["length"],
                       "occurrences_found": len(pos),
                       "occurrences_saved": sv["occurrences"],
                       "distinct_cores": len(cores),
                       "modal_core": list(cores.most_common(1)[0][0])
                       if cores else [],
                       "modal_core_n": cores.most_common(1)[0][1]
                       if cores else 0,
                       "cores": [{"core": list(c), "n": n}
                                 for c, n in cores.most_common(12)]}
                OUT["residue_at_source"].append(rec)
                emit(f"- {rname} / {label} / {sv['phrase'][:20]}… "
                     f"L{sv['length']} x{len(pos)}: {len(cores)} distinct "
                     f"cores, modal {rec['modal_core_n']}")

    # ---------------------------------------------------------------
    # (4b) THE TWO NAMED RESIDUE FLAGS, occurrence by occurrence
    # (DD-8, DD-9) — ARM 1, Minor texts.
    # ---------------------------------------------------------------
    emit("\n## RESIDUE FLAGS AT SOURCE (DD-8, DD-9)")
    ss = streams[("arm1_order", "Minor texts (H, Aog, AZ, Vyt)")]
    for flag, phrase in [("patronymic", "FADABFGEDAFF"),
                         ("humata_triad", "BADGEAABDCFGCCGEBEEAABD")]:
        occ = []
        for p in positions_of(ss.notes, phrase):
            seg, txt = ss.span_text(p, len(phrase))
            occ.append({"offset": p, "segment": seg, "span_text": txt,
                        "core": list(ss.core_words(p, len(phrase)))})
        OUT["residue_flags"].append({"flag": flag, "phrase": phrase,
                                     "occurrences": occ})
        emit(f"- {flag} {phrase}: {len(occ)} occurrences")
        for o in occ:
            emit(f"    @{o['offset']} [{o['segment']}] {o['span_text']}")

    # ---------------------------------------------------------------
    # (2) DIVE-DEPTH CONTROLS (DD-10) — 200 + 200 shuffles per
    # BUILT unit-reading. Distribution leg invariant by
    # construction (counts preserved); key leg re-derived; phrase
    # analogue = >= 1 original survivor re-dealt at >= 2.
    # ---------------------------------------------------------------
    emit(f"\n## DIVE-DEPTH CONTROLS (DD-10) — {N_TRIALS}+{N_TRIALS} per BUILT unit-reading")
    for rname in B.READINGS:
        for label in TARGET_UNITS:
            sj = next(u for u in saved[rname]["units"] if u["unit"] == label)
            if not sj["built"]:
                continue
            ss = streams[(rname, label)]
            ref_old = refs[rname]["old"]
            dist0 = B.distribution(ss.notes, ref_old, "AVESTAN", 0.05 / 10)
            surv_strings = [sv["phrase"] for sv in sj["phrases"]["survivors"]]
            seg_sizes = [len(s) for s in ss.seg_streams]
            # the unit's words, for the word-shuffle
            all_words = [w for _, words in ss.raw_units for w in words]
            for kind in ("letter", "word"):
                rng = random.Random(SEED)
                key_holds = redeal = analogue = 0
                redealt_counts = Counter()
                for _ in range(N_TRIALS):
                    if kind == "letter":
                        notes = list(ss.notes)
                        rng.shuffle(notes)
                        shuffled = "".join(notes)
                        seg_streams, at = [], 0
                        for sz in seg_sizes:
                            seg_streams.append(shuffled[at:at + sz])
                            at += sz
                    else:
                        words = all_words[:]
                        rng.shuffle(words)
                        chunks, at = [], 0
                        for _, seg_words in ss.raw_units:
                            chunks.append(words[at:at + len(seg_words)])
                            at += len(seg_words)
                        trial_ss = B.UnitStream(
                            [(lab, ws) for (lab, _), ws in
                             zip(ss.raw_units, chunks)],
                            B.READINGS[rname][1])
                        shuffled = trial_ss.notes
                        seg_streams = trial_ss.seg_streams
                    kv, _kd = B.test_key(seg_streams, shuffled, dist0, ref_old)
                    dealt = [s for s in surv_strings
                             if count_occurrences(shuffled, s) >= 2]
                    for s in dealt:
                        redealt_counts[s] += 1
                    if kv == "KEY HOLDS":
                        key_holds += 1
                    if dealt:
                        redeal += 1
                    if kv == "KEY HOLDS" and dealt:
                        analogue += 1
                rec = {"reading": rname, "unit": label, "kind": kind,
                       "trials": N_TRIALS, "key_holds": key_holds,
                       "redeal_any_survivor": redeal,
                       "conjunction_analogue": analogue,
                       "redealt_per_survivor": dict(redealt_counts)}
                OUT["controls"].append(rec)
                emit(f"- {rname} / {label} / {kind}-shuffle: KEY HOLDS "
                     f"{key_holds}/{N_TRIALS} · re-deal {redeal}/{N_TRIALS} "
                     f"· conjunction analogue {analogue}/{N_TRIALS}")

    # ---------------------------------------------------------------
    # (3) THE SIZE CONTROL (DD-11) — random scrap units at the
    # catch's word counts, identical battery, both readings.
    # ---------------------------------------------------------------
    emit(f"\n## SIZE CONTROL (DD-11) — {N_SCRAPS} scraps x 2 sizes, identical battery")
    book_segments = []   # paragraph word-lists of the 8 whole-book units
    for u in units:
        if u["label"] in TARGET_UNITS:
            continue
        for _, words in u["segments"]:
            book_segments.append(list(words))
    for target_words in (3423, 4657):
        for k in range(N_SCRAPS):
            rng = random.Random(SEED + 1000 * target_words + k)
            pool = book_segments[:]
            rng.shuffle(pool)
            segs, total = [], 0
            for words in pool:
                if total >= target_words:
                    break
                take = words[:target_words - total]
                segs.append(take)
                total += len(take)
            scrap = {"label": f"scrap-{target_words}-{k + 1}",
                     "group": "young",
                     "segments": [(f"s{i}", s) for i, s in enumerate(segs)]}
            words_actual = sum(len(s) for s in segs)
            for rname, (rtitle, wfn) in B.READINGS.items():
                ss = B.UnitStream(scrap["segments"], wfn)
                ref_old = refs[rname]["old"]
                dist = B.distribution(ss.notes, ref_old, "AVESTAN", 0.05 / 10)
                key_v, key_d = B.test_key(ss.seg_streams, ss.notes,
                                          dist, ref_old)
                phr_v, phr_d = B.test_phrases(ss)
                built = (dist["test3"].startswith("NOT")
                         and key_v == "KEY HOLDS"
                         and phr_v == "MUSICAL PHRASE")
                rec = {"scrap": scrap["label"], "target_words": target_words,
                       "words": words_actual, "segments": len(segs),
                       "reading": rname, "notes": dist["notes"],
                       "tvd": dist["tvd"], "test3": dist["test3"],
                       "key_verdict": key_v,
                       "tonal_concentration_pct":
                           key_d["tonal_concentration_pct"],
                       "phrases_verdict": phr_v,
                       "survivors": len(phr_d["survivors"]),
                       "built": built}
                OUT["size_control"].append(rec)
                emit(f"- {scrap['label']} / {rname}: {words_actual} words · "
                     f"TVD {dist['tvd']} {dist['test3']} · {key_v} · "
                     f"{phr_v} ({len(phr_d['survivors'])} surv) · "
                     f"BUILT={built}")
                del ss

    (HERE / "deep_dive_results.json").write_text(
        json.dumps(OUT, ensure_ascii=False, indent=1), encoding="utf-8")
    (HERE / "deep_dive_battery_output.txt").write_text(
        "\n".join(lines) + "\n", encoding="utf-8")
    emit("\nWROTE deep_dive_results.json + deep_dive_battery_output.txt")


if __name__ == "__main__":
    import threading
    threading.stack_size(1024 * 1024 * 1024)
    t = threading.Thread(target=main)
    t.start()
    t.join()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
