#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# NATIVE_TONGUE_ABC.PY — the Native-Tongue Notation Test battery.
# Commissioned by Johnathan 'Qasparr' Monroe, 2026-12-08 17:35 EST:
# "Maybe thats the problem ABC their OWN Tongue? Perhaps the
# Notations hit differently?" Every Arabic/Coptic verdict of the
# Arabic Scriptures Audit Program ran through a Latin-shaped
# instrument at some coordinate: a first-seven-letters filter
# (Arabic Bible, Coptic Thomas), the abjad-cyclic seat alone
# (Quran, Suhuf micro-corpus), or the Latin A-G filter over a
# translation layer (Hadith seat, Barnabas, Picatrix). This battery
# builds the test in each tongue's own notation and re-runs the
# program's corpora as seated. Method tier: CONSTRUCTED (the
# method is the desk's construction, printed whole, before the run).
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-08 e.v., Moon 10 / Day 12 of 28, Anno V:xii e.n. — the
# face as struck by this program's sibling batteries for this date;
# the house date mechanism (skyfield/DE421) was not importable in
# this run shell, so no new face is struck here (the Barnabas
# battery's precedent: no face invented).
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# ---------------------------------------------------------------------
# THE MAPPING LAW (printed whole, with reasoning, before any run)
# ---------------------------------------------------------------------
# The house battery of record (THE WHOLE-BOOK ABC AUDIT, 1611) kept
# the letters A-G of English and read them as notes. Two native
# arms replace that single Latin-shaped instrument; the arms are
# never merged into one verdict.
#
# ARM 1 — ORDER. The tongue's own canonical letter order is dealt
# cyclically onto the seven diatonic seats: the n-th letter of the
# order takes seat (n-1) mod 7. EVERY letter of the tongue sounds;
# nothing is filtered out. Reasoning: the order is the tongue's
# own — for Arabic, the abjad order (ا ب ج د هـ و ز ح ط ي ك ل م ن س
# ع ف ص ق ر ش ت ث خ ذ ض ظ غ), whose head is the ancestor of the
# Greek and Latin orders themselves; for Coptic, its alphabet
# order (the Greek-derived letters in their Greek sequence, then
# the Demotic-derived letters at their seated positions: ϣ ϥ ϩ ϧ
# ϫ ϭ ϯ); for the Latin-tongued layers, the Latin alphabet order.
# For Arabic, ARM 1 is identical by construction to the Quran
# battery's abjad-cyclic seat — where this battery re-runs a
# corpus that battery already ran, ARM 1 is a REPRODUCTION, and it
# is printed as such; the new water is ARM 2 and the corpora the
# cyclic seat never touched (the Arabic Bible entire, the Arabic
# Bukhari, the full Coptic alphabet, the Kubra).
#
# ARM 2 — VALUE. Each letter is seated by its value in the
# tongue's own number system: seat = (value - 1) mod 7, the value
# counted in sevens from the first seat. Arabic: the abjad values
# (ا 1 ... غ 1000). Coptic: the Milesian values its letters carry
# from Greek (ⲁ 1 ... ⲱ 800); the Demotic-derived letters carry
# NO Greek seat (the Nag Hammadi battery's ruling, carried entire)
# — in ARM 2 they are unseated: dropped, and their count printed,
# never assigned an invented value. Latin layers: the Latin
# ordinal (A=1 ... Z=26), the house's Latin bank.
#
# THE TESTS — identical in form to the house machinery of record
# (whole_book_abc_audit.py run 3 and the Quran battery's calibrated
# forms, reused, not re-invented):
#   TEST 3' (distribution): the unit's note distribution against
#   the tongue's OWN letter frequency, pushed through the arm —
#   Arabic: the published general-Arabic table (Intellaren counts;
#   the Quran battery's folded table, reused); Coptic: the UD
#   Coptic-Scriptorium treebank counted by this desk over the full
#   alphabet (58,974 tokens, 147,568 letters; counts seated at
#   coptic_baseline_counts.json beside this battery, and they
#   reproduce the sibling battery's seven-letter counts exactly);
#   Latin layers: the standard English letter-frequency table.
#   A unit reads NOT <TONGUE> FREQUENCY only if chi-square
#   p < 0.05/n_units (Bonferroni, printed per corpus) AND TVD >=
#   0.10. Chi-square is a witness; the effect size carries it.
#   TEST 1' (key): segments at the corpus's own grain (ayahs in a
#   surah, chapters in a book, kitabs' hadiths, logia, chapters,
#   pages/blocks as each loader prints). A KEY HOLDS only if the
#   whole-unit modal note is modal in >= 2/3 of segments, its
#   share >= 20%, TVD >= 0.05, AND >= 50% of the unit's positive
#   excess over the tongue's expectation is carried by the modal
#   note and its fifth in the A-G cycle.
#   TEST 2 (phrases): maximal repeated substrings length >= 8,
#   sieved in the precedent's order: (i) identical full-word core
#   in every occurrence -> PROSE; (ii) formula frame (LCS of the
#   occurrences' core word lists) covering >= 80% of the phrase's
#   notes in every sampled occurrence -> PROSE; (iii) controls —
#   the testable population (length >= 10, or 8-9 with >= 5
#   occurrences) must out-recur, for its length, the largest
#   repeat count in EACH of 10 letter-shuffles and 10 word-shuffles
#   of its own unit (seed 777); (iv) shared vocabulary — words
#   appearing in >= 2 occurrences must carry >= 50% of the notes
#   in every sampled occurrence, else word-carried PROSE.
#   Survivors are printed with their sources for accounting.
#   THE CONJUNCTION (the sheets' rule): BUILT only where all
#   three tests pass in the same unit. Verdicts print per arm per
#   unit and per arm per corpus; the arms never merge.
#
# NORMALIZATION (published, never silent): Arabic — the Quran
# battery's rules entire (diacritics and tatweel stripped; U+0670
# dagger alif counts as ا; آ أ إ ٱ ى -> ا, ة -> ه, ؤ -> و, ئ -> ي;
# ء alone dropped, no seat among the 28). Coptic — combining
# marks (category Mn) stripped; editorial [] {} removed, letters
# kept; U+FFFD dropped; case folded. Latin layers — words by the
# precedent's WORD_RE; letters case-folded.
#
# HOUSE RULE: TRVVTH BUILT vs UNBUILT — RAW == RECONSTRUCTED —
# Synergy Not Argument. ADMITTED does not mean ATTESTED. A clean
# collision is printed as a collision, not a hit. Per-unit note
# streams for both arms are published under streams/ beside this
# battery, so every number below is reconstructible.
# =====================================================================

