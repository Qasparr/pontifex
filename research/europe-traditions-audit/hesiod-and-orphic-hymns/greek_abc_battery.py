#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# GREEK_ABC_BATTERY.PY — Source 2 of the Europe Traditions Audit
# Program: Hesiod's Theogony and the Orphic Hymns. The ABC
# Notation analysis in THREE readings, arms NEVER merged
# (charter SIII; native-tongue method instrument, Arabic
# program; machinery carried entire from Source 1, Homer):
#
#   READING L — LATIN-FILTER (form of record): the Greek stream
#     transliterated by the published table below, filtered to
#     a-g. Tier: CONSTRUCTED (the transliteration is the desk's;
#     neither Hesiod nor the hymnists wrote Latin). Printed
#     beside the native arms, never instead.
#   READING O — ARM 1 · ORDER (native): the 24-letter Greek
#     alphabetic order (ATTESTED as order) cycled onto the seven
#     diatonic seats, position mod 7.
#   READING V — ARM 2 · VALUE (native): Greek isopsephy values
#     (ATTESTED bank: alpha 1 ... omega 800, with digamma 6,
#     koppa 90, sampi 900 seated in the table though absent from
#     the corpora), seat (value - 1) mod 7.
#
# THE STREAM SEATS: Theogony PerseusDL canonical-greekLit TEI
# (Evelyn-White 1914); Orphic Hymns Abel 1885 via Greek
# Wikisource (the Perseus road failed at its printed coordinate
# — CORPUS-SEAT.md). UNIT LAW, printed: ~100-line blocks —
# Theogony in 100-line blocks of the seated element order;
# Orphic seats (proem + 87 hymns) accumulated whole, hymn
# boundaries respected, into blocks of >= 100 lines; segments
# are line-quarters within each block (the key test's
# provenance units). Reasoning: neither corpus has books; the
# block is the smallest unit that keeps the two corpora's units
# at one scale (~3,500 letters) without cutting a hymn.
# FREQUENCY COURT seat: the companion corpus's pooled
# frequencies pushed through the same reading (Theogony blocks
# vs pooled Orphic, Orphic blocks vs pooled Theogony) — the
# Asian/Source 1 companion-pool form, so no block is judged
# against a pool containing itself. QB1-5's Homer-pool bridge
# stays queued, cross-referenced, not absorbed (HO-34).
#
# NORMALIZATION, published, never silent: case folded; accents,
# breathings, iota subscript and diaeresis stripped (NFD, Mn
# dropped); final sigma folded to sigma; elision marks and all
# non-letters dropped. Every Greek letter sounds in both native
# arms; nothing is filtered there. Orphic titles and fumigation
# rubrics are metadata and never enter the verse stream.
#
# THE BATTERY — identical house battery (Whole-Book / Quran /
# Native-Tongue / Asian / Source 1 calibrated forms): frequency/
# TVD against the companion pool (floor 0.10, chi-square witness
# Bonferroni), key test (modal stable >= 2/3 segments, share
# >= 20%, modal + fifth >= 50% of positive excess, TVD >= 0.05),
# phrase sieves (identical core; formula LCS >= 80%; letter/word
# shuffle controls seed 777, 10+10; shared vocabulary >= 50%),
# collision census. BUILT requires all three legs in the same
# unit. THE HYBRID LAW binds every survivor: verbatim share /
# chance share / RESIDUE; only a surviving residue is a CATCH.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 38' Sagittarius (262° 38' ecliptical), Luna in
# 23° 14' Aquarius (323° 14' ecliptical), dies Lunae,
# Moon 10 / Day 18 of 28, Anno V:xii e.n. (2026 e.v.)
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
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "data" / "corpus"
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
# DOCTRINE: the two native banks. ORDER is the recitation order a
# child of the tongue learns (ATTESTED); VALUE is the Milesian
# isopsephy bank the tongue counts in (ATTESTED). The arms part
# because the systems part: eta is 7th in order, 8 in value; the
# value bank's tens and hundreds fold mod 7 to seats the order
# never assigns. Reasoning rides with the assignment.
# ---------------------------------------------------------------------
ALPHABET = list("αβγδεζηθικλμνξοπρστυφχψω")          # 24 seats
ISOPSEPHY = dict(zip("αβγδεϛζηθικλμνξοπϟρστυφχψωϡ",
                     [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40,
                      50, 60, 70, 80, 90, 100, 200, 300, 400,
                      500, 600, 700, 800, 900]))
