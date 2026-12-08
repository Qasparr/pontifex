#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "No key is in the text, no rhythm is in the text, no
# barlines are in the text. The filter is the experiment." — the
# Method of the front sheets, WHOLE-BOOK ABC AUDIT (founder's
# upload, 2026-12-02), carried entire into this audit.
#
# ABC_BARNABAS.PY — the ABC Notation battery for the Gospel of
# Barnabas, Source 4 of the Arabic Scriptures Audit Program.
# Commissioned by Johnathan 'Qasparr' Monroe, 2026-12-08: Pontifex
# + ABC analysis of the Gospel of Barnabas, feeding a Teacher's
# Revision MAGVS PDF built by a sibling agent. This script is the
# battery only; the instrument is ABC-ANALYSIS.md beside it.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-08 e.v. — the Thelemic face for this strike is carried in
# ABC-ANALYSIS.md; the house date mechanism (skyfield/DE421) was
# not importable in the run shell, so no face is invented here.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# HOUSE RULE (the precedent's, governing this run):
# TRVVTH BUILT vs UNBUILT — RAW == RECONSTRUCTED — Synergy Not
# Argument. ADMITTED does not mean ATTESTED. A clean collision is
# printed as a collision, not a hit.
#
# MECHANISM — THE CORPUS. The reachable public-domain text is the
# Ragg 1907 English translation (Lonsdale and Laura Ragg, Oxford,
# Clarendon Press, 1907 — edited from the Italian MS. in the
# Imperial Library at Vienna), as reproduced complete-as-served at
# the Good Works Library, lab.tianmu.org, "The Gospel of
# Barnabas" (site-stated length 73,516 words; added Apr 2026).
# WHY THIS CORPUS: (1) it is the Ragg translation entire in one
# fetchable English file — the tongue of the corpus is therefore
# ENGLISH, and by the precedent audit's rule the letter-to-note
# mapping and the English-frequency reference follow the corpus's
# tongue; (2) the archive.org djvu text of the 1907 parallel
# edition interleaves the Italian and English page by page in OCR,
# so an English stream cannot be separated from it honestly
# without hand editing, which the desk does not do silently;
# (3) Project Gutenberg carries no standalone Ragg Barnabas.
# CORPUS BOUNDARY, PRINTED AS A COORDINATE (never filled from
# memory): the Tianmu reproduction serves 223 <section> units —
# the Prologue ("True Gospel of Jesus...") and chapters 1–222.
# Of these, 159 carry body text and 64 are HEADING-ONLY as served
# (the Prologue unit and 63 chapters, listed by number in the
# output). The battery therefore runs over the 159 body-bearing
# chapters ONLY. Chapter headings are EXCLUDED from the stream
# (the precedent's headings layer was a declared KJV-tradition
# layer for Psalms superscriptions; no such layer is seated here,
# and importing the headings would load the stream with the
# summarist's words, not the text's). Every number below is a
# number about the REACHED text, at that boundary.
#
# MECHANISM — THE FILTER. Exactly the precedent's: keep only
# letters A–G / a–g from the text, map to uppercase A–G as if ABC
# notes. No key, rhythm, or barline is imposed at any stage.
#
# MECHANISM — THE THREE TESTS, AS CALIBRATED BY THE PRECEDENT
# (whole-book-abc-audit, runs 1–3; the calibration failures and
# amendments are printed entire in that instrument §IV and are
# NOT re-litigated here — this battery inherits the calibrated
# forms, stated before this run):
#   TEST 3' (distribution): the verdict rides the EFFECT SIZE —
#   a text reads NOT ENGLISH only if its total-variation distance
#   (TVD) from standard English letter frequency renormalized
#   over A–G reaches 0.10. Chi-square and its p print as witnesses,
#   never as the verdict. Reference: A 8.17 · B 1.49 · C 2.78 ·
#   D 4.25 · E 12.70 · F 2.23 · G 2.02.
#   TEST 1' (key): stability is necessary but not sufficient —
#   a key holds only if (i) the whole-text modal note is modal in
#   at least two-thirds of segments (here: body-bearing chapters),
#   (ii) TVD >= 0.05, and (iii) the positive excess over English
#   expectation is carried at least half by the modal note and its
#   fifth in the A–G cycle (for finalis E, the pair E+B).
#   TEST 2' (phrases): maximal repeated substrings of length >= 8.
#   Sieves in the precedent's order: (i) identical-core — every
#   occurrence sharing one full-word core is PROSE; (ii) formula —
#   one word-frame (longest common subsequence) covering >= 80%
#   of a candidate's occurrences classes it FORMULA; (iii)
#   controls — a candidate is musical only if its count beats the
#   maximum same-string count in each of ten letter-shuffles and
#   ten word-shuffles of the text (seed 777); the testable
#   population is length >= 10, or length 8–9 recurring >= 5
#   times; (iv) shared-vocabulary — the words appearing in at
#   least two occurrences must cover >= half the candidate's
#   notes in every sampled occurrence, else word-carried prose.
#   ADAPTATION, PRINTED: the precedent ran its shuffle controls
#   by full maximal-repeat search inside each shuffle; this
#   battery counts each CANDIDATE STRING's occurrences inside
#   each shuffle (the same chance question — "does this string
#   recur this often by chance in this text shuffled?" — asked
#   directly, at a fraction of the compute). The question is the
#   precedent's; the counting road is this battery's, and the
#   difference is stated, not hidden.
#   THE CONJUNCTION (the sheets' rule): BUILT only where all
#   three tests pass in the same text. Otherwise UNBUILT.
#
# DOCTRINE: a negative result at full size is the project's
# honour. Where the data refuses a seat, this script prints the
# refusal; it does not tune a threshold to manufacture a hit.
# =====================================================================

