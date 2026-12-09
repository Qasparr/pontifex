#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "see if we find more pieces in the same BLOBS" — the
# founder, 2026-12-08 18:36 EST. The joints court found pieces;
# this battery weighs what they are.
#
# THOMAS_JOINTS_DEEP_DIVE.PY — the Deep Dive fired by the standing
# conditional order over the Counter-Intuitive Arms' JOINTS catch
# on the Coptic Gospel of Thomas: all four joint paths (ST7/ST8 x
# ORDER/VALUE) returned JOINT RECURRENCE with residues standing
# under the strike's local decomposition. This battery extends
# every surviving joint phrase to its MAXIMAL note-span, seats
# its occurrences in their logia, and weighs the catch entire:
# verbatim share, formula-frame share, the shuffle courts at the
# maximal span, the overlap with the native Test-2 survivors of
# record, the retro symmetry, and the composition question.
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
# CLAIMS FROZEN BEFORE WEIGHING (the desk's extraction):
#   DD-1  The joint survivors are the bigram shadows of the
#         native Test-2 survivors of record (arm1: EEEFEECAFEBGFE,
#         AEFAEAFEEEEFDAC; arm2: EFEAFEBGAECAAE, AAGABAEBGBAAAA,
#         AEEABAFADCEAAAAE).
#   DD-2  Extended to their maximal note-spans, the survivors'
#         occurrences share a formula frame covering >= 80% of
#         the span at every occurrence (the projection mechanism
#         of the EEEEEEEE dive of record).
#   DD-3  The occurrences localize to parallel logia (a named
#         seat set), not spread evenly over the 114 logia.
#   DD-4  At the maximal span the survivors beat the precedent's
#         shuffle courts (10 letter + 10 word, seed 777).
#   DD-5  A residue survives the frame's removal: after the
#         frame's words are struck, the remaining matter still
#         recurs above the courts' baseline.
#   DD-6  The JOINTS-RETRO survivors are exactly the reverses of
#         the forward survivors (the symmetry a real transition
#         structure must show).
#   DD-7  The ORDER and VALUE joint survivors seat on the same
#         passages (one structure, two projections).
#   DD-8  The catch is a composition: a joints-level conjunction
#         (recurrence + residue + a named seat) holds.
# Verdict classes: VERIFIED · PARTED · DESCRIBED · NOT-SEATED ·
# FAILS, per claim, with the tally printed at the close.
# =====================================================================

import importlib.util
import json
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
NATIVE_SURVIVORS = {
    "O": ["EEEFEECAFEBGFE", "AEFAEAFEEEEFDAC"],
    "V": ["EFEAFEBGAECAAE", "AAGABAEBGBAAAA", "AEEABAFADCEAAAAE"],
}


def maximal_extension(ss, phrase):
    """Extend a note phrase left/right over its whole occurrence
    set while every occurrence agrees (the precedent's maximal
    repeat over this set)."""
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


def logion_of(ss, pos):
    ui = ss.note_unit[pos]
    return ss.units[ui][0]


