#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# PONTIFEX_ABC_BATTERY.PY — Strand B of the Arabic Scriptures
# Audit, Source 1 (the Quran): (1) the Pontifex abjad weighing of
# the Quran's title/foundational terms, and (2) the ABC Notation
# analysis of the Quran entire, run by the method of the house
# instrument of record, THE WHOLE-BOOK ABC AUDIT (1611 Bible;
# ~/workspace/pontifex/research/whole-book-abc-audit/), whose final
# calibrated form (runs 1-3, amendments printed in that instrument
# at §IV) this battery follows: test 3' on effect size (TVD floor
# 0.10), test 1' on stability plus tonic/fifth excess
# concentration, test 2 on the four sieves (identical core,
# formula coverage, shuffle controls seed 777, shared vocabulary)
# with the conjunctive BUILT/UNBUILT rule per unit.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 16° 37' Sagittarius (256° 37' ecliptical), Luna in 13° 01'
# Sagittarius (253° 01' ecliptical), dies Martis, Moon 10 / Day 12
# of 28, Anno V:xii e.n. — computed from DE421 by the house
# mechanism (doctrine_date.py) for 2026-12-08.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM — PART 1 (ABJAD). Standard abjad values, stated in the
# table below in full; every term is summed letter by letter from
# that table and the decomposition prints. Variant seats are ruled
# before the weighing, never after: آ أ إ ٱ fold to ا (1) — they are
# alif with a hamza/madda seat, and abjad weighs the letter, not
# the seat-mark; ء (hamza standing alone) carries no abjad value
# (0) — it is not one of the 28 letters of the abjad order; ة (ta
# marbuta) weighs as ه (5) in the primary count — in pause it is
# sounded /h/, and the classical abjad tables seat it with ha —
# with the alternative ة-as-ت (400) count printed beside it
# wherever it occurs, so the parting is a coordinate, not a secret.
# Provenance tiers: the abjad table itself is ATTESTED (the
# classical order and values); a sum computed from it by this
# battery is DERIVED; a seat assigned by the desk's own ruling
# (e.g. the ة alternative) is CONSTRUCTED at that coordinate.
#
# MECHANISM — PART 2 (ABC). Corpus: Tanzil Quran Text (Uthmani,
# Version 1.1), XML edition, 114 surahs / 6,236 ayahs, SHA-256
# verified at run time and printed. Scope: what was processed is
# the Tanzil Uthmani text entire, ayah by ayah, surah by surah;
# surah titles and the editorial basmala headings Tanzil does not
# print as ayahs are NOT in the corpus (the basmala is ayah 1 of
# Surah 1 and ayah 30 of Surah 27 in the text as seated, and
# stands at the head of other surahs only as the traditional
# printed heading, which this corpus does not carry — the
# coordinate is printed, not repaired).
#
# MECHANISM — NORMALIZATION (published, never silent, per the
# precedent's rule). Diacritics (harakat, tanwin, Quranic pause
# and annotation marks U+0610–U+061A, U+064B–U+065F, U+06D6–U+06ED,
# U+0640 tatweel) are stripped: they are recitation marks, not
# letters. Two exceptions, each with its reason: U+0670 (dagger
# alif, alif khanjariyya) COUNTS as ا — in Uthmani orthography it
# is a written alif, a letter of the text, not a vowel mark; and
# the folded forms seat on their base letters: آ أ إ ٱ ى -> ا,
# ة -> ه, ؤ -> و, ئ -> ي; ء standing alone is dropped (no seat
# among the 28, as in the abjad ruling above).
#
# MECHANISM — THE MAPPING LAW (the design decision, in print).
# The Bible audit kept the letters A–G that English already
# carries. Arabic carries none of them, so a mapping must be
# seated, and the seat chosen is the ABJAD ORDER ITSELF: the 28
# letters in classical abjad order are dealt cyclically onto the
# seven ABC seats, A B C D E F G A B C … — four full cycles, each
# seat receiving exactly four letters, no letter privileged, the
# order taken from the tradition's own numerological sequence
# (the same order Part 1 weighs by). Reasoning: any mapping is a
# desk construction (tier CONSTRUCTED, printed as such); the
# abjad-cyclic seat is the least arbitrary construction available
# because it imports no phonetic theory and no transliteration
# convention — it uses only the order the tradition itself keeps.
# ALTERNATIVE TESTED: the HIJAI-CYCLIC seat (the modern
# dictionary order ا ب ت ث ج ح خ د ذ ر ز س ش ص ض ط ظ ع غ ف ق ك ل م
# ن ه و ي dealt cyclically the same way) is run as a sensitivity
# witness for tests 3' and 1' entire and per surah; if the two
# constructions part, the parting prints at its coordinate.
#
# MECHANISM — THE TESTS, AS CALIBRATED BY THE PRECEDENT (run 3):
#   TEST 3' (distribution): the surah's note distribution against
#   the source tongue's own letter frequency — here the published
#   general-Arabic letter-frequency table (Wikipedia, "Arabic
#   letter frequency": Ibn Kathir's al-Bidaya wa-l-Nihaya vols.
#   1–7, al-Mubarakfuri, al-Shuri; 5,122,132 letters), folded onto
#   the 28 base letters by this battery's own normalization rules
#   (آ أ إ ى folded to ا; ة to ه; ؤ to و; ئ to ي; ء dropped and
#   the table renormalized) and then through the mapping law onto
#   A–G. A surah reads NOT ARABIC FREQUENCY only if chi-square
#   p < 0.00044 (≈ Bonferroni 0.05 over 114 surahs) AND TVD >=
#   0.10. Chi-square is a witness; the effect size carries the
#   verdict, exactly as the precedent's calibration ruled.
#   TEST 1' (key): segments are the surah's ayahs (the precedent's
#   chapters, at this corpus's own grain). A KEY HOLDS only if
#   the whole-surah modal note is modal in >= 2/3 of ayahs, its
#   share is >= 20%, TVD >= 0.05, AND >= 50% of the surah's total
#   positive excess over Arabic expectation is carried by the
#   modal note and its fifth in the A–G cycle (A->E, B->F, C->G,
#   D->A, E->B, F->C, G->D).
#   TEST 2 (phrases): maximal repeated substrings of length >= 8
#   occurring >= 2 times, sieved in the precedent's order:
#   (i) identical full-word core in every occurrence -> PROSE;
#   (ii) formula frame (longest common subsequence of the
#   occurrences' word lists) covering >= 80% of the phrase's
#   notes in every occurrence -> PROSE; (iii) controls — the
#   testable population (length >= 10, or length 8–9 with >= 5
#   occurrences) must out-recur, for its length, the largest
#   repeat count in EACH of 10 letter-shuffles and 10
#   word-shuffles of its own surah (seed 777); (iv) shared
#   vocabulary (run 3's mechanism, read at its seat before this
#   run) — if the words appearing in at least two occurrences
#   cover >= 50% of the phrase's notes in EVERY sampled
#   occurrence (first 6), the recurrence is carried by those
#   shared words -> PROSE; a phrase survives (iv) only where
#   its occurrences come from substantially different
#   vocabularies. Survivors
#   of all four sieves print entire, for reading and accounting,
#   as the precedent printed its 77. A surah passes test 2 only
#   if at least one phrase survives all four sieves AND is
#   accounted musical on reading; survivors the desk's accounting
#   classes as NAME / FORMULA / VERBATIM / COLLOCATION /
#   COLLISION are collisions or prose at their coordinates,
#   never dressed as hits.
#   CONJUNCTION (the precedent's rule): BUILT only where all
#   three tests pass in the same surah. RAW == RECONSTRUCTED:
#   every surah's note stream is published (data/streams_quran/)
#   and the battery re-reads the streams and re-derives every
#   printed distribution before it reports — a mismatch stops
#   the run.
#
# DOCTRINE: a negative result at full size is the project's
# honour. Where the data refuses a seat, this script prints the
# refusal; it does not tune a threshold to manufacture a hit.
# =====================================================================

