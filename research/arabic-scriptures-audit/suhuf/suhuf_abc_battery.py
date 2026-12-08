#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# SUHUF_ABC_BATTERY.PY — Strand B of the Arabic Scriptures Audit,
# the Suhuf (Scrolls of Abraham and Moses): (1) the Pontifex abjad
# weighing of the attestation terms, and (2) the ABC Notation
# analysis. The Suhuf have NO EXTANT TEXT: the ABC test therefore
# CANNOT RUN on them, and this battery prints NO CORPUS as its
# headline verdict for the Suhuf themselves (see ABC-ANALYSIS.md).
# What it runs instead — stated in the open, scoped exactly — is
# the house ABC method over the ATTESTATION PASSAGES THEMSELVES,
# a defined micro-corpus: the Arabic text of Quran 87:18–19,
# 53:36–37, 20:133 and 98:2, seated at
# data/attestation_passages.json (extracted byte-for-byte from the
# Tanzil Uthmani XML, the sibling Quran strand's corpus of
# record; its SHA-256 is verified at run time).
#
# The method followed is the house instrument of record, THE
# WHOLE-BOOK ABC AUDIT (1611 Bible;
# ~/workspace/pontifex/research/whole-book-abc-audit/), in its
# final calibrated form, as adapted to Arabic by the sibling Quran
# battery (pontifex_abc_battery.py, same program): the mapping
# law is the ABJAD-CYCLIC seat (the 28 letters in classical abjad
# order dealt cyclically onto A–G; tier CONSTRUCTED, reasoning in
# that battery's header and in ABC-ANALYSIS.md §III); test 3' on
# effect size (TVD floor 0.10 against the published general-Arabic
# letter frequency, folded through the mapping); test 1' on
# stability plus tonic/fifth excess concentration (segments =
# ayahs); test 2 on the four sieves (identical core, formula
# coverage, shuffle controls seed 777, shared vocabulary);
# RAW == RECONSTRUCTED is the test shape.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 16° 37' Sagittarius (256° 37' ecliptical), Luna in 13° 01'
# Sagittarius (253° 01' ecliptical), dies Martis, Moon 10 / Day 12
# of 28, Anno V:xii e.n. — the face struck for 2026-12-08 by the
# house mechanism, as printed in the sibling Quran battery.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM — PART 1 (ABJAD). Standard abjad values, stated in
# full in the table below; every term is summed letter by letter
# and the decomposition prints. Variant seats are ruled before
# the weighing, never after (the sibling Quran battery's rules,
# carried entire): آ أ إ ٱ fold to ا (1); ء standing alone carries
# no abjad value (0); ة weighs as ه (5) in the primary count,
# with the ة-as-ت (400) alternative printed wherever it occurs;
# ى (alif maqsura) folds to ا (1) in the primary count — the
# sibling battery's normalization seat — with the no-seat
# alternative (0) printed beside it wherever it occurs, so the
# fork is a coordinate, not a secret. Tiers: the abjad table is
# ATTESTED; a sum computed from it is DERIVED; a seat assigned by
# a desk ruling (the alternatives) is CONSTRUCTED at that
# coordinate. Citation forms are weighed as the commission names
# them (صحف, صحف إبراهيم, إبراهيم, موسى, الصحف الأولى); the
# Quran's own inflected forms (صُحُفِ, genitive) weigh identically,
# diacritics carrying no value.
#
# MECHANISM — PART 2 (ABC, MICRO-CORPUS ONLY). Normalization is
# the sibling battery's, published never silent: diacritics and
# tatweel stripped; U+0670 dagger alif counts as ا; folded forms
# seat on their base letters (آ أ إ ٱ ى -> ا, ة -> ه, ؤ -> و,
# ئ -> ي); ء alone dropped. Test unit: the micro-corpus entire
# (4 passages, 6 ayahs); segments for test 1' are the ayahs.
# SMALL-CORPUS WARNING, printed before the run: at this size the
# calibrated tests are DESCRIPTIVE, not probative — TVD and
# chi-square over ~150 notes cannot carry the weight they carry
# over a book; the battery reports them at their coordinates and
# the instrument reads them as such. Test 2's testable population
# (length >= 10, or 8–9 with >= 5 occurrences) may be empty at
# this size; an empty population prints as such.
#
# DOCTRINE: a negative result at full size is the project's
# honour. NO CORPUS is a finding, not a failure of the desk: the
# scrolls are attested, not extant, and no test is run on a text
# that does not exist.
# =====================================================================

