#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "see if we find more pieces in the same BLOBS" — the
# founder, 2026-12-08 18:36 EST. The joints court found pieces in
# every blob; this battery weighs what the strongest of them are.
#
# JOINTS_DEEP_DIVE.PY — the Deep Dive fired by the standing
# conditional order over the Counter-Intuitive Arms' JOINTS
# catches, generalized over corpus. THE DIVE LINE (printed, the
# Chance Court's calibration against the corpora's own weather):
# a joint survivor enters the dive if its span is >= 20 bigrams,
# or its occurrences are >= 10 at a span of >= 12 bigrams;
# count-only short phrases (a census formula recurring x127 at
# 9 bigrams in Numbers) print as ACCOUNTED WEATHER in the
# addenda, their mechanism named, not dived. Per corpus the
# dive weighs the TOP 6 line-crossers across its joint paths,
# ranked by span x log2(occurrences), deduplicated by note
# phrase. Each is extended to its MAXIMAL note-span and weighed
# entire: the frame, the courts at the maximal span, the
# residue after the frame is struck, the seats it localizes to.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-08 e.v., Moon 10 / Day 12 of 28, Anno V:xii e.n. — the
# face as struck by this program's sibling batteries for this
# date; no new face is struck here.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# CLAIMS FROZEN BEFORE WEIGHING (per corpus, the desk's
# extraction; DD-1 seats only where the native program left
# Test-2 survivors of record for the corpus):
#   DD-1  The dive's maximal spans are the bigram shadows of
#         the native Test-2 survivors of record.
#   DD-2  At the maximal span, the occurrences share a formula
#         frame covering >= 80% of the span at every occurrence
#         (the projection mechanism of the EEEEEEEE dive).
#   DD-3  The occurrences localize to named seats (parallel
#         passages), not spread evenly over the corpus.
#   DD-4  At the maximal span the spans beat the precedent's
#         shuffle courts (10 letter + 10 word, seed 777).
#   DD-5  A residue survives the frame's removal: the struck
#         occurrences still share a common string >= 8 notes.
#   DD-6  The JOINTS-RETRO line-crossers are exactly the
#         reverses of the forward ones.
#   DD-7  The two bases' line-crossers seat on the same
#         passages (one structure, two projections).
#   DD-8  The catch is a composition: recurrence + residue +
#         a named seat conjunctively hold for some span.
# Verdict classes: VERIFIED · PARTED · DESCRIBED · NOT-SEATED ·
# FAILS, per claim, tallied at the close of the dive document.
# =====================================================================

import importlib.util
import json
import math
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
RESEARCH = BASE.parent
sys.path.insert(0, str(BASE / "native-tongue-abc"))
sys.path.insert(0, str(RESEARCH / "whole-book-abc-audit"))
sys.path.insert(0, str(BASE / "quran"))
_spec = importlib.util.spec_from_file_location(
    "native_tongue_abc", BASE / "native-tongue-abc" / "native_tongue_abc.py")
nt = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(nt)
_spec2 = importlib.util.spec_from_file_location(
    "cia", HERE / "counter_intuitive_arms.py")
cia = importlib.util.module_from_spec(_spec2)
_spec2.loader.exec_module(cia)
sys.setrecursionlimit(300000)

SEATS = cia.SEATS7
TOP_K = 6


def maximal_extension(ss, phrase):
    positions = []
    start = 0
    while True:
        i = ss.notes.find(phrase, start)
        if i < 0:
            break
        positions.append(i)
        start = i + 1
    if not positions:
        return phrase, positions
    left = 0
    while all(p - left - 1 >= 0 for p in positions) and \
            len({ss.notes[p - left - 1] for p in positions}) == 1:
        left += 1
    right = len(phrase)
    while all(p + right < len(ss.notes) for p in positions) and \
            len({ss.notes[p + right] for p in positions}) == 1:
        right += 1
    return ss.notes[positions[0] - left:positions[0] + right], \
        [p - left for p in positions]


def note_phrase_of(transitions):
    pairs = [t.split(">") for t in transitions.split()]
    return pairs[0][0] + "".join(p[1] for p in pairs)


def dive_line(sv):
    return sv["length_bigrams"] >= 20 or \
        (sv["occurrences"] >= 10 and sv["length_bigrams"] >= 12)