import hashlib
import json
import math
import random
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent                                   # arabic-scriptures-audit/
RESEARCH = BASE.parent                               # pontifex/research/
sys.path.insert(0, str(RESEARCH / "whole-book-abc-audit"))
sys.path.insert(0, str(BASE / "quran"))
import whole_book_abc_audit as wba                   # chi2_sf, maximal_repeats
import pontifex_abc_battery as qb                    # Arabic tables/machinery

NOTES = "ABCDEFG"
FIFTH = {"A": "E", "B": "F", "C": "G", "D": "A", "E": "B",
         "F": "C", "G": "D"}
TVD_FLOOR = 0.10
TONAL_TVD_MIN = 0.05
TONAL_CONC_MIN = 0.50
FORMULA_COV_MIN = 0.80
SHARED_COV_MIN = 0.50
CONTROL_SEED = 777
N_CONTROLS = 10

chi2_sf = wba.chi2_sf
maximal_repeats = wba.maximal_repeats
# The precedent's own copy of maximal_repeats raises the recursion
# limit inside itself (long verbatim chains recurse by length);
# wba's module copy relies on the caller. The Arabic Bukhari's
# isnad chains are the deepest repeats in the program — the limit
# and the main thread's stack are raised here, before any run.
sys.setrecursionlimit(300000)

# ---------------------------------------------------------------------
# The arms
# ---------------------------------------------------------------------
ABJAD_ORDER = qb.ABJAD_ORDER
ABJAD = qb.ABJAD

COPTIC_ORDER = ["ⲁ", "ⲃ", "ⲅ", "ⲇ", "ⲉ", "ⲍ", "ⲏ", "ⲑ", "ⲓ", "ⲕ",
                "ⲗ", "ⲙ", "ⲛ", "ⲝ", "ⲟ", "ⲡ", "ⲣ", "ⲥ", "ⲧ", "ⲩ",
                "ⲫ", "ⲭ", "ⲯ", "ⲱ",
                "ϣ", "ϥ", "ϩ", "ϧ", "ϫ", "ϭ", "ϯ"]
COPTIC_VALUES = {"ⲁ": 1, "ⲃ": 2, "ⲅ": 3, "ⲇ": 4, "ⲉ": 5, "ⲍ": 7,
                 "ⲏ": 8, "ⲑ": 9, "ⲓ": 10, "ⲕ": 20, "ⲗ": 30, "ⲙ": 40,
                 "ⲛ": 50, "ⲝ": 60, "ⲟ": 70, "ⲡ": 80, "ⲣ": 100,
                 "ⲥ": 200, "ⲧ": 300, "ⲩ": 400, "ⲫ": 500, "ⲭ": 600,
                 "ⲯ": 700, "ⲱ": 800}   # Demotic letters: no seat

LATIN_ORDER = [chr(c) for c in range(ord("A"), ord("Z") + 1)]
LATIN_VALUES = {ch: i + 1 for i, ch in enumerate(LATIN_ORDER)}

ENGLISH_FREQ = {"A": 8.17, "B": 1.49, "C": 2.78, "D": 4.25,
                "E": 12.70, "F": 2.23, "G": 2.02, "H": 6.09,
                "I": 6.97, "J": 0.15, "K": 0.77, "L": 4.03,
                "M": 2.41, "N": 6.75, "O": 7.51, "P": 1.93,
                "Q": 0.10, "R": 5.99, "S": 6.33, "T": 9.06,
                "U": 2.76, "V": 0.98, "W": 2.36, "X": 0.15,
                "Y": 1.97, "Z": 0.07}


def order_map(order):
    """ARM 1: deal a canonical order cyclically onto A-G."""
    return {ch: NOTES[i % 7] for i, ch in enumerate(order)}