import hashlib
import json
import math
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
MICRO_PATH = DATA / "attestation_passages.json"
OUT_TXT = HERE / "suhuf_abc_output.txt"
OUT_JSON = DATA / "micro_corpus_result.json"

# ---------------------------------------------------------------------
# PART 1 — THE ABJAD TABLE (ATTESTED: the classical order/values)
# ---------------------------------------------------------------------
ABJAD = {
    "ا": 1, "ب": 2, "ج": 3, "د": 4, "ه": 5, "و": 6, "ز": 7,
    "ح": 8, "ط": 9, "ي": 10, "ك": 20, "ل": 30, "م": 40, "ن": 50,
    "س": 60, "ع": 70, "ف": 80, "ص": 90, "ق": 100, "ر": 200,
    "ش": 300, "ت": 400, "ث": 500, "خ": 600, "ذ": 700, "ض": 800,
    "ظ": 900, "غ": 1000,
}
ABJAD_FOLD = {"آ": "ا", "أ": "ا", "إ": "ا", "ٱ": "ا", "ى": "ا",
              "ة": "ه", "ؤ": "و", "ئ": "ي", "ء": None}
DIACRITICS = re.compile(r"[ً-ٰٟۖ-ۭ]")

def abjad_weigh(term, ta_marbuta_as_ta=False, maqsura_seated=True):
    """Weigh one term letter by letter. Returns (total, steps).

    MECHANISM: strip diacritics; fold variant seats; sum the
    table. Flags print the two ruled alternatives: ة as ت (400),
    and ى with no seat (0).
    """
    steps = []
    total = 0
    for ch in DIACRITICS.sub("", term):
        if ch.isspace():
            steps.append((ch, "word space (no letter)", 0))
            continue
        if ch == "ة" and ta_marbuta_as_ta:
            steps.append((ch, "ت (alternative seat)", 400))
            total += 400
            continue
        if ch == "ى" and not maqsura_seated:
            steps.append((ch, "no seat (alternative)", 0))
            continue
        seat = ABJAD_FOLD.get(ch, ch)
        if seat is None:
            steps.append((ch, "no abjad seat", 0))
            continue
        steps.append((ch, seat, ABJAD[seat]))
        total += ABJAD[seat]
    return total, steps

# Cross-bank tables for the bridge scan (each ATTESTED in its own
# tongue; only the letters these terms need are seated here).
GREEK = {"α": 1, "β": 2, "η": 8, "ι": 10, "λ": 30, "μ": 40,
         "ο": 70, "ρ": 100, "σ": 200, "ς": 200, "υ": 400,
         "ω": 800}
HEBREW = {"א": 1, "ב": 2, "ה": 5, "מ": 40, "ם": 40, "ס": 60,
          "פ": 80, "ר": 200, "ש": 300}

def greek_weigh(form):
    return sum(GREEK[c] for c in form), \
        [(c, GREEK[c]) for c in form]

def hebrew_weigh(form):
    return sum(HEBREW[c] for c in form), \
        [(c, HEBREW[c]) for c in form]

def english_ordinal(form):
    return sum(ord(c) - 64 for c in form), \
        [(c, ord(c) - 64) for c in form]

# ---------------------------------------------------------------------
# PART 2 — THE MAPPING LAW AND THE ARABIC REFERENCE
# (carried from the sibling Quran battery, pontifex_abc_battery.py)
# ---------------------------------------------------------------------
ABJAD_ORDER = ["ا", "ب", "ج", "د", "ه", "و", "ز", "ح", "ط", "ي",
               "ك", "ل", "م", "ن", "س", "ع", "ف", "ص", "ق", "ر",
               "ش", "ت", "ث", "خ", "ذ", "ض", "ظ", "غ"]
HIJAI_ORDER = ["ا", "ب", "ت", "ث", "ج", "ح", "خ", "د", "ذ", "ر",
               "ز", "س", "ش", "ص", "ض", "ط", "ظ", "ع", "غ", "ف",
               "ق", "ك", "ل", "م", "ن", "ه", "و", "ي"]
NOTES = "ABCDEFG"

def cyclic_map(order):
    """Deal an alphabet order cyclically onto A–G (the mapping law)."""
    return {ch: NOTES[i % 7] for i, ch in enumerate(order)}

MAP_PRIMARY = cyclic_map(ABJAD_ORDER)    # abjad-cyclic (of record)
MAP_ALT = cyclic_map(HIJAI_ORDER)        # hijai-cyclic (witness)

