#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# PALI_ABC_BATTERY.PY — Strand B (Pali Bench V-08), Source 2 of
# the Asian Traditions Audit Program: the ABC Notation analysis
# of the Pali Canon / Tipitaka in BOTH forms from the start,
# arms NEVER merged (Assignment SSV):
#
#   READING L — LATIN-FILTER (the form of record): the roman
#     Pali stream filtered to the Latin alphabet's first seven
#     letters a-g, exactly as the prior batteries ran it.
#   READING O — ARM 1 · ORDER (native): the Pali varnamala
#     order (ATTESTED as order) cycled onto the seven diatonic
#     seats: a letter's position in the varnamala mod 7 is its
#     seat (position counted from 0).
#   READING V — ARM 2 · VALUE: NOT-SEATED for Pali (Assignment
#     SSV): no attested Pali letter-value system seats at this
#     desk, so the arm prints NOT-SEATED at its coordinate in
#     the run output and its JSON, with the reasoning; it is
#     never run and never forced. The DERIVED position bank of
#     the Pontifex weighing is a weighing bank, not a value
#     system of the tradition, and does NOT seat this arm.
#
# THE STREAM SEAT, printed in the open: SuttaCentral's bilara-data
# seats the Mahasanggiti edition root texts in ROMAN Pali; that
# roman stream is the seated stream (CORPUS-SEAT.md). Pali's own
# scripts (Sinhala / Burmese / Thai / Khmer / Devanagari) are NOT
# REACHED as streams. The roman stream IS the edition's own form,
# not a transliteration substituted by this desk; the varnamala
# token mapping over it (digraph aspirates as single letters,
# longest match first) is printed in full below.
#
# THE BATTERY — identical house battery for each reading run
# (the Whole-Book ABC audit and the Quran / Native-Tongue /
# Vedas batteries' calibrated forms, machinery carried from the
# Source 1 precedent, not re-invented): frequency/TVD key test
# against Pali's own letter frequencies (Frequency Court seat,
# printed: the COMPANION corpus of record — the four Nikayas
# pooled vs the Khuddaka Nikaya books pooled, each unit tested
# against the OTHER pool's frequencies pushed through the same
# reading; an independent published Pali prose frequency table
# was NOT REACHED at this desk, and the cross-corpus seat is
# printed rather than a table invented); RAW vs RECONSTRUCTED
# (every unit's note stream is published under data/streams/,
# and the pooled counts re-derive from them); repeat sieves
# with prose-family accounting; shuffle baselines (10 letter-
# shuffles + 10 word-shuffles, seed 777); collision census with
# chance expectations printed.
#
# THE HYBRID LAW (Assignment SSIV, the founder's ruling
# 2026-12-08 18:33 EST) binds every survivor: each is DECOMPOSED
# before it is reported — verbatim share / chance share /
# RESIDUE — and printed in the law's form. Only a residue
# surviving decomposition is a CATCH.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-08 e.v. — the program's date face for 2026-12-08,
# carried from the assignment of record.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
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
CORPUS = HERE / "data" / "corpus" / "sutta"
RESEARCH = HERE.parents[1]                     # pontifex/research
sys.path.insert(0, str(RESEARCH / "whole-book-abc-audit"))
import whole_book_abc_audit as wba             # chi2_sf, maximal_repeats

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
sys.setrecursionlimit(300000)

# ---------------------------------------------------------------------
# The Pali varnamala (ATTESTED as order; the same seat as
# PONTIFEX-WEIGHING.md Table (a)): 8 vowels, 32 consonants in
# their vargas with the semivowel/sibilant close and l, then the
# niggahita m. Tokens are matched longest-first over the
# normalized roman text (digraph aspirates are single letters).
# ---------------------------------------------------------------------
VARNAMALA_TOKENS = [
    "a", "ā", "i", "ī", "u", "ū", "e", "o",
    "k", "kh", "g", "gh", "ṅ", "c", "ch", "j", "jh", "ñ",
    "ṭ", "ṭh", "ḍ", "ḍh", "ṇ", "t", "th", "d", "dh", "n",
    "p", "ph", "b", "bh", "m", "y", "r", "l", "v", "s", "h",
    "ḷ", "ṃ"]
ORDER_MAP = {tok: NOTES[i % 7]
             for i, tok in enumerate(VARNAMALA_TOKENS)}
_TOKEN_RE = re.compile(
    "(" + "|".join(re.escape(t) for t in
                   sorted(VARNAMALA_TOKENS, key=len, reverse=True))
    + ")")


