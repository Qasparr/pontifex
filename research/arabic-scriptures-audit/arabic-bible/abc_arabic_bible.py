#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "No key is in the text, no rhythm is in the text, no
# barlines are in the text. The filter is the experiment." — the
# Method of the front sheets, WHOLE-BOOK ABC AUDIT | Teacher's
# Revision | 1611 Bible (the founder's upload, 2026-12-02), carried
# to the Arabic text by the precedent's own charter.
#
# ABC_ARABIC_BIBLE.PY — the secrets test over the Van Dyck Arabic
# Bible entire (66 books), following the 1611 Whole-Book ABC Audit
# (pontifex/research/whole-book-abc-audit/) entire: its house rule,
# its three tests, and its run-3 calibrated instruments — test 3 on
# effect size, test 1 on stability plus tonal concentration, test 2
# on four sieves with the survivors accounted, never anointed.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 16° 46' Sagittarius (256° 46' ecliptical), Luna in 14° 49'
# Sagittarius (254° 49' ecliptical), dies Martis, Moon 10 / Day 12
# of 28, Anno V:xii e.n. (2026-12-08 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# HOUSE RULE (the precedent's, governing this run): TRVVTH BUILT vs
# UNBUILT — RAW == RECONSTRUCTED — Synergy Not Argument. ADMITTED
# does not mean ATTESTED.
#
# MECHANISM — THE MAPPING (stated before the run; the run may not
# fit it after). The precedent kept the Latin alphabet's first
# seven letters, A–G. The Arabic analogue seats the first seven
# letters of the tongue's own canonical ordering — the abjad order,
# the order of the house's Arabic bank itself:
#   ا -> A   ب -> B   ج -> C   د -> D   ه -> E   و -> F   ز -> G
# Variant graphs fold first (vd_corpus.fold_variants, published):
# hamza-seated alifs and alif maqsura to ا, ؤ to و, ئ to ي (no
# seat), ة to ه. Diacritics are stripped (the printing is fully
# vocalized; the filter reads consonantal letters, as the precedent
# read letters and not accents). Every other letter vanishes. No
# key, rhythm or barline is imposed anywhere.
# DOCTRINE: the mapping is DERIVED — the precedent's rule carried
# across tongues by the tongue's own ordering, not a table the
# Arabic tradition hands down for music. ADMITTED does not mean
# ATTESTED: the filter is the experiment, in Arabic as in English.
#
# MECHANISM — THE GATE (stated before the run). No Arabic front
# sheets exist, so the precedent's sheet-sample gate cannot run;
# in its place, a dual-parse gate: two independent parses of the
# seated USFM (the line parser of vd_corpus, and a regex parse
# written separately below) must produce byte-identical note
# streams for Genesis, Psalms and John, and the corpus must
# resolve to 66 books. If the gate fails, the run stops.
#
# MECHANISM — THE THREE TESTS, AS CALIBRATED BY THE PRECEDENT'S
# RUN 3 (its calibration failures are the reason these forms, and
# not the run-1 forms, are used; the precedent prints them entire):
#   TEST 3' (distribution): a book reads NOT ARABIC only if its
#   total-variation distance from general Arabic letter frequency
#   reaches 0.10; chi-square is printed as witness, never verdict.
#   Reference: the published general-Arabic table (Wikipedia,
#   "Arabic letter frequency": the Intellaren counts over Ibn
#   Kathir's Al-Bidaya, Al-Raheeq Al-Makhtum and Tuhfat Al-Aroosayn
#   — 5,122,132 letters), folded by this filter's own fold rule:
#   A-seat ا 12.50 + أ 2.89 + إ 1.00 + آ 0.15 + ى 1.29 = 17.83;
#   B ب 4.67; C ج 1.23; D د 2.67; E ه 5.08 + ة 1.42 = 6.50;
#   F و 5.80 + ؤ 0.09 = 5.89; G ز 0.52 — sum 59.31, renormalized
#   over the seven seats in the code below.
#   TEST 1' (a key that holds): the book's modal note is modal in
#   at least two-thirds of its chapters, AND at least half of the
#   book's positive excess over the reference is carried by the
#   modal note and its fifth in the seven-note cycle (A->E, B->F,
#   C->G, D->A, E->B, F->C, G->D), with TVD at least 0.05.
#   TEST 2' (a repeated phrase that is musical): candidates are
#   repeated note-strings of length 10+, or length 8–9 recurring
#   at least five times. Four sieves: (i) the identical-core rule —
#   one identical source-word sequence covering at least 80% of a
#   candidate's occurrences classes it prose; (ii) the formula
#   sieve — one word-frame common to all occurrences, computed by
#   iterated common-subsequence shrink (conservative: never larger
#   than the true longest-common-subsequence frame), covering at
#   least 80% of the candidate's notes classes it a formula at
#   shifting offsets; (iii) the
#   shuffle controls — a candidate is musical only if its count
#   beats the maximum same-length repeat count in each of ten
#   letter-shuffles and ten word-shuffles of its own book
#   (seed 777); (iv) the shared-vocabulary sieve — the words
#   appearing in at least two occurrences must cover at least
#   half the candidate's notes in every sampled occurrence.
#   Survivors of all four sieves are printed with their sources
#   for accounting in the instrument; none is anointed here.
#   THE CONJUNCTION (the precedent's rule): a hidden tune stands
#   only where all three tests pass in the same book.
# =====================================================================

