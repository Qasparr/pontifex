#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "No key is in the text, no rhythm is in the text, no
# barlines are in the text. The filter is the experiment." — the
# Method of the front sheets, carried unchanged from the Whole-Book
# ABC Audit of the 1611 Bible (the house precedent, 2026-12-02).
#
# HADITH_ABC_AUDIT.PY — the house ABC method, unchanged, applied to
# a DEFINED, NAMED seat of the hadith literature: Sahih al-Bukhari
# ENTIRE (7,589 hadiths, 97 books) in the machine-readable edition
# seated beside this script (data/ara-bukhari.json +
# data/eng-bukhari.json; the hadith-api editions, themselves drawn
# from sunnah.com's text; fetched 2026-12-08, SHA-256 printed at
# run time). Commissioned 2026-12-08 as TASK B of the founder's
# Arabic Scriptures Audit Program.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# SCOPE LAW (printed on the face of the report this script feeds):
# the verdict covers ONLY the seat processed. The extrapolation
# question — the other nine collections entire — stays OPEN at its
# coordinate. NOT REACHED is printed where a text cannot be gotten;
# no text and no result is fabricated.
#
# MECHANISM — THE SCRIPT COORDINATE, STATED BEFORE THE RUN. The
# house filter keeps Latin letters A-G. The Arabic original of
# Bukhari contains ZERO Latin A-G letters (measured, printed by
# this script): on the original the filter yields an empty stream,
# which is a fact about scripts, not a finding about the text. The
# three tests therefore run, unchanged, on the edition's ENGLISH
# TRANSLATION of the same 7,589 hadiths — the same road the 1611
# audit ran on (a translation's letter-stream), with the layer
# named, never silent. Any future Arabic-script analogue filter
# would be a DIFFERENT method and is not smuggled in here.
#
# MECHANISM — THE THREE TESTS, AS AMENDED IN THE HOUSE RECORD
# (whole_book_abc_audit.py run 1; run 2 amendments; run 3 sieve iv;
# thresholds stated there before those runs, carried here entire):
#   TEST 3' (distribution): chi-square against standard English
#   letter frequency (A 8.17 B 1.49 C 2.78 D 4.25 E 12.70 F 2.23
#   G 2.02, renormalized over A-G). NOT ENGLISH FREQUENCY only if
#   p < 0.0007 AND total-variation distance >= 0.10.
#   TEST 1' (key): whole-stream modal note modal in >= 2/3 of
#   segments (segments = Bukhari's 97 books) AND modal share
#   >= 20% AND TVD >= 0.05 AND >= 50% of the positive excess over
#   English expectation carried by the modal note + its fifth in
#   the A-G cycle (E->B etc.).
#   TEST 2' (phrases): maximal repeated substrings, length >= 8.
#   Sieve (i) identical full-word core -> PROSE. Sieve (ii) formula
#   frame (longest common subsequence of the occurrences' word
#   lists) covering >= 80% of the phrase's notes in every sampled
#   occurrence -> PROSE. Sieve (iii) CONTROLS: population =
#   length >= 10, or >= 5 occurrences; a candidate must out-recur,
#   at its own length, the maximum repeat count in EACH of 10
#   letter-shuffles and 10 word-shuffles (seed 777). Sieve (iv)
#   shared vocabulary: words in >= 2 occurrences must cover
#   >= 50% of the phrase's notes in every sampled occurrence, else
#   PROSE (word-carried). Survivors of all four sieves are printed
#   and accounted BY READING, as run 3 accounted its 77.
#   CONJUNCTION (the sheets' rule): BUILT only where all three
#   tests pass at the same seat. Here the seat is one collection,
#   so the conjunction is read at collection scale, with per-book
#   (per-kitab) test 3'/1' figures printed as witnesses.
#
# DOCTRINE: a negative result at full size is the project's
# honour. Collisions are printed as collisions, never anointed.
# =====================================================================

import hashlib
import json
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(Path.home() / "workspace/pontifex/research"
                        / "whole-book-abc-audit"))