import hashlib
import html as html_mod
import json
import math
import random
import re
import sys
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

# MECHANISM: the corpus seat. The fetched HTML is cached beside
# this script (data/) so every printed number is reconstructible
# offline — RAW == RECONSTRUCTED.
HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
CACHE = DATA / "barnabas_ragg1907_tianmu.html"
SOURCE_URL = ("https://lab.tianmu.org/beta/islamic/"
              "general-texts/the-gospel-of-barnabas/")

AG = set("abcdefg")
LETTERS = "ABCDEFG"
# DOCTRINE: the standard English table, as stated before run 1 of
# the precedent — the reference follows the corpus's tongue.
ENGLISH_FREQ = {"A": 8.17, "B": 1.49, "C": 2.78, "D": 4.25,
                "E": 12.70, "F": 2.23, "G": 2.02}
TVD_FLOOR = 0.10        # test 3' — stated before this run
KEY_TVD_MIN = 0.05      # test 1' — the precedent's floor
PHRASE_MIN_LEN = 8      # test 2 — the sheets' 8+ rule
SEED = 777              # the precedent's shuffle seed


def fetch_corpus() -> str:
    """MECHANISM: read the cached HTML if seated; else fetch the
    one public file named in the header and seat the cache.
    DOCTRINE: a fetch failure is printed, never filled from
    memory — the run stops at the boundary it can prove."""
    if CACHE.exists():
        return CACHE.read_text(encoding="utf-8", errors="replace")
    req = urllib.request.Request(
        SOURCE_URL, headers={"User-Agent": "Mozilla/5.0"})
    raw = urllib.request.urlopen(req, timeout=60).read()
    text = raw.decode("utf-8", errors="replace")
    DATA.mkdir(exist_ok=True)
    CACHE.write_text(text, encoding="utf-8")
    return text


def parse_sections(raw_html: str):
    """MECHANISM: the served page carries one <section> per unit
    (Prologue + chapters 1–222), each opening with an <h2> title.
    Returns [(number, title, [words])] in served order; number 0
    is the Prologue unit. Body words come from the section's
    paragraphs only — headings are excluded by the corpus rule
    printed in the header.
    DOCTRINE: a section whose paragraphs carry no words is a
    HEADING-ONLY unit at the corpus boundary; it is counted and
    listed, never filled."""
    sections = []
    sec_re = re.compile(
        r'<section class="sec sec-body".*?</section>',
        flags=re.S)
    word_re = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")
    for sec in sec_re.findall(raw_html):
        h = re.search(r"<h2[^>]*>(.*?)</h2>", sec, flags=re.S)
        title = re.sub(r"<[^>]+>", "", h.group(1)) if h else ""
        title = html_mod.unescape(title).strip()
        m = re.match(r"(\d{1,3})\.", title)
        number = int(m.group(1)) if m else 0
        paras = re.findall(r"<p[^>]*>(.*?)</p>", sec, flags=re.S)
        words = []
        for p in paras:
            clean = html_mod.unescape(re.sub(r"<[^>]+>", " ", p))
            words.extend(word_re.findall(clean))
        sections.append((number, title, words))
    return sections


