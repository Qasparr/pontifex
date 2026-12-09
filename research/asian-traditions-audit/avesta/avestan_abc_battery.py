#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# AVESTAN_ABC_BATTERY.PY — Strand B (Avestan Bench V-10, Cardinal
# W), Source 8 of the Asian Traditions Audit Program: the ABC
# Notation analysis of the Avesta (Avestan) in BOTH forms from
# the start, arms NEVER merged (Assignment SSV):
#
#   READING L — LATIN-FILTER (the form of record): the roman
#     Avestan stream filtered to a-g, as the prior batteries ran
#     it (c enters via c-caron; schwa and the Greek-letter seats
#     sound nothing in this filter — printed on its face).
#   READING O — ARM 1 · ORDER (native): the Avestan alphabet
#     order (ATTESTED as order; PONTIFEX-WEIGHING.md Table (a),
#     45 seats) cycled onto the seven diatonic seats, position
#     mod 7.
#   READING V — ARM 2 · VALUE: NOT-SEATED for Avestan (Assignment
#     SSV): no attested Avestan letter-value system seats at this
#     desk; printed at its coordinate, never run.
#
# THE STREAM SEAT: the TITUS Avestan Corpus (Geldner edition
# transliterations; CORPUS-SEAT.md), 248 part pages fetched and
# hashed entire. THE UNIT LAW, printed: the Gathas as ONE unit
# (Y 28-34, 43-51, 53); the Yasna Haptanghaiti block as one unit
# (Y 35-42); the Yasna remainder in two blocks (Y 0-27; Y 52,
# 54-72); the other seated books per book (Yasts, Videvdad,
# Visperad, the Khordeh Avesta seats, the minor texts, the
# Fragments). STRATIGRAPHY COORDINATE, printed in the battery
# itself: the Gathas and Haptanghaiti units are OLD AVESTAN; all
# other units are YOUNG AVESTAN; the Frequency Court's companion
# reference is the other stratum's pool (leave-one-out at the
# stratum level, as the benches ran it). Pahlavi (Zand) parts of
# the TITUS corpus are NOT seated as units (CORPUS-SEAT.md).
#
# EXTRACTION LAW, printed, never silent: markup stripped; the
# header cut at the first Chapter marker and the tail at the
# TITUS colophon line; verse segments TITUS labels C* (the
# Pahlavi / Sanskrit commentary verses interleaved in Y 9 and
# the fragments) are DROPPED — they are Zand, not Avesta;
# parenthetical recitation notes dropped; structural labels
# (Chapter / Paragraph / Verse / Strophe) removed; digits and
# editorial marks removed. Segments split at Paragraph markers,
# any run past 400 words chunked. In Y 9 some Zand gloss words
# ride inside kept verses — printed as this seat's coordinate
# in CORPUS-SEAT.md, not silently cleaned further.
#
# THE BATTERY — identical house battery (Whole-Book / Quran /
# Native-Tongue / Vedas / Pali / Jain calibrated forms, machinery
# carried from the Source 7 precedent entire): frequency/TVD
# against Avestan's own letter frequencies (Frequency Court
# seat: the COMPANION stratum pool, above); RAW vs
# RECONSTRUCTED (streams published under data/streams/); repeat
# sieves with prose-family accounting (the Yasna's liturgical
# refrains and the Gathas' verse structures are families —
# accounted in ABC-ANALYSIS.md); shuffle baselines (10+10,
# seed 777); collision census.
#
# THE HYBRID LAW (Assignment SSIV) binds every survivor:
# verbatim share / chance share / RESIDUE, printed in the law's
# form. Only a surviving residue is a CATCH.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-08 e.v. — the program's date face for 2026-12-08.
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
# The Avestan alphabet (ATTESTED as order; the same seat as
# PONTIFEX-WEIGHING.md Table (a)): 14 vowels, then the consonants
# in the tradition's recited order — 45 seats. Tokens are matched
# longest-first over the normalized roman text.
# ---------------------------------------------------------------------
ALPHABET = [
    "a", "\u0101", "\u0259", "\u0259\u0304", "e", "\u0113", "o", "\u014d",
    "\u00e5", "\u0105", "i", "\u012b", "u", "\u016b",
    "k", "g", "\u03b3", "x", "x\u02b7",
    "\u010d", "\u01f0",
    "\u1e6f", "\u03b8", "d", "\u03b4", "t",
    "p", "f", "b", "\u03b2",
    "\u014b", "\u014b\u0301", "\u014b\u02b7", "n", "m",
    "y", "w", "v", "r",
    "s", "z", "\u0161", "\u017e", "\u1e63\u030c", "h"]
