#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "ADMITTED does not mean ATTESTED." — the house rule of
# the front sheets, applied by this run to the audit's own methods.
#
# WHOLE_BOOK_ABC_AUDIT_RUN2.PY — the Whole-Book ABC Audit, second
# run: the three tests amended after calibration against the front
# sheets' own verified samples, and re-run entire. Run 1
# (whole_book_abc_audit.py; data/run1_per_book.json) stands
# preserved entire — its numbers are facts and are not re-struck;
# what failed in run 1 was not its arithmetic but its verdict
# machinery, and the failure is printed here at its coordinates:
#
#   CALIBRATION FAILURE 1 (test 1). Run 1's stability test passed
#   all 66 books: the modal note is E in every book, E's share is
#   35-44% everywhere, and E is modal in nearly every chapter —
#   because every book is English prose and E is English's own
#   mode. A test that every English text passes tests nothing; the
#   sheets print "No key" for Genesis 1 and Psalm 23, and run 1's
#   machinery cannot say why. AMENDMENT: a key must depart from
#   English in a tonal direction — see test 1' below.
#   CALIBRATION FAILURE 2 (test 2). Run 1's identical-core rule
#   branded 8,767 Genesis repeats "musical candidates": chance
#   collisions of filtered prose ("EADEADEE" from unrelated
#   "and he..." fragments) and variable-slot formulas (the begat
#   genealogies, whose cores differ only in the names — the
#   sheets name genealogy repeats prose repeats outright).
#   AMENDMENT: formula coverage + the house's required controls —
#   see test 2' below.
#   CALIBRATION FAILURE 3 (test 3). Run 1's TVD floor (0.05)
#   branded half the canon NOT ENGLISH FREQUENCY while the
#   sheets' samples — drawn from those same books — read
#   "English frequency only", and while the whole-Bible aggregate
#   reads ENGLISH FREQUENCY under the same test. The deviations
#   at 0.05-0.09 are register: KJV morphology (thee/thou/-eth) and
#   name density move a few points of mass inside English; they
#   do not leave it. AMENDMENT: the floor is set where a
#   distribution's shape, not its register, differs — see test 3'.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Doctrine date as run 1 (the run instant stands in run 1's face).
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM — THE AMENDED TESTS, STATED BEFORE THIS RUN:
#   TEST 3' (distribution): same chi-square against the same
#   English reference as run 1. NOT ENGLISH FREQUENCY only if
#   p < 0.0007 AND TVD >= 0.10 — ten points of the distribution's
#   mass moved, a different letter economy (a stream composed
#   over the seven notes, e.g. near-uniform, sits at TVD ~ 0.30
#   against English; register variation inside English, measured
#   across this canon in run 1, tops out at 0.089). Every book's
#   TVD and chi-square print, so a reader may apply any floor:
#   the numbers are the record; the threshold is named.
#   TEST 1' (key): run 1's stability criteria (whole-book modal
#   note modal in >= 2/3 of segments; whole-book share >= 20%)
#   AND a tonal departure: the book's TVD >= 0.05 (a departure
#   from English exists to explain) AND the departure is
#   concentrated on the tonal centre and its fifth — of the
#   book's total positive excess over English expectation
#   (summed over letters), the modal note and the note a fifth
#   above it in the A-G cycle (A->E, B->F, C->G, D->A, E->B,
#   F->C, G->D) carry >= 50%. Tonic-and-dominant emphasis is the
#   frequency signature of tonal melody (the Krumhansl profiles
#   weight tonic and dominant highest in both modes); a
#   departure driven by other letters is prose dialect, not a
#   key. Finalis agreement prints as supporting data.
#   TEST 2' (phrases): run 1's maximal repeats, classified in
#   three sieves, in order. (i) IDENTICAL CORE — every
#   occurrence's full-word core identical: PROSE REPEAT (as
#   run 1). (ii) FORMULA COVERAGE — the occurrences' word lists
#   share a common subsequence (their formula frame); if the
#   frame's words account for >= 80% of the phrase's notes in
#   every occurrence, the phrase is a PROSE REPEAT with variable
#   slots (the begat genealogies live here). (iii) CONTROLS —
#   a surviving phrase (length >= 10, or >= 5 occurrences; the
#   population that could be a composed figure rather than
#   collocation noise) must out-recur chance in the book's own
#   matter: its occurrence count must exceed, for its length,
#   the largest repeat count found in EACH of 10 letter-shuffles
#   (the book's notes permuted — letter frequencies preserved,
#   all structure destroyed) and 10 word-shuffles (the book's
#   words permuted intact — word-internal letters preserved,
#   word order destroyed). A phrase carried by word order
#   collapses in the word-shuffles; a phrase carried by letter
#   density collapses in the letter-shuffles; a composed figure
#   survives both. Control seed 777, printed for reconstruction.
#   A book passes test 2' only if at least one phrase survives
#   all three sieves.
#
# DOCTRINE: the amendment is printed, not hidden; run 1 stands in
# the data beside run 2, and the instrument carries both. A
# method that contradicts the charter's own verified samples is
# mis-specified, and the audit says so at full size — that is
# the same discipline the sheets apply to the text.
# =====================================================================