import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vd_corpus  # noqa: E402

HERE = Path(__file__).resolve().parent
NOTES = "ABCDEFG"
NOTE_OF = {"ا": "A", "ب": "B", "ج": "C", "د": "D", "ه": "E",
           "و": "F", "ز": "G"}
FIFTH = {"A": "E", "B": "F", "C": "G", "D": "A", "E": "B",
         "F": "C", "G": "D"}
# The folded general-Arabic reference (header), percent.
REF_PCT = {"A": 17.83, "B": 4.67, "C": 1.23, "D": 2.67,
           "E": 6.50, "F": 5.89, "G": 0.52}
_ref_sum = sum(REF_PCT.values())
REF = {k: v / _ref_sum for k, v in REF_PCT.items()}


def notes_of(text):
    """The filter: fold variants, keep the seven abjad-first
    letters, map to A–G. Returns the note string."""
    folded = vd_corpus.fold_variants(vd_corpus.strip_diacritics(text))
    return "".join(NOTE_OF[c] for c in folded if c in NOTE_OF)


def words_of(text):
    """The book's words, folded and stripped, in order — the
    word-shuffle control's and the vocabulary sieve's raw material.
    """
    folded = vd_corpus.fold_variants(vd_corpus.strip_diacritics(text))
    return [w for w in re.split(r"[^ء-يٱ]+", folded) if w]


def parse_book_regex(path):
    """The gate's second parse: one regex over the whole file,
    written independently of vd_corpus's line parser."""
    raw = path.read_text(encoding="utf-8")
    verses = re.findall(r"\\v \d+ ([^\n]*)", raw)
    return notes_of(" ".join(verses))


def book_streams(book):
    """Per-chapter note streams + the whole-book stream + words."""
    by_ch = {}
    words = []
    for ch, _v, text in book["verses"]:
        by_ch.setdefault(ch, []).append(notes_of(text))
        words.extend(words_of(text))
    chapters = ["".join(by_ch[c]) for c in sorted(by_ch)]
    return chapters, "".join(chapters), words


def tvd(counts, total):
    return sum(abs(counts.get(n, 0) / total - REF[n])
               for n in NOTES) / 2.0


def chi2(counts, total):
    return sum((counts.get(n, 0) - REF[n] * total) ** 2 /
               (REF[n] * total) for n in NOTES)


def test3(counts, total):
    d = tvd(counts, total)
    return ("NOT ARABIC" if d >= 0.10 else "ARABIC FREQUENCY"), d


def test1(chapters, counts, total):
    """Stability + tonal concentration (the precedent's test 1')."""
    modal = max(NOTES, key=lambda n: counts.get(n, 0))
    modal_ch = 0
    for s in chapters:
        if s:
            m = Counter(s).most_common(1)[0][0]
            if m == modal:
                modal_ch += 1
    stable = chapters and modal_ch / len(chapters) >= 2 / 3
    pair = {modal, FIFTH[modal]}
    pos = {n: max(0.0, counts.get(n, 0) / total - REF[n])
           for n in NOTES}
    tot_pos = sum(pos.values())
    conc = (sum(pos[n] for n in pair) / tot_pos
            if tot_pos > 0 else 0.0)
    d = tvd(counts, total)
    holds = bool(stable and conc >= 0.5 and d >= 0.05)
    return {"verdict": "KEY HOLDS" if holds else "NO KEY",
            "modal": modal, "modal_chapters": modal_ch,
            "n_chapters": len(chapters), "concentration": conc,
            "tvd": d, "drivers": sorted(
                NOTES, key=lambda n: -pos[n])[:2]}


