#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "No key is in the text, no rhythm is in the text, no
# barlines are in the text. The filter is the experiment." — the
# Method of the front sheets, WHOLE-BOOK ABC AUDIT (2026-12-02).
#
# PICATRIX_ABC_BATTERY.PY — Strike B, Arabic Scriptures Audit,
# Source 6: the house ABC extraction over the REACHABLE Picatrix
# corpus, by the method of record of
# ~/workspace/pontifex/research/whole-book-abc-audit/ — the A-G
# filter, and the three tests AS AMENDED by runs 2-3 of that audit
# (the amendments are inherited, not reinvented):
#   TEST 3' — distribution: verdict rides the EFFECT SIZE (total
#     variation distance from the English A-G reference), floor
#     0.10; chi-square printed as witness, never as verdict. The
#     corpora here ARE English (translations), so the English
#     reference is the correct control — stated on the face.
#   TEST 1' — key: stability (modal note modal in >= 2/3 of
#     segments) PLUS tonal concentration: the positive excess over
#     English expectation carried >= 1/2 by modal note + its fifth
#     (for finalis E, the pair E+B), with TVD >= 0.05.
#   TEST 2' — phrases: repeated substrings, sieved in order —
#     (i) identical word-core = prose; (ii) formula frame (one
#     word-frame covering >= 80% of occurrences = that formula at
#     shifting offsets); (iii) shuffle controls (10 letter-shuffles
#     + 10 word-shuffles of the corpus itself, seed 777; candidate
#     must beat the max control count); (iv) shared-vocabulary
#     sieve (words in >= 2 occurrences must cover >= 1/2 the
#     candidate's notes in every sampled occurrence).
# The conjunctive verdict is the sheets' own: BUILT only where all
# three tests pass in the same corpus; otherwise UNBUILT.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Anno V:xii e.n. (2026 e.v.) — strike date 2026-12-08.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM — THE CORPUS, PRINTED EXACTLY (the scope law: the
# verdict binds ONLY the portion weighed). Two portions were
# publicly reachable as machine text on 2026-12-08:
#   P1 — Hashem Atallah's English translation FROM THE ARABIC,
#     Vol. I (Prologue + Books I-II of the Ghaya), Ouroboros Press
#     2002, via archive.org item picatrix_201905, file
#     picatrix_djvu.txt (OCR text layer). SHA-256 computed at run.
#   P2 — Attrell & Porreca's English translation FROM PINGREE'S
#     LATIN, complete (Prologue + Books I-IV), Penn State UP 2019,
#     via archive.org item picatrix-a-medieval-treatise-on-astral-
#     magic, djvu.txt (OCR text layer). SHA-256 computed at run.
# NOT REACHED as machine text in this strike: the Arabic Ritter
# edition (1933) and Pingree's Latin edition (1986) — both stand
# as scanned PDFs at the Warburg Library Commons; no text layer
# was extracted, and NO Arabic-script or Latin corpus is claimed.
# The ABC filter reads Latin-alphabet letters, so it runs on the
# translations as seated; what it can find or refuse is a property
# of THESE portions, and the verdict is printed with that scope.
#
# MECHANISM — SEGMENTS. The Bible audit segmented by chapter.
# These OCR streams carry no reliable chapter map, so test 1'
# segments are 24 equal blocks of the note stream — a stated
# proxy, printed on the face of every test-1' number. Stability
# under a proxy segmentation is a weaker witness than under
# chapters; the concentration half of test 1' is segment-free and
# carries the verdict's weight, as it did in the audit of record.
#
# MECHANISM — TEST 2' POPULATION. Candidates: distinct substrings
# of length 12 occurring >= 3 times, length 10 occurring >= 5,
# length 8 occurring >= 8 (the audit of record's testable
# population, scaled to these stream lengths and stated before
# the run). Sieve (iii) controls are run on the top 40 candidates
# by occurrence count; survivors of all sieves are printed with
# their first sources for the accounting, as Appendix A did.
#
# DOCTRINE: a negative result at full size is the project's
# honour, not its embarrassment. Collisions print as collisions.
# =====================================================================

import hashlib
import json
import math
import random
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "corpus"
DATA = HERE / "data"