def value_map(values):
    """ARM 2: seat = (value - 1) mod 7; unseated letters absent."""
    return {ch: NOTES[(v - 1) % 7] for ch, v in values.items()}


def reference_notes(freq_by_letter, mapping):
    """A tongue's letter-frequency table pushed through an arm."""
    total = sum(freq_by_letter.values())
    ref = {n: 0.0 for n in NOTES}
    for ch, pct in freq_by_letter.items():
        if ch in mapping:
            ref[mapping[ch]] += pct / total
    return ref


ARABIC_FREQ = qb.ARABIC_FREQ_RAW                     # folded, percent
COPTIC_FREQ = {ch: n for ch, n in json.loads(
    (HERE / "coptic_baseline_counts.json").read_text(encoding="utf-8")
)["counts"].items()}

ARMS = {
    "arabic": {
        "arm1": order_map(ABJAD_ORDER),
        "arm2": value_map(ABJAD),
        "freq": ARABIC_FREQ,
        "tongue": "ARABIC",
    },
    "coptic": {
        "arm1": order_map(COPTIC_ORDER),
        "arm2": value_map(COPTIC_VALUES),
        "freq": COPTIC_FREQ,
        "tongue": "COPTIC",
    },
    "latin": {
        "arm1": order_map(LATIN_ORDER),
        "arm2": value_map(LATIN_VALUES),
        "freq": ENGLISH_FREQ,
        "tongue": "ENGLISH",
    },
}

# ---------------------------------------------------------------------
# The stream — one unit's notes with word provenance, per arm.
# Words arrive as letter-strings in the tongue's alphabet (the
# loaders normalize); the mapping turns letters into notes.
# ---------------------------------------------------------------------
class UnitStream:
    def __init__(self, segments, mapping):
        """segments: [(seg_label, [letter-words])] in reading order."""
        self.segments_in = segments
        self.units = []            # (label, [words]) flattened
        self.notes = []
        self.note_unit, self.note_word = [], []
        self.word_spans = {}
        self.seg_spans = {}
        for si, (label, words) in enumerate(segments):
            start = len(self.notes)
            self.units.append((label, words))
            for wi, w in enumerate(words):
                wn = "".join(mapping[ch] for ch in w if ch in mapping)
                if wn:
                    self.word_spans[(si, wi)] = (
                        len(self.notes), len(self.notes) + len(wn) - 1)
                for note in wn:
                    self.notes.append(note)
                    self.note_unit.append(si)
                    self.note_word.append(wi)
            self.seg_spans[si] = (start, len(self.notes))
        self.notes = "".join(self.notes)
        self.seg_streams = [self.notes[a:b] for a, b in
                            (self.seg_spans[i]
                             for i in range(len(segments)))]

    def words_touched(self, start, length):
        out = []
        for p in range(start, start + length):
            key = (self.note_unit[p], self.note_word[p])
            if not out or out[-1] != key:
                out.append(key)
        return out

    def core_words(self, start, length):
        end = start + length - 1
        core = []
        for ui, wi in self.words_touched(start, length):
            if (ui, wi) in self.word_spans:
                a, b = self.word_spans[(ui, wi)]
                if a >= start and b <= end:
                    core.append(self.units[ui][1][wi])
        return core

    def touched_words(self, start, length):
        return [self.units[ui][1][wi]
                for ui, wi in self.words_touched(start, length)]

    def span_text(self, start, length):
        touched = self.words_touched(start, length)
        words = [self.units[ui][1][wi] for ui, wi in touched]
        return self.units[touched[0][0]][0], " ".join(words)


# ---------------------------------------------------------------------
# The tests (the calibrated forms, generalized over tongue and arm)
# ---------------------------------------------------------------------
def distribution(stream, ref, tongue, p_max):
    c = Counter(stream)
    n = len(stream)
    pct = {L: (100.0 * c.get(L, 0) / n if n else 0.0) for L in NOTES}
    chi2, tvd = 0.0, 0.0
    for L in NOTES:
        exp = ref[L] * n
        if exp > 0:
            chi2 += (c.get(L, 0) - exp) ** 2 / exp
        tvd += abs((c.get(L, 0) / n if n else 0.0) - ref[L])
    tvd /= 2.0
    p = chi2_sf(chi2, 6) if n else 1.0
    not_freq = bool(p < p_max and tvd >= TVD_FLOOR)
    return {"notes": n, "counts": {L: c.get(L, 0) for L in NOTES},
            "pct": {L: round(pct[L], 1) for L in NOTES},
            "chi2": round(chi2, 2), "chi2_p": p, "tvd": round(tvd, 4),
            "test3": f"NOT {tongue} FREQUENCY" if not_freq
                     else f"{tongue} FREQUENCY"}