def max_repeat(stream, length):
    if len(stream) < length:
        return 0
    c = Counter(stream[i:i + length]
                for i in range(len(stream) - length + 1))
    return max(c.values()) if c else 0


def candidates(stream):
    """Testable population: maximal repeated strings, length 10+
    (count >= 2) or length 8–9 (count >= 5). A shorter string is
    dropped when a longer candidate contains it at the same count
    (it is the longer phrase's shadow, not a second phrase)."""
    found = {}
    for length in (8, 9, 10, 12, 14, 16, 20, 24):
        if len(stream) < length:
            continue
        c = Counter(stream[i:i + length]
                    for i in range(len(stream) - length + 1))
        floor = 5 if length < 10 else 2
        for s, n in c.items():
            if n >= floor:
                found[s] = n
    keep = {}
    for s, n in sorted(found.items(), key=lambda kv: -len(kv[0])):
        if any(s in t and n == m for t, m in keep.items()):
            continue
        keep[s] = n
    return keep


def occurrences(stream, cand):
    starts, i = [], stream.find(cand)
    while i != -1:
        starts.append(i)
        i = stream.find(cand, i + 1)
    return starts


def build_spans(words):
    """One pass over the book's words: (start, end, word, notelen)
    per word, in stream order — built once per book, because a
    span lookup per occurrence must never rebuild it."""
    spans, acc = [], 0
    for w in words:
        wn = len(notes_of(w))
        spans.append((acc, acc + wn, w, wn))
        acc += wn
    return spans


def word_span(spans, starts, note_pos, cand_len):
    """The source words covering a note occurrence, by bisection
    over the precomputed span starts."""
    import bisect
    i = bisect.bisect_right(starts, note_pos) - 1
    out = []
    while i < len(spans) and spans[i][0] < note_pos + cand_len:
        a, b, w, ln = spans[i]
        if b > note_pos:
            out.append((w, ln))
        i += 1
    return out


def lcs_len(a, b):
    """Longest common subsequence length over word lists."""
    if len(a) > len(b):
        a, b = b, a
    prev = [0] * (len(a) + 1)
    for y in b:
        cur = [0]
        for i, x in enumerate(a):
            cur.append(prev[i] + 1 if x == y
                       else max(prev[i + 1], cur[-1]))
        prev = cur
    return prev[-1]


def sieve_book(stream, words, cand_map):
    """Run sieves (i)–(iv). Returns (survivors, tally per sieve)."""
    rng = random.Random(777)
    notes = list(stream)
    spans_all = build_spans(words)
    span_starts = [s[0] for s in spans_all]
    word_notes = [notes_of(w) for w in words]
    shuffle_max = {}
    survivors = []
    tally = Counter()
    for cand, n in sorted(cand_map.items(), key=lambda kv: -kv[1]):
        occ = occurrences(stream, cand)
        spans = [word_span(spans_all, span_starts, p, len(cand))
                 for p in occ]
        seqs = [tuple(w for w, _ in sp) for sp in spans]
        # (i) identical core.
        top_seq, top_n = Counter(seqs).most_common(1)[0]
        if top_n / len(occ) >= 0.8:
            tally["i_identical_core"] += 1
            continue
        # (ii) formula frame: the word-frame common to all
        # occurrences, by iterated LCS, priced in notes.
        frame = list(seqs[0])
        for s in seqs[1:]:
            # keep an LCS of frame and s (reconstruct one).
            if lcs_len(frame, list(s)) < len(frame):
                # shrink frame to the words of s in frame order
                # that also appear in s — a conservative frame.
                pool = Counter(s)
                new = []
                for w in frame:
                    if pool[w] > 0:
                        new.append(w)
                        pool[w] -= 1
                frame = new
        frame_notes = sum(len(notes_of(w)) for w in frame)
        if frame_notes / len(cand) >= 0.8:
            tally["ii_formula_frame"] += 1
            continue
        # (iii) shuffle controls, computed once per (book, length).
        L = len(cand)
        if L not in shuffle_max:
            mx = 0
            for _ in range(10):
                sh = notes[:]
                rng.shuffle(sh)
                mx = max(mx, max_repeat("".join(sh), L))
            for _ in range(10):
                order = list(range(len(words)))
                rng.shuffle(order)
                sh = "".join(word_notes[i] for i in order)
                mx = max(mx, max_repeat(sh, L))
            shuffle_max[L] = mx
        if n <= shuffle_max[L]:
            tally["iii_shuffle_controls"] += 1
            continue
        # (iv) shared vocabulary.
        word_counts = Counter()
        for s in seqs:
            word_counts.update(set(s))
        shared = {w for w, c in word_counts.items() if c >= 2}
        ok = True
        for sp in spans[:5]:
            cov = sum(ln for w, ln in sp if w in shared)
            tot = sum(ln for _, ln in sp)
            if tot and cov / tot < 0.5:
                ok = False
                break
        if not ok:
            tally["iv_word_carried"] += 1
            continue
        tally["survivors"] += 1
        survivors.append({
            "phrase": cand, "len": L, "occ": len(occ),
            "first_sources": [" ".join(s) for s in seqs[:3]]})
    return survivors, tally