def main(source):
    corpus = nt.LOADERS[source]()
    tongue = corpus["tongue"]
    cia_res = json.loads((HERE / "results" / f"{source}_cia_results.json")
                         .read_text(encoding="utf-8"))
    order, values = cia.ORDERS[tongue], cia.VALUES[tongue]
    mO = cia.order_map_k(order, SEATS)
    mV = cia.value_map_k(values, SEATS)
    latin = tongue == "latin"
    bases = ([("L", mO)] if latin else [("O", mO), ("V", mV)])
    units = corpus["units"]
    streams = {tag: [nt.UnitStream(u["segments"], m) for u in units]
               for tag, m in bases}
    unit_index = {u["label"]: i for i, u in enumerate(units)}
    lines = []

    def emit(s=""):
        lines.append(s)
        print(s, flush=True)

    emit(f"JOINTS DEEP DIVE — {source.upper()}")
    emit("=" * 64)

    # Collect line-crossers per joint path, dedup by (unit, phrase).
    crossers = []
    for pid, arm in cia_res["paths"].items():
        if "recurrence_units" not in arm:
            continue
        tag = pid.rsplit("-", 1)[1]
        retro = pid.startswith("ST8")
        for sv in arm["survivors"]:
            if dive_line(sv):
                crossers.append({"path": pid, "tag": tag,
                                 "retro": retro, **sv})
    crossers.sort(key=lambda sv: -(sv["length_bigrams"]
                                   * math.log2(sv["occurrences"])))
    seen, top = set(), []
    for sv in crossers:
        key = (sv["unit"], sv["phrase_transitions"], sv["retro"])
        if key in seen:
            continue
        seen.add(key)
        top.append(sv)
        if len(top) >= TOP_K:
            break
    emit(f"Line-crossers: {len(crossers)}; weighed (top {TOP_K}): "
         f"{len(top)}")

    weighed = []
    for sv in top:
        ss = streams[sv["tag"]][unit_index[sv["unit"]]]
        if sv["retro"]:
            ss = cia.retro_stream(ss)
        np_ = note_phrase_of(sv["phrase_transitions"])
        ext, positions = maximal_extension(ss, np_)
        cores = [ss.core_words(p, len(ext)) for p in positions[:20]]
        frame = cores[0] if cores else []
        for cl in cores[1:]:
            frame = nt._lcs_words(frame, cl)
        covs = [nt.formula_coverage(ss, p, len(ext), frame)
                if frame else 0.0 for p in positions[:20]]
        seats_hit = sorted({ss.units[ss.note_unit[p]][0]
                            for p in positions})
        residues = []
        for p in positions[:20]:
            touched = ss.words_touched(p, len(ext))
            fi, kept, end = 0, [], p + len(ext) - 1
            for (ui, wi) in touched:
                w = ss.units[ui][1][wi]
                if fi < len(frame) and w == frame[fi]:
                    fi += 1
                    continue
                if (ui, wi) in ss.word_spans:
                    a, b = ss.word_spans[(ui, wi)]
                    kept.append(ss.notes[max(a, p):min(b, end) + 1])
            residues.append("".join(kept))
        common_res = residues[0] if residues else ""
        for r in residues[1:]:
            # longest common substring, bounded (residues are short)
            best = ""
            for i in range(len(r)):
                for j in range(i + 8, len(r) + 1):
                    if r[i:j] in common_res and len(r[i:j]) > len(best):
                        best = r[i:j]
            common_res = best
            if len(common_res) < 8:
                break
        rng = random.Random(777)
        lmax, wmax = nt.control_maxima(ss, [len(ext)], rng) \
            if len(ext) >= 8 else ({len(ext): 0}, {len(ext): 0})
        row = {"path": sv["path"], "unit": sv["unit"],
               "joint_phrase": sv["phrase_transitions"],
               "note_phrase": np_, "maximal_span": ext,
               "maximal_length": len(ext),
               "occurrences": len(positions), "seats": seats_hit,
               "frame_words": frame,
               "min_frame_coverage_pct":
                   round(100.0 * (min(covs) if covs else 0.0), 1),
               "letter_shuffle_max": lmax.get(len(ext), 0),
               "word_shuffle_max": wmax.get(len(ext), 0),
               "common_residue": common_res,
               "first_source": ss.span_text(positions[0], len(ext))
               if positions else None}
        weighed.append(row)
        emit(f"[{sv['path']}] {sv['unit']}: maximal len {len(ext)} "
             f"x{len(positions)} frame-cov "
             f"{row['min_frame_coverage_pct']}% controls "
             f"{row['letter_shuffle_max']}/{row['word_shuffle_max']} "
             f"residue {common_res!r} seats {seats_hit[:4]}")

    # DD-6: retro symmetry over line-crossers (phrase level).
    fwd = {note_phrase_of(sv["phrase_transitions"])
           for sv in crossers if not sv["retro"]}
    rev = {note_phrase_of(sv["phrase_transitions"])[::-1]
           for sv in crossers if sv["retro"]}
    emit(f"DD-6 sets: forward {len(fwd)} · retro-reversed {len(rev)} "
         f"· shared {len(fwd & rev)}")

    out = {"source": source, "line_crossers": len(crossers),
           "weighed": weighed,
           "dd6": {"forward": len(fwd), "retro_reversed": len(rev),
                   "shared": len(fwd & rev)}}
    (HERE / "results" / f"{source}_joints_dd_results.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    (HERE / "results" / f"{source}_joints_dd_output.txt").write_text(
        "\n".join(lines) + "\n", encoding="utf-8")
    emit(f"WROTE results/{source}_joints_dd_results.json")


if __name__ == "__main__":
    import threading
    threading.stack_size(1024 * 1024 * 1024)
    for src in sys.argv[1:]:
        t = threading.Thread(target=main, args=(src,))
        t.start()
        t.join()