def normalize_pali(text):
    """Published normalization: case folded; m -> m (the bilara
    stream's niggahita glyph unified with the seat's)."""
    return unicodedata.normalize("NFC", text.lower()).replace("ṁ", "ṃ")


def tokenize_word(word):
    """One written word -> its varnamala token list (every token
    is a varnamala letter; characters outside the mapping —
    digits, punctuation, Latin debris — are dropped)."""
    return _TOKEN_RE.findall(normalize_pali(word))


def word_notes_order(tokens):
    """ARM 1: every letter sounds, seated by varnamala order."""
    return "".join(ORDER_MAP[t] for t in tokens)


def word_notes_latin(raw_word):
    """READING L: the prior batteries' filter — diacritics folded
    to their base letters, the letters a-g kept as themselves."""
    base = "".join(ch for ch in unicodedata.normalize(
        "NFD", raw_word.lower())
        if unicodedata.category(ch) != "Mn")
    base = base.replace("ṁ", "m")
    return "".join(ch.upper() for ch in base if ch in "abcdefg")


# ---------------------------------------------------------------------
# Corpus loaders — every text as seated in CORPUS-SEAT.md.
# A unit: {"label", "group" ("nikaya"/"kn"), "segments":
# [(label, [raw words])]} — one segment per bilara file (one
# sutta / text), its words the file's segment values in order.
# ---------------------------------------------------------------------
def _natkey(p):
    """Natural file order (sn1.2 before sn1.10): the bilara seat
    names its files by sutta number; reading order follows it."""
    return [int(t) if t.isdigit() else t
            for t in re.split(r"(\d+)", p.name)]


def _load_book(files, label, group):
    files = sorted(files, key=_natkey)
    segs = []
    for f in files:
        d = json.loads(f.read_text(encoding="utf-8"))
        words = []
        for v in d.values():
            words.extend(v.split())
        if words:
            segs.append((f.stem.replace("_root-pli-ms", ""), words))
    return {"label": label, "group": group, "segments": segs}


def load_corpus():
    units = []
    for code, label in [("dn", "Dīgha Nikāya"),
                        ("mn", "Majjhima Nikāya"),
                        ("sn", "Saṁyutta Nikāya"),
                        ("an", "Aṅguttara Nikāya")]:
        units.append(_load_book(sorted((CORPUS / code).rglob("*.json")),
                                label, "nikaya"))
    kn_names = {
        "kp": "Khuddakapāṭha", "dhp": "Dhammapada", "ud": "Udāna",
        "iti": "Itivuttaka", "snp": "Sutta Nipāta", "vv": "Vimānavatthu",
        "pv": "Petavatthu", "thag": "Theragāthā", "thig": "Therīgāthā",
        "tha-ap": "Therāpadāna", "thi-ap": "Therīpadāna", "ja": "Jātaka",
        "mnd": "Mahāniddesa", "cnd": "Cūḷaniddesa", "ps": "Paṭisambhidāmagga",
        "bv": "Buddhavaṁsa", "cp": "Cariyāpiṭaka", "ne": "Nettippakaraṇa",
        "pe": "Peṭakopadesa", "mil": "Milindapañha"}
    for code in sorted(kn_names):
        d = CORPUS / "kn" / code
        if d.is_dir():
            units.append(_load_book(sorted(d.rglob("*.json")),
                                    f"KN · {kn_names[code]}", "kn"))
    return units


# ---------------------------------------------------------------------
# The stream — one unit's notes with word provenance, per reading.
# (The precedent's UnitStream shape, carried entire.)
# ---------------------------------------------------------------------
class UnitStream:
    def __init__(self, segments, word_fn):
        self.units = []
        self.notes = []
        self.note_unit, self.note_word = [], []
        self.word_spans, self.seg_spans = {}, {}
        for si, (label, words) in enumerate(segments):
            start = len(self.notes)
            keys = []
            for wi, w in enumerate(words):
                wn = word_fn(w)
                keys.append(wn)
                if wn:
                    self.word_spans[(si, wi)] = (
                        len(self.notes), len(self.notes) + len(wn) - 1)
                for note in wn:
                    self.notes.append(note)
                    self.note_unit.append(si)
                    self.note_word.append(wi)
            self.units.append((label, keys))
            self.seg_spans[si] = (start, len(self.notes))
        self.notes = "".join(self.notes)
        self.seg_streams = [self.notes[a:b] for a, b in
                            (self.seg_spans[i]
                             for i in range(len(segments)))]
        self.raw_units = segments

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
                    core.append(self.raw_units[ui][1][wi])
        return core

    def span_text(self, start, length):
        touched = self.words_touched(start, length)
        words = [self.raw_units[ui][1][wi] for ui, wi in touched]
        return self.raw_units[touched[0][0]][0], " ".join(words)


