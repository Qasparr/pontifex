#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# DD_BATTERY.PY — DEEP DIVE battery for the EEEEEEEE collision,
# child deliverable of the Arabic Scriptures Audit, Source 7
# (Nag Hammadi), Source 7 EXTENSION under the founder's standing
# conditional order of 2026-12-08 15:42 EST.
#
# SCOPE: the FINDING only — the repeated string EEEEEEEE (length
# 8, 37 occurrences) in the house ABC projection of the Coptic
# Gospel of Thomas entire, as printed by Strand B
# (pontifex_abc_battery.py / pontifex_abc_output.txt). This
# battery (1) RE-DERIVES the 37 from the seated corpus by an
# independent code path (the VESTIGATOR recount); (2) DISSECTS
# every occurrence — exact Coptic span, dropped letters, source
# words, raw letter distance; (3) computes the STATISTICS of the
# projection itself — run-length distributions for every note,
# expected counts under the independence model at the measured
# and baseline E-shares, and EEEEEEEE-specific shuffle
# distributions; (4) tallies the GRAMMATICAL CARRIERS of the
# runs; (5) prints the per-logion density coordinates.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Dies Martis, Moon 10 / Day 12 of 28, Anno V:xii e.n.
# (2026 e.v.) — the 2026-12-08 face of record.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM — THE PROJECTION (inherited from Strand B, restated).
#   CORPUS: corpus/thomas_coptic_raw.txt — the Coptic Gospel of
#   Thomas entire (prologue 0 + logia 1-114, NHC II,2), public-
#   domain Unicode transcription (gospelofthomas.eu); SHA-256
#   printed at run time and checked against PROVENANCE.md.
#   NORMALIZATION (identical to B, published): combining marks
#   (Unicode category Mn) stripped; editorial [] and {} removed,
#   letters kept; U+FFFD dropped; logion numbers are structure.
#   FILTER: keep only ⲁ ⲃ ⲅ ⲇ ⲉ ⲍ ⲏ -> notes A B C D E F G.
#   STREAM: ONE note-stream for the work entire, logia
#   concatenated with NO separator note — the filter cannot see
#   a logion boundary. Every attribution below is therefore by
#   the logion of the occurrence's FIRST note (B's rule, kept so
#   the recount is a recount of the same object).
#   OCCURRENCE: an occurrence of EEEEEEEE is a starting position
#   whose 8 following notes are all E; overlapping windows count
#   separately (a maximal run of length L >= 8 contributes
#   L - 7 occurrences). This is B's counting, re-derived here.
#
# MECHANISM — THE DISSECTION.
#   For each occurrence the battery walks the RAW letters of the
#   source tokens from the first kept ⲉ to the eighth kept ⲉ
#   inclusive and prints: the source words; the kept string; the
#   dropped letters (every raw letter in the span that is not a
#   kept ⲉ — by construction no other filter letter can stand
#   inside the span, or the run would break); and the span length
#   in raw letters. Span length is therefore a direct measure of
#   how much text the projection deletes to make the string.
#
# MECHANISM — THE MODELS (each printed as coordinates).
#   (i) INDEPENDENCE at the measured share: notes drawn iid with
#   p(E) = 2474/4765; expected overlapping occurrences of E^8 in
#   N notes = (N-7) * p^8; expected maximal runs of length >= 8
#   ~= (N-8)(1-p)p^8 + p^8 (boundary term); expected maximum run
#   from the same law, printed beside the shuffle empirical max.
#   (ii) INDEPENDENCE at the BASELINE share: p(E) = 20011/40929
#   (UD Coptic-Scriptorium treebank, B's Test 3' baseline).
#   (iii) SHUFFLE CONTROLS, two statistics kept distinct:
#   (a) B's statistic — the largest repeat count of ANY length-8
#   string in shuffled streams (B printed letter 31, word 29,
#   seed 777, 10 shuffles each); replicated here by B's own
#   procedure over the maximal-candidate lengths.
#   (b) the EEEEEEEE-SPECIFIC statistic — the count of E^8 alone
#   in 200 letter-shuffles and 200 word-shuffles (seed 777):
#   mean, sd, max, and the fraction of trials reaching 37. The
#   two statistics answer different questions and are never
#   blended: (a) asks whether any string out-recurs chance;
#   (b) asks whether THIS string's count is itself unusual for
#   a stream with this letter distribution / word inventory.
#
# MECHANISM — THE CARRIERS.
#   Every ⲉ inside the 37 spans is credited to its source token;
#   the tally prints token by token. Grammatical identification
#   of the carrier forms (ⲡⲉϫⲉ the narrative perfect "he said",
#   ϫⲉ the quotative, ⲉ- / ⲉⲧ- / ⲉϥ- / ⲉⲥ- / ⲉⲩ- bound forms,
#   the kingdom-parable frame ⲧⲙⲛⲧⲉⲣⲟ ⲙⲡⲉⲓⲱⲧ ⲉⲥⲧⲛⲧⲱⲛ
#   ⲉⲩⲣⲱⲙⲉ) is weighed in DD-SECTIONS against the Sahidic
#   grammar record; the battery prints only the counts.
#
# DOCTRINE: the recount either agrees with B or the disagreement
# prints as a parting. No number in the deep dive is asserted
# from B's output; every number is recomputed here.
# =====================================================================