import hashlib
import json
import math
import random
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
XML_PATH = DATA / "quran-uthmani.xml"
XML_SHA256_WANT = ("203f0f1bf3158b1e5be4ab9f8f6870e570aab6d9a626fe6192"
                   "a70b75d4afe0fd")
OUT_TXT = HERE / "pontifex_abc_output.txt"
OUT_JSON = DATA / "per_surah.json"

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
# Folded seats for weighing (reasoning in the header): alif forms
# weigh as alif; hamza alone weighs nothing; ta marbuta weighs as
# ha in the primary count.
ABJAD_FOLD = {"آ": "ا", "أ": "ا", "إ": "ا", "ٱ": "ا", "ى": "ا",
              "ة": "ه", "ؤ": "و", "ئ": "ي", "ء": None}
# Diacritics stripped before weighing a citation-form term.
DIACRITICS = re.compile(r"[ً-ٰٟۖ-ۭ]")

def abjad_weigh(term, ta_marbuta_as_ta=False):
    """Weigh one term letter by letter. Returns (total, steps).

    MECHANISM: strip diacritics; fold variant seats; sum the
    table. With ta_marbuta_as_ta=True the ة seat is read as ت
    (400) instead of ه (5) — the alternative count, printed
    beside the primary wherever ة occurs.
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
        seat = ABJAD_FOLD.get(ch, ch)
        if seat is None:
            steps.append((ch, "no abjad seat", 0))
            continue
        steps.append((ch, seat, ABJAD[seat]))
        total += ABJAD[seat]
    return total, steps

# ---------------------------------------------------------------------
# PART 2 — THE MAPPING LAW AND THE ARABIC REFERENCE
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
# onto base letters by the battery's normalization rules; the raw
# published entries are listed in the instrument. ء (0.31) is
# dropped; the folded table is renormalized inside the run.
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

# Normalization of Uthmani text to base letters (header rules).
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
        # anything else (digits, punctuation) is not a letter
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

CHI2_P_MAX = 0.00044     # ≈ Bonferroni 0.05 / 114 surahs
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
    not_ar = bool(p < CHI2_P_MAX and tvd >= TVD_FLOOR)
    return {"notes": n, "counts": {L: c.get(L, 0) for L in NOTES},
            "pct": {L: round(pct[L], 1) for L in NOTES},
            "chi2": round(chi2, 2), "chi2_p": p, "tvd": round(tvd, 4),
            "test3": "NOT ARABIC FREQUENCY" if not_ar
                     else "ARABIC FREQUENCY"}

def test_key(segments, stream, dist, ref):
    """Test 1' — stability plus tonic/fifth excess concentration.
    Segments are the unit's ayahs (list of note strings)."""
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
# Test 2 machinery — maximal repeats (the precedent's mechanism:
# index every 8-gram, extend by subgroup right, then left).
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