def test_key(seg_streams, stream, dist, ref):
    """Test 1' — stability plus tonic/fifth excess concentration."""
    whole = Counter(stream)
    mode, mode_n = whole.most_common(1)[0]
    share = mode_n / len(stream) if stream else 0.0
    agree = sum(1 for s in seg_streams
                if s and Counter(s).most_common(1)[0][0] == mode)
    seg_frac = agree / len(seg_streams) if seg_streams else 0.0
    devs = {L: (dist["pct"][L] / 100.0 - ref[L]) for L in NOTES}
    positive = sum(max(0.0, d) for d in devs.values())
    fifth = FIFTH[mode]
    tonal = ((max(0.0, devs[mode]) + max(0.0, devs[fifth])) / positive
             if positive > 0 else 0.0)
    stable = seg_frac >= 2.0 / 3.0 and share >= 0.20
    holds = bool(stable and dist["tvd"] >= TONAL_TVD_MIN
                 and tonal >= TONAL_CONC_MIN)
    return ("KEY HOLDS" if holds else "NO KEY"), {
        "modal_note": mode, "fifth": fifth,
        "modal_share_pct": round(100.0 * share, 1),
        "segments": len(seg_streams),
        "segment_agreement_pct": round(100.0 * seg_frac, 1),
        "tonal_concentration_pct": round(100.0 * tonal, 1),
        "stability_criteria_met": stable, "tvd": dist["tvd"]}


def _lcs_words(a, b):
    m, n = len(a), len(b)
    if m == 0 or n == 0:
        return []
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m):
        for j in range(n):
            dp[i + 1][j + 1] = dp[i][j] + 1 if a[i] == b[j] else \
                max(dp[i][j + 1], dp[i + 1][j])
    out, i, j = [], m, n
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


def formula_coverage(ss, start, length, frame):
    """Share of one occurrence's notes covered by frame words,
    matched greedily in order over the occurrence's touched words
    (the Quran battery's mechanism, word identity = letter-string)."""
    touched = ss.words_touched(start, length)
    fi, covered, end = 0, 0, start + length - 1
    for (ui, wi) in touched:
        w = ss.units[ui][1][wi]
        if fi < len(frame) and w == frame[fi]:
            if (ui, wi) in ss.word_spans:
                a, b = ss.word_spans[(ui, wi)]
                covered += max(0, min(b, end) - max(a, start) + 1)
            fi += 1
    return covered / length if length else 0.0


def _max_gram_counts_exact(s, lengths):
    """Exact per-length maxima of repeated L-gram counts (the
    original Counter form; kept as the fallback and the court of
    appeal for the fast path below)."""
    out = {}
    for L in lengths:
        c = Counter(s[i:i + L] for i in range(len(s) - L + 1))
        out[L] = max((v for v in c.values() if v >= 2), default=0)
    return out


def _max_gram_counts(s, lengths):
    """The same maxima as _max_gram_counts_exact, computed by a
    polynomial hash in the uint64 ring (numpy-vectorized).
    ENGINE UPKEEP, printed: the Counter form costs one full pass
    per length per shuffle — over a ~1M-note unit with 42 testable
    lengths and 20 controls that is ~10^9 substring operations,
    and the Shams and Hadith runs died by SIGTERM inside it. The
    hash form: with P[j] = sum_{k<j} code[k]·B^k (ring arithmetic,
    B = 31, odd, hence invertible mod 2^64), the window hash
    V[i] = sum_{k<L} code[i+k]·B^k equals
    (P[i+L] − P[i]) · (B^-1)^i — three cumprod/cumsum passes build
    every power once, then each length costs one vector pass.
    Every (stream, length) maximum is VERIFIED exactly before
    use: a position achieving the hashed maximum is extracted,
    its string counted exactly, and any bucket whose size
    disagrees with the exact count of its string (a hash
    collision) falls back to the exact Counter for that length —
    so the returned maxima are the exact maxima, not hashed
    approximations. Equivalence was proven on two completed
    corpora before this path was trusted (Barnabas + Picatrix:
    control maxima and survivor sets identical, both arms)."""
    try:
        import numpy as np
    except Exception:
        return _max_gram_counts_exact(s, lengths)
    n = len(s)
    if n == 0:
        return {L: 0 for L in lengths}
    with np.errstate(all="ignore"):
        codes = np.frombuffer(
            s.encode("ascii"), dtype=np.uint8).astype(np.uint64)
        B = np.uint64(31)
        powB = np.empty(n + 1, dtype=np.uint64)
        powB[0] = 1
        np.cumprod(np.full(n, B, dtype=np.uint64), out=powB[1:])
        # B^-1 mod 2^64 by Newton iteration (B odd => a unit)
        binv = 1
        for _ in range(6):
            binv = (binv * (2 - 31 * binv)) % (1 << 64)
        powBinv = np.empty(n + 1, dtype=np.uint64)
        powBinv[0] = 1
        np.cumprod(np.full(n, np.uint64(binv), dtype=np.uint64),
                   out=powBinv[1:])
        P = np.empty(n + 1, dtype=np.uint64)
        P[0] = 0
        np.cumsum(codes * powB[:n], out=P[1:])
        out = {}
        for L in lengths:
            if n - L + 1 <= 0:
                out[L] = 0
                continue
            V = (P[L:] - P[:n - L + 1]) * powBinv[:n - L + 1]
            vals, counts = np.unique(V, return_counts=True)
            m = int(counts.max()) if len(counts) else 0
            if m < 2:
                out[L] = 0
                continue
            pos = int(np.argmax(counts))
            bucket = np.flatnonzero(V == vals[pos])
            cand = s[int(bucket[0]):int(bucket[0]) + L]
            if s.count(cand) == m and len(bucket) == m:
                out[L] = m
            else:
                out[L] = _max_gram_counts_exact(s, [L])[L]
    return out