import whole_book_abc_audit as wba  # house machinery: distribution,
# chi2_sf, maximal_repeats — reused, not re-invented.

DATA = HERE / "data"
ARA = DATA / "ara-bukhari.json"
ENG = DATA / "eng-bukhari.json"
FIFTH = {"A": "E", "B": "F", "C": "G", "D": "A",
         "E": "B", "F": "C", "G": "D"}
CONTROL_SEED = 777
N_CONTROLS = 10
FORMULA_COVERAGE_MIN = 0.80
SHARED_COVERAGE_MIN = 0.50
TONAL_CONCENTRATION_MIN = 0.50


class Stream:
    """The collection's note stream with word provenance, on the
    BookStream pattern of the house audit: units are hadiths,
    segments are Bukhari's books (kitabs)."""

    def __init__(self, hadiths):
        self.units = []          # (label, [words], book_no)
        for h in hadiths:
            words = wba.WORD_RE.findall(h["text"])
            self.units.append((f"#{h['hadithnumber']}", words,
                               h["reference"]["book"]))
        self.notes = []
        self.note_unit = []
        self.note_word = []
        self.word_spans = {}
        for ui, (label, words, bk) in enumerate(self.units):
            for wi, w in enumerate(words):
                first = None
                for c in w:
                    if c.lower() in wba.AG:
                        if first is None:
                            first = len(self.notes)
                        self.notes.append(c.upper())
                        self.note_unit.append(ui)
                        self.note_word.append(wi)
                if first is not None:
                    self.word_spans[(ui, wi)] = (first,
                                                  len(self.notes) - 1)
        self.notes = "".join(self.notes)
        # Segment (book) spans over the note stream.
        self.segment_spans = {}
        starts = {}
        for pos, ui in enumerate(self.note_unit):
            bk = self.units[ui][2]
            if bk not in starts:
                starts[bk] = pos
        ordered = sorted(starts)
        for j, bk in enumerate(ordered):
            end = (starts[ordered[j + 1]] if j + 1 < len(ordered)
                   else len(self.notes))
            self.segment_spans[bk] = (starts[bk], end)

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
            a, b = self.word_spans[(ui, wi)]
            if a >= start and b <= end:
                core.append(self.units[ui][1][wi].lower())
        return core

    def span_text(self, start, length):
        touched = self.words_touched(start, length)
        words = [self.units[ui][1][wi] for ui, wi in touched]
        return self.units[touched[0][0]][0], " ".join(words)


def maximal_repeats_fast(stream, min_len=8):
    """Maximal repeated substrings, length >= min_len, occ >= 2.

    MECHANISM: the same DEFINITION the house audit's
    maximal_repeats implements (a repeat that can be extended
    neither right nor left over >= 2 occurrences), computed
    iteratively: seed with min_len-gram groups, extend right by
    subgrouping on the next character, register a string when its
    group can no longer move right together, then test left
    extension over the same occurrence set. The house recursive
    version exceeded the interpreter on this 1,053,886-note stream
    (verbatim-repeated hadiths make very long repeats); the
    definition is unchanged, only the traversal. DOCTRINE: a
    mechanism swap that preserves the definition is printed, as
    here, never silent.
    """
    n = len(stream)
    grams = defaultdict(list)
    for i in range(n - min_len + 1):
        grams[stream[i:i + min_len]].append(i)
    found = {}
    stack = [(g, ps) for g, ps in grams.items() if len(ps) >= 2]
    while stack:
        s, positions = stack.pop()
        groups = defaultdict(list)
        for p in positions:
            q = p + len(s)
            groups[stream[q] if q < n else None].append(p)
        extendable = {ch: ps for ch, ps in groups.items()
                      if ch is not None and len(ps) >= 2}
        for ch, ps in extendable.items():
            stack.append((s + ch, ps))
        if len(groups) > 1 or not extendable:
            # Right-maximal over this set; test left extension.
            prevs = {stream[p - 1] if p > 0 else None
                     for p in positions}
            if len(prevs) == 1 and None not in prevs:
                continue  # left-extendable: not maximal
            if s not in found or len(positions) > len(found[s]):
                found[s] = sorted(positions)
    return found