import json
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import whole_book_abc_audit as wba

DATA = HERE / "data"
TVD_FLOOR_V2 = 0.10
TONAL_CONCENTRATION_MIN = 0.50
TONAL_TVD_MIN = 0.05
FORMULA_COVERAGE_MIN = 0.80
CONTROL_SEED = 777
N_CONTROLS = 10
FIFTH = {"A": "E", "B": "F", "C": "G", "D": "A",
         "E": "B", "F": "C", "G": "D"}


def test3_v2(dist):
    """Test 3' — run 1's statistics, the amended floor."""
    not_eng = dist["chi2_p"] < wba.CHI2_P_MAX and \
        dist["tvd"] >= TVD_FLOOR_V2
    return "NOT ENGLISH FREQUENCY" if not_eng else "ENGLISH FREQUENCY"


def driver_letters(dist):
    """The two letters whose shares depart most from the English
    reference — the deviation's drivers, printed per book."""
    total_ref = sum(wba.ENGLISH_FREQ.values())
    devs = {}
    for L in wba.LETTERS:
        ref = 100.0 * wba.ENGLISH_FREQ[L] / total_ref
        devs[L] = dist["pct"][L] - ref
    ranked = sorted(devs.items(), key=lambda kv: -abs(kv[1]))
    return [{"letter": L, "deviation_pp": round(d, 2)}
            for L, d in ranked[:2]], devs


def test1_v2(bs, dist, key_detail):
    """Test 1' — stability (run 1) + tonal concentration."""
    _, devs = driver_letters(dist)
    mode = key_detail["modal_note"]
    fifth = FIFTH[mode]
    positive = sum(max(0.0, d) for d in devs.values())
    tonal = (max(0.0, devs[mode]) + max(0.0, devs[fifth])) / positive \
        if positive > 0 else 0.0
    stable = (key_detail["segment_agreement_pct"] >=
              100.0 * wba.KEY_SEGMENT_MIN - 1e-9
              and key_detail["modal_share_pct"] >=
              100.0 * wba.KEY_SHARE_MIN - 1e-9)
    holds = bool(stable and dist["tvd"] >= TONAL_TVD_MIN
                 and tonal >= TONAL_CONCENTRATION_MIN)
    return ("KEY HOLDS" if holds else "NO KEY"), {
        "modal_note": mode, "fifth": fifth,
        "tonal_concentration_pct": round(100.0 * tonal, 1),
        "stability_criteria_met": stable,
        "tvd": dist["tvd"],
    }