ENGLISH_FREQ = {"A": 8.17, "B": 1.49, "C": 2.78, "D": 4.25,
                "E": 12.70, "F": 2.23, "G": 2.02}
LETTERS = "ABCDEFG"
TVD_FLOOR = 0.10          # test 3' verdict floor (run-2 amendment)
CONC_MIN = 0.50           # test 1' E+B excess concentration floor
TVD_KEY_MIN = 0.05        # test 1' TVD floor
SEGMENTS = 24             # proxy segmentation for test 1'
SEED = 777                # the audit of record's shuffle seed

PORTIONS = [
    ("P1_atallah_vol1_from_arabic", CORPUS / "atallah_vol1.txt"),
    ("P2_attrell_porreca_from_latin", CORPUS / "attrell_porreca_djvu.txt"),
]


def load_stream(path):
    """Return (raw_text, note_stream, word_notes) where word_notes
    is a list of (word, its A-G note substring) in text order, so
    any note index maps back to its source words."""
    raw = path.read_text(encoding="utf-8", errors="replace")
    words = re.findall(r"[A-Za-z]+", raw)
    word_notes = []
    stream_parts = []
    for w in words:
        notes = "".join(c for c in w.upper() if c in LETTERS)
        word_notes.append((w, notes))
        stream_parts.append(notes)
    return raw, "".join(stream_parts), word_notes


def distribution(stream):
    """Test 3': counts, percentages, TVD, chi-square witness."""
    n = len(stream)
    counts = Counter(stream)
    total_ref = sum(ENGLISH_FREQ.values())
    ref = {k: v / total_ref for k, v in ENGLISH_FREQ.items()}
    obs = {k: counts.get(k, 0) / n for k in LETTERS}
    tvd = 0.5 * sum(abs(obs[k] - ref[k]) for k in LETTERS)
    chi2 = sum((counts.get(k, 0) - ref[k] * n) ** 2 / (ref[k] * n)
               for k in LETTERS)
    # chi-square survival, df=6, via regularized gamma (witness only)
    x = chi2 / 2.0
    p = math.exp(-x) * (1 + x + x * x / 2.0)  # df=6 closed form
    verdict = "NOT ENGLISH" if tvd >= TVD_FLOOR else "ENGLISH FREQUENCY"
    return {"n": n, "counts": {k: counts.get(k, 0) for k in LETTERS},
            "pct": {k: round(100 * obs[k], 1) for k in LETTERS},
            "tvd": round(tvd, 4), "chi2": round(chi2, 1),
            "p_witness": p, "verdict": verdict, "_obs": obs, "_ref": ref}


def test1(stream, dist):
    """Test 1': segment stability (proxy segments) + E+B excess
    concentration. Modal note and its fifth in the A-G cycle."""
    n = len(stream)
    modal = max(LETTERS, key=lambda k: dist["counts"][k])
    seg_len = n // SEGMENTS
    modal_segs = 0
    for i in range(SEGMENTS):
        seg = stream[i * seg_len:(i + 1) * seg_len] if i < SEGMENTS - 1 \
            else stream[i * seg_len:]
        if Counter(seg).most_common(1)[0][0] == modal:
            modal_segs += 1
    idx = LETTERS.index(modal)
    fifth = LETTERS[(idx + 4) % 7]  # fifth above in the 7-cycle
    obs, ref = dist["_obs"], dist["_ref"]
    pos_excess = sum(max(0.0, obs[k] - ref[k]) for k in LETTERS)
    pair_excess = (max(0.0, obs[modal] - ref[modal])
                   + max(0.0, obs[fifth] - ref[fifth]))
    conc = pair_excess / pos_excess if pos_excess > 0 else 0.0
    holds = (modal_segs >= math.ceil(SEGMENTS * 2 / 3)
             and conc >= CONC_MIN and dist["tvd"] >= TVD_KEY_MIN)
    return {"modal": modal, "fifth": fifth,
            "modal_segments": f"{modal_segs}/{SEGMENTS}",
            "concentration_pct": round(100 * conc, 1),
            "verdict": "KEY HOLDS" if holds else "NO KEY"}