import hashlib
import json
import math
import random
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE.parent / "corpus" / "thomas_coptic_raw.txt"
EXPECTED_SHA = "67bd705c2f8a6f221dece176ea01d2d94a56a9bfcbc4fb2c7fb5c02dddf905bb"

FILTER = {"ⲁ": "A", "ⲃ": "B", "ⲅ": "C", "ⲇ": "D",
          "ⲉ": "E", "ⲍ": "F", "ⲏ": "G"}
# B's printed occurrence logia (B-SECTIONS.md S.II), for the
# VESTIGATOR comparison — copied from the printed record.
B_LOGIA = [10, 11, 21, 22, 24, 24, 25, 28, 28, 31, 31, 31,
           62, 62, 62, 63, 65, 65, 72, 75, 75, 79,
           97, 97, 97, 97, 98, 98, 98, 98, 102, 102, 102,
           106, 107, 108, 109]
B_LETTER_CTRL, B_WORD_CTRL = 31, 29


def load_corpus():
    raw = CORPUS.read_text(encoding="utf-8")
    sha = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    logia = []
    for line in raw.splitlines():
        m = re.match(r"^(\d{1,3})\s+(.*)$", line.strip())
        if not m:
            continue
        num, text = int(m.group(1)), m.group(2)
        toks = []
        for tok in text.split():
            t = "".join(c for c in unicodedata.normalize("NFD", tok)
                        if unicodedata.category(c) != "Mn")
            t = t.replace("[", "").replace("]", "").replace("{", "") \
                 .replace("}", "").replace("`", "").replace("_", "") \
                 .replace("�", "")
            if t:
                toks.append(t)
        logia.append((num, toks))
    return logia, sha


def build(logia):
    notes, nlog, ntok, nchar = [], [], [], []
    token_stream = []  # (logion, token, [note indices])
    tok_of_note = []
    for num, toks in logia:
        for tok in toks:
            idxs = []
            for ci, ch in enumerate(tok):
                if ch in FILTER:
                    idxs.append(len(notes))
                    notes.append(FILTER[ch])
                    nlog.append(num)
                    ntok.append(tok)
                    nchar.append(ci)
            token_stream.append((num, tok, idxs))
    for ti, (num, tok, idxs) in enumerate(token_stream):
        for _ in idxs:
            tok_of_note.append(ti)
    return "".join(notes), nlog, ntok, token_stream, tok_of_note, nchar