# ---------------------------------------------------------------------
# The tests (the calibrated house forms, as in the precedent)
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
            "chi2": round(chi2, 2), "chi2_p": p,
            "tvd": round(tvd, 4),
            "test3": f"NOT {tongue} FREQUENCY" if not_freq
                     else f"{tongue} FREQUENCY"}


def test_key(seg_streams, stream, dist, ref):
    whole = Counter(stream)
    mode, mode_n = whole.most_common(1)[0]
    share = mode_n / len(stream) if stream else 0.0
    agree = sum(1 for s in seg_streams
                if s and Counter(s).most_common(1)[0][0] == mode)
    seg_frac = agree / len(seg_streams) if seg_streams else 0.0
    devs = {L: (dist["pct"][L] / 100.0 - ref[L]) for L in NOTES}
    positive = sum(max(0.0, d) for d in devs.values())
    fifth = FIFTH[mode]
    tonal = ((max(0.0, devs[mode]) + max(0.0, devs[fifth]))
             / positive if positive > 0 else 0.0)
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
    touched = ss.words_touched(start, length)
    fi, covered, end = 0, 0, start + length - 1
    for (ui, wi) in touched:
        w = ss.raw_units[ui][1][wi]
        if fi < len(frame) and w == frame[fi]:
            if (ui, wi) in ss.word_spans:
                a, b = ss.word_spans[(ui, wi)]
                covered += max(0, min(b, end) - max(a, start) + 1)
            fi += 1
    return covered / length if length else 0.0


def _exact_max_from_codes(s, codes, L):
    """The EXACT maximum multiplicity (>=2, else 0) of any L-gram
    in s, given uint64 polynomial rolling codes of its L-grams.
    MECHANISM: groups are taken in descending code-count order;
    each group is verified exactly (a Counter over its actual
    substrings); the search stops when the next group's code
    count cannot beat the best exact count found. Hash
    collisions can only merge groups, never split them, and
    every merged group is opened and counted exactly — the
    returned number is the precedent's own quantity, exact."""
    import numpy as np
    if len(codes) == 0:
        return 0
    vals, counts = np.unique(codes, return_counts=True)
    order = np.argsort(-counts, kind="stable")
    best = 0
    for idx in order:
        c = int(counts[idx])
        if c < 2 or c <= best:
            break
        pos = np.flatnonzero(codes == vals[idx])
        sub = Counter(s[int(p):int(p) + L] for p in pos)
        exact = max(sub.values())
        if exact > best:
            best = exact
    return best


def _shuffle_maxima(s, lengths):
    """Per-length exact shuffle maxima for ONE shuffled string.
    MECHANISM (the desk speed correction, printed in
    ABC-ANALYSIS SI): rolling uint64 codes are stepped length by
    length (base 131 over digits+1); counts are taken only at
    the needed lengths and verified exactly per
    _exact_max_from_codes; and once a needed length's exact
    maximum is 0, every larger length's is 0 with it (a repeated
    (L+1)-gram contains a repeated L-gram), so the stepping
    stops — in shuffled streams repeats die young, which is
    what makes the precedent's control form close at Pali
    stream sizes at all."""
    import numpy as np
    digits = (np.frombuffer(s.encode("ascii"), dtype=np.uint8)
              .astype(np.uint64) - np.uint64(64))  # A->1 .. G->7
    n = len(digits)
    want = sorted(lengths)
    out = {}
    cur = np.zeros(n, dtype=np.uint64)
    wi = 0
    for L in range(1, want[-1] + 1):
        cur = cur[:n - L + 1] * np.uint64(131) + digits[L - 1:]
        if wi < len(want) and L == want[wi]:
            m = _exact_max_from_codes(s, cur, L) if n >= L else 0
            out[L] = m
            wi += 1
            if m == 0:
                break
    for L in want:
        out.setdefault(L, 0)
    return out