def control_maxima(ss, lengths, rng):
    """Largest repeat count per length in 10 letter-shuffles and
    10 word-shuffles of the unit's own matter (seed 777)."""
    # note-words in reading order, rebuilt from the word spans:
    words = []
    for (ui, wi), (a, b) in sorted(ss.word_spans.items()):
        words.append(ss.notes[a:b + 1])
    letter_max = {L: 0 for L in lengths}
    word_max = {L: 0 for L in lengths}
    notes = list(ss.notes)
    for _ in range(N_CONTROLS):
        rng.shuffle(notes)
        s = "".join(notes)
        got = _max_gram_counts(s, lengths)
        for L in lengths:
            letter_max[L] = max(letter_max[L], got[L])
    for _ in range(N_CONTROLS):
        ws = words[:]
        rng.shuffle(ws)
        s = "".join(ws)
        got = _max_gram_counts(s, lengths)
        for L in lengths:
            word_max[L] = max(word_max[L], got[L])
    return letter_max, word_max


def shared_vocab_coverage(ss, positions, length):
    """Sieve (iv): per sampled occurrence, the share of notes
    carried by words appearing in at least two occurrences."""
    occ_words = []
    freq = Counter()
    for p in positions[:6]:
        ws = ss.touched_words(p, length)
        occ_words.append((p, ws))
        for w in set(ws):
            freq[w] += 1
    shared = {w for w, k in freq.items() if k >= 2}
    covs = []
    for p, ws in occ_words:
        touched = ss.words_touched(p, length)
        end = p + length - 1
        covered = 0
        for (ui, wi), w in zip(touched, ws):
            if w in shared and (ui, wi) in ss.word_spans:
                a, b = ss.word_spans[(ui, wi)]
                covered += max(0, min(b, end) - max(a, p) + 1)
        covs.append(covered / length if length else 0.0)
    return covs


def test_phrases(ss):
    """Test 2 entire: maximal repeats through sieves (i)-(iv)."""
    reps = maximal_repeats(ss.notes)
    n_ident = n_formula = 0
    testable = []
    for s, positions in reps.items():
        cores = {tuple(ss.core_words(p, len(s))) for p in positions}
        if len(cores) == 1 and len(next(iter(cores))) > 0:
            n_ident += 1
            continue
        core_lists = [ss.core_words(p, len(s)) for p in positions[:20]]
        frame = core_lists[0]
        for cl in core_lists[1:]:
            frame = _lcs_words(frame, cl)
        if frame and all(formula_coverage(ss, p, len(s), frame)
                         >= FORMULA_COV_MIN for p in positions[:20]):
            n_formula += 1
            continue
        if len(s) >= 10 or (len(s) >= 8 and len(positions) >= 5):
            testable.append((s, positions))
    survivors3 = []
    if testable:
        rng = random.Random(CONTROL_SEED)
        lengths = sorted({len(s) for s, _ in testable})
        lmax, wmax = control_maxima(ss, lengths, rng)
        for s, positions in testable:
            if len(positions) > lmax[len(s)] and \
               len(positions) > wmax[len(s)]:
                survivors3.append((s, positions))
    survivors4, n_carried = [], 0
    for s, positions in survivors3:
        covs = shared_vocab_coverage(ss, positions, len(s))
        if covs and all(c >= SHARED_COV_MIN for c in covs):
            n_carried += 1
        else:
            survivors4.append((s, positions))
    detail_survivors = []
    for s, positions in survivors4:
        label, txt = ss.span_text(positions[0], len(s))
        detail_survivors.append({
            "phrase": s, "length": len(s),
            "occurrences": len(positions),
            "first_source": f"{label} — {txt}"})
    verdict = "MUSICAL PHRASE" if survivors4 else (
        "PROSE REPEATS ONLY" if reps else "NO 8+ REPEATS")
    return verdict, {
        "distinct_maximal_repeats": len(reps),
        "sieve_i_identical_core": n_ident,
        "sieve_ii_formula_coverage": n_formula,
        "testable_after_i_ii": len(testable),
        "sieve_iii_control_survivors": len(survivors3),
        "sieve_iv_word_carried": n_carried,
        "survivors": detail_survivors}


# ---------------------------------------------------------------------
# Corpus loaders — every corpus as seated by its own audit; the
# editions are NOT re-fetched (the Shams OCR layer, reached by the
# sibling audit only as a citation, was seated by this battery from
# the same archive.org item the sibling audit cites — its fetch is
# printed in the addendum as a parting of reach, not of text).
# A loader returns {"tongue":..., "scope":..., "units":[...]} with
# each unit {"label":..., "segments":[(seg_label, [letter-words])]}.
# ---------------------------------------------------------------------
def arabic_words(text):
    return [w for w in (qb.normalize_word(tok) for tok in text.split())
            if w]