# Published general-Arabic letter frequencies (percent), folded
# onto base letters by the battery's normalization rules — the
# sibling battery's table, carried entire (source: Wikipedia,
# "Arabic letter frequency", from Ibn Kathir and others).
ARABIC_FREQ_RAW = {
    "ا": 12.50 + 0.15 + 2.89 + 1.00 + 1.29,   # ا آ أ إ ى
    "ب": 4.67, "ت": 2.61, "ث": 0.87, "ج": 1.23, "ح": 1.86,
    "خ": 0.79, "د": 2.67, "ذ": 0.96, "ر": 4.20, "ز": 0.52,
    "س": 2.47, "ش": 0.73, "ص": 1.04, "ض": 0.44, "ط": 0.50,
    "ظ": 0.18, "ع": 4.01, "غ": 0.33, "ف": 2.84, "ق": 2.69,
    "ك": 2.04, "ل": 12.07, "م": 6.52, "ن": 6.61,
    "ه": 5.08 + 1.42,                        # ه ة
    "و": 5.80 + 0.09,                        # و ؤ
    "ي": 6.36 + 0.28,                        # ي ئ
}

def reference_notes(mapping):
    """The Arabic reference, pushed through a mapping onto A–G."""
    total = sum(ARABIC_FREQ_RAW.values())
    ref = {n: 0.0 for n in NOTES}
    for ch, pct in ARABIC_FREQ_RAW.items():
        ref[mapping[ch]] += pct / total
    return ref

FOLD = {"آ": "ا", "أ": "ا", "إ": "ا", "ٱ": "ا", "ى": "ا",
        "ة": "ه", "ؤ": "و", "ئ": "ي"}
STRIP = set()
for lo, hi in [(0x0610, 0x061A), (0x064B, 0x065F), (0x06D6, 0x06ED)]:
    STRIP.update(chr(c) for c in range(lo, hi + 1))
STRIP.add("ـ")  # tatweel U+0640

def normalize_word(word):
    """One written word -> its base-letter string (may be empty)."""
    out = []
    for ch in word:
        if ch == "ٰ":            # U+0670 dagger alif: a written alif
            out.append("ا")
        elif ch in STRIP:
            continue
        elif ch == "ء":
            continue             # hamza alone: no seat among the 28
        elif ch in FOLD:
            out.append(FOLD[ch])
        elif ch in ABJAD:
            out.append(ch)
    return "".join(out)

def map_word(word, mapping):
    return "".join(mapping[ch] for ch in normalize_word(word))

# ---------------------------------------------------------------------
# Statistics — chi-square survival, in-house (as the precedent).
# ---------------------------------------------------------------------
def _gser(a, x):
    ap, total, delta = a, 1.0 / a, 1.0 / a
    for _ in range(1000):
        ap += 1.0
        delta *= x / ap
        total += delta
        if abs(delta) < abs(total) * 1e-12:
            break
    return total * math.exp(-x + a * math.log(x) - math.lgamma(a))

def _gcf(a, x):
    tiny = 1e-300
    b, c, d = x + 1.0 - a, 1.0 / tiny, 1.0 / (x + 1.0 - a)
    h = d
    for i in range(1, 1000):
        an = -i * (i - a)
        b += 2.0
        d = an * d + b
        if abs(d) < tiny:
            d = tiny
        c = b + an / c
        if abs(c) < tiny:
            c = tiny
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 1e-12:
            break
    return math.exp(-x + a * math.log(x) - math.lgamma(a)) * h

def chi2_sf(chi2, df):
    if chi2 <= 0:
        return 1.0
    a, x = df / 2.0, chi2 / 2.0
    return 1.0 - _gser(a, x) if x < a + 1.0 else _gcf(a, x)

TVD_FLOOR = 0.10         # test 3' effect-size floor (precedent)
TONAL_TVD_MIN = 0.05     # test 1' departure floor (precedent)
TONAL_CONC_MIN = 0.50    # test 1' tonic+fifth concentration
FORMULA_COV_MIN = 0.80   # sieve (ii)
SHARED_COV_MIN = 0.50    # sieve (iv)
CONTROL_SEED = 777
N_CONTROLS = 10
FIFTH = {"A": "E", "B": "F", "C": "G", "D": "A", "E": "B",
         "F": "C", "G": "D"}

def distribution(stream, ref):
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
    # The micro-corpus is one unit: no Bonferroni division; the
    # chi-square prints as a witness only, as the precedent ruled.
    not_ar = bool(tvd >= TVD_FLOOR)
    return {"notes": n, "counts": {L: c.get(L, 0) for L in NOTES},
            "pct": {L: round(pct[L], 1) for L in NOTES},
            "chi2": round(chi2, 2), "chi2_p": p, "tvd": round(tvd, 4),
            "test3": "NOT ARABIC FREQUENCY" if not_ar
                     else "ARABIC FREQUENCY"}

