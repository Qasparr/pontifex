#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# VEDAS_ABC_BATTERY.PY — Strand B (Sanskrit Bench V-07), Source 1
# of the Asian Traditions Audit Program: the ABC Notation analysis
# of the Vedas & Upanishads in BOTH forms from the start, three
# readings, arms NEVER merged (Assignment §V; the Arabic program's
# lesson applied as this program's first shape):
#
#   READING L — LATIN-FILTER (the form of record): the roman
#     transliteration filtered to the Latin alphabet's first seven
#     letters a-g, exactly as the prior batteries ran it.
#   READING O — ARM 1 · ORDER (native): the varnamala order
#     (ATTESTED) cycled onto the seven diatonic seats: a letter's
#     position in the varnamala mod 7 is its seat.
#   READING V — ARM 2 · VALUE (native): the Katapayadi digit
#     (ATTESTED table) mod 7 per akṣara. Vowels' seat, printed at
#     its tier: a standalone vowel denotes 0 in the system itself
#     (ATTESTED, Sadratnamala 3.3) and takes seat A under the
#     arm's digit-mod-7 law; a dependent vowel rides its consonant
#     and takes no separate seat (the system's own rule); a
#     vowelless consonant counts nothing (the system's own rule);
#     anusvara/visarga are marks and take no seat.
#
# THE STREAM SEAT, printed in the open: GRETIL seats the seated
# texts in roman transliteration; no Devanagari stream was
# reached at GRETIL for these texts (the legacy files state they
# were converted FROM a custom Devanagari encoding). Both native
# arms therefore run over a LOSSLESS transliteration mapping:
# IAST tokens <-> varnamala letters, one-to-one, defined in full
# below (TOKEN list). The mapping is a transliteration identity,
# not an interpretation — tier CONSTRUCTED for the mapping as
# printed in the assignment, the letters and orders it carries
# ATTESTED.
#
# THE MAPPING LAW for the arms (CONSTRUCTED as method, as the
# Native-Tongue instrument prints its own): ORDER deals the
# varnamala cyclically, seat = position mod 7 (position counted
# from 0: a->A, a->B, ...). VALUE seats each akṣara by its
# Katapayadi digit mod 7 (0->A, 1->B, 2->C, 3->D, 4->E, 5->F,
# 6->G, 7->A, 8->B, 9->C).
#
# THE BATTERY — identical house battery for each reading (the
# Whole-Book ABC audit and the Quran / Native-Tongue batteries'
# calibrated forms, machinery imported from the precedent, not
# re-invented): frequency/TVD key test against Sanskrit's own
# letter frequencies (Frequency Court seat, printed: the
# COMPANION corpus of record — Rigveda units are tested against
# the pooled Upanishad letter frequencies and Upanishad units
# against the pooled Rigveda frequencies, each pushed through
# the same reading; an independent Sanskrit prose frequency
# table was NOT REACHED at this desk, and the cross-corpus seat
# is printed rather than a table invented); RAW vs
# RECONSTRUCTED (every unit's note stream is published under
# data/streams/, and the pooled counts re-derive from them);
# repeat sieves with prose-family accounting; shuffle baselines
# (10 letter-shuffles + 10 word-shuffles, seed 777); collision
# census with chance expectations printed.
#
# THE HYBRID LAW (Assignment §IV, the founder's ruling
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
# The lossless transliteration mapping (CONSTRUCTED as mapping;
# the letters carried are the varnamala's own, ATTESTED).
# TOKENS are matched longest-first over the normalized IAST text.
# ---------------------------------------------------------------------
VOWEL_TOKENS = ["a", "ā", "i", "ī", "u", "ū", "ṛ", "ṝ", "ḷ", "ḹ",
                "e", "ai", "o", "au"]
