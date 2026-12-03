#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "not just a repeated English word" — the front sheets'
# test 2, whose last clause this run mechanizes.
#
# WHOLE_BOOK_ABC_AUDIT_RUN3.PY — the Whole-Book ABC Audit, third
# run: test 2 gains its fourth sieve after inspection of run 2's
# survivors. Runs 1 and 2 stand preserved entire in the data
# (data/run1_per_book.json; run 2's per_book.json is copied to
# data/run2_per_book.json by this script before it writes).
#
# WHY A FOURTH SIEVE — printed at its coordinate. Run 2's
# survivors were inspected with their sources, and every class
# was English wearing a costume the first three sieves do not
# strip: dialogue seams ("and he said" collocations spanning
# clause boundaries), prophetic formulas with long slots ("the
# word of the LORD came ... me"), name lists ("the children of
# X, the children of Y"), and the begat genealogies — whose
# frame words (begat / and / begat) carry only ~70% of the
# phrase's notes because the name slots carry the rest, under
# run 2's 80% coverage bar. The sheets settle the classes by
# name — "Genealogy and refrain repeats are prose repeats, not
# composed phrases" — and their test 2 definition has one more
# clause to mechanize: a repeat is "just" English not only when
# the same words recur in the same order, but when the same
# WORDS carry the recurrence in any order. Sieve (iv) measures
# exactly that.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM — SIEVE (IV), SHARED VOCABULARY, STATED BEFORE THIS
# RUN: for a phrase surviving sieves (i)-(iii) of run 2, take
# its occurrences (up to 6 sampled, as before). The SHARED
# VOCABULARY is the set of words (case-insensitive) appearing in
# at least two distinct occurrences. For each occurrence, sum
# the A-G notes contributed by its touched words that belong
# to the shared vocabulary (a word contributes the A-G letters
# of its span inside the phrase window). If that sum covers
# >= 50% of the phrase's length in EVERY sampled occurrence,
# the recurrence is carried by the shared words — PROSE
# REPEAT (word-carried). A phrase whose occurrences genuinely
# come from different vocabularies — the only shape a composed
# letter-figure can take in this corpus — survives sieve (iv)
# and is the audit's MUSICAL CANDIDATE. Tests 1' and 3' are
# carried from run 2 unchanged; their criteria were stated
# before run 2 and are not re-fitted here.
#
# DOCTRINE: three runs, three printed amendments, all data
# preserved — the calibration history is part of the audit, and
# the instrument carries it entire. The verdicts of record are
# this run's; the road to them is not hidden.
# =====================================================================

import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import whole_book_abc_audit as wba
import whole_book_abc_audit_run2 as r2

DATA = HERE / "data"
SHARED_COVERAGE_MIN = 0.50


def shared_vocabulary_coverage(bs, positions, length):
    """Per-occurrence shared-vocabulary coverage (sieve iv).
    Returns the minimum coverage across sampled occurrences."""
    occ = []
    for p in positions[:6]:
        touched = bs.words_touched(p, length)
        occ.append((p, touched))
    vocab = Counter()
    for _, touched in occ:
        seen = {bs.units[ui][1][wi].lower() for ui, wi in touched}
        for w in seen:
            vocab[w] += 1
    shared = {w for w, k in vocab.items() if k >= 2}
    worst = 1.0
    for p, touched in occ:
        end = p + length - 1
        covered = 0
        for ui, wi in touched:
            if bs.units[ui][1][wi].lower() in shared:
                a, b = bs.word_spans[(ui, wi)]
                covered += max(0, min(b, end) - max(a, p) + 1)
        worst = min(worst, covered / length if length else 0.0)
    return worst