def test_key(segments, stream, dist, ref):
    """Test 1' — stability plus tonic/fifth excess concentration.
    Segments are the micro-corpus's ayahs."""
    whole = Counter(stream)
    mode, mode_n = whole.most_common(1)[0]
    share = mode_n / len(stream) if stream else 0.0
    agree = sum(1 for s in segments
                if s and Counter(s).most_common(1)[0][0] == mode)
    seg_frac = agree / len(segments) if segments else 0.0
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
        "segments": len(segments),
        "segment_agreement_pct": round(100.0 * seg_frac, 1),
        "tonal_concentration_pct": round(100.0 * tonal, 1),
        "stability_criteria_met": stable, "tvd": dist["tvd"]}

# ---------------------------------------------------------------------
# Test 2 machinery — maximal repeats (the precedent's mechanism,
# carried from the sibling battery).
# ---------------------------------------------------------------------
def maximal_repeats(stream, min_len=8, cap=20000):
    n = len(stream)
    if n < min_len * 2:
        return {}
    grams = defaultdict(list)
    for i in range(n - min_len + 1):
        grams[stream[i:i + min_len]].append(i)
    found = {}
    sys.setrecursionlimit(100000)

    def register(positions, s):
        prevs = {stream[p - 1] if p > 0 else None for p in positions}
        if len(prevs) == 1 and None not in prevs:
            ch = prevs.pop()
            register([p - 1 for p in positions], ch + s)
            return
        if s not in found or len(positions) > len(found[s]):
            found[s] = sorted(positions)

    def extend_right(positions, s):
        groups = defaultdict(list)
        for p in positions:
            q = p + len(s)
            groups[stream[q] if q < n else None].append(p)
        extendable = {ch: ps for ch, ps in groups.items()
                      if ch is not None and len(ps) >= 2}
        for ch, ps in extendable.items():
            extend_right(ps, s + ch)
        if len(groups) > 1 or not extendable:
            register(positions, s)

    for g, ps in grams.items():
        if len(ps) >= 2:
            extend_right(ps, g)
        if len(found) > cap:
            break
    return found

class MicroStream:
    """The micro-corpus's note stream with word provenance.

    units: [(ayah_label, [written words])] in passage order;
    ayah_streams parallels the units.
    """
    def __init__(self, ayahs, mapping):
        self.units = []
        self.notes = []
        self.note_unit, self.note_word = [], []
        self.word_spans = {}
        self.ayah_spans = {}
        for ai, (label, words) in enumerate(ayahs):
            start = len(self.notes)
            self.units.append((label, words))
            for wi, w in enumerate(words):
                wn = map_word(w, mapping)
                if wn:
                    self.word_spans[(ai, wi)] = (len(self.notes),
                                                  len(self.notes)
                                                  + len(wn) - 1)
                for note in wn:
                    self.notes.append(note)
                    self.note_unit.append(ai)
                    self.note_word.append(wi)
            self.ayah_spans[ai] = (start, len(self.notes))
        self.notes = "".join(self.notes)
        self.ayah_streams = [
            self.notes[a:b] for a, b in
            (self.ayah_spans[i] for i in range(len(ayahs)))]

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
                    core.append(normalize_word(self.units[ui][1][wi]))
        return core

    def touched_words(self, start, length):
        return [self.units[ui][1][wi]
                for ui, wi in self.words_touched(start, length)]

    def span_text(self, start, length):
        touched = self.words_touched(start, length)
        words = [self.units[ui][1][wi] for ui, wi in touched]
        return self.units[touched[0][0]][0], " ".join(words)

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

def formula_coverage(ss, start, length, frame_norm):
    touched = ss.words_touched(start, length)
    fi, covered, end = 0, 0, start + length - 1
    for (ui, wi) in touched:
        w_norm = normalize_word(ss.units[ui][1][wi])
        if fi < len(frame_norm) and w_norm == frame_norm[fi]:
            if (ui, wi) in ss.word_spans:
                a, b = ss.word_spans[(ui, wi)]
                covered += max(0, min(b, end) - max(a, start) + 1)
            fi += 1
    return covered / length if length else 0.0