def word_core(stream, word_notes, start, length):
    """The full-word core of an occurrence: walk the word map to
    the words the occurrence's notes came from; strip the leading
    and trailing partial words (the audit of record's rule)."""
    # Build cumulative note offsets once per call is too slow; the
    # caller passes a prebuilt offset list instead. See test2.
    raise NotImplementedError


def test2(stream, word_notes, raw_words_lower):
    """Test 2': candidate repeats + sieves (i)-(iv). Returns the
    stage tallies and the survivors with first sources."""
    # note-offset map: offsets[i] = stream index where word i's
    # notes begin; word_at(pos) via bisect.
    import bisect
    offsets = []
    pos = 0
    for _, notes in word_notes:
        offsets.append(pos)
        pos += len(notes)

    def occurrence_words(start, length):
        i = bisect.bisect_right(offsets, start) - 1
        out = []
        covered = 0
        j = i
        while j < len(word_notes) and covered < length:
            out.append(j)
            covered += len(word_notes[j][1])
            j += 1
        return out  # word indices touched, partials included

    def core_of(start, length):
        idxs = occurrence_words(start, length)
        if len(idxs) <= 2:
            return tuple(word_notes[i][0].lower() for i in idxs)
        return tuple(word_notes[i][0].lower() for i in idxs[1:-1])

    # Candidate population (stated in the header, before the run).
    pops = [(12, 3), (10, 5), (8, 8)]
    candidates = {}  # phrase -> [start positions]
    for length, min_occ in pops:
        grams = {}
        for i in range(len(stream) - length + 1):
            g = stream[i:i + length]
            grams.setdefault(g, []).append(i)
        for g, starts in grams.items():
            if len(starts) >= min_occ and g not in candidates:
                candidates[g] = starts
    total_found = len(candidates)

    # Sieve (i): identical word-core everywhere = prose outright.
    after_i = {}
    prose_i = 0
    cores_cache = {}
    for g, starts in candidates.items():
        cores = [core_of(s, len(g)) for s in starts]
        cores_cache[g] = cores
        if len(set(cores)) <= 1:
            prose_i += 1
        else:
            after_i[g] = starts

    # Sieve (ii): formula frame — LCS-based frame coverage >= 80%
    # of occurrences (approximation of record: the most common
    # core, as a subsequence frame, covering the occurrences).
    def lcs_len(a, b):
        dp = [0] * (len(b) + 1)
        for x in a:
            prev = 0
            for j, y in enumerate(b):
                cur = dp[j + 1]
                dp[j + 1] = prev + 1 if x == y else max(dp[j + 1], dp[j])
                prev = cur
        return dp[-1]

    after_ii = {}
    prose_ii = 0
    for g, starts in after_i.items():
        cores = cores_cache[g]
        frame = Counter(cores).most_common(1)[0][0]
        if not frame:
            after_ii[g] = starts
            continue
        covered = 0
        for c in cores:
            if lcs_len(frame, c) >= 0.8 * max(len(frame), 1) and \
               lcs_len(frame, c) >= 0.8 * max(len(c), 1):
                covered += 1
        if covered / len(cores) >= 0.8:
            prose_ii += 1
        else:
            after_ii[g] = starts

    # Sieve (iii): shuffle controls on the top 40 by count.
    rng = random.Random(SEED)
    letters = list(stream)
    word_seq = [n for _, n in word_notes if n]
    top = sorted(after_ii.items(), key=lambda kv: -len(kv[1]))[:40]
    survivors_iii = {}
    prose_iii = 0
    for g, starts in top:
        L = len(g)
        max_ctrl = 0
        for _ in range(10):
            sh = letters[:]
            rng.shuffle(sh)
            s = "".join(sh)
            max_ctrl = max(max_ctrl, s.count(g))
        for _ in range(10):
            ws = word_seq[:]
            rng.shuffle(ws)
            s = "".join(ws)
            max_ctrl = max(max_ctrl, s.count(g))
        if len(starts) > max_ctrl:
            survivors_iii[g] = (starts, max_ctrl)
        else:
            prose_iii += 1
    untested_iii = len(after_ii) - len(top)

    # Sieve (iv): shared vocabulary — words in >= 2 occurrences
    # must cover >= 1/2 the candidate's notes in every sampled
    # occurrence (first 5 sampled).
    final = []
    prose_iv = 0
    for g, (starts, max_ctrl) in survivors_iii.items():
        occ_words = [occurrence_words(s, len(g)) for s in starts[:5]]
        freq = Counter()
        for ow in occ_words:
            for wi in set(ow):
                freq[wi] += 1
        shared = {wi for wi, c in freq.items() if c >= 2}
        ok = True
        for ow in occ_words:
            covered = sum(len(word_notes[wi][1]) for wi in ow
                          if wi in shared)
            if covered < 0.5 * len(g):
                ok = False
                break
        if ok:
            first = starts[0]
            ow = occurrence_words(first, len(g))
            src = " ".join(word_notes[i][0] for i in ow)
            final.append({"phrase": g, "len": len(g),
                          "occ": len(starts), "max_control": max_ctrl,
                          "first_source": src})
        else:
            prose_iv += 1

    return {"distinct_candidates": total_found,
            "sieve_i_prose": prose_i, "sieve_ii_prose": prose_ii,
            "sieve_iii_tested": len(top), "sieve_iii_prose": prose_iii,
            "sieve_iii_untested": untested_iii,
            "sieve_iv_prose": prose_iv, "survivors": final}