class SurahStream:
    """One surah's note stream with word provenance (per mapping).

    units: [(ayah_label, [written words])]; word_notes parallels
    the words with their mapped note strings; word_spans maps
    (unit, word) -> (first, last) note offsets.
    """
    def __init__(self, ayahs, mapping):
        self.units = []
        self.notes = []
        self.note_unit, self.note_word = [], []
        self.word_spans = {}
        self.ayah_spans = {}
        pos = 0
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
            pos = len(self.notes)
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
    """Share of one occurrence's notes covered by frame words
    (frame given as normalized base-letter strings), matched
    greedily in order over the occurrence's touched words."""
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
    """Largest repeat count per length in 10 letter-shuffles and
    10 word-shuffles of the surah's own matter (seed 777)."""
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
    """Sieve (iv): per sampled occurrence, the share of notes
    carried by words that appear in at least two occurrences."""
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
    for s, positions in reps.items():
        cores = {tuple(ss.core_words(p, len(s))) for p in positions}
        if len(cores) == 1 and len(next(iter(cores))) > 0:
            n_ident += 1
            continue
        # sieve (ii): formula frame from the occurrences' cores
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
        # Run 3's rule: shared words carrying >= 50% in EVERY
        # sampled occurrence = word-carried PROSE; the phrase
        # survives only where some occurrence's vocabulary is
        # substantially its own.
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
# Corpus loading
# ---------------------------------------------------------------------
def load_corpus():
    raw = XML_PATH.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    if sha != XML_SHA256_WANT:
        raise SystemExit(f"CORPUS HASH MISMATCH: {sha}")
    root = ET.fromstring(raw.decode("utf-8"))
    surahs = []
    for sura in root.findall("sura"):
        ayahs = []
        for aya in sura.findall("aya"):
            text = aya.get("text")
            ayahs.append((f"{sura.get('index')}:{aya.get('index')}",
                          text.split()))
        surahs.append({"index": int(sura.get("index")),
                       "name": sura.get("name"), "ayahs": ayahs})
    return sha, surahs