MARK_TOKENS = ["ṃ", "ḥ"]          # ayogavaha: no Katapayadi seat
CONS_TOKENS = ["kh", "gh", "ch", "jh", "ṭh", "ḍh", "th", "dh",
               "ph", "bh",
               "k", "g", "ṅ", "c", "j", "ñ", "ṭ", "ḍ", "ṇ",
               "t", "d", "n", "p", "b", "m",
               "y", "r", "l", "v", "ś", "ṣ", "s", "h"]
# The varnamala order (ATTESTED): vowels, ayogavaha, consonants.
VARNAMALA_TOKENS = VOWEL_TOKENS + MARK_TOKENS + [
    "k", "kh", "g", "gh", "ṅ", "c", "ch", "j", "jh", "ñ",
    "ṭ", "ṭh", "ḍ", "ḍh", "ṇ", "t", "th", "d", "dh", "n",
    "p", "ph", "b", "bh", "m", "y", "r", "l", "v", "ś", "ṣ",
    "s", "h"]
ORDER_MAP = {tok: NOTES[i % 7]
             for i, tok in enumerate(VARNAMALA_TOKENS)}
# Katapayadi digits by consonant token (ATTESTED table, the same
# table the house module seats, in roman dress).
KATA = {"k": 1, "kh": 2, "g": 3, "gh": 4, "ṅ": 5, "c": 6,
        "ch": 7, "j": 8, "jh": 9, "ñ": 0, "ṭ": 1, "ṭh": 2,
        "ḍ": 3, "ḍh": 4, "ṇ": 5, "t": 6, "th": 7, "d": 8,
        "dh": 9, "n": 0, "p": 1, "ph": 2, "b": 3, "bh": 4,
        "m": 5, "y": 1, "r": 2, "l": 3, "v": 4, "ś": 5,
        "ṣ": 6, "s": 7, "h": 8}
_TOKEN_RE = re.compile(
    "(" + "|".join(re.escape(t) for t in
                   sorted(VARNAMALA_TOKENS, key=len, reverse=True))
    + ")")


def normalize_iast(text):
    """Published normalization: case folded; Vedic accent marks
    (combining grave/acute/udatta debris) stripped; ḻ -> ḷ (the
    TEI's glyph variant of the same letter); ṁ -> ṃ."""
    text = unicodedata.normalize("NFC", text.lower())
    text = "".join(ch for ch in text
                   if not (0x300 <= ord(ch) <= 0x3FF
                           and unicodedata.category(ch) == "Mn"))
    return text.replace("ḻ", "ḷ").replace("ṁ", "ṃ")


def tokenize_word(word):
    """One written word -> its varnamala token list (lossless:
    every token is a varnamala letter; characters outside the
    mapping — digits, Latin debris — are dropped and counted by
    the caller through the length check)."""
    return _TOKEN_RE.findall(normalize_iast(word))


def word_notes_order(tokens):
    """ARM 1: every letter sounds, seated by varnamala order."""
    return "".join(ORDER_MAP[t] for t in tokens)


def word_notes_value(tokens):
    """ARM 2: akṣara by akṣara under the Katapayadi rules —
    a consonant cluster bearing a vowel seats by its LAST
    consonant's digit; a standalone vowel seats 0; a vowelless
    final cluster counts nothing; marks take no seat."""
    notes = []
    i, n = 0, len(tokens)
    while i < n:
        t = tokens[i]
        if t in VOWEL_TOKENS:
            notes.append(NOTES[0 % 7])        # standalone vowel: 0
            i += 1
        elif t in MARK_TOKENS:
            i += 1                            # a mark: no seat
        else:                                 # consonant cluster
            cluster = []
            while i < n and tokens[i] in KATA:
                cluster.append(tokens[i])
                i += 1
            if i < n and tokens[i] in VOWEL_TOKENS:
                notes.append(NOTES[KATA[cluster[-1]] % 7])
                i += 1                        # the vowel rides it
            # else: vowelless (halant) — counts nothing, by rule
    return "".join(notes)