ORDER_MAP = {tok: NOTES[i % 7] for i, tok in enumerate(ALPHABET)}
_TOKEN_RE = re.compile(
    "(" + "|".join(re.escape(t) for t in
                   sorted(ALPHABET, key=len, reverse=True)) + ")")


def normalize_avestan(text):
    """Published normalization (shared with the Pontifex
    weighing): case folded; TITUS glyph variants seated
    (theta-symbol -> theta, t + U+0330 -> the syllable-boundary
    seat, s-caron + dot-below -> the dot-below sibilant seat,
    x / eng + U+1D65 -> the labialized seats, eng + acute ->
    the acute nasal seat, a-macron + ring -> a-ring); Geldner's
    glide spellings ii / uu read as y / w; stray combining marks
    stripped (the macron, acute and caron that form seats are
    kept)."""
    w = unicodedata.normalize("NFC", text.lower())
    w = w.replace("\u03d1", "\u03b8").replace("\u03f4", "\u03b8")
    w = w.replace("t\u0330", "\u1e6f").replace("\u0161\u0323",
                                              "\u1e63\u030c")
    w = w.replace("x\u1d65", "x\u02b7").replace("\u014b\u1d65",
                                                 "\u014b\u02b7")
    w = w.replace("\u0101\u030a", "\u00e5").replace("a\u030a",
                                                      "\u00e5")
    w = "".join(ch for ch in w
                if unicodedata.category(ch) != "Mn"
                or ch in "\u0304\u0301\u030c")
    w = w.replace("ii", "y").replace("uu", "w")
    return w


def tokenize_word(word):
    """One written word -> its alphabet token list (characters
    outside the mapping — digits, punctuation, Latin debris,
    unseated Zand letters — are dropped by the tokenizer and
    sound nothing in ARM 1)."""
    return _TOKEN_RE.findall(normalize_avestan(word))


def word_notes_order(tokens):
    """ARM 1: every letter sounds, seated by alphabet order."""
    return "".join(ORDER_MAP[t] for t in tokens)


def word_notes_latin(raw_word):
    """READING L: the prior batteries' filter — diacritics folded
    to their base letters, the letters a-g kept as themselves."""
    base = "".join(ch for ch in unicodedata.normalize(
        "NFD", raw_word.lower())
        if unicodedata.category(ch) != "Mn")
    return "".join(ch.upper() for ch in base if ch in "abcdefg")


# ---------------------------------------------------------------------
# Corpus loaders — every text as seated in CORPUS-SEAT.md.
# A unit: {"label", "group" ("old"/"young"), "segments":
# [(label, [raw words])]} — segments split at the texts' own
# Paragraph markers, chunked past 400 words.
# ---------------------------------------------------------------------
_VERSE = re.compile(r"Verse:\s*(\S+)")
_STRUCT = re.compile(
    r"(Chapter|Paragraph|Strophe):\s*\S+|Part No\.\s*\d+|"
    r"Book:\s*\S+(\s+\S+)?")