def test2_v3(bs):
    """Test 2 entire, run 3: sieves (i)-(iii) as run 2, then (iv).
    Recomputes run 2's sieves so this run stands alone; the
    counts per sieve print for the calibration history."""
    reps = wba.maximal_repeats(bs.notes)
    import random
    rng = random.Random(r2.CONTROL_SEED)
    n_ident = n_formula = 0
    pool = []
    for s, positions in reps.items():
        occ_words = []
        cores = set()
        for p in positions[:6]:
            cores.add(tuple(bs.core_words(p, len(s))))
            touched = bs.words_touched(p, len(s))
            occ_words.append([bs.units[ui][1][wi].lower()
                              for ui, wi in touched])
        if len(cores) == 1 and len(next(iter(cores))) > 0:
            n_ident += 1
            continue
        frame = occ_words[0]
        for ow in occ_words[1:]:
            frame = r2._lcs_words(frame, ow)
        if frame and all(
                r2.formula_coverage(bs, p, len(s), frame)
                >= r2.FORMULA_COVERAGE_MIN for p in positions[:6]):
            n_formula += 1
            continue
        pool.append((s, positions))
    testable = [(s, ps) for s, ps in pool
                if len(s) >= 10 or len(ps) >= 5]
    survivors3 = []
    if testable:
        lengths = sorted({len(s) for s, _ in testable})
        letter_max, word_max = r2.control_maxima(bs, lengths, rng)
        for s, ps in testable:
            if len(ps) > letter_max[len(s)] and \
                    len(ps) > word_max[len(s)]:
                survivors3.append((s, ps))
    final = []
    n_word_carried = 0
    for s, ps in survivors3:
        cov = shared_vocabulary_coverage(bs, ps, len(s))
        if cov >= SHARED_COVERAGE_MIN:
            n_word_carried += 1
            continue
        label, txt = bs.span_text(ps[0], len(s))
        occ_src = []
        for p in ps[:6]:
            lab, tx = bs.span_text(p, len(s))
            occ_src.append({"at": lab, "words": tx})
        final.append({
            "phrase": s, "length": len(s), "occurrences": len(ps),
            "shared_vocab_coverage_min_pct": round(100.0 * cov, 1),
            "sources": occ_src,
        })
    verdict = "MUSICAL PHRASE" if final else (
        "PROSE REPEATS ONLY" if reps else "NO 8+ REPEATS")
    return verdict, {
        "distinct_maximal_repeats": len(reps),
        "sieve_i_identical_core": n_ident,
        "sieve_ii_formula_coverage": n_formula,
        "sieve_iii_control_survivors": len(survivors3),
        "sieve_iv_word_carried": n_word_carried,
        "candidates": final,
    }


def main():
    run2_path = DATA / "per_book.json"
    run2 = json.loads(run2_path.read_text())
    (DATA / "run2_per_book.json").write_text(
        json.dumps(run2, indent=1))
    superscriptions = json.loads(
        (DATA / "psalm_superscriptions.json").read_text())
    index = wba.parse_pg10(wba.PG_PATH)
    books_out = {}
    tally = Counter()
    for _, _, book_list in wba.VOLUMES:
        for book in book_list:
            bs = wba.BookStream(book, index, superscriptions)
            prev = run2["books"][book]
            t2, t2d = test2_v3(bs)
            rec = dict(prev)
            rec["run2_test2"] = prev["test2_phrase"]
            rec["test2_phrase"] = t2
            rec["phrase_detail_v3"] = t2d
            books_out[book] = rec
            tally[t2] += 1
            print(f"{book:16s} T2''={t2:18s} "
                  f"sieves i={t2d['sieve_i_identical_core']} "
                  f"ii={t2d['sieve_ii_formula_coverage']} "
                  f"iii={t2d['sieve_iii_control_survivors']} "
                  f"iv_carried={t2d['sieve_iv_word_carried']} "
                  f"cand={len(t2d['candidates'])}")
    out = dict(run2)
    out["books"] = books_out
    out["run3_amendment"] = (
        "test 2 sieve (iv) shared vocabulary added after "
        "inspection of run 2's survivors; runs 1-2 preserved at "
        "data/run1_per_book.json and data/run2_per_book.json")
    (DATA / "per_book.json").write_text(json.dumps(out, indent=1))
    print("\ntest 2 final tally:", dict(tally))
    # The conjunctive rule of the sheets: a hidden tune requires
    # all three tests in a book.
    joint = [b for b, r in books_out.items()
             if r["test1_key"] == "KEY HOLDS"
             and r["test2_phrase"] == "MUSICAL PHRASE"
             and r["test3_distribution"] == "NOT ENGLISH FREQUENCY"]
    print("books passing all three tests jointly:", joint)
    return 0


if __name__ == "__main__":
    sys.exit(main())

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