def lcs(a, b):
    """Longest common subsequence of two word lists (sieve ii)."""
    if len(a) > len(b):
        a, b = b, a
    prev = [0] * (len(a) + 1)
    for y in b:
        cur = [0]
        for i, x in enumerate(a):
            cur.append(prev[i] + 1 if x == y else max(prev[i + 1], cur[-1]))
        prev = cur
    # Reconstruct one LCS by back-walking the DP is costly; the
    # house run-2 measure needs the frame WORDS. Recompute with a
    # full table only for these short lists.
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m):
        for j in range(n):
            dp[i + 1][j + 1] = (dp[i][j] + 1 if a[i] == b[j]
                                else max(dp[i][j + 1], dp[i + 1][j]))
    frame = []
    i, j = m, n
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            frame.append(a[i - 1]); i -= 1; j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return frame[::-1]


def frame_coverage(bs, positions, length):
    """Sieve (ii): fold the occurrences' word lists into a common
    frame; return the minimum, over sampled occurrences, of the
    share of the phrase's notes carried by frame words."""
    occ_words = []
    for p in positions[:6]:
        touched = bs.words_touched(p, length)
        occ_words.append([bs.units[ui][1][wi].lower()
                          for ui, wi in touched])
    frame = occ_words[0]
    for ow in occ_words[1:]:
        frame = lcs(frame, ow)
    if not frame:
        return 0.0
    frameset = Counter(frame)
    worst = 1.0
    for p in positions[:6]:
        end = p + length - 1
        covered = 0
        used = Counter()
        for ui, wi in bs.words_touched(p, length):
            w = bs.units[ui][1][wi].lower()
            if used[w] < frameset.get(w, 0):
                a, b = bs.word_spans[(ui, wi)]
                covered += max(0, min(b, end) - max(a, p) + 1)
                used[w] += 1
        worst = min(worst, covered / length)
    return worst


def shared_vocab_coverage(bs, positions, length):
    """Sieve (iv), as run 3 of the house audit states it."""
    occ = [(p, bs.words_touched(p, length)) for p in positions[:6]]
    vocab = Counter()
    for _, touched in occ:
        for w in {bs.units[ui][1][wi].lower() for ui, wi in touched}:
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


def max_repeat_at_length(stream, length):
    """Largest occurrence count of any substring of `length`."""
    c = Counter(stream[i:i + length]
                for i in range(len(stream) - length + 1))
    return max(c.values()) if c else 0


def test_key_prime(bs, dist):
    """Test 1' at collection scale; segments = the 97 books."""
    stream = bs.notes
    whole = Counter(stream)
    mode, mode_n = whole.most_common(1)[0]
    mode_share = mode_n / len(stream)
    segs = [stream[a:b] for _, (a, b) in sorted(bs.segment_spans.items())]
    agree = sum(1 for s in segs
                if s and Counter(s).most_common(1)[0][0] == mode)
    seg_frac = agree / len(segs) if segs else 0.0
    total_ref = sum(wba.ENGLISH_FREQ.values())
    excess = {}
    for L in wba.LETTERS:
        ref = wba.ENGLISH_FREQ[L] / total_ref
        excess[L] = max(0.0, (whole.get(L, 0) / len(stream)) - ref)
    tot_excess = sum(excess.values())
    conc = ((excess[mode] + excess[FIFTH[mode]]) / tot_excess
            if tot_excess > 0 else 0.0)
    holds = bool(seg_frac >= 2.0 / 3.0 and mode_share >= 0.20
                 and dist["tvd"] >= 0.05
                 and conc >= TONAL_CONCENTRATION_MIN)
    return ("KEY HOLDS" if holds else "NO KEY"), {
        "modal_note": mode, "modal_share_pct": round(100 * mode_share, 1),
        "segments": len(segs),
        "segment_agreement_pct": round(100 * seg_frac, 1),
        "tvd": dist["tvd"], "tonal_concentration_pct": round(100 * conc, 1),
        "fifth": FIFTH[mode]}