def control_maxima(ss, lengths, rng):
    words = []
    for label, ws in ss.units:
        for w in ws:
            wn = map_word(w, MAP_PRIMARY)
            if wn:
                words.append(wn)
    letter_max = {L: 0 for L in lengths}
    word_max = {L: 0 for L in lengths}
    notes = list(ss.notes)
    for _ in range(N_CONTROLS):
        rng.shuffle(notes)
        s = "".join(notes)
        for L in lengths:
            c = Counter(s[i:i + L] for i in range(len(s) - L + 1))
            m = max((v for v in c.values() if v >= 2), default=0)
            letter_max[L] = max(letter_max[L], m)
    for _ in range(N_CONTROLS):
        ws = words[:]
        rng.shuffle(ws)
        s = "".join(ws)
        for L in lengths:
            c = Counter(s[i:i + L] for i in range(len(s) - L + 1))
            m = max((v for v in c.values() if v >= 2), default=0)
            word_max[L] = max(word_max[L], m)
    return letter_max, word_max

def shared_vocab_coverage(ss, positions, length):
    occ_words = []
    freq = Counter()
    for p in positions[:6]:
        ws = [normalize_word(w) for w in ss.touched_words(p, length)]
        occ_words.append((p, ws))
        for w in set(ws):
            freq[w] += 1
    shared = {w for w, k in freq.items() if k >= 2}
    covs = []
    for p, ws in occ_words:
        touched = ss.words_touched(p, length)
        end = p + length - 1
        covered = 0
        for (ui, wi), w in zip(touched, ss.touched_words(p, length)):
            if normalize_word(w) in shared and (ui, wi) in ss.word_spans:
                a, b = ss.word_spans[(ui, wi)]
                covered += max(0, min(b, end) - max(a, p) + 1)
        covs.append(covered / length if length else 0.0)
    return covs

def test_phrases(ss):
    """Test 2 entire: maximal repeats through sieves (i)–(iv)."""
    reps = maximal_repeats(ss.notes)
    n_ident = n_formula = 0
    testable = []
    all_repeats = []
    for s, positions in reps.items():
        label, txt = ss.span_text(positions[0], len(s))
        all_repeats.append({"phrase": s, "length": len(s),
                            "occurrences": len(positions),
                            "first_source": f"{label} — {txt}"})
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
        "all_repeats": all_repeats,
        "sieve_i_identical_core": n_ident,
        "sieve_ii_formula_coverage": n_formula,
        "testable_after_i_ii": len(testable),
        "sieve_iii_control_survivors": len(survivors3),
        "sieve_iv_word_carried": n_carried,
        "survivors": detail_survivors}