def load_quran():
    sha, surahs = qb.load_corpus()
    units = []
    for s in surahs:
        segs = [(label, [w for w in (qb.normalize_word(t)
                                     for t in words) if w])
                for label, words in s["ayahs"]]
        units.append({"label": f"Surah {s['index']} {s['name']}",
                      "segments": segs})
    return {"tongue": "arabic",
            "scope": "Tanzil Uthmani v1.1 entire, 114 surahs / 6,236 "
                     f"ayahs, sha256 {sha[:16]}… (the Quran audit's "
                     "corpus of record, reused as seated)",
            "units": units}


def load_arabic_bible():
    sys.path.insert(0, str(BASE / "arabic-bible"))
    import vd_corpus
    units = []
    for code in vd_corpus.BOOK_ORDER:
        book = vd_corpus.parse_book(code)
        chapters = {}
        for ch, v, raw in book["verses"]:
            chapters.setdefault(ch, []).extend(arabic_words(raw))
        segs = [(f"{code} {ch}", ws) for ch, ws in sorted(chapters.items())]
        units.append({"label": f"{code} {book['title']}",
                      "segments": segs})
    return {"tongue": "arabic",
            "scope": "Van Dyck Arabic Bible entire (Smith–Van Dyck–"
                     "Bustani, Beirut 1865), 66 books, USFM as seated "
                     "by the Arabic Bible audit; the Arabic layer "
                     "itself, not the transliteration face",
            "units": units}


def load_hadith():
    path = BASE / "hadith-collections" / "data" / "ara-bukhari.json"
    d = json.loads(path.read_text(encoding="utf-8"))
    sha = hashlib.sha256(path.read_bytes()).hexdigest()
    kitabs = {}
    for h in d["hadiths"]:
        kitabs.setdefault(h["reference"]["book"], []).append(h)
    units = []
    for bk in sorted(kitabs):
        segs = [(f"#{h['hadithnumber']}", arabic_words(h["text"]))
                for h in kitabs[bk]]
        units.append({"label": f"Kitab {bk}", "segments": segs})
    return {"tongue": "arabic",
            "scope": "Sahih al-Bukhari entire, 7,589 hadiths / 97 "
                     f"kitabs, the ARABIC layer as seated (ara-bukhari"
                     f".json, sha256 {sha[:16]}…) — the seat the "
                     "Hadith audit defined; its Latin-filter verdict "
                     "bound the English layer only",
            "units": units}


def coptic_letters(text):
    out = []
    for ch in text:
        if ch == "�":
            continue
        if unicodedata.category(ch) == "Mn":
            continue
        ch = ch.lower()
        if ch in COPTIC_ORDER:
            out.append(ch)
    return "".join(out)


def load_nag_hammadi():
    raw = (BASE / "nag-hammadi" / "corpus" / "thomas_coptic_raw.txt"
           ).read_text(encoding="utf-8")
    segs = []
    for line in raw.splitlines():
        line = line.strip()
        if not line:
            continue
        m = re.match(r"^(\d+)\s+(.*)$", line)
        if m:
            label, text = f"Logion {m.group(1)}", m.group(2)
        else:
            label, text = "Logion ?", line
        text = text.replace("[", "").replace("]", "") \
                   .replace("{", "").replace("}", "")
        words = [w for w in (coptic_letters(tok)
                             for tok in text.split()) if w]
        if words:
            segs.append((label, words))
    return {"tongue": "coptic",
            "scope": "Coptic Gospel of Thomas entire (prologue + "
                     "logia 1–114, NHC II,2), the Nag Hammadi "
                     "audit's corpus of record as seated — the "
                     "codices seat as scoped in that audit (Thomas "
                     "is its processed corpus)",
            "units": [{"label": "Gospel of Thomas (Coptic)",
                       "segments": segs}]}


def load_barnabas():
    sys.path.insert(0, str(BASE / "gospel-of-barnabas"))
    raw = (BASE / "gospel-of-barnabas" / "data"
           / "barnabas_ragg1907_tianmu.html").read_text(encoding="utf-8")
    import html as html_mod
    sec_re = re.compile(r'<section class="sec sec-body".*?</section>',
                        re.S)
    segs = []
    for i, sec in enumerate(sec_re.findall(raw)):
        words = []
        for p in re.findall(r"<p[^>]*>(.*?)</p>", sec, re.S):
            clean = html_mod.unescape(re.sub(r"<[^>]+>", " ", p))
            words.extend(w.upper() for w in wba.WORD_RE.findall(clean))
        if words:
            segs.append((f"Chapter {i}", words))
    return {"tongue": "latin",
            "scope": "Ragg 1907 English translation, body-bearing "
                     "chapters only, headings excluded — the corpus "
                     "as seated by the Barnabas audit (the Italian "
                     "manuscript-tradition text itself stands NOT "
                     "REACHED at its coordinate, as in that audit; "
                     "the native arms here are the Latin arms over "
                     "the seated layer, and the coordinate prints)",
            "units": [{"label": "Gospel of Barnabas (Ragg 1907)",
                       "segments": segs}]}


def latin_words(text):
    return [w.upper() for w in wba.WORD_RE.findall(text)]