def control_maxima(ss, lengths, rng):
    words = []
    for (ui, wi), (a, b) in sorted(ss.word_spans.items()):
        words.append(ss.notes[a:b + 1])
    letter_max = {L: 0 for L in lengths}
    word_max = {L: 0 for L in lengths}
    notes = list(ss.notes)
    for _ in range(N_CONTROLS):
        rng.shuffle(notes)
        s = "".join(notes)
        for L, m in _shuffle_maxima(s, lengths).items():
            letter_max[L] = max(letter_max[L], m)
    for _ in range(N_CONTROLS):
        ws = words[:]
        rng.shuffle(ws)
        s = "".join(ws)
        for L, m in _shuffle_maxima(s, lengths).items():
            word_max[L] = max(word_max[L], m)
    return letter_max, word_max


def shared_vocab_coverage(ss, positions, length):
    occ_words, freq = [], Counter()
    for p in positions[:6]:
        ws = [ss.raw_units[ui][1][wi]
              for ui, wi in ss.words_touched(p, length)]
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


def expected_colliding_pairs(stream, L):
    """Chance Court: expected colliding pairs at length L under
    independence from the stream's own note economy —
    C(N-L+1, 2) x (sum p_i^2)^L. Printed beside every census."""
    n = len(stream)
    if n < L + 1:
        return 0.0
    c = Counter(stream)
    s2 = sum((v / n) ** 2 for v in c.values())
    return round(math.comb(n - L + 1, 2) * (s2 ** L), 2)


def test_phrases(ss):
    reps = maximal_repeats(ss.notes)
    n_ident = n_formula = 0
    testable = []
    for s, positions in reps.items():
        # MECHANISM (the same desk speed correction): sieve (i)
        # asks only whether EVERY occurrence's word-core is one
        # identical non-empty core. The precedent built the full
        # set of cores; here the cores are compared against the
        # first with early exit at the first parting — the
        # identical-core verdict is the same quantity, and the
        # frame below still takes the first 20 core lists entire.
        core_lists = [ss.core_words(p, len(s))
                      for p in positions[:20]]
        first_core = tuple(core_lists[0]) if core_lists else ()
        identical = bool(first_core) and all(
            tuple(cl) == first_core for cl in core_lists)
        if identical and len(positions) > len(core_lists):
            for p in positions[len(core_lists):]:
                if tuple(ss.core_words(p, len(s))) != first_core:
                    identical = False
                    break
        if identical:
            n_ident += 1
            continue
        frame = core_lists[0]
        for cl in core_lists[1:]:
            frame = _lcs_words(frame, cl)
        if frame and all(formula_coverage(ss, p, len(s), frame)
                         >= FORMULA_COV_MIN
                         for p in positions[:20]):
            n_formula += 1
            continue
        if len(s) >= 10 or (len(s) >= 8 and len(positions) >= 5):
            testable.append((s, positions))
    survivors3, lmax, wmax = [], {}, {}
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
    detail = []
    for s, positions in survivors4:
        # HYBRID decomposition (Assignment SSIV): the verbatim
        # share is the occurrences whose full-word core is the
        # modal core — one text saying the same thing again; the
        # chance share is the Chance Court's numbers at this
        # length; the RESIDUE is what neither share carries.
        cores = [tuple(ss.core_words(p, len(s))) for p in positions]
        modal_core, modal_n = Counter(cores).most_common(1)[0]
        verbatim_n = modal_n if modal_core else 0
        residue_n = len(positions) - verbatim_n
        label, txt = ss.span_text(positions[0], len(s))
        detail.append({
            "phrase": s, "length": len(s),
            "occurrences": len(positions),
            "first_source": f"{label} — {txt}",
            "hybrid": {
                "verbatim_share": f"{verbatim_n}/{len(positions)}"
                    " occurrences on one identical word-core",
                "chance_share": {
                    "expected_colliding_pairs_at_L":
                        expected_colliding_pairs(ss.notes, len(s)),
                    "letter_shuffle_max": lmax.get(len(s)),
                    "word_shuffle_max": wmax.get(len(s))},
                "residue_occurrences": residue_n,
                "residue_faces": bool(residue_n >= 2)}})
    verdict = "MUSICAL PHRASE" if survivors4 else (
        "PROSE REPEATS ONLY" if reps else "NO 8+ REPEATS")
    return verdict, {
        "distinct_maximal_repeats": len(reps),
        "sieve_i_identical_core": n_ident,
        "sieve_ii_formula_coverage": n_formula,
        "testable_after_i_ii": len(testable),
        "sieve_iii_control_survivors": len(survivors3),
        "sieve_iv_word_carried": n_carried,
        "collision_census": {
            "expected_pairs_L8": expected_colliding_pairs(
                ss.notes, 8),
            "expected_pairs_L10": expected_colliding_pairs(
                ss.notes, 10),
            "distinct_repeats_L8plus": len(reps)},
        "survivors": detail}