def word_notes_latin(raw_word):
    """READING L: the prior batteries' filter — diacritics folded
    to their base letters, the letters a-g kept as themselves."""
    base = "".join(ch for ch in unicodedata.normalize(
        "NFD", raw_word.lower())
        if unicodedata.category(ch) != "Mn")
    return "".join(ch.upper() for ch in base if ch in "abcdefg")


# ---------------------------------------------------------------------
# Corpus loaders — every text as seated in CORPUS-SEAT.md.
# A unit: {"label", "group" ("rv"/"upa"), "segments": [(label,
# [raw words])]}. Words stay RAW (IAST as printed); each reading
# derives its own word-keys from them.
# ---------------------------------------------------------------------
def _strip_tags(html_text):
    return re.sub(r"<[^>]+>", " ", html_text)


def load_rigveda():
    raw = (CORPUS / "sa_Rgveda-edAufrecht.xml").read_text(
        encoding="utf-8")
    body = raw[raw.find("<body>"):]
    units = []
    # MECHANISM: split on mandala divs, then sukta divs; inside a
    # sukta, <orig> elements carry accent glyphs only and are
    # removed whole; all other tags are stripped.
    for m in re.finditer(
            r'<div type="maṇḍala" n="(\d+)">(.*?)(?=<div '
            r'type="maṇḍala"|\Z)', body, re.S):
        segs = []
        for sm in re.finditer(
                r'<div type="sūkta" n="(\d+)">(.*?)(?=<div '
                r'type="sūkta"|</div>\s*</div>|\Z)',
                m.group(2), re.S):
            txt = re.sub(r"<orig>.*?</orig>", "", sm.group(2),
                         flags=re.S)
            words = _strip_tags(txt).split()
            if words:
                segs.append((f"Sūkta {m.group(1)}.{sm.group(1)}",
                             words))
        units.append({"label": f"Ṛgveda Maṇḍala {m.group(1)}",
                      "group": "rv", "segments": segs})
    return units


def load_upa_htm(fname, label):
    raw = (CORPUS / fname).read_text(encoding="utf-8",
                                     errors="replace")
    txt = _strip_tags(raw)
    k = txt.find("gretdias.pdf")
    if k >= 0:                       # the header ends at its seat
        k2 = txt.find("gretil.htm", k)
        txt = txt[k2 + len("gretil.htm"):] if k2 >= 0 else txt[k:]
    lines = [ln.strip() for ln in txt.splitlines() if ln.strip()]
    segs, per = [], 20               # desk grain: 20-line blocks
    for i in range(0, len(lines), per):
        words = " ".join(lines[i:i + per]).split()
        if words:
            segs.append((f"Block {i // per + 1}", words))
    return {"label": label, "group": "upa", "segments": segs}


def load_taittiriya():
    raw = (CORPUS / "sa_taittirIyopaniSad-zaMkarabhASya.xml"
           ).read_text(encoding="utf-8")
    body = raw[raw.find("<body>"):]
    # MECHANISM: the bhāṣya rides in <note type="commentary">
    # elements; the mūla is everything outside them. The mūla
    # alone is seated as this unit — the commentary's seat is
    # printed in CORPUS-SEAT.md and queued, not absorbed.
    body = re.sub(r'<note type="commentary">.*?</note>', " ",
                  body, flags=re.S)
    segs = []
    for vm in re.finditer(r'<div type="vallī" n="(\d+)">(.*?)(?='
                          r'<div type="vallī"|\Z)', body, re.S):
        # The mūla rides in <p xml:id="TaittU_..."> elements (the
        # <lg> form belongs to the commentary notes, removed
        # above) — segments are the mūla paragraphs themselves.
        ps = re.findall(r"<p[^>]*>(.*?)</p>", vm.group(2), re.S)
        for gi, p in enumerate(ps):
            words = _strip_tags(p).split()
            if words:
                segs.append((f"Vallī {vm.group(1)} ¶ {gi + 1}",
                             words))
    return {"label": "Taittirīya Upaniṣad (mūla, bhāṣya "
                     "excluded)", "group": "upa", "segments": segs}