class Stream:
    """MECHANISM: one text's A–G note stream with word provenance,
    carried from the precedent's BookStream in miniature: every
    note remembers its chapter and its word, so test 2 can print
    a phrase's source words beside it — the sheets' own demand."""

    def __init__(self, chapters):
        # chapters: [(number, [words])] — body-bearing only.
        self.chapters = chapters
        self.notes = []
        self.note_ch = []
        self.note_word = []
        self.word_spans = {}
        self.chapter_spans = {}
        starts = {}
        for ci, (num, words) in enumerate(chapters):
            for wi, w in enumerate(words):
                first = None
                for c in w:
                    if c.lower() in AG:
                        if first is None:
                            first = len(self.notes)
                        self.notes.append(c.upper())
                        self.note_ch.append(ci)
                        self.note_word.append(wi)
                if first is not None:
                    self.word_spans[(ci, wi)] = (
                        first, len(self.notes) - 1)
            # chapter span: first note of this chapter to the
            # first note of the next (headings carry no notes).
        for pos, ci in enumerate(self.note_ch):
            if ci not in starts:
                starts[ci] = pos
        order = sorted(starts)
        for j, ci in enumerate(order):
            end = (starts[order[j + 1]] if j + 1 < len(order)
                   else len(self.notes))
            self.chapter_spans[ci] = (starts[ci], end)
        self.notes = "".join(self.notes)

    def words_touched(self, start, length):
        """The (chapter, word) pairs an occurrence spans."""
        out = []
        for p in range(start, start + length):
            key = (self.note_ch[p], self.note_word[p])
            if not out or out[-1] != key:
                out.append(key)
        return out

    def core_words(self, start, length):
        """Full-word core: touched words whose whole A–G span
        lies inside the occurrence window (precedent's rule)."""
        end = start + length - 1
        core = []
        for ci, wi in self.words_touched(start, length):
            a, b = self.word_spans[(ci, wi)]
            if a >= start and b <= end:
                core.append(self.chapters[ci][1][wi].lower())
        return core

    def span_text(self, start, length):
        """A readable source citation: chapter + touched words."""
        touched = self.words_touched(start, length)
        words = [self.chapters[ci][1][wi] for ci, wi in touched]
        return (f"ch. {self.chapters[touched[0][0]][0]}",
                " ".join(words))


# ---------------------------------------------------------------------
# Statistics — chi-square survival function, computed in-house
# (regularized upper incomplete gamma, Numerical Recipes roads),
# carried from the precedent so the run depends on no statistics
# package whose version the reader cannot see.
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


def distribution(stream: str) -> dict:
    """MECHANISM: counts, percentages, chi-square witness and TVD
    for a note stream — the precedent's distribution(), entire.
    E+A follows the sheets' printed convention: the sum of the
    printed tenths, not the rounded raw sum."""
    c = Counter(stream)
    n = len(stream)
    pct = {L: (100.0 * c.get(L, 0) / n if n else 0.0)
           for L in LETTERS}
    total_ref = sum(ENGLISH_FREQ.values())
    chi2, tvd = 0.0, 0.0
    excess = {}
    for L in LETTERS:
        p_ref = ENGLISH_FREQ[L] / total_ref
        exp = p_ref * n
        if exp > 0:
            chi2 += (c.get(L, 0) - exp) ** 2 / exp
        share = c.get(L, 0) / n if n else 0.0
        tvd += abs(share - p_ref)
        excess[L] = share - p_ref
    tvd /= 2.0
    return {
        "notes": n,
        "counts": {L: c.get(L, 0) for L in LETTERS},
        "pct": {L: round(pct[L], 1) for L in LETTERS},
        "E_pct": round(pct["E"], 1), "A_pct": round(pct["A"], 1),
        "EA_pct": round(round(pct["E"], 1) + round(pct["A"], 1), 1),
        "chi2": round(chi2, 2),
        "chi2_p": chi2_sf(chi2, 6) if n else 1.0,
        "tvd": round(tvd, 4), "excess": excess,
        "test3": ("NOT ENGLISH FREQUENCY" if tvd >= TVD_FLOOR
                  else "ENGLISH FREQUENCY"),
    }