# ---------------------------------------------------------------------
# The runner — readings in their own processes, arms never merged.
# ---------------------------------------------------------------------
READINGS = {
    "latin_filter": ("LATIN-FILTER (form of record)",
                     lambda w: word_notes_latin(w)),
    "arm1_order": ("ARM 1 · ORDER (varnamala)",
                   lambda w: word_notes_order(tokenize_word(w))),
}

ARM2_NOT_SEATED = {
    "reading": "arm2_value",
    "status": "NOT-SEATED",
    "reasoning": "Assignment SSV: no value system of Pali's own "
                 "seat attests at this desk. The DERIVED position "
                 "bank of the Pontifex weighing is a desk "
                 "derivation from the attested order, not an "
                 "attested Pali value system, and does not seat "
                 "this arm. The arm is printed at its coordinate, "
                 "never run, never forced."}


def slug(label):
    """Stream filename slug. MECHANISM (a desk correction,
    printed in ABC-ANALYSIS SI): the plain slug collided for
    Therapadana / Theripadana (their diacritics fold to the
    same ASCII), so a 6-hex hash of the full label rides the
    slug — every unit's stream is its own file."""
    base = re.sub(r"[^A-Za-z0-9]+", "-", label).strip("-")[:40]
    return base + "-" + hashlib.sha256(
        label.encode("utf-8")).hexdigest()[:6]


def run_reading(rname, units, lines):
    """One reading entire, in its own process (the Source 1
    precedent's correction: one reading per process, one stream
    at a time, results written after every unit)."""
    import gc
    rtitle, wfn = READINGS[rname]
    def emit(s=""):
        lines.append(s)
        print(s, flush=True)
    emit(f"\n#### {rtitle} ####")
    n_units = len(units)
    p_max = 0.05 / n_units
    stream_dir = HERE / "data" / "streams"
    stream_dir.mkdir(parents=True, exist_ok=True)
    # Pass 1: pooled counts per group (counters only, no streams
    # held) — the companion-corpus reference, pushed through.
    pooled_counts = {"nikaya": Counter(), "kn": Counter()}
    for u in units:
        ss = UnitStream(u["segments"], wfn)
        pooled_counts[u["group"]].update(ss.notes)
        del ss
        gc.collect()
    pooled = {}
    for grp in ("nikaya", "kn"):
        tot = sum(pooled_counts[grp].values())
        pooled[grp] = {L: (pooled_counts[grp].get(L, 0) / tot
                           if tot else 0.0) for L in NOTES}
        emit(f"Pooled {grp}: {tot} notes · " +
             " · ".join(f"{L} {100 * pooled[grp][L]:.1f}%"
                        for L in NOTES))
    reading = {"units": [], "built_units": [], "key_units": [],
               "notfreq_units": [], "musical_units": [],
               "survivors": []}
    out_json = HERE / f"abc_results_{rname}.json"
    for u in units:
        ss = UnitStream(u["segments"], wfn)
        ref = pooled["kn" if u["group"] == "nikaya" else "nikaya"]
        dist = distribution(ss.notes, ref, "PALI", p_max)
        key_v, key_d = test_key(ss.seg_streams, ss.notes, dist, ref)
        phr_v, phr_d = test_phrases(ss)
        built = (dist["test3"].startswith("NOT")
                 and key_v == "KEY HOLDS"
                 and phr_v == "MUSICAL PHRASE")
        reading["units"].append({
            "unit": u["label"], "notes": dist["notes"],
            "distribution": dist, "key": key_d,
            "key_verdict": key_v, "phrases_verdict": phr_v,
            "phrases": phr_d, "built": built})
        if built:
            reading["built_units"].append(u["label"])
        if key_v == "KEY HOLDS":
            reading["key_units"].append(u["label"])
        if dist["test3"].startswith("NOT"):
            reading["notfreq_units"].append(u["label"])
        if phr_v == "MUSICAL PHRASE":
            reading["musical_units"].append(u["label"])
        for sv in phr_d["survivors"]:
            reading["survivors"].append({"unit": u["label"], **sv})
        (stream_dir / f"{slug(u['label'])}__{rname}.txt"
         ).write_text(ss.notes, encoding="utf-8")
        emit(f"- {u['label']}: {dist['notes']} notes · TVD "
             f"{dist['tvd']} {dist['test3']} · {key_v} "
             f"(conc {key_d['tonal_concentration_pct']}%) · "
             f"{phr_v} (reps {phr_d['distinct_maximal_repeats']}, "
             f"survivors {len(phr_d['survivors'])})"
             + (" · ** BUILT **" if built else ""))
        del ss
        gc.collect()
        out_json.write_text(json.dumps(
            {"reading": rname, **reading},
            ensure_ascii=False, indent=1), encoding="utf-8")
    verdict = ("BUILT — " + "; ".join(reading["built_units"])
               if reading["built_units"] else
               f"UNBUILT as a hidden ABC tune ({rname})")
    reading["verdict"] = verdict
    emit(f"READING VERDICT: {verdict}")
    emit(f"  key-holds: {len(reading['key_units'])}; "
         f"not-frequency: {len(reading['notfreq_units'])}; "
         f"musical-phrase units: {len(reading['musical_units'])}; "
         f"survivors total: {len(reading['survivors'])}")
    for sv in reading["survivors"]:
        h = sv["hybrid"]
        emit(f"  SURVIVOR [{sv['unit']}] {sv['phrase']} len "
             f"{sv['length']} x{sv['occurrences']} — "
             f"{sv['first_source']}")
        emit(f"    HYBRID — verbatim share: {h['verbatim_share']} "
             f"· chance share: expected colliding pairs at L="
             f"{sv['length']}: "
             f"{h['chance_share']['expected_colliding_pairs_at_L']}"
             f" (baseline: letter-shuffle max "
             f"{h['chance_share']['letter_shuffle_max']}, "
             f"word-shuffle max "
             f"{h['chance_share']['word_shuffle_max']}, controls "
             f"seed 777, 10+10) · RESIDUE: "
             f"{h['residue_occurrences']} occurrence(s) — the "
             f"residue {'faces' if h['residue_faces'] else 'fails'}"
             f" the composition test on its own.")
    out_json.write_text(json.dumps({"reading": rname, **reading},
                                   ensure_ascii=False, indent=1),
                        encoding="utf-8")
    return reading