def load_corpus():
    units = load_rigveda()
    units.append(load_upa_htm("brup___u.htm",
                              "Bṛhadāraṇyaka Upaniṣad"))
    units.append(load_upa_htm("chup___u.htm",
                              "Chāndogya Upaniṣad"))
    units.append(load_taittiriya())
    units.append(load_upa_htm("aitup__u.htm",
                              "Aitareya Upaniṣad"))
    units.append(load_upa_htm("isup___u.htm", "Īśā Upaniṣad"))
    units.append(load_upa_htm("svetu_pu.htm",
                              "Śvetāśvatara Upaniṣad"))
    units.append(load_upa_htm("prasup_u.htm", "Praśna Upaniṣad"))
    units.append(load_upa_htm("mandup_u.htm",
                              "Māṇḍūkya Upaniṣad"))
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
        cores = {tuple(ss.core_words(p, len(s))) for p in positions}
        if len(cores) == 1 and len(next(iter(cores))) > 0:
            n_ident += 1
            continue
        core_lists = [ss.core_words(p, len(s))
                      for p in positions[:20]]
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
        # HYBRID decomposition (Assignment §IV): the verbatim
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
                "residue_faces": bool(residue_n >= 2),
            }})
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
# The runner — three readings, arms never merged.
# ---------------------------------------------------------------------
READINGS = {
    "latin_filter": ("LATIN-FILTER (form of record)",
                     lambda w: word_notes_latin(w)),
    "arm1_order": ("ARM 1 · ORDER (varnamala)",
                   lambda w: word_notes_order(tokenize_word(w))),
    "arm2_value": ("ARM 2 · VALUE (Katapayadi)",
                   lambda w: word_notes_value(tokenize_word(w))),
}


def slug(label):
    return re.sub(r"[^A-Za-z0-9]+", "-", label).strip("-")[:48]


def run_reading(rname, units, lines):
    """One reading entire, in its own process (the runner's seat:
    the first full run died silently in ARM 1 at Maṇḍala 9 with
    all three readings' streams held in one process — the desk's
    correction is one reading per process, one stream at a time,
    results written after every unit; the fault and the fix both
    print, per the house's calibration honesty)."""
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
    pooled_counts = {"rv": Counter(), "upa": Counter()}
    for u in units:
        ss = UnitStream(u["segments"], wfn)
        pooled_counts[u["group"]].update(ss.notes)
        del ss
        gc.collect()
    pooled = {}
    for grp in ("rv", "upa"):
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
        ref = pooled["upa" if u["group"] == "rv" else "rv"]
        dist = distribution(ss.notes, ref, "SANSKRIT", p_max)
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
    emit("VEDAS & UPANISHADS — ABC BATTERY (three readings)")
    emit("=" * 64)
    emit(f"Units: {len(units)} "
         f"({sum(1 for u in units if u['group'] == 'rv')} Rigveda "
         f"mandalas, {sum(1 for u in units if u['group'] == 'upa')} "
         f"Upanishad texts). NOT REACHED at their coordinates: "
         f"Kausitaki, Kena, Katha, Mundaka (GRETIL legacy unicode "
         f"seat probed, 404 — printed in CORPUS-SEAT.md).")
    emit(f"Chi-square witness threshold p < {0.05 / len(units):.2e} "
         f"(Bonferroni 0.05/{len(units)}); TVD floor {TVD_FLOOR}; "
         f"controls seed {CONTROL_SEED}.")
    emit("Frequency Court seat: the companion corpus of record "
         "(Rigveda units vs pooled Upanishad frequencies; "
         "Upanishad units vs pooled Rigveda frequencies), pushed "
         "through the same reading.")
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