def test_key(st: Stream, dist: dict) -> dict:
    """MECHANISM: test 1' — modal stability across chapters plus
    the E+B excess concentration, as calibrated by the precedent.
    The fifth of finalis E in the A–G cycle (A B C D E F G) is B:
    E->F->G->A->B, four steps up the seven-note cycle."""
    whole = Counter(st.notes)
    mode, mode_n = whole.most_common(1)[0]
    mode_share = mode_n / len(st.notes) if st.notes else 0.0
    segs = [st.notes[a:b] for _, (a, b) in
            sorted(st.chapter_spans.items()) if b > a]
    agree = sum(1 for s in segs
                if s and Counter(s).most_common(1)[0][0] == mode)
    seg_frac = agree / len(segs) if segs else 0.0
    fifth = {"A": "E", "B": "F", "C": "G", "D": "A", "E": "B",
             "F": "C", "G": "D"}[mode]
    pos_total = sum(v for v in dist["excess"].values() if v > 0)
    pair = sum(max(dist["excess"][L], 0.0) for L in (mode, fifth))
    conc = (100.0 * pair / pos_total) if pos_total > 0 else 0.0
    holds = bool(seg_frac >= 2.0 / 3.0 and dist["tvd"] >= KEY_TVD_MIN
                 and conc >= 50.0)
    return {"verdict": "KEY HOLDS" if holds else "NO KEY",
            "modal_note": mode,
            "modal_share_pct": round(100.0 * mode_share, 1),
            "segments": len(segs), "segment_agreement_pct":
            round(100.0 * seg_frac, 1), "fifth": fifth,
            "concentration_pct": round(conc, 1)}


def maximal_repeats(stream: str, min_len=PHRASE_MIN_LEN):
    """MECHANISM: maximal repeated substrings, the precedent's
    road entire: index every 8-gram, extend right by subgroup,
    register what cannot extend, checking the left at register
    time. Returns {string: sorted positions}."""
    n = len(stream)
    if n < min_len * 2:
        return {}
    grams = defaultdict(list)
    for i in range(n - min_len + 1):
        grams[stream[i:i + min_len]].append(i)
    found = {}

    def register(positions, s):
        prevs = {stream[p - 1] if p > 0 else None
                 for p in positions}
        if (len(prevs) == 1 and None not in prevs
                and len(positions) >= 2):
            register([p - 1 for p in positions], prevs.pop() + s)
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
    return found