def _extract_paragraphs(path):
    """One TITUS part -> its paragraph word-lists, under the
    extraction law printed in the header: markup stripped, the
    header cut at the first Chapter marker, the tail at the
    TITUS colophon line, C-labelled verse segments (Zand
    commentary) dropped, parenthetical recitation notes
    dropped, structural labels / digits / editorial marks
    removed."""
    import html as _html
    t = path.read_text(encoding="utf-8", errors="ignore")
    t = re.sub(r"<(style|script)[^>]*>.*?</\1>", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    t = _html.unescape(t)
    t = t.split("This text is part of the TITUS edition")[0]
    i = t.find("Chapter:")
    if i > 0:
        t = t[i:]
    # Drop C-labelled verse segments (Zand), keep the rest.
    parts = _VERSE.split(t)
    kept = [parts[0]]
    for j in range(1, len(parts), 2):
        label, seg = parts[j], parts[j + 1] if j + 1 < len(parts) else ""
        if not label.startswith("C"):
            kept.append(seg)
    t = " ".join(kept)
    t = re.sub(r"\([^)]*\)", " ", t)
    paras, cur = [], []
    for chunk in re.split(r"Paragraph:\s*\S+", t):
        chunk = _STRUCT.sub(" ", chunk)
        chunk = re.sub(r"[^\w\s.\u0300-\u036f\u1d65\u02b7-]",
                       " ", chunk, flags=re.UNICODE)
        words = [w for w in re.split(r"[\s.]+", chunk)
                 if any(ch.isalpha() for ch in w)]
        if words:
            paras.append(words)
    return paras


def _segments(paras, label):
    """Segmentation law, printed: one segment per Paragraph,
    any run past 400 words chunked — segments are provenance
    units for the key test."""
    segs = []
    for words in paras:
        for k in range(0, len(words), 400):
            segs.append(words[k:k + 400])
    return [(f"{label}#{i + 1}", s) for i, s in enumerate(segs)]


def _parts(a, b):
    return list(range(a, b + 1))


# The unit law (ABC-ANALYSIS.md SSI): part N of the TITUS series
# carries Yasna chapter N-1 for parts 2..73; the book blocks
# follow the Book markers TITUS itself prints (Yt at 74, Vd at
# 95, Vr at 117, the Khordeh seats at 142-160, H at 161).
UNIT_SPEC = [
    ("Gathas (Y 28-34, 43-51, 53)", "old",
     _parts(29, 35) + _parts(44, 52) + [54]),
    ("Yasna Haptanghaiti (Y 35-42)", "old", _parts(36, 43)),
    ("Yasna early (Y 0-27)", "young", _parts(1, 28)),
    ("Yasna late (Y 52, 54-72)", "young", [53] + _parts(55, 73)),
    ("Yasts (Yt 1-21)", "young", _parts(74, 94)),
    ("Videvdad (Vd 1-22)", "young", _parts(95, 116)),
    ("Visperad (Vr 1-24 + prayers)", "young", _parts(117, 141)),
    ("Khordeh Avesta (NkB, SrB, Hb, Ny, G, S, A)", "young",
     _parts(142, 160)),
    ("Minor texts (H, Aog, AZ, Vyt)", "young",
     [161, 162, 167, 168] + _parts(169, 176)),
    ("Fragments (Fr seats + scraps)", "young",
     [165, 177] + _parts(179, 198)),
]


def load_corpus():
    units = []
    for label, group, parts in UNIT_SPEC:
        paras = []
        for p in parts:
            paras.extend(_extract_paragraphs(
                CORPUS / f"avest{p:03d}.htm"))
        units.append({"label": label, "group": group,
                      "segments": _segments(paras, f"u{len(units)}")})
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


READINGS = {
    "latin_filter": ("LATIN-FILTER (form of record)",
                     lambda w: word_notes_latin(w)),
    "arm1_order": ("ARM 1 \u00b7 ORDER (Avestan alphabet)",
                   lambda w: word_notes_order(tokenize_word(w))),
}

ARM2_NOT_SEATED = {
    "reading": "arm2_value",
    "status": "NOT-SEATED",
    "reasoning": "Assignment SSV: no value system of Avestan's "
                 "own seat attests at this desk. The DERIVED "
                 "position bank of the Pontifex weighing is a desk "
                 "derivation from the attested order, not an attested "
                 "Avestan value system, and does not seat this arm. "
                 "The arm is printed at its coordinate, never run, "
                 "never forced."}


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
    pooled_counts = {"old": Counter(), "young": Counter()}
    for u in units:
        ss = UnitStream(u["segments"], wfn)
        pooled_counts[u["group"]].update(ss.notes)
        del ss
        gc.collect()
    pooled = {}
    for grp in ("old", "young"):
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
        ref = pooled["young" if u["group"] == "old" else "old"]
        dist = distribution(ss.notes, ref, "AVESTAN", p_max)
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
    emit("AVESTA — ABC BATTERY (three readings; ARM 2 NOT-SEATED)")
    emit("=" * 64)
    emit(f"Units: {len(units)} "
         f"({sum(1 for u in units if u['group'] == 'old')} "
         f"Old Avestan, {sum(1 for u in units if u['group'] == 'young')} "
         f"Young Avestan). Corpus: the TITUS Avestan Corpus "
         f"(Geldner) as seated in CORPUS-SEAT.md.")
    emit(f"Chi-square witness threshold p < {0.05 / len(units):.2e} "
         f"(Bonferroni 0.05/{len(units)}); TVD floor {TVD_FLOOR}; "
         f"controls seed {CONTROL_SEED}.")
    emit("Frequency Court seat: the companion stratum pool "
         "(Old Avestan units vs pooled Young Avestan frequencies; "
         "Young units vs pooled Old frequencies), pushed through "
         "the same reading — the stratigraphy coordinate.")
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