def main():
    DATA.mkdir(parents=True, exist_ok=True)
    report = {}
    for name, path in PORTIONS:
        raw, stream, word_notes = load_stream(path)
        sha = hashlib.sha256(path.read_bytes()).hexdigest()
        dist = distribution(stream)
        t1 = test1(stream, dist)
        t2 = test2(stream, word_notes,
                   [w.lower() for w, _ in word_notes])
        built = (dist["verdict"] == "NOT ENGLISH"
                 and t1["verdict"] == "KEY HOLDS"
                 and len(t2["survivors"]) > 0)
        report[name] = {
            "file": path.name, "sha256": sha,
            "chars": len(raw), "words": len(raw.split()),
            "notes": dist["n"], "pct": dist["pct"],
            "tvd": dist["tvd"], "chi2": dist["chi2"],
            "test3": dist["verdict"], "test1": t1,
            "test2": {k: v for k, v in t2.items() if k != "survivors"},
            "survivors": t2["survivors"],
            "verdict": "BUILT" if built else "UNBUILT",
        }
        r = report[name]
        print("=" * 72)
        print(f"PORTION {name} — {path.name}")
        print(f"  sha256 {sha}")
        print(f"  chars {r['chars']}  words {r['words']}  "
              f"A-G notes {r['notes']}")
        print(f"  distribution {r['pct']}  TVD {r['tvd']}  "
              f"chi2 {r['chi2']} (witness)")
        print(f"  TEST 3': {r['test3']}")
        print(f"  TEST 1': {t1['verdict']} — modal {t1['modal']}, "
              f"fifth {t1['fifth']}, segments {t1['modal_segments']}, "
              f"{t1['modal']}+{t1['fifth']} concentration "
              f"{t1['concentration_pct']}%")
        print(f"  TEST 2': {t2['distinct_candidates']} distinct "
              f"candidates; sieve(i) prose {t2['sieve_i_prose']}; "
              f"sieve(ii) prose {t2['sieve_ii_prose']}; sieve(iii) "
              f"tested {t2['sieve_iii_tested']}, prose "
              f"{t2['sieve_iii_prose']}, untested "
              f"{t2['sieve_iii_untested']}; sieve(iv) prose "
              f"{t2['sieve_iv_prose']}; SURVIVORS "
              f"{len(t2['survivors'])}")
        for s in t2["survivors"]:
            print(f"    SURVIVOR {s['phrase']} len {s['len']} "
                  f"occ {s['occ']} maxctrl {s['max_control']} — "
                  f"first source: {s['first_source']}")
        print(f"  CONJUNCTIVE VERDICT (this portion only): "
              f"{r['verdict']}")
    (DATA / "abc_results.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False))
    print("\nResults written to data/abc_results.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# 93 — Live, Love, and let Love, Live.