def main():
    units = load_corpus()
    lines = []
    def emit(s=""):
        lines.append(s)
        print(s, flush=True)
    emit("PALI CANON / TIPITAKA — ABC BATTERY (three readings; "
         "ARM 2 NOT-SEATED)")
    emit("=" * 64)
    emit(f"Units: {len(units)} "
         f"({sum(1 for u in units if u['group'] == 'nikaya')} "
         f"Nikayas, {sum(1 for u in units if u['group'] == 'kn')} "
         f"KN books). Corpus: Sutta Pitaka entire as seated in "
         f"CORPUS-SEAT.md (bilara-data, Mahasanggiti root texts, "
         f"roman Pali).")
    emit(f"Chi-square witness threshold p < {0.05 / len(units):.2e} "
         f"(Bonferroni 0.05/{len(units)}); TVD floor {TVD_FLOOR}; "
         f"controls seed {CONTROL_SEED}.")
    emit("Frequency Court seat: the companion corpus of record "
         "(Nikaya units vs pooled KN frequencies; KN units vs "
         "pooled Nikaya frequencies), pushed through the same "
         "reading.")
    emit("")
    emit("#### ARM 2 · VALUE ####")
    emit("NOT-SEATED — " + ARM2_NOT_SEATED["reasoning"])
    (HERE / "abc_results_arm2_value.json").write_text(json.dumps(
        ARM2_NOT_SEATED, ensure_ascii=False, indent=1),
        encoding="utf-8")
    only = sys.argv[1] if len(sys.argv) > 1 else None
    for rname in READINGS:
        if only and rname != only:
            continue
        run_reading(rname, units, lines)
    suffix = f"_{only}" if only else ""
    (HERE / f"abc_battery_output{suffix}.txt").write_text(
        "\n".join(lines) + "\n", encoding="utf-8")
    emit(f"\nWROTE abc_battery_output{suffix}.txt + per-reading "
         f"JSON + data/streams/ (RAW == RECONSTRUCTED)")


if __name__ == "__main__":
    import threading
    threading.stack_size(1024 * 1024 * 1024)
    t = threading.Thread(target=main)
    t.start()
    t.join()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