# ---------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------
def main():
    lines = []
    def emit(s=""):
        lines.append(s)
        print(s)

    emit("PONTIFEX + ABC BATTERY — QURAN (STRAND B)")
    emit("=" * 60)

    # ---- self-tests first: the engine proves itself ----
    emit("\n== SELF-TESTS (the engine proves itself before it weighs) ==")
    ruth, ruth_steps = abjad_weigh("راعوث")
    emit(f"راعوث (RUTH, Arabic Bible spelling): "
         + " + ".join(f"{c}={v}" for c, _, v in ruth_steps)
         + f" = {ruth}  [house precedent: 777]")
    assert ruth == 777, "RUTH CHECK FAILED"
    emit("SELF-TEST راعوث = 777: PASS")
    basmala, bas_steps = abjad_weigh("بسم الله الرحمن الرحيم")
    emit("بسم الله الرحمن الرحيم letter by letter: "
         + " + ".join(f"{c}={v}" for c, _, v in bas_steps)
         + f" = {basmala}")
    assert basmala == 786, "BASMALA CHECK FAILED"
    emit("SELF-TEST basmala computed = 786: PASS "
         "(agrees with the commonly cited figure, at its coordinate)")

    # ---- Part 1: the weighing ----
    emit("\n== PART 1 — PONTIFEX ABJAD WEIGHING ==")
    terms = [
        ("القرآن", "al-Qur'an — the Recitation; the book's own title "
                   "for itself (e.g. Q 2:2's ذلك الكتاب stands beside "
                   "it; القرآن is the name under which the text is "
                   "cited entire). آ seats as ا (alif with madda)."),
        ("الإسلام", "al-Islam — submission; the religion's name "
                    "(Q 3:19). همزة-bearing إ seats as ا."),
        ("الله", "Allah — the divine name, weighed ONLY as a "
                 "letter-value exercise (see the caution printed "
                 "in the instrument): ا+ل+ل+ه on the table."),
        ("محمد", "Muhammad — the Prophet's name (Q 3:144 et al.)."),
        ("سورة", "sura — a chapter of the Quran; ة seats as ه (5) "
                 "in the primary count."),
        ("آية", "aya — a verse; also 'a sign'. آ seats as ا; "
                "ة seats as ه (5) in the primary count."),
        ("بسم الله الرحمن الرحيم", "the basmala entire — the "
                 "opening formula of the surahs."),
        ("راعوث", "RUTH in the Arabic Bible's spelling — the "
                  "precedent of record, cross-checked above."),
    ]
    results = {}
    for term, reason in terms:
        total, steps = abjad_weigh(term)
        alt, _ = abjad_weigh(term, ta_marbuta_as_ta=True)
        results[term] = total
        emit(f"\n{term} = {total}  [DERIVED from the ATTESTED table]")
        emit("  " + " + ".join(f"{c}({seat})={v}"
                              for c, seat, v in steps)
             + f" = {total}")
        emit(f"  Reasoning: {reason}")
        if alt != total:
            emit(f"  Alternative seat (ة as ت=400): {alt} "
                 f"[CONSTRUCTED seat, printed as a parting]")
    assert results["الله"] == 66
    assert results["محمد"] == 92
    emit("\nSELF-TESTS الله = 66, محمد = 92: PASS")

    # Bridges — printed only where the arithmetic agrees exactly.
    emit("\n-- Bridges (exact agreement only; near misses named) --")
    emit(f"راعوث = {results['راعوث']} stands as the precedent "
         f"bridge of record (Arabic abjad 777).")
    emit(f"سورة primary = {results['سورة']}; its ة-as-ت alternative "
         f"= {abjad_weigh('سورة', True)[0]} — the alternative seat, "
         f"not the primary, touches 666 (the Greek χξϛ seat of "
         f"Revelation 13:18, isopsephy ATTESTED); printed as a "
         f"CONSTRUCTED-seat coordinate, not a bridge of record.")
    emit("No headline term's primary total equals 777, 93 "
         "(θέλημα, Greek isopsephy ATTESTED), or 441 (אמת, Hebrew "
         "mispar hechrechi ATTESTED) — no further bridge is "
         "claimed; a near miss is printed as a near miss: "
         f"القرآن = {results['القرآن']} stands alone in this set.")

    # ---- Part 2: the ABC analysis ----
    emit("\n== PART 2 — ABC NOTATION ANALYSIS (QURAN ENTIRE) ==")
    sha, surahs = load_corpus()
    n_ayahs = sum(len(s["ayahs"]) for s in surahs)
    emit(f"corpus: Tanzil Uthmani v1.1 XML; sha256 verified; "
         f"{len(surahs)} surahs; {n_ayahs} ayahs")
    assert len(surahs) == 114 and n_ayahs == 6236
    ref_p = reference_notes(MAP_PRIMARY)
    ref_a = reference_notes(MAP_ALT)
    emit("reference (Arabic frequency through the abjad-cyclic "
         "map): " + " ".join(f"{L}={100*ref_p[L]:.1f}%" for L in NOTES))
    emit("mapping (abjad-cyclic): "
         + " ".join(f"{ch}->{MAP_PRIMARY[ch]}" for ch in ABJAD_ORDER))

    streams_dir = DATA / "streams_quran"
    streams_dir.mkdir(exist_ok=True)
    per_surah = {}
    entire_notes_p, entire_notes_a = [], []
    entire_segments_p = []
    t3_pass, t1_pass, t2_pass = [], [], []
    for s in surahs:
        ss = SurahStream(s["ayahs"], MAP_PRIMARY)
        sa = SurahStream(s["ayahs"], MAP_ALT)
        dist = distribution(ss.notes, ref_p)
        key_v, key_d = test_key(ss.ayah_streams, ss.notes, dist, ref_p)
        phrase_v, phrase_d = test_phrases(ss)
        dist_a = distribution(sa.notes, ref_a)
        key_a_v, key_a_d = test_key(sa.ayah_streams, sa.notes,
                                    dist_a, ref_a)
        per_surah[s["index"]] = {
            "surah": s["index"], "name": s["name"],
            "ayahs": len(s["ayahs"]), "distribution": dist,
            "test1_key": key_v, "key_detail": key_d,
            "test2_phrase": phrase_v, "phrase_detail": phrase_d,
            "alt_mapping": {"distribution": dist_a,
                            "test1_key": key_a_v,
                            "key_detail": key_a_d}}
        (streams_dir / f"surah_{s['index']:03d}.txt").write_text(
            f"# Surah {s['index']} ({s['name']}) — {len(ss.notes)} "
            f"notes (abjad-cyclic ABC filter, Tanzil Uthmani)\n"
            + ss.notes + "\n", encoding="utf-8")
        entire_notes_p.append(ss.notes)
        entire_notes_a.append(sa.notes)
        entire_segments_p.extend(ss.ayah_streams)
        if dist["test3"] == "NOT ARABIC FREQUENCY":
            t3_pass.append(s["index"])
        if key_v == "KEY HOLDS":
            t1_pass.append(s["index"])
        if phrase_v == "MUSICAL PHRASE":
            t2_pass.append(s["index"])
        emit(f"Surah {s['index']:3d} ({s['name']}): ayahs="
             f"{len(s['ayahs']):3d} notes={dist['notes']:6d} "
             f"TVD={dist['tvd']:.4f} T3={dist['test3'][:12]:12s} "
             f"T1={key_v:9s} (mode {key_d['modal_note']}, conc "
             f"{key_d['tonal_concentration_pct']}%) "
             f"T2={phrase_v} (reps {phrase_d['distinct_maximal_repeats']}, "
             f"surv {len(phrase_d['survivors'])})")

    entire_p = "".join(entire_notes_p)
    dist_e = distribution(entire_p, ref_p)
    key_e_v, key_e_d = test_key(entire_segments_p, entire_p,
                                dist_e, ref_p)
    entire_a = "".join(entire_notes_a)
    dist_ea = distribution(entire_a, ref_a)
    emit(f"\nENTIRE (primary map): notes={dist_e['notes']} "
         f"TVD={dist_e['tvd']:.4f} T3={dist_e['test3']} "
         f"T1={key_e_v} (mode {key_e_d['modal_note']}, conc "
         f"{key_e_d['tonal_concentration_pct']}%)")
    emit(f"ENTIRE (alt hijai-cyclic map): notes={dist_ea['notes']} "
         f"TVD={dist_ea['tvd']:.4f} T3={dist_ea['test3']}")
    emit(f"Test 3' NOT ARABIC FREQUENCY surahs: {t3_pass}")
    emit(f"Test 1' KEY HOLDS surahs: {t1_pass}")
    emit(f"Test 2 MUSICAL PHRASE surahs (pre-accounting): {t2_pass}")

    # RAW == RECONSTRUCTED: re-read the published streams.
    emit("\n== RAW == RECONSTRUCTED ==")
    ok = True
    for s in surahs:
        txt = (streams_dir / f"surah_{s['index']:03d}.txt") \
            .read_text(encoding="utf-8").splitlines()
        stream = txt[1] if len(txt) > 1 else ""
        d2 = distribution(stream, ref_p)
        d1 = per_surah[s["index"]]["distribution"]
        if d2["counts"] != d1["counts"] or d2["notes"] != d1["notes"]:
            ok = False
            emit(f"Surah {s['index']}: RECONSTRUCTION MISMATCH")
    emit("RAW == RECONSTRUCTED: " + ("PASS — every surah's printed "
         "distribution re-derives from its published stream"
         if ok else "FAIL"))
    assert ok

    # Conjunctive verdict + nearest miss, by the precedent's rule.
    def tests_passed(idx):
        r = per_surah[idx]
        return sum([r["distribution"]["test3"] ==
                    "NOT ARABIC FREQUENCY",
                    r["test1_key"] == "KEY HOLDS",
                    r["test2_phrase"] == "MUSICAL PHRASE"])
    joint = [i for i in per_surah if tests_passed(i) == 3]
    # Nearest miss, by a stated rule: most tests passed; ties
    # broken by closeness on the failing test — for a test-2
    # failure, the number of candidates that reached sieve (iii)
    # (the deeper the survival, the nearer the miss); then by
    # tonal concentration on test 1'.
    ranked = sorted(per_surah, key=lambda i: (
        -tests_passed(i),
        -per_surah[i]["phrase_detail"]["sieve_iii_control_survivors"],
        -per_surah[i]["key_detail"]["tonal_concentration_pct"]))
    nearest = ranked[0] if ranked else None
    emit(f"\nCONJUNCTIVE: surahs passing all three tests: {joint}")
    if nearest:
        r = per_surah[nearest]
        emit(f"NEAREST MISS: Surah {nearest} ({r['name']}) — "
             f"{tests_passed(nearest)}/3 tests pass; "
             f"T3={r['distribution']['test3']} "
             f"(TVD {r['distribution']['tvd']}), "
             f"T1={r['test1_key']} (conc "
             f"{r['key_detail']['tonal_concentration_pct']}%), "
             f"T2={r['test2_phrase']}")
    emit("VERDICT: " + ("BUILT" if joint else
         "UNBUILT as a hidden ABC tune — in every surah and entire, "
         "under the primary mapping; the alternative mapping's "
         "witness prints in the data (per-surah alt_mapping)"))

    result = {"corpus": {"text": "Tanzil Quran Text (Uthmani, "
                         "Version 1.1), XML edition",
                         "sha256": sha, "surahs": 114,
                         "ayahs": n_ayahs},
              "abjad": {t: results[t] for t, _ in terms},
              "surahs": per_surah,
              "entire_primary": {"distribution": dist_e,
                                 "test1_key": key_e_v,
                                 "key_detail": key_e_d},
              "entire_alt": {"distribution": dist_ea},
              "joint_pass": joint,
              "nearest_miss": nearest,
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