def main():
    books = [vd_corpus.parse_book(c) for c in vd_corpus.BOOK_ORDER]

    # THE GATE: dual-parse agreement on three books + 66 resolved.
    gate = {}
    for code in ("GEN", "PSA", "JHN"):
        b = next(x for x in books if x["code"] == code)
        _, stream_a, _ = book_streams(b)
        stream_b = parse_book_regex(vd_corpus.book_file(code))
        gate[code] = (stream_a == stream_b, len(stream_a))
    print("=== GATE (dual parse) ===")
    for code, (ok, n) in gate.items():
        print(f"{code}: {'EXACT' if ok else 'PARTS'} — {n} notes")
    if not all(ok for ok, _ in gate.values()) or len(books) != 66:
        print("GATE FAILS — the run stops here.")
        return

    results = []
    all_survivors = []
    tot_notes = 0
    tot_counts = Counter()
    for b in books:
        chapters, stream, words = book_streams(b)
        counts = Counter(stream)
        total = len(stream)
        tot_notes += total
        tot_counts.update(counts)
        v3, d3 = test3(counts, total)
        t1 = test1(chapters, counts, total)
        cand = candidates(stream)
        survivors, tally = sieve_book(stream, words, cand)
        for s in survivors:
            s["book"] = b["code"]
            all_survivors.append(s)
        results.append({
            "code": b["code"], "chapters": b["chapters"],
            "verses": len(b["verses"]), "notes": total,
            "counts": {n: counts.get(n, 0) for n in NOTES},
            "pct": {n: round(100 * counts.get(n, 0) / total, 1)
                    if total else 0.0 for n in NOTES},
            "tvd": d3, "chi2": chi2(counts, total),
            "test3": v3, "test1": t1,
            "test2_candidates": len(cand),
            "test2_sieve_tally": dict(tally),
            "test2": ("SURVIVORS PRINTED FOR ACCOUNTING"
                      if survivors else "PROSE REPEATS ONLY"),
            "survivors": survivors})
        print(f'{b["code"]}: notes {total} TVD {d3:.4f} {v3} | '
              f'{t1["verdict"]} conc {t1["concentration"]:.3f} | '
              f'cand {len(cand)} sieves {dict(tally)}')
        # RAW == RECONSTRUCTED: the per-book stream is published.
        (HERE / "data" / "streams" / f'{b["code"]}.txt').write_text(
            stream, encoding="utf-8")

    joint = [r["code"] for r in results
             if r["test3"] == "NOT ARABIC"
             and r["test1"]["verdict"] == "KEY HOLDS"
             and r["survivors"]]
    print("=== WHOLE CORPUS ===")
    print("notes total", tot_notes,
          {n: round(100 * tot_counts[n] / tot_notes, 1)
           for n in NOTES},
          "TVD", round(tvd(tot_counts, tot_notes), 4))
    print("test3 NOT ARABIC books:",
          [r["code"] for r in results if r["test3"] == "NOT ARABIC"])
    print("test1 KEY HOLDS books:",
          [r["code"] for r in results
           if r["test1"]["verdict"] == "KEY HOLDS"])
    print("survivors total:", len(all_survivors))
    for s in all_survivors:
        print("SURVIVOR", s["book"], s["phrase"], "len", s["len"],
              "occ", s["occ"], "|", " // ".join(s["first_sources"]))
    print("JOINT PASS (all three tests, same book):", joint)
    print("VERDICT:", "BUILT" if joint else
          "UNBUILT as a hidden ABC tune (bounded to the corpus "
          "named in the instrument)")

    (HERE / "data" / "per_book_abc.json").write_text(json.dumps(
        {"reference_pct": REF_PCT, "results": results,
         "survivors": all_survivors, "joint_pass": joint,
         "gate": {k: {"exact": v[0], "notes": v[1]}
                  for k, v in gate.items()},
         "corpus_notes": tot_notes}, ensure_ascii=False, indent=1),
        encoding="utf-8")


if __name__ == "__main__":
    main()