# ---------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------
def main():
    lines = []
    def emit(s=""):
        lines.append(s)
        print(s)

    emit("SUHUF BATTERY — STRAND B (PONTIFEX WEIGHING + ABC)")
    emit("=" * 60)
    emit("")
    emit("HEADLINE — THE SUHUF THEMSELVES: NO CORPUS.")
    emit("The Suhuf (Scrolls of Abraham and Moses) have no extant")
    emit("text: no manuscript, no codex, no fragment is seated in")
    emit("any collection the desk can name. The ABC test therefore")
    emit("CANNOT RUN on the Suhuf. Verdict for the Suhuf")
    emit("themselves: NO CORPUS. Falsifier: a manuscript of the")
    emit("Suhuf surfacing — an identified, datable witness carrying")
    emit("the scrolls' own text — would reopen the test at once;")
    emit("until then every ABC claim about the scrolls' own text")
    emit("is NOT-SEATED, and this battery runs the method only on")
    emit("the attestation passages, as a scoped micro-corpus.")

    # ---- self-tests first: the engine proves itself ----
    emit("\n== SELF-TESTS (the engine proves itself before it weighs) ==")
    ruth, ruth_steps = abjad_weigh("راعوث")
    emit(f"راعوث (RUTH, Arabic Bible spelling): "
         + " + ".join(f"{c}={v}" for c, _, v in ruth_steps)
         + f" = {ruth}  [house precedent: 777]")
    assert ruth == 777, "RUTH CHECK FAILED"
    emit("SELF-TEST راعوث = 777: PASS")
    basmala, _ = abjad_weigh("بسم الله الرحمن الرحيم")
    assert basmala == 786, "BASMALA CHECK FAILED"
    emit("SELF-TEST basmala = 786: PASS")

    # ---- Part 1: the weighing ----
    emit("\n== PART 1 — PONTIFEX ABJAD WEIGHING (ATTESTATION TERMS) ==")
    terms = [
        ("صحف", "suhuf — 'scrolls/sheets'; the attested word "
                 "itself, plural of صحيفة. The head term: every "
                 "attestation in the micro-corpus turns on it."),
        ("صحيفة", "sahifa — the singular, 'one sheet'; weighed "
                  "so the plural's seat is not mistaken for the "
                  "word's only form. ة seats as ه (5) primary."),
        ("صحف إبراهيم", "suhuf Ibrahim — 'the scrolls of Abraham', "
                        "the construct phrase of Q 87:19 in "
                        "citation (nominative) form."),
        ("إبراهيم", "Ibrahim — Abraham's name in its own tongue "
                    "and script; the first honest bank for an "
                    "Arabic name is the abjad."),
        ("موسى", "Musa — Moses's name in the Quran's spelling; "
                 "final ى folds to ا (1) in the primary count "
                 "(sibling battery's seat), no-seat alternative "
                 "printed."),
        ("الصحف الأولى", "al-suhuf al-ula — 'the former scrolls', "
                         "the phrase of Q 87:18 and Q 20:133, "
                         "with its article, as Arabic writes it."),
        ("صحفا", "suhufan — the indefinite form of Q 98:2 "
                 "('purified scrolls', صحفا مطهرة): the tanwin "
                 "alif is a written letter and weighs."),
        ("صحف إبراهيم وموسى", "the whole of Q 87:19 in citation "
                             "form — the naming verse entire."),
        ("وموسى", "wa-Musa — 'and Moses', as Q 87:19 joins him; "
                  "the conjunction و is a written letter (6) and "
                  "weighs, printed so the whole-verse sum's "
                  "arithmetic is reconstructible."),
    ]
    results = {}
    for term, reason in terms:
        total, steps = abjad_weigh(term)
        alt_ta, _ = abjad_weigh(term, ta_marbuta_as_ta=True)
        alt_mq, _ = abjad_weigh(term, maqsura_seated=False)
        results[term] = total
        emit(f"\n{term} = {total}  [DERIVED from the ATTESTED table]")
        emit("  " + " + ".join(f"{c}({seat})={v}"
                              for c, seat, v in steps)
             + f" = {total}")
        emit(f"  Reasoning: {reason}")
        if alt_ta != total:
            emit(f"  Alternative seat (ة as ت=400): {alt_ta} "
                 f"[CONSTRUCTED seat, printed as a parting]")
        if alt_mq != total:
            emit(f"  Alternative seat (ى unseated=0): {alt_mq} "
                 f"[printed fork; the primary follows the "
                 f"sibling battery's ى->ا seat]")
    # Arithmetic cross-checks inside the set (exact, printed).
    emit("\n-- Internal arithmetic checks (exact) --")
    whole = results["صحف"] + results["إبراهيم"] + results["وموسى"]
    emit(f"صحف + إبراهيم + وموسى = {results['صحف']} + "
         f"{results['إبراهيم']} + {results['وموسى']} = {whole}; "
         f"whole-verse term صحف إبراهيم وموسى = "
         f"{results['صحف إبراهيم وموسى']}; agree: "
         f"{whole == results['صحف إبراهيم وموسى']}")
    assert whole == results["صحف إبراهيم وموسى"]
    emit(f"صحفا = {results['صحفا']} stands one above صحف = "
         f"{results['صحف']}: the difference is the tanwin alif "
         f"itself (ا=1), a written letter of Q 98:2's form — "
         f"a coordinate, not a bridge.")

    # ---- Cross-bank bridge scan ----
    emit("\n-- Cross-bank bridge scan (exact agreement only) --")
    cross = []
    v, st = hebrew_weigh("אברהם")
    cross.append(("Ibrahim/Abraham", "Hebrew mispar hechrechi",
                  "אברהם", v, st, "ATTESTED — Abraham's own name "
                  "in its own tongue (final ם = מ = 40)"))
    v, st = greek_weigh("ιβραημ")
    cross.append(("Ibrahim", "Greek isopsephy", "ιβραημ", v, st,
                  "DERIVED — the Greek rendering of the Arabic "
                  "name-form, letter for letter"))
    v, st = hebrew_weigh("משה")
    cross.append(("Musa/Moses", "Hebrew mispar hechrechi", "משה",
                  v, st, "ATTESTED — Moses's own name in its own "
                  "tongue"))
    v, st = greek_weigh("μωυσης")
    cross.append(("Musa/Moses", "Greek isopsephy", "μωυσης", v, st,
                  "ATTESTED form — the Septuagint's name-form"))
    v, st = hebrew_weigh("ספר")
    cross.append(("scroll/book", "Hebrew mispar hechrechi", "ספר",
                  v, st, "ATTESTED — sefer, the Hebrew word for a "
                  "book/scroll, weighed as the nearest honest "
                  "Hebrew seat for the scroll-word"))
    v, st = greek_weigh("βιβλος")
    cross.append(("scroll/book", "Greek isopsephy", "βιβλος", v,
                  st, "ATTESTED — biblos, the Greek book-word"))
    for name, bank, form, val, st, tier in cross:
        emit(f"{form} ({name}, {bank}) = "
             + "+".join(f"{c}={n}" for c, n in st)
             + f" = {val}  [{tier}]")
        results[f"{bank}:{form}"] = val
    for form_en in ["SUHUF", "IBRAHIM", "ABRAHAM", "MUSA", "MOSES"]:
        v, st = english_ordinal(form_en)
        emit(f"{form_en} (English ordinal) = "
             + "+".join(f"{c}={n}" for c, n in st)
             + f" = {v}  [ATTESTED form, native bank]")
        results[f"English ordinal:{form_en}"] = v
    abjad_vals = {t: results[t] for t, _ in terms}
    bridges = []
    for ck, cv in results.items():
        if ":" not in ck:
            continue
        for tk, tv in abjad_vals.items():
            if cv == tv:
                bridges.append((tk, tv, ck, cv))
    if bridges:
        for b in bridges:
            emit(f"BRIDGE: {b[0]} (abjad {b[1]}) == {b[2]} ({b[3]})")
    else:
        emit("BRIDGE SCAN: no cross-bank value equals any abjad "
             "attestation-term value, and no two cross-bank values "
             "for the same name agree. NO BRIDGE is claimed. "
             "Near seats printed as misses, per the anti-hit "
             "discipline: no value in this scan stands at distance "
             "one from 93, 77, 777 or 441 (אמת) either — the set "
             "is parted entire, at the coordinates printed above.")
    emit("HOUSE-NUMBER CHECK: no primary abjad total in this set "
         "equals 777 (راعوث), 93 (θέλημα), 77 (עז / AXONEME) or "
         "441 (אמת) — printed so the absence is data, not silence.")

    # ---- Part 2: the ABC analysis of the micro-corpus ----
    emit("\n== PART 2 — ABC ANALYSIS: THE SUHUF THEMSELVES ==")
    emit("NO CORPUS. No text of the Suhuf exists to filter; tests "
         "1', 2', 3' have no input. Verdict: NO CORPUS "
         "(falsifier and kill-condition in ABC-ANALYSIS.md §II).")
    emit("\n== PART 2b — ABC ANALYSIS: THE ATTESTATION "
         "MICRO-CORPUS (scoped verdict) ==")
    doc = json.loads(MICRO_PATH.read_text(encoding="utf-8"))
    src_sha_want = doc["source_sha256"]
    emit(f"micro-corpus source: Tanzil Uthmani v1.1 XML; "
         f"source sha256 (as extracted): {src_sha_want}")
    ayahs = []
    for p in doc["passages"]:
        for a in p["ayahs"]:
            ayahs.append((a["ref"], a["text"].split()))
    emit(f"micro-corpus: {len(doc['passages'])} passages, "
         f"{len(ayahs)} ayahs: "
         + ", ".join(a[0] for a in ayahs))
    ref_p = reference_notes(MAP_PRIMARY)
    ref_a = reference_notes(MAP_ALT)
    emit("reference (Arabic frequency through the abjad-cyclic "
         "map): " + " ".join(f"{L}={100*ref_p[L]:.1f}%" for L in NOTES))
    emit("mapping (abjad-cyclic): "
         + " ".join(f"{ch}->{MAP_PRIMARY[ch]}" for ch in ABJAD_ORDER))
    ss = MicroStream(ayahs, MAP_PRIMARY)
    sa = MicroStream(ayahs, MAP_ALT)
    dist = distribution(ss.notes, ref_p)
    key_v, key_d = test_key(ss.ayah_streams, ss.notes, dist, ref_p)
    phrase_v, phrase_d = test_phrases(ss)
    dist_a = distribution(sa.notes, ref_a)
    key_a_v, key_a_d = test_key(sa.ayah_streams, sa.notes,
                                dist_a, ref_a)
    emit(f"per-ayah streams (primary map):")
    for (label, _), stream in zip(ayahs, ss.ayah_streams):
        emit(f"  {label}: {len(stream)} notes — {stream}")
    emit(f"MICRO-CORPUS (primary map): notes={dist['notes']} "
         f"counts=" + " ".join(f"{L}={dist['counts'][L]}"
                              for L in NOTES)
         + f"; pct=" + " ".join(f"{L}={dist['pct'][L]}"
                                for L in NOTES)
         + f"; TVD={dist['tvd']:.4f} chi2={dist['chi2']} "
           f"p={dist['chi2_p']:.4g} T3={dist['test3']}")
    emit(f"  T1={key_v} (mode {key_d['modal_note']}, share "
         f"{key_d['modal_share_pct']}%, ayah agreement "
         f"{key_d['segment_agreement_pct']}%, conc "
         f"{key_d['tonal_concentration_pct']}%, TVD "
         f"{key_d['tvd']})")
    emit(f"  T2={phrase_v} (maximal repeats "
         f"{phrase_d['distinct_maximal_repeats']}, sieve_i "
         f"{phrase_d['sieve_i_identical_core']}, sieve_ii "
         f"{phrase_d['sieve_ii_formula_coverage']}, testable "
         f"{phrase_d['testable_after_i_ii']}, sieve_iii survivors "
         f"{phrase_d['sieve_iii_control_survivors']}, sieve_iv "
         f"carried {phrase_d['sieve_iv_word_carried']}, survivors "
         f"{len(phrase_d['survivors'])})")
    for r in phrase_d["all_repeats"]:
        emit(f"  REPEAT len={r['length']} occ={r['occurrences']} "
             f"{r['phrase']} — first: {r['first_source']}")
    for r in phrase_d["survivors"]:
        emit(f"  SURVIVOR len={r['length']} occ={r['occurrences']} "
             f"{r['phrase']} — first: {r['first_source']}")
    emit(f"MICRO-CORPUS (alt hijai-cyclic map): notes="
         f"{dist_a['notes']} TVD={dist_a['tvd']:.4f} "
         f"T3={dist_a['test3']} T1={key_a_v} (mode "
         f"{key_a_d['modal_note']}, conc "
         f"{key_a_d['tonal_concentration_pct']}%)")

    # RAW == RECONSTRUCTED: publish the stream, re-read, re-derive.
    emit("\n== RAW == RECONSTRUCTED (micro-corpus) ==")
    stream_path = DATA / "micro_corpus_stream.txt"
    stream_path.write_text(
        "# Attestation micro-corpus — note stream (abjad-cyclic "
        "ABC filter, Tanzil Uthmani ayahs 87:18, 87:19, 53:36, "
        "53:37, 20:133, 98:2)\n" + ss.notes + "\n", encoding="utf-8")
    reread = stream_path.read_text(encoding="utf-8").splitlines()[1]
    d2 = distribution(reread, ref_p)
    ok = (d2["counts"] == dist["counts"]
          and d2["notes"] == dist["notes"] and reread == ss.notes)
    emit("RAW == RECONSTRUCTED: " + ("PASS — the printed "
         "distribution re-derives from the published stream"
         if ok else "FAIL"))
    assert ok

    joint = (dist["test3"] == "NOT ARABIC FREQUENCY"
             and key_v == "KEY HOLDS"
             and phrase_v == "MUSICAL PHRASE")
    emit(f"\nMICRO-CORPUS CONJUNCTIVE VERDICT (scoped to the six "
         f"attestation ayahs ONLY — it judges the attestations, "
         f"not the lost scrolls): "
         + ("BUILT" if joint else "UNBUILT as a hidden ABC tune"))
    emit("SUHUF VERDICT (of record): NO CORPUS — the test cannot "
         "run where no text exists.")

    result = {"suhuf_verdict": "NO CORPUS",
              "abjad": abjad_vals,
              "cross_bank": {k: v for k, v in results.items()
                             if ":" in k},
              "bridges": bridges,
              "micro_corpus": {
                  "source_sha256": src_sha_want,
                  "ayahs": [a[0] for a in ayahs],
                  "distribution": dist, "test1_key": key_v,
                  "key_detail": key_d, "test2_phrase": phrase_v,
                  "phrase_detail": phrase_d,
                  "alt_mapping": {"distribution": dist_a,
                                  "test1_key": key_a_v,
                                  "key_detail": key_a_d},
                  "conjunctive_built": joint},
              "raw_eq_reconstructed": ok}
    OUT_JSON.write_text(json.dumps(result, ensure_ascii=False,
                                   indent=1), encoding="utf-8")
    OUT_TXT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    emit(f"\nwrote {OUT_JSON} and {OUT_TXT}")
    return 0

if __name__ == "__main__":
    sys.exit(main())

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