ORDER_MAP = {ch: NOTES[i % 7] for i, ch in enumerate(ALPHABET)}
VALUE_MAP = {ch: NOTES[(v - 1) % 7] for ch, v in ISOPSEPHY.items()}
# Latin-filter transliteration (CONSTRUCTED, printed): eta/omega
# fold to e/o, theta/phi/chi/psi expand digraphically, upsilon
# to y. The a-g filter then keeps a b c d e f g only.
TRANSLIT = {"α": "a", "β": "b", "γ": "g", "δ": "d", "ε": "e",
            "ζ": "z", "η": "e", "θ": "th", "ι": "i", "κ": "k",
            "λ": "l", "μ": "m", "ν": "n", "ξ": "x", "ο": "o",
            "π": "p", "ρ": "r", "σ": "s", "τ": "t", "υ": "y",
            "φ": "ph", "χ": "ch", "ψ": "ps", "ω": "o"}


def fold(text):
    """MECHANISM: the published normalization — case folded,
    diacritics stripped, final sigma seated as sigma, only the
    24 letters kept. The digamma does not occur in the seated
    edition's text (its traces are metrical; claim HO-35)."""
    w = unicodedata.normalize("NFD", text.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return "".join(c for c in w.replace("ς", "σ") if c in ORDER_MAP)


def word_notes_order(word):
    return "".join(ORDER_MAP[c] for c in fold(word))


def word_notes_value(word):
    return "".join(VALUE_MAP[c] for c in fold(word))


def word_notes_latin(word):
    lat = "".join(TRANSLIT[c] for c in fold(word))
    return "".join(c.upper() for c in lat if c in "abcdefg")


# ---------------------------------------------------------------------
# Corpus loader — the seats as seated. Theogony: TEI <l>
# elements entire, 100-line blocks. Orphic: verse lines of the
# Abel seat, hymns accumulated whole into >= 100-line blocks.
# Segments are line-quarters of each block.
# ---------------------------------------------------------------------
NS = {"t": "http://www.tei-c.org/ns/1.0"}


def _quarters(label, lines):
    segs = []
    n = len(lines)
    bounds = [round(i * n / 4) for i in range(5)]
    for i in range(4):
        chunk = lines[bounds[i]:bounds[i + 1]]
        if chunk:
            segs.append((f"{label} quarter {i + 1}", 
                         " ".join(chunk).split()))
    return segs


def load_corpus():
    units = []
    root = ET.parse(CORPUS / "tlg0020.tlg001.perseus-grc2.xml"
                    ).getroot()
    th_lines = ["".join(l.itertext()).strip()
                for l in root.findall(".//t:l", NS)]
    for i in range(0, len(th_lines), 100):
        chunk = th_lines[i:i + 100]
        label = f"Theogony block {i // 100 + 1}"
        units.append({"label": label, "group": "theogony",
                      "segments": _quarters(label, chunk),
                      "lines": len(chunk)})
    seats, cur = [], None
    for raw in (CORPUS / "orphic-hymns-abel1885.txt").read_text(
            encoding="utf-8").splitlines():
        if raw.startswith("@@ "):
            cur = {"head": raw[3:], "lines": []}
            seats.append(cur)
        elif raw.startswith("@") or raw.startswith("#") \
                or not raw.strip():
            continue
        else:
            cur["lines"].append(raw)
    block, block_seats = [], []
    def flush(block, block_seats):
        label = ("Orphic block " +
                 f"{block_seats[0].split()[0]}-"
                 f"{block_seats[-1].split()[0]}")
        units.append({"label": label, "group": "orphic",
                      "segments": _quarters(label, block),
                      "lines": len(block)})
    for seat in seats:
        block.extend(seat["lines"])
        block_seats.append(seat["head"])
        if len(block) >= 100:
            flush(block, block_seats)
            block, block_seats = [], []
    if block:
        flush(block, block_seats)
    return units


# ---------------------------------------------------------------------
# The stream — one unit's notes with word provenance (precedent
# shape carried entire).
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
                    core.append(fold(self.raw_units[ui][1][wi]))
        return core

    def span_text(self, start, length):
        touched = self.words_touched(start, length)
        words = [self.raw_units[ui][1][wi] for ui, wi in touched]
        return self.raw_units[touched[0][0]][0], " ".join(words)


# ---------------------------------------------------------------------
# The tests (calibrated house forms, as in the precedent)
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
        w = fold(ss.raw_units[ui][1][wi])
        if fi < len(frame) and w == frame[fi]:
            if (ui, wi) in ss.word_spans:
                a, b = ss.word_spans[(ui, wi)]
                covered += max(0, min(b, end) - max(a, start) + 1)
            fi += 1
    return covered / length if length else 0.0


def _exact_max_from_codes(s, codes, L):
    """Exact maximum multiplicity of any L-gram (precedent's
    verified-rolling-code mechanism, carried entire)."""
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
    import numpy as np
    digits = (np.frombuffer(s.encode("ascii"), dtype=np.uint8)
              .astype(np.uint64) - np.uint64(64))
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
    words = [ss.notes[a:b + 1]
             for (ui, wi), (a, b) in sorted(ss.word_spans.items())]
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
        ws = [fold(ss.raw_units[ui][1][wi])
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
    """Chance Court: C(N-L+1, 2) x (sum p_i^2)^L under the
    stream's own note economy."""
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
        # HYBRID decomposition: verbatim share = occurrences on
        # the modal identical word-core; chance share = the
        # Chance Court's numbers; RESIDUE = the rest.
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
    verdict = "MUSICAL PHRASE" if survivors4 else \
        ("PROSE REPEATS ONLY" if reps else "NO 8+ REPEATS")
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


READINGS = {
    "latin_filter": ("LATIN-FILTER (form of record)",
                     word_notes_latin),
    "arm1_order": ("ARM 1 · ORDER (Greek alphabetic order)",
                   word_notes_order),
    "arm2_value": ("ARM 2 · VALUE (Greek isopsephy)",
                   word_notes_value),
}


def slug(label):
    base = re.sub(r"[^A-Za-z0-9]+", "-", label).strip("-")[:40]
    return base + "-" + hashlib.sha256(
        label.encode("utf-8")).hexdigest()[:6]


def run_reading(rname, units, lines):
    import gc
    rtitle, wfn = READINGS[rname]

    def emit(s=""):
        lines.append(s)
        print(s, flush=True)
    emit(f"\n#### {rtitle} ####")
    p_max = 0.05 / len(units)
    stream_dir = HERE / "data" / "streams"
    stream_dir.mkdir(parents=True, exist_ok=True)
    pooled_counts = {"theogony": Counter(), "orphic": Counter()}
    for u in units:
        ss = UnitStream(u["segments"], wfn)
        pooled_counts[u["group"]].update(ss.notes)
        del ss
        gc.collect()
    pooled = {}
    for grp in ("theogony", "orphic"):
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
        ref = pooled["orphic" if u["group"] == "theogony"
                     else "theogony"]
        dist = distribution(ss.notes, ref, "GREEK", p_max)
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
    emit("HESIOD AND THE ORPHIC HYMNS — ABC BATTERY "
         "(three readings)")
    emit("=" * 64)
    emit(f"Units: {len(units)} ~100-line blocks "
         f"({sum(1 for u in units if u['group']=='theogony')} "
         f"Theogony + {sum(1 for u in units if u['group']=='orphic')} "
         f"Orphic). Corpora as seated in CORPUS-SEAT.md.")
    emit(f"Chi-square witness threshold p < {0.05 / len(units):.2e} "
         f"(Bonferroni 0.05/{len(units)}); TVD floor {TVD_FLOOR}; "
         f"controls seed {CONTROL_SEED}.")
    emit("Frequency Court seat: the companion corpus's pooled "
         "frequencies, pushed through the same reading.")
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