def _lcs_words(a, b):
    """Longest common subsequence of two word lists (order kept)."""
    m, n = len(a), len(b)
    if m == 0 or n == 0:
        return []
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m):
        for j in range(n):
            dp[i + 1][j + 1] = dp[i][j] + 1 if a[i] == b[j] else \
                max(dp[i][j + 1], dp[i + 1][j])
    out = []
    i, j = m, n
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            out.append(a[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return list(reversed(out))


def formula_coverage(bs, start, length, frame):
    """Share of one occurrence's notes accounted for by the frame
    words, matched greedily in order against the occurrence's
    touched words; a matched word contributes the A-G letters of
    its span that lie inside the window."""
    touched = bs.words_touched(start, length)
    words = [bs.units[ui][1][wi] for ui, wi in touched]
    fi = 0
    covered = 0
    end = start + length - 1
    for (ui, wi), w in zip(touched, words):
        if fi < len(frame) and w.lower() == frame[fi]:
            a, b = bs.word_spans[(ui, wi)]
            covered += max(0, min(b, end) - max(a, start) + 1)
            fi += 1
    return covered / length if length else 0.0


def control_maxima(bs, lengths, rng):
    """For each control family and each length L: the largest
    count of any repeated L-gram across N_CONTROLS shuffles."""
    words = [w for _, ws in bs.units for w in ws]
    letter_max = {L: 0 for L in lengths}
    word_max = {L: 0 for L in lengths}
    notes = list(bs.notes)
    for _ in range(N_CONTROLS):
        rng.shuffle(notes)
        s = "".join(notes)
        for L in lengths:
            c = Counter(s[i:i + L] for i in range(len(s) - L + 1))
            m = max((v for v in c.values() if v >= 2), default=0)
            letter_max[L] = max(letter_max[L], m)
        rng.shuffle(words)
        s2 = "".join(ch.upper() for w in words for ch in w
                     if ch.lower() in wba.AG)
        for L in lengths:
            c = Counter(s2[i:i + L] for i in range(len(s2) - L + 1))
            m = max((v for v in c.values() if v >= 2), default=0)
            word_max[L] = max(word_max[L], m)
    return letter_max, word_max


def test2_v2(bs):
    """Test 2' — the three sieves, as stated in the header."""
    reps = wba.maximal_repeats(bs.notes)
    rng = random.Random(CONTROL_SEED)
    prose_identical = 0
    prose_formula = 0
    pool = []   # (phrase, positions) surviving sieves (i) and (ii)
    for s, positions in reps.items():
        occ_words = []
        cores = set()
        for p in positions[:6]:
            cores.add(tuple(bs.core_words(p, len(s))))
            touched = bs.words_touched(p, len(s))
            occ_words.append([bs.units[ui][1][wi].lower()
                              for ui, wi in touched])
        if len(cores) == 1 and len(next(iter(cores))) > 0:
            prose_identical += 1
            continue
        frame = occ_words[0]
        for ow in occ_words[1:]:
            frame = _lcs_words(frame, ow)
        if frame and all(
                formula_coverage(bs, p, len(s), frame)
                >= FORMULA_COVERAGE_MIN for p in positions[:6]):
            prose_formula += 1
            continue
        pool.append((s, positions))
    # Sieve (iii) — controls, on the plausible-figure population.
    testable = [(s, ps) for s, ps in pool
                if len(s) >= 10 or len(ps) >= 5]
    survivors = []
    if testable:
        lengths = sorted({len(s) for s, _ in testable})
        letter_max, word_max = control_maxima(bs, lengths, rng)
        for s, ps in testable:
            if len(ps) > letter_max[len(s)] and \
                    len(ps) > word_max[len(s)]:
                label, txt = bs.span_text(ps[0], len(s))
                survivors.append({
                    "phrase": s, "length": len(s),
                    "occurrences": len(ps),
                    "letter_control_max": letter_max[len(s)],
                    "word_control_max": word_max[len(s)],
                    "first_source": {"at": label, "words": txt},
                })
    verdict = "MUSICAL PHRASE" if survivors else (
        "PROSE REPEATS ONLY" if reps else "NO 8+ REPEATS")
    return verdict, {
        "distinct_maximal_repeats": len(reps),
        "prose_identical_core": prose_identical,
        "prose_formula_coverage": prose_formula,
        "control_tested": len(testable),
        "survivors": survivors[:10],
    }


def main():
    run1 = json.loads((DATA / "run1_per_book.json").read_text())
    superscriptions = json.loads(
        (DATA / "psalm_superscriptions.json").read_text())
    index = wba.parse_pg10(wba.PG_PATH)
    books_out = {}
    tally = Counter()
    for _, _, book_list in wba.VOLUMES:
        for book in book_list:
            bs = wba.BookStream(book, index, superscriptions)
            r1 = run1["books"][book]
            dist = r1["distribution"]
            t3 = test3_v2(dist)
            drivers, _ = driver_letters(dist)
            t1, t1d = test1_v2(bs, dist, r1["key_detail"])
            t2, t2d = test2_v2(bs)
            books_out[book] = {
                "book": book, "volume": r1["volume"],
                "run1": {"test1": r1["test1_key"],
                         "test2": r1["test2_phrase"],
                         "test3": dist["test3"]},
                "test1_key": t1, "key_detail_v2": t1d,
                "key_detail": r1["key_detail"],
                "test2_phrase": t2, "phrase_detail_v2": t2d,
                "test3_distribution": t3,
                "driver_letters": drivers,
                "distribution": dist,
            }
            tally[("t1", t1)] += 1
            tally[("t2", t2)] += 1
            tally[("t3", t3)] += 1
            print(f"{book:16s} T1'={t1:9s} (conc "
                  f"{t1d['tonal_concentration_pct']:5.1f}%) "
                  f"T2'={t2:18s} surv={len(t2d['survivors'])} "
                  f"T3'={t3}")
    out = {"amendment": "run 2 — tests amended after calibration "
                        "against the sheets' verified samples; "
                        "run 1 preserved at data/run1_per_book.json",
           "books": books_out,
           "psalms_register": run1["psalms_register"],
           "gate": run1["gate"], "secondary_samples":
           run1["secondary_samples"], "corpus": run1["corpus"],
           "volumes": run1["volumes"], "bible": run1["bible"]}
    (DATA / "per_book.json").write_text(json.dumps(out, indent=1))
    print("\ntally:", dict(tally))
    return 0


if __name__ == "__main__":
    sys.exit(main())

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