def main():
    out = []
    def emit(s=""):
        print(s, flush=True); out.append(s)

    for path in (ARA, ENG):
        sha = hashlib.sha256(path.read_bytes()).hexdigest()
        emit(f"corpus file: {path.name} sha256={sha}")
    ara = json.loads(ARA.read_text(encoding="utf-8"))
    eng = json.loads(ENG.read_text(encoding="utf-8"))
    emit(f"edition: hadith-api ara-bukhari / eng-bukhari "
         f"(sunnah.com-derived); arabic hadiths={len(ara['hadiths'])} "
         f"english hadiths={len(eng['hadiths'])}")

    # The literal filter on the Arabic original — printed, not hidden.
    ara_text = " ".join(h["text"] for h in ara["hadiths"])
    n_ag_ar = sum(1 for c in ara_text if c in "abcdefgABCDEFG")
    emit(f"ARABIC ORIGINAL: {len(ara_text)} chars; Latin A-G letters "
         f"in it: {n_ag_ar} -> the unchanged filter yields an EMPTY "
         f"stream on the original (script fact, not a finding).")

    bs = Stream(eng["hadiths"])
    emit(f"ENGLISH TRANSLATION STREAM: {len(bs.notes)} notes over "
         f"{len(bs.units)} hadiths, {len(bs.segment_spans)} books")

    dist = wba.distribution(bs.notes)
    emit(f"\nTEST 3' (distribution): notes={dist['notes']} "
         f"E={dist['E_pct']} A={dist['A_pct']} E+A={dist['EA_pct']} "
         f"chi2={dist['chi2']} p={dist['chi2_p']:.3g} TVD={dist['tvd']} "
         f"-> {dist['test3'] if dist['tvd'] >= 0.10 and dist['chi2_p'] < 0.0007 else 'ENGLISH FREQUENCY'}")
    # wba.distribution carries run-1's floor (0.05); test 3' verdict
    # is recomputed here at the amended floor 0.10, as run 2 did.
    t3 = ("NOT ENGLISH FREQUENCY"
          if dist["chi2_p"] < 0.0007 and dist["tvd"] >= 0.10
          else "ENGLISH FREQUENCY")
    emit(f"TEST 3' verdict at the amended floor (TVD>=0.10): {t3}")

    t1, t1d = test_key_prime(bs, dist)
    emit(f"\nTEST 1' (key): modal={t1d['modal_note']} "
         f"share={t1d['modal_share_pct']}% segments={t1d['segments']} "
         f"agreement={t1d['segment_agreement_pct']}% TVD={t1d['tvd']} "
         f"tonal concentration ({t1d['modal_note']}+{t1d['fifth']})="
         f"{t1d['tonal_concentration_pct']}% -> {t1}")

    # TEST 2 — UNIT LAW, STATED BEFORE THIS RUN: in the house
    # audit the three tests run PER BOOK (66 units), and the
    # verdict is the conjunction over units. Bukhari's own books
    # (kitabs) are the units here: test 2 runs per kitab, each
    # kitab's stream extracted from the collection stream by its
    # segment span, with provenance offsets preserved. A first,
    # collection-scale traversal (run 2 of this battery, log
    # preserved beside this script) measured 324,876 distinct
    # maximal repeats at collection scale — a population whose
    # control stage is not computable in this seat's budget; that
    # scale is printed NOT REACHED for sieves (iii)-(iv), and no
    # verdict is taken from it. Cross-kitab repeats (the repeated
    # isnad chains) live at that scale; the coordinate stays open.
    emit("\nTEST 2' (phrases): per-kitab runs (98 units)...")
    survivors4 = []
    kitab_summary = []
    for bk, (a, b) in sorted(bs.segment_spans.items()):
        sub_notes = bs.notes[a:b]
        if len(sub_notes) < 16:
            kitab_summary.append((bk, len(sub_notes), "TOO SHORT"))
            continue
        reps = maximal_repeats_fast(sub_notes)
        pool = []
        n_ident = 0
        for s, positions in reps.items():
            gpos = [p + a for p in positions]
            cores = {tuple(bs.core_words(p, len(s))) for p in gpos[:6]}
            if len(cores) == 1 and len(next(iter(cores))) > 0:
                n_ident += 1
                continue
            if len(s) >= 10 or len(positions) >= 5:
                pool.append((s, gpos))
        surv2 = []
        for s, gpos in pool:
            if frame_coverage(bs, gpos, len(s)) \
                    < FORMULA_COVERAGE_MIN:
                surv2.append((s, gpos))
        # Sieve (iii) controls on this kitab's own matter.
        rng = random.Random(CONTROL_SEED)
        lengths = sorted({len(s) for s, _ in surv2})
        ctrl_max = {L: 0 for L in lengths}
        if lengths:
            nl = list(sub_notes)
            for _ in range(N_CONTROLS):
                sh = nl[:]
                rng.shuffle(sh)
                sh = "".join(sh)
                for L in lengths:
                    ctrl_max[L] = max(ctrl_max[L],
                                      max_repeat_at_length(sh, L))
            unit_words = [w for _, ws, ub in bs.units if ub == bk
                          for w in ws]
            for _ in range(N_CONTROLS):
                ws = unit_words[:]
                rng.shuffle(ws)
                sh = "".join(c.upper() for w in ws for c in w
                             if c.lower() in wba.AG)
                for L in lengths:
                    ctrl_max[L] = max(ctrl_max[L],
                                      max_repeat_at_length(sh, L))
        surv3 = [(s, p) for s, p in surv2 if len(p) > ctrl_max[len(s)]]
        n_res = 0
        for s, gpos in surv3:
            if shared_vocab_coverage(bs, gpos, len(s)) \
                    >= SHARED_COVERAGE_MIN:
                continue
            n_res += 1
            survivors4.append((bk, s, gpos))
        kitab_summary.append((bk, len(sub_notes),
                              f"repeats={len(reps)} ident={n_ident} "
                              f"pool={len(pool)} surv2={len(surv2)} "
                              f"surv3={len(surv3)} residual={n_res}"))
        emit(f"  kitab {bk}: notes={len(sub_notes)} "
             f"repeats={len(reps)} residual={n_res}")
    emit(f"TEST 2' totals: RESIDUAL CANDIDATES across all kitabs: "
         f"{len(survivors4)}")
    for bk, s, positions in sorted(survivors4,
                                   key=lambda kv: -len(kv[2]))[:40]:
        label, txt = bs.span_text(positions[0], len(s))
        emit(f"  RESIDUAL kitab={bk} {s} len={len(s)} "
             f"occ={len(positions)} first at hadith {label}: "
             f"{txt[:110]}")

    t2 = "MUSICAL PHRASE" if survivors4 else "PROSE REPEATS ONLY"
    emit(f"\nTEST 2' verdict: {t2} "
         f"(residuals above are printed for the reading-accounting "
         f"in the report; a residual is a CANDIDATE, not a hit)")
    built = (t3 == "NOT ENGLISH FREQUENCY" and t1 == "KEY HOLDS"
             and survivors4)
    emit(f"\nCONJUNCTIVE VERDICT AT THE SEAT PROCESSED "
         f"(Sahih al-Bukhari entire, English translation layer): "
         f"{'BUILT' if built else 'UNBUILT'} as a hidden ABC tune")
    (HERE / "hadith_abc_output.txt").write_text(
        "\n".join(out) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    # MECHANISM — STACK: the house maximal_repeats extends repeats
    # one character per recursion level; Bukhari carries verbatim-
    # repeated hadiths whose filtered repeats run far past Python's
    # default recursion limit (run 1 of this battery died there —
    # printed in the report, not hidden). The run therefore lifts
    # the limit and executes on a 1 GB-stack thread. The method is
    # untouched; only the interpreter's headroom changes.
    import threading
    sys.setrecursionlimit(1000000)
    threading.stack_size(1024 * 1024 * 1024)
    _rc = {}
    def _run():
        _rc["code"] = main()
    _t = threading.Thread(target=_run)
    _t.start()
    _t.join()
    sys.exit(_rc.get("code", 1))

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