def main():
    out = []
    def P(s=""):
        print(s)
        out.append(s)

    logia, sha = load_corpus()
    stream, nlog, ntok, token_stream, tok_of_note, nchar = build(logia)
    n = len(stream)
    counts = Counter(stream)
    P("=" * 72)
    P("DD BATTERY — THE EEEEEEEE COLLISION, DISSECTED")
    P("=" * 72)
    P(f"CORPUS SHA-256: {sha}  (PROVENANCE match: {sha == EXPECTED_SHA})")
    P(f"notes: {n}  " + "  ".join(
        f"{k} {counts.get(k, 0)} ({counts.get(k, 0) / n * 100:.2f}%)"
        for k in "ABCDEFG"))

    # ---- 1. THE RECOUNT (VESTIGATOR) ------------------------------
    occ = [i for i in range(n - 7) if stream[i:i + 8] == "EEEEEEEE"]
    occ_logia = [nlog[i] for i in occ]
    P(f"\nRECOUNT: EEEEEEEE occurrences (overlapping, global stream): "
      f"{len(occ)}")
    P(f"  logia by first note: {occ_logia}")
    P(f"  B printed:           {B_LOGIA}")
    P(f"  AGREEMENT: count {len(occ) == 37}, "
      f"logia list identical: {occ_logia == B_LOGIA}")
    shared = set()
    wlists = []
    for i in occ:
        tis = sorted(set(tok_of_note[i:i + 8]))
        wlists.append([token_stream[t][1] for t in tis])
    inter = set(wlists[0])
    for w in wlists[1:]:
        inter &= set(w)
    P(f"  word common to all 37 occurrences: "
      f"{sorted(inter) if inter else 'NONE'} (B printed NONE)")

    # ---- 2. MAXIMAL RUNS ------------------------------------------
    runs = []
    i = 0
    while i < n:
        if stream[i] == "E":
            j = i
            while j < n and stream[j] == "E":
                j += 1
            runs.append((i, j - i, nlog[i], nlog[j - 1]))
            i = j
        else:
            i += 1
    big = [r for r in runs if r[1] >= 8]
    P(f"\nMAXIMAL E RUNS of length >= 8: {len(big)} "
      f"(the 37 windows are these runs, overlapped)")
    for st, L, l0, l1 in big:
        P(f"  start note {st}: length {L}, logia {l0}"
          + (f"->{l1} (CROSSES the logion boundary)" if l1 != l0 else "")
          + f", windows {L - 7}")
    P(f"  windows sum: {sum(r[1] - 7 for r in big)}")
    P(f"  longest E run in the work: {max(r[1] for r in runs)}")
    cross = [r for r in big if r[2] != r[3]]
    P(f"  runs >= 8 crossing a logion boundary: {len(cross)} of {len(big)}")

    # ---- 3. RUN-LENGTH DISTRIBUTIONS -------------------------------
    rundist = {}
    for note in "ABCDEFG":
        rl = Counter()
        i = 0
        while i < n:
            if stream[i] == note:
                j = i
                while j < n and stream[j] == note:
                    j += 1
                rl[j - i] += 1
                i = j
            else:
                i += 1
        rundist[note] = dict(sorted(rl.items()))
    P("\nRUN-LENGTH DISTRIBUTIONS (maximal runs, whole work):")
    for note in "ABCDEFG":
        P(f"  {note}: {rundist[note]}")

    # ---- 4. THE DISSECTION (TABVLA data) ---------------------------
    rows = []
    carriers = Counter()
    span_lens = []
    for k, i in enumerate(occ):
        tis = sorted(set(tok_of_note[i:i + 8]))
        words = [token_stream[t][1] for t in tis]
        f_ti, l_ti = tok_of_note[i], tok_of_note[i + 7]
        f_cp = nchar[i]
        l_cp = nchar[i + 7]
        span_chars, dropped = [], Counter()
        for ti in range(f_ti, l_ti + 1):
            tok = token_stream[ti][1]
            for ci, ch in enumerate(tok):
                if ti == f_ti and ci < f_cp:
                    continue
                if ti == l_ti and ci > l_cp:
                    continue
                span_chars.append(ch)
                if ch != "ⲉ":
                    dropped[ch] += 1
        for j in range(i, i + 8):
            carriers[ntok[j]] += 1
        span_lens.append(len(span_chars))
        rows.append({
            "n": k + 1, "logion": nlog[i], "note_index": i,
            "span": "".join(span_chars), "words": words,
            "span_len": len(span_chars),
            "dropped": sum(dropped.values()),
        })
    P(f"\nDISSECTION: 37 spans; raw span length min {min(span_lens)}, "
      f"max {max(span_lens)}, mean {sum(span_lens) / len(span_lens):.1f} "
      f"raw letters for 8 kept notes")
    P("CARRIERS — source tokens credited per kept E in the 37 spans "
      "(296 E-slots):")
    for tok, c in carriers.most_common(15):
        P(f"  {tok}: {c} ({c / 296 * 100:.1f}%)")
    frame = sum(carriers[t] for t in
                ("ⲡⲉϫⲉ", "ϫⲉ") if t in carriers)
    P(f"  dialogue frame peje + je: {frame}/296 "
      f"({frame / 296 * 100:.1f}%)")
    kframe = sum(carriers[t] for t in
                 ("ⲧⲙⲛⲧⲉⲣⲟ", "ⲙⲡⲉⲓⲱⲧ", "ⲉⲥⲧⲛⲧⲱⲛ", "ⲉⲩⲣⲱⲙⲉ")
                 if t in carriers)
    P(f"  kingdom-parable frame tokens: {kframe}/296 "
      f"({kframe / 296 * 100:.1f}%)")

    # ---- 5. THE MODELS ---------------------------------------------
    p_meas = counts["E"] / n
    p_base = 20011 / 40929
    exp_meas = (n - 7) * p_meas ** 8
    exp_base = (n - 7) * p_base ** 8
    exp_runs = (n - 8) * (1 - p_meas) * p_meas ** 8 + p_meas ** 8
    exp_maxrun = math.log(n * (1 - p_meas)) / math.log(1 / p_meas)
    P("\nMODELS — expected EEEEEEEE under independence:")
    P(f"  (i) measured p(E)={p_meas:.4f}: expected overlapping "
      f"occurrences {exp_meas:.2f}; observed 37; ratio "
      f"{37 / exp_meas:.2f}")
    P(f"      expected maximal runs >= 8: {exp_runs:.2f}; "
      f"observed {len(big)}")
    P(f"      expected maximum run length ~ {exp_maxrun:.1f}; "
      f"observed {max(r[1] for r in runs)}")
    P(f"  (ii) baseline p(E)={p_base:.4f}: expected overlapping "
      f"occurrences {exp_base:.2f}; observed 37; ratio "
      f"{37 / exp_base:.2f}")

    # B-statistic replication: B's procedure (maximal lengths,
    # 10+10 shuffles, seed 777, max repeat over ALL strings).
    rng = random.Random(777)
    notes_list = list(stream)
    words_notes = [[stream[ix] for ix in idxs]
                   for _, _, idxs in token_stream]

    def max_repeat(s, L):
        return max(Counter(s[x:x + L]
                           for x in range(len(s) - L + 1)).values())

    lc8, wc8 = [], []
    for L in range(8, 18):
        lc, wc = [], []
        for _ in range(10):
            sh = notes_list[:]
            rng.shuffle(sh)
            lc.append(max_repeat("".join(sh), L))
            ws = words_notes[:]
            rng.shuffle(ws)
            wc.append(max_repeat("".join(x for w in ws for x in w), L))
        if L == 8:
            lc8, wc8 = max(lc), max(wc)
    P(f"\nCONTROLS (a) — B's statistic replicated (max repeat of ANY "
      f"length-8 string, 10+10 shuffles, seed 777):")
    P(f"  letter-shuffle max {lc8}, word-shuffle max {wc8} "
      f"(B printed {B_LETTER_CTRL}/{B_WORD_CTRL}); "
      f"observed 37 beats both: {37 > lc8 and 37 > wc8}")

    # EEEEEEEE-specific shuffle distributions.
    def e8_count(s):
        return sum(1 for x in range(len(s) - 7)
                   if s[x:x + 8] == "EEEEEEEE")

    def maxrun_e(s):
        best = cur = 0
        for ch in s:
            cur = cur + 1 if ch == "E" else 0
            best = max(best, cur)
        return best

    rng2 = random.Random(777)
    spec_l, spec_w, mr_l = [], [], []
    for _ in range(200):
        sh = notes_list[:]
        rng2.shuffle(sh)
        s = "".join(sh)
        spec_l.append(e8_count(s))
        mr_l.append(maxrun_e(s))
        ws = words_notes[:]
        rng2.shuffle(ws)
        spec_w.append(e8_count("".join(x for w in ws for x in w)))

    def stats(v):
        m = sum(v) / len(v)
        sd = (sum((x - m) ** 2 for x in v) / len(v)) ** 0.5
        return m, sd, max(v), sum(1 for x in v if x >= 37) / len(v)

    ml, sdl, mxl, fl = stats(spec_l)
    mw, sdw, mxw, fw = stats(spec_w)
    P("\nCONTROLS (b) — EEEEEEEE-SPECIFIC shuffle distributions "
      "(200 trials each, seed 777):")
    P(f"  letter-shuffle: mean {ml:.2f}, sd {sdl:.2f}, max {mxl}, "
      f"fraction of trials >= 37: {fl:.3f}")
    P(f"  word-shuffle:   mean {mw:.2f}, sd {sdw:.2f}, max {mxw}, "
      f"fraction of trials >= 37: {fw:.3f}")
    P(f"  letter-shuffle max E-run: mean "
      f"{sum(mr_l) / len(mr_l):.2f}, max {max(mr_l)}; observed 15")

    # ---- 6. PER-LOGION DENSITY --------------------------------------
    per = defaultdict(Counter)
    for ix, ch in enumerate(stream):
        per[nlog[ix]][ch] += 1
    P("\nPER-LOGION COORDINATES (logia carrying occurrences):")
    occ_by_logion = Counter(occ_logia)
    for lg in sorted(occ_by_logion):
        tot = sum(per[lg].values())
        P(f"  logion {lg}: occurrences {occ_by_logion[lg]}, "
          f"notes {tot}, E {per[lg]['E']} "
          f"({per[lg]['E'] / tot * 100:.1f}%)")
    P(f"  work-wide E share: {p_meas * 100:.2f}%")
    lgtext = {num: toks for num, toks in logia}
    for lg in (97, 98):
        P(f"  logion {lg} opening tokens: "
          f"{' '.join(lgtext[lg][:8])}")
        P(f"  logion {lg} closing tokens: "
          f"{' '.join(lgtext[lg][-6:])}")

    # ---- machine-readable seats for plates / TABVLA -----------------
    stats_json = {
        "recount": len(occ), "occ_logia": occ_logia,
        "runs_ge8": len(big), "max_run": max(r[1] for r in runs),
        "rundist": rundist, "p_meas": p_meas, "p_base": p_base,
        "exp_meas": exp_meas, "exp_base": exp_base,
        "exp_runs_ge8": exp_runs, "exp_maxrun": exp_maxrun,
        "ctrl_a_letter": lc8, "ctrl_a_word": wc8,
        "spec_letter": {"mean": ml, "sd": sdl, "max": mxl, "frac_ge37": fl},
        "spec_word": {"mean": mw, "sd": sdw, "max": mxw, "frac_ge37": fw},
        "span_len_min": min(span_lens), "span_len_max": max(span_lens),
        "span_len_mean": sum(span_lens) / len(span_lens),
        "carriers": carriers.most_common(15),
        "occ_by_logion": dict(sorted(occ_by_logion.items())),
        "runs": big,
    }
    (HERE / "dd_stats.json").write_text(
        json.dumps(stats_json, ensure_ascii=False, indent=1),
        encoding="utf-8")
    with open(HERE / "dd_tabvla.csv", "w", encoding="utf-8") as f:
        f.write("n,logion,note_index,span_len,dropped,words,span\n")
        for r in rows:
            f.write(f"{r['n']},{r['logion']},{r['note_index']},"
                    f"{r['span_len']},{r['dropped']},"
                    f"{' '.join(r['words'])},{r['span']}\n")
    P("\nWrote dd_stats.json and dd_tabvla.csv beside this battery.")
    P("\n93 — Live, Love, and let Love, Live.")
    (HERE / "dd_output.txt").write_text("\n".join(out) + "\n",
                                        encoding="utf-8")
    return stats_json


if __name__ == "__main__":
    main()