def load_picatrix():
    units = []
    for name, fname in [("Atallah Vol. I (English from the Arabic)",
                         "atallah_vol1.txt"),
                        ("Attrell & Porreca (English from Pingree's "
                         "Latin)", "attrell_porreca_djvu.txt")]:
        text = (BASE / "picatrix" / "corpus" / fname).read_text(
            encoding="utf-8", errors="replace")
        words = latin_words(text)
        blocks = []
        per = math.ceil(len(words) / 24) if words else 0
        for i in range(24):
            blocks.append((f"Block {i + 1}", words[i * per:(i + 1) * per]))
        units.append({"label": name,
                      "segments": [b for b in blocks if b[1]]})
    return {"tongue": "latin",
            "scope": "The two English translation layers as seated "
                     "by the Picatrix audit; segments are 24 equal "
                     "blocks (the sibling battery's proxy "
                     "segmentation). The Arabic Ritter text and "
                     "Pingree's Latin stand NOT REACHED, so the "
                     "native test on the work's own tongues is "
                     "NOT-SEATED at that coordinate; the Latin arms "
                     "run over the seated layers as witnesses",
            "units": units}


def load_shams():
    path = BASE / "shams-al-maarif" / "data" / "kubra_djvu.txt"
    raw = path.read_text(encoding="utf-8", errors="replace")
    sha = hashlib.sha256(path.read_bytes()).hexdigest()
    pages = raw.split("\f")
    if len(pages) < 10:
        lines = raw.splitlines()
        pages = ["\n".join(lines[i:i + 40])
                 for i in range(0, len(lines), 40)]
    segs = []
    for i, page in enumerate(pages):
        ws = arabic_words(page)
        if ws:
            segs.append((f"Page {i + 1}", ws))
    return {"tongue": "arabic",
            "scope": "Shams al-Ma'arif al-Kubra, printed edition, "
                     "archive.org item shams_al_maarif djvu OCR text "
                     f"entire as served (sha256 {sha[:16]}…), seated "
                     "by this battery from the item the Shams audit "
                     "cites — OCR-CORRUPTED ON ITS FACE: the verdict "
                     "binds the OCR layer, and RAW == RECONSTRUCTED "
                     "holds of the OCR stream, not of al-Buni's page",
            "units": [{"label": "Kubra (printed, OCR layer)",
                       "segments": segs}]}


def load_suhuf():
    d = json.loads((BASE / "suhuf" / "data"
                    / "attestation_passages.json").read_text(
                        encoding="utf-8"))
    segs = []
    for p in d["passages"]:
        for a in p["ayahs"]:
            segs.append((a["ref"], arabic_words(a["text"])))
    return {"tongue": "arabic",
            "scope": "The attestation micro-corpus (Q 87:18–19, "
                     "53:36–37, 20:133, 98:2) as seated by the Suhuf "
                     "audit. SMALL-CORPUS WARNING: at ~150 notes "
                     "the calibrated tests are DESCRIPTIVE, not "
                     "probative. For the Suhuf themselves the native "
                     "verdict stands NO CORPUS, as in the sibling "
                     "audit — no text is extant to test",
            "units": [{"label": "Attestation micro-corpus",
                       "segments": segs}]}


LOADERS = {"quran": load_quran, "arabic-bible": load_arabic_bible,
           "hadith": load_hadith, "nag-hammadi": load_nag_hammadi,
           "barnabas": load_barnabas, "picatrix": load_picatrix,
           "shams": load_shams, "suhuf": load_suhuf}

# ---------------------------------------------------------------------
# The runner
# ---------------------------------------------------------------------
def slug(label):
    return re.sub(r"[^A-Za-z0-9]+", "-", label).strip("-")[:60]