def main():
    corpus = nt.LOADERS["nag-hammadi"]()
    unit = corpus["units"][0]
    cia_res = json.loads((HERE / "results"
                          / "nag-hammadi_cia_results.json")
                         .read_text(encoding="utf-8"))
    bases = {"O": nt.UnitStream(unit["segments"],
                                cia.order_map_k(cia.COPTIC_ORDER, SEATS)),
             "V": nt.UnitStream(unit["segments"],
                                cia.value_map_k(cia.COPTIC_VALUES, SEATS))}
    retro = {t: cia.retro_stream(ss) for t, ss in bases.items()}
    lines = []

    def emit(s=""):
        lines.append(s)
        print(s, flush=True)

    emit("THOMAS JOINTS DEEP DIVE — BATTERY")
    emit("=" * 64)
    findings = {}

    # Collect the catch: every joint survivor, by path.
    catch = {}
    for pid, arm in cia_res["paths"].items():
        if "survivors" in arm and arm.get("recurrence_units"):
            catch[pid] = arm["survivors"]
    emit(f"Catch paths: { {k: len(v) for k, v in catch.items()} }")

    # Per-survivor maximal weighing (forward bases).
    weighed = {}
    for tag in ("O", "V"):
        ss = bases[tag]
        pid = f"ST7-JNT-{tag}"
        rows = []
        for sv in catch.get(pid, []):
            syms = sv["phrase_transitions"]
            # reconstruct the note phrase from the transitions text
            pairs = [t.split(">") for t in syms.split()]
            note_phrase = pairs[0][0] + "".join(p[1] for p in pairs)
            ext, positions = maximal_extension(ss, note_phrase)
            cores = [ss.core_words(p, len(ext)) for p in positions[:20]]
            frame = cores[0] if cores else []
            for cl in cores[1:]:
                frame = nt._lcs_words(frame, cl)
            covs = [nt.formula_coverage(ss, p, len(ext), frame)
                    if frame else 0.0 for p in positions[:20]]
            logia = sorted({logion_of(ss, p) for p in positions})
            # DD-5 matter: the residue strings — each occurrence's
            # notes with the frame's words struck (greedy in-order
            # match, the formula mechanism's own walk).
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
            rng = random.Random(777)
            lmax, wmax = nt.control_maxima(ss, [len(ext)], rng)
            rows.append({
                "joint_phrase": syms, "note_phrase": note_phrase,
                "maximal_span": ext, "maximal_length": len(ext),
                "occurrences": len(positions),
                "logia": logia,
                "frame_words": frame,
                "min_frame_coverage_pct":
                    round(100.0 * (min(covs) if covs else 0.0), 1),
                "letter_shuffle_max": lmax[len(ext)],
                "word_shuffle_max": wmax[len(ext)],
                "residue_strings": residues,
                "first_source": ss.span_text(positions[0], len(ext))})
            emit(f"[{tag}] maximal {ext} len {len(ext)} "
                 f"x{len(positions)} logia {logia} frame-cov "
                 f"{rows[-1]['min_frame_coverage_pct']}% controls "
                 f"{lmax[len(ext)]}/{wmax[len(ext)]}")
        weighed[tag] = rows

    # DD-1: shadows of the native survivors?
    dd1 = {}
    for tag in ("O", "V"):
        ss = bases[tag]
        hits = []
        for nat in NATIVE_SURVIVORS[tag]:
            for row in weighed[tag]:
                if nat in row["maximal_span"] or \
                   row["note_phrase"] in nat:
                    hits.append((nat, row["maximal_span"]))
        dd1[tag] = hits
    emit(f"DD-1 shadow overlaps: {dd1}")

    # DD-6: retro symmetry — the retro survivors reversed must
    # equal forward survivors (as note phrases, reversed).
    fwd_phrases = {t: {r["note_phrase"] for r in weighed[t]}
                   for t in ("O", "V")}
    sym_ok = {}
    for tag in ("O", "V"):
        pid = f"ST8-JNTR-{tag}"
        rev = set()
        for sv in catch.get(pid, []):
            pairs = [t.split(">") for t in
                     sv["phrase_transitions"].split()]
            np_ = pairs[0][0] + "".join(p[1] for p in pairs)
            rev.add(np_[::-1])
        sym_ok[tag] = (rev == fwd_phrases[tag], len(rev),
                       len(fwd_phrases[tag]))
    emit(f"DD-6 retro symmetry (equal, retro n, fwd n): {sym_ok}")

    # DD-7: same passages across arms — compare logia sets.
    logia_O = {l for r in weighed["O"] for l in r["logia"]}
    logia_V = {l for r in weighed["V"] for l in r["logia"]}
    emit(f"DD-7 logia ORDER {sorted(logia_O)} · VALUE "
         f"{sorted(logia_V)} · shared {sorted(logia_O & logia_V)}")

    out = {"weighed": weighed, "dd1_overlaps": dd1,
           "dd6_symmetry": {k: list(v) for k, v in sym_ok.items()},
           "dd7_logia": {"O": sorted(logia_O), "V": sorted(logia_V),
                         "shared": sorted(logia_O & logia_V)}}
    (HERE / "results" / "thomas_joints_dd_results.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    (HERE / "results" / "thomas_joints_dd_output.txt").write_text(
        "\n".join(lines) + "\n", encoding="utf-8")
    emit("WROTE results/thomas_joints_dd_results.json")


if __name__ == "__main__":
    import threading
    threading.stack_size(1024 * 1024 * 1024)
    t = threading.Thread(target=main)
    t.start()
    t.join()