def _lcs_seq(a, b):
    """MECHANISM: one longest-common-subsequence of two word
    lists, returned as a word list — sieve (ii)'s word-frame.
    DOCTRINE: the frame is words, and its coverage is measured
    in NOTES (the A–G letters those frame words carry), against
    the candidate's own length — the precedent's measure."""
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            dp[i][j] = (dp[i - 1][j - 1] + 1
                        if a[i - 1] == b[j - 1]
                        else max(dp[i - 1][j], dp[i][j - 1]))
    seq, i, j = [], len(a), len(b)
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            seq.append(a[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return list(reversed(seq))


def _notes_in(words):
    """MECHANISM: the A–G note count a word list carries."""
    return sum(1 for w in words for ch in w if ch.lower() in AG)


def count_overlapping(hay: str, needle: str) -> int:
    """MECHANISM: overlapping occurrence count of one candidate
    string in one (shuffled) stream — sieve (iii)'s direct road,
    as printed in the header's adaptation note."""
    n, i, c = len(needle), hay.find(needle), 0
    while i != -1:
        c += 1
        i = hay.find(needle, i + 1)
    return c


def test_phrases(st: Stream) -> dict:
    """MECHANISM: test 2' — the four sieves in the precedent's
    order, over the testable population (length >= 10, or
    length 8–9 with >= 5 occurrences)."""
    reps = maximal_repeats(st.notes)
    testable = {s: ps for s, ps in reps.items()
                if len(s) >= 10 or len(ps) >= 5}
    # DOCTRINE: the shuffles are the text's own chance level,
    # measured, not assumed — seed 777, the precedent's.
    rng = random.Random(SEED)
    letters = list(st.notes)
    letter_shuffles = []
    for _ in range(10):
        sh = letters[:]
        rng.shuffle(sh)
        letter_shuffles.append("".join(sh))
    all_words = [w for _, ws in st.chapters for w in ws]
    word_shuffles = []
    for _ in range(10):
        ws = all_words[:]
        rng.shuffle(ws)
        joined = " ".join(ws)
        word_shuffles.append(
            "".join(c.upper() for c in joined if c.lower() in AG))
    tally = Counter()
    residuals = []
    for s, positions in sorted(
            testable.items(),
            key=lambda kv: (len(kv[0]) * len(kv[1])),
            reverse=True):
        occ_cores = [st.core_words(p, len(s)) for p in positions]
        # Sieve (i) — identical core.
        cores = {tuple(c) for c in occ_cores}
        if len(cores) == 1 and len(next(iter(cores))) > 0:
            tally["sieve_i_identical_core_prose"] += 1
            continue
        # Sieve (ii) — formula frame >= 80% mean coverage: for
        # each sampled occurrence, the notes carried by the
        # word-frame it shares with the first occurrence, as a
        # share of the candidate's length.
        if occ_cores and occ_cores[0]:
            base = occ_cores[0]
            cov = [_notes_in(_lcs_seq(base, c)) / len(s)
                   for c in occ_cores[:6]]
            if cov and sum(cov) / len(cov) >= 0.80:
                tally["sieve_ii_formula"] += 1
                continue
        # Sieve (iii) — shuffle controls (direct counting road).
        cnt = len(positions)
        beats = all(count_overlapping(sh, s) < cnt
                    for sh in letter_shuffles) and all(
                    count_overlapping(sh, s) < cnt
                    for sh in word_shuffles)
        if not beats:
            tally["sieve_iii_chance"] += 1
            continue
        # Sieve (iv) — shared vocabulary >= half the notes, every
        # sampled occurrence.
        word_counts = Counter()
        for c in occ_cores:
            for w in set(c):
                word_counts[w] += 1
        shared = {w for w, k in word_counts.items() if k >= 2}
        ok = True
        for c in occ_cores[:6]:
            covered = sum(sum(1 for ch in w if ch.lower() in AG)
                          for w in c if w in shared)
            if covered < 0.5 * len(s):
                ok = False
                break
        if not ok:
            tally["sieve_iv_word_carried"] += 1
            continue
        tally["residual"] += 1
        label, txt = st.span_text(positions[0], len(s))
        residuals.append({"phrase": s, "length": len(s),
                          "occurrences": cnt,
                          "first_source": f"{label} — {txt}"})
    # DOCTRINE: the sieves can only refuse. Residuals are NOT a
    # musical verdict — the precedent's final test-2 instrument
    # is the human accounting of every residual, printed in
    # ABC-ANALYSIS.md, which classes each as NAME / FORMULA /
    # VERBATIM / COLLOCATION / COLLISION. The script therefore
    # reports residuals as requiring that accounting.
    verdict = ("RESIDUALS REQUIRE ACCOUNTING" if residuals else
               "PROSE REPEATS ONLY" if reps else "NO 8+ REPEATS")
    return {"verdict": verdict,
            "distinct_maximal_repeats": len(reps),
            "testable_population": len(testable),
            "sieve_tally": dict(tally), "residuals": residuals}


def main():
    raw = fetch_corpus()
    sha = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    sections = parse_sections(raw)
    body = [(n, ws) for n, _, ws in sections if ws]
    heading_only = [n for n, _, ws in sections if not ws]
    chapters = [(n, ws) for n, ws in body if n != 0]
    prologue = [(n, ws) for n, ws in body if n == 0]
    # DOCTRINE: the Prologue unit (number 0) is heading-only as
    # served in this run, so it contributes no words; the code
    # path that would include a body-bearing Prologue stands
    # ready and is named, not hidden.
    st = Stream(prologue + chapters)
    dist = distribution(st.notes)
    key = test_key(st, dist)
    phrases = test_phrases(st)
    built = (dist["test3"] == "NOT ENGLISH FREQUENCY"
             and key["verdict"] == "KEY HOLDS"
             and phrases["verdict"] == "MUSICAL PHRASE")
    out = {
        "corpus": {
            "text": "The Gospel of Barnabas, trans. Lonsdale and "
                    "Laura Ragg (Oxford, Clarendon Press, 1907), "
                    "as reproduced at lab.tianmu.org (Good Works "
                    "Library)",
            "url": SOURCE_URL, "html_sha256": sha,
            "html_bytes": len(raw.encode("utf-8")),
            "sections_served": len(sections),
            "body_bearing_units": len(body),
            "heading_only_units": heading_only,
            "words_in_stream": sum(len(ws) for _, ws in
                                   prologue + chapters),
        },
        "distribution": dist, "test1_key": key,
        "test2_phrases": phrases,
        "conjunctive_verdict": "BUILT" if built else "UNBUILT",
    }
    print(json.dumps(out, indent=1, ensure_ascii=False))
    (DATA / "abc_result.json").write_text(
        json.dumps(out, indent=1, ensure_ascii=False),
        encoding="utf-8")
    print(f"\nnotes={dist['notes']} E={dist['E_pct']} "
          f"A={dist['A_pct']} TVD={dist['tvd']} "
          f"T3={dist['test3']} T1={key['verdict']} "
          f"T2={phrases['verdict']} => {out['conjunctive_verdict']}",
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