def run_source(source):
    corpus = LOADERS[source]()
    tongue = corpus["tongue"]
    cfg = ARMS[tongue]
    units = corpus["units"]
    p_max = 0.05 / max(1, len(units))
    lines = []
    def emit(s=""):
        lines.append(s)
        print(s, flush=True)

    emit(f"NATIVE-TONGUE ABC BATTERY — {source.upper()}")
    emit("=" * 64)
    emit(f"SCOPE: {corpus['scope']}")
    emit(f"Units: {len(units)}; chi-square witness threshold "
         f"p < {p_max:.2e} (Bonferroni 0.05/{len(units)}); "
         f"TVD floor {TVD_FLOOR}; controls seed {CONTROL_SEED}.")
    results = {"source": source, "tongue": tongue,
               "scope": corpus["scope"], "arms": {}}
    stream_dir = HERE / "streams" / source
    stream_dir.mkdir(parents=True, exist_ok=True)

    for arm_name in ("arm1", "arm2"):
        mapping = cfg[arm_name]
        ref = reference_notes(cfg["freq"], mapping)
        emit(f"\n#### {arm_name.upper()} — "
             f"{'ORDER' if arm_name == 'arm1' else 'VALUE'} arm "
             f"({tongue}) ####")
        emit("Reference through the arm: " + " · ".join(
            f"{n} {100 * ref[n]:.1f}%" for n in NOTES))
        arm = {"units": [], "built_units": [], "key_units": [],
               "notfreq_units": [], "musical_units": [],
               "survivors": []}
        pooled_segments = []
        pooled_words = []
        for unit in units:
            ss = UnitStream(unit["segments"], mapping)
            dist = distribution(ss.notes, ref, cfg["tongue"], p_max)
            key_v, key_d = test_key(ss.seg_streams, ss.notes, dist, ref)
            phr_v, phr_d = test_phrases(ss)
            built = (dist["test3"].startswith("NOT") and
                     key_v == "KEY HOLDS" and
                     phr_v == "MUSICAL PHRASE")
            rec = {"unit": unit["label"], "notes": dist["notes"],
                   "distribution": dist, "key": key_d,
                   "key_verdict": key_v, "phrases_verdict": phr_v,
                   "phrases": phr_d, "built": built}
            arm["units"].append(rec)
            if built:
                arm["built_units"].append(unit["label"])
            if key_v == "KEY HOLDS":
                arm["key_units"].append(unit["label"])
            if dist["test3"].startswith("NOT"):
                arm["notfreq_units"].append(unit["label"])
            if phr_v == "MUSICAL PHRASE":
                arm["musical_units"].append(unit["label"])
            for sv in phr_d["survivors"]:
                arm["survivors"].append({"unit": unit["label"], **sv})
            (stream_dir / f"{slug(unit['label'])}__{arm_name}.txt"
             ).write_text(ss.notes, encoding="utf-8")
            pooled_segments.extend(unit["segments"])
            emit(f"- {unit['label']}: {dist['notes']} notes · "
                 f"TVD {dist['tvd']} {dist['test3']} · {key_v} "
                 f"(conc {key_d['tonal_concentration_pct']}%) · "
                 f"{phr_v} (reps {phr_d['distinct_maximal_repeats']}, "
                 f"survivors {len(phr_d['survivors'])})"
                 + (" · ** BUILT **" if built else ""))
        # pooled witness: tests 3'/1' over the corpus entire
        pooled = UnitStream(pooled_segments, mapping)
        pdist = distribution(pooled.notes, ref, cfg["tongue"], p_max)
        pkey_v, pkey_d = test_key(pooled.seg_streams, pooled.notes,
                                  pdist, ref)
        arm["pooled"] = {"notes": pdist["notes"],
                         "distribution": pdist, "key": pkey_d,
                         "key_verdict": pkey_v}
        emit(f"POOLED ENTIRE: {pdist['notes']} notes · TVD "
             f"{pdist['tvd']} {pdist['test3']} · {pkey_v} "
             f"(conc {pkey_d['tonal_concentration_pct']}%)")
        verdict = ("BUILT — " + "; ".join(arm["built_units"])
                   if arm["built_units"] else
                   f"UNBUILT as a hidden ABC tune (native {arm_name})")
        arm["verdict"] = verdict
        emit(f"ARM VERDICT: {verdict}")
        emit(f"  key-holds units: {len(arm['key_units'])}; "
             f"not-frequency units: {len(arm['notfreq_units'])}; "
             f"musical-phrase units: {len(arm['musical_units'])}; "
             f"test-2 survivors (all units): {len(arm['survivors'])}")
        for sv in arm["survivors"]:
            emit(f"  SURVIVOR [{sv['unit']}] {sv['phrase']} "
                 f"len {sv['length']} x{sv['occurrences']} — "
                 f"{sv['first_source']}")
        results["arms"][arm_name] = arm

    out_dir = HERE / "results"
    out_dir.mkdir(exist_ok=True)
    (out_dir / f"{source}_native_results.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=1),
        encoding="utf-8")
    (out_dir / f"{source}_native_output.txt").write_text(
        "\n".join(lines) + "\n", encoding="utf-8")
    emit(f"\nWROTE results/{source}_native_results.json")
    return results


def main():
    src = sys.argv[1]
    if src == "selftest":
        # The engine proves itself on the house precedent seats:
        # ARM 1 Arabic == the Quran battery's abjad-cyclic map.
        assert ARMS["arabic"]["arm1"] == qb.MAP_PRIMARY, \
            "ARM 1 Arabic must reproduce the abjad-cyclic seat"
        # ARM 2 seats: alif value 1 -> A; ghayn 1000 -> (999)%7=5 -> F
        assert ARMS["arabic"]["arm2"]["ا"] == "A"
        assert ARMS["arabic"]["arm2"]["غ"] == NOTES[999 % 7]
        # Coptic: demotic letters unseated in ARM 2, seated in ARM 1
        assert "ϣ" not in ARMS["coptic"]["arm2"]
        assert "ϣ" in ARMS["coptic"]["arm1"]
        print("SELFTESTS PASS: arm construction, reproduction seat, "
              "Coptic unseated coordinate")
        return
    run_source(src)


if __name__ == "__main__":
    # Run on a thread with a large stack: maximal_repeats recurses
    # once per note of the longest verbatim repeat, and the C stack
    # must hold those frames (the Bukhari isnad coordinate).
    import threading
    threading.stack_size(1024 * 1024 * 1024)
    t = threading.Thread(target=main)
    t.start()
    t.join()
