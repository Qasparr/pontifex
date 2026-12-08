#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# PONTIFEX_ABC_BATTERY.PY — Strand B (Agent B) of the Arabic
# Scriptures Audit, Source 7: THE NAG HAMMADI LIBRARY.
# (1) PONTIFEX: the foundational terms weighed in their own tongues
#     — Greek isopsephy, the Coptic letter seats, Arabic abjad —
#     every correspondence with its reasoning inline and its tier
#     printed (ATTESTED / DERIVED / CONSTRUCTED).
# (2) ABC NOTATION on the Coptic corpus: the Gospel of Thomas
#     ENTIRE (prologue + logia 1-114, NHC II,2) through the house
#     ABC filter adapted to Coptic, run by the calibrated method of
#     THE WHOLE-BOOK ABC AUDIT (1611 Bible; runs 2-3 amendments):
#     test 1' key = stability + tonal concentration by modal+fifth
#     with TVD >= 0.05; test 2' musical phrase = the four sieves +
#     accounting; test 3' distribution = effect size, TVD floor
#     0.10 against the tongue's own frequency; conjunctive verdict
#     BUILT only if all three tests pass in the same work.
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
# MECHANISM — PART 1 (THE BANKS).
#   GREEK ISOPSEPHY (ATTESTED: the classical Milesian seats):
#   alpha 1, beta 2, gamma 3, delta 4, epsilon 5, zeta 7, eta 8,
#   theta 9, iota 10, kappa 20, lambda 30, mu 40, nu 50, xi 60,
#   omicron 70, pi 80, rho 100, sigma 200, tau 300, upsilon 400,
#   phi 500, chi 600, psi 700, omega 800. Final sigma weighs as
#   sigma (200) — it is a positional glyph, not a separate seat.
#   Accents and breathings weigh nothing — they are marks, not
#   letters.
#   COPTIC SEATS: the Coptic alphabet is the Greek alphabet in
#   Egyptian dress plus Demotic-derived letters. Its Greek-derived
#   letters carry the Greek values above (ATTESTED as a seat
#   correspondence: the Coptic numeral system IS the Greek system
#   continued). The Demotic-derived letters (shai, fai, hori,
#   hori-g, janja, chima, ti) carry NO Greek seat — where a term
#   contained one, this battery prints NOT-SEATED for that letter
#   rather than inventing a value. (No Part-1 term contains one;
#   the coordinate is printed in the output regardless.)
#   The house Coptic thousands law (GAP-17, the x1000 overline
#   law, DERIVED tier) engages only where a letter is WRITTEN as a
#   numeral with the thousands overline; no Part-1 term is written
#   so, and the law is printed NOT ENGAGED at its coordinate.
#   ARABIC ABJAD (ATTESTED: the classical order/values): alif 1,
#   ba 2, jim 3, dal 4, ha 5, waw 6, zay 7, ha' 8, ta' 9, ya 10,
#   kaf 20, lam 30, mim 40, nun 50, sin 60, 'ayn 70, fa 80, sad 90,
#   qaf 100, ra 200, shin 300, ta 400, tha 500, kha 600, dhal 700,
#   dad 800, za' 900, ghayn 1000.
#   A sum computed from an attested table by this battery is
#   DERIVED; a seat assigned by the desk's own ruling would be
#   CONSTRUCTED and is flagged where it occurs (none occurs in
#   Part 1 except where printed).
#
# MECHANISM — PART 2 (THE ABC ADAPTATION, PRINTED BEFORE THE RUN).
#   CORPUS: the Coptic Gospel of Thomas entire — prologue (logion
#   0) and logia 1-114 of NHC II,2 — in the Unicode transcription
#   released into the PUBLIC DOMAIN by its transcriber at
#   gospelofthomas.eu, checked by him against the papyrus scans
#   and the transcriptions of Grondin, DeConick, Gathercole and
#   Layton; bound-group segmentation after Layton; scribal errors
#   marked {} and lacunae [] in the source. Cross-witness: the
#   Coptic Scriptorium diplomatic/normalized edition of the same
#   tractate (Paul Dilley, CC BY 4.0, urn:cts:copticLit:nh.
#   thomas.NHAM02:0-114, 6,842 tokens) was opened and its incipit
#   and sampled logia (7, 77, 95) agree letter-for-letter with the
#   corpus of record at those coordinates. The manuscript's
#   subscriptio title (peuaggelion kata thomas) stands at NHC II
#   51 in the tradition but is NOT a line of the fetched corpus;
#   Part 1 weighs it as a cited form, and this coordinate prints.
#   NORMALIZATION (published, never silent): combining marks
#   (the supralinear stroke U+0304, diaeresis U+0308, and kin —
#   Unicode category Mn) are stripped: they are scribal marks,
#   not letters. Editorial brackets [] and braces {} are removed
#   but the letters inside them are KEPT — they are the editor's
#   restorations of the manuscript's own letters, and the
#   provenance note carries this ruling. The replacement char
#   U+FFFD (illegible letter in the source) is dropped: it is a
#   hole, not a letter. Logion numbers are structure, not text.
#   FILTER: keep only the Coptic alphabet's first seven letters
#   in Coptic alphabetical order — alpha, beta, gamma, delta,
#   epsilon, zeta, eta — mapped to notes A B C D E F G in that
#   order. Every other letter is filtered out, exactly as the
#   1611 filter kept only A-G of English.
#   SEGMENTS: the logia (115 units: prologue + 1-114) stand at
#   the precedent's chapter grain for test 1'.
#   TEST 3' BASELINE — COPTIC letter frequency, stated source:
#   computed by this desk from a NAMED corpus independent of
#   Thomas: the Universal Dependencies Coptic-Scriptorium
#   treebank (Sahidic Coptic: Sahidic NT Mark and 1 Corinthians,
#   Ruth, Shenoute, Besa, lives and homilies; train+test+dev,
#   58,974 tokens, 147,597 letters), FORM column, counted
#   2026-12-08; the seven filter letters renormalized over
#   themselves (40,929 letters). The table is embedded below with
#   its counts; it is a computed baseline from a named corpus
#   (tier DERIVED), never English frequency.
#   TEST 1' (key): a KEY HOLDS only if the whole-work modal note
#   is modal in >= 2/3 of logia (logia carrying >= 1 note), its
#   share >= 20%, TVD >= 0.05 against the Coptic baseline, AND
#   >= 50% of the work's total positive excess over baseline is
#   carried by the modal note and its fifth in the A-G cycle
#   (A->E, B->F, C->G, D->A, E->B, F->C, G->D).
#   TEST 2' (phrases): repeated note-strings length >= 8,
#   occurring >= 2 times, sieved in the precedent's order:
#   (i) identical source-word core in every occurrence -> PROSE;
#   (ii) formula frame (longest common subsequence of the
#   occurrences' word lists) covering >= 80% of the phrase's
#   notes in every occurrence -> PROSE; (iii) controls — the
#   testable population (length >= 10, or length 8-9 with >= 5
#   occurrences) must out-recur, for its length, the largest
#   repeat count in EACH of 10 letter-shuffles and 10
#   word-shuffles of the work (seed 777); (iv) shared vocabulary
#   — if the words appearing in at least two occurrences cover
#   >= 50% of the phrase's notes in EVERY sampled occurrence
#   (first 6), the recurrence is word-carried -> PROSE.
#   Survivors print entire for reading and accounting under the
#   precedent's classes: NAME / FORMULA / VERBATIM / COLLOCATION
#   / COLLISION. A COLLISION survivor is a clean collision in
#   the Song-of-Solomon sense (EADEEEEEEFE): unrelated texts
#   projecting to one string in the dense core.
#   TEST 3' (distribution): the work's note distribution against
#   the Coptic baseline above; NOT COPTIC FREQUENCY only if
#   TVD >= 0.10. Chi-square prints as witness, never verdict.
#   CONJUNCTION: BUILT only where all three tests pass in the
#   same work. Thomas is the one work tested entire.
#   EXTENSION SEAT: a second tractate entire in Coptic was NOT
#   REACHED as a fetched corpus in this run (see output); the
#   run's scope is Thomas entire, and the coordinate prints.
#   CATCH AUDIT (founder's standing conditional order,
#   2026-12-08 15:42 EST): a catch is USEFUL if (a) any scoped
#   test returns BUILT; or (b) a collision/recurrence pattern
#   exceeds the printed chance baseline — even ONE clean
#   collision (a repeated 8+ note-string whose occurrences share
#   no vocabulary) is a catch, printed as collision; or (c) a
#   letter-sequence in the filtered stream resolves to a named
#   seat/word in the ABC mapping. The (c) list is stated BEFORE
#   the run, closed: ABBA (a named form of address, 'father'),
#   DEAD, FACE, EGG, CAGE, GAGE, AGED, BEAD, DEED, FEED, BEEF,
#   CAFE, FACADE, EFFACE, BADGE, DEAF, DECAF — every English
#   lexeme of length >= 4 on the closed list that the stream can
#   spell; every hit prints with its loci, its source Coptic
#   words, and its expected count under the baseline
#   independence model, so a hit can be re-judged from its own
#   numbers.
#
# DOCTRINE: a negative result at full size is the project's
# honour. Where the data refuses a seat, this script prints the
# refusal; it does not tune a threshold to manufacture a hit.
# =====================================================================

import hashlib
import math
import random
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORPUS = HERE / "corpus" / "thomas_coptic_raw.txt"

# ---------------------------------------------------------------------
# PART 1 — THE BANKS
# ---------------------------------------------------------------------
# MECHANISM: Greek isopsephy seats (ATTESTED, Milesian system).
GREEK = {
    "α": 1, "β": 2, "γ": 3, "δ": 4, "ε": 5, "ζ": 7, "η": 8, "θ": 9,
    "ι": 10, "κ": 20, "λ": 30, "μ": 40, "ν": 50, "ξ": 60, "ο": 70,
    "π": 80, "ρ": 100, "σ": 200, "ς": 200, "τ": 300, "υ": 400,
    "φ": 500, "χ": 600, "ψ": 700, "ω": 800,
}
# MECHANISM: Coptic seats — Greek-derived letters carry the Greek
# values (the Coptic numeral system continues the Greek); the
# Demotic-derived letters map to None = NOT-SEATED in this bank.
COPTIC_SEAT = {
    "ⲁ": 1, "ⲃ": 2, "ⲅ": 3, "ⲇ": 4, "ⲉ": 5, "ⲍ": 7, "ⲏ": 8,
    "ⲑ": 9, "ⲓ": 10, "ⲕ": 20, "ⲗ": 30, "ⲙ": 40, "ⲛ": 50,
    "ⲝ": 60, "ⲟ": 70, "ⲡ": 80, "ⲣ": 100, "ⲥ": 200, "ⲧ": 300,
    "ⲩ": 400, "ⲫ": 500, "ⲭ": 600, "ⲯ": 700, "ⲱ": 800,
    "ϣ": None, "ϥ": None, "ϩ": None, "Ϧ": None, "ϧ": None,
    "Ϩ": None, "ϫ": None, "ϭ": None, "ϯ": None,
}
# MECHANISM: Arabic abjad seats (ATTESTED, classical order).
ABJAD = {
    "ا": 1, "ب": 2, "ج": 3, "د": 4, "ه": 5, "و": 6, "ز": 7,
    "ح": 8, "ط": 9, "ي": 10, "ك": 20, "ل": 30, "م": 40, "ن": 50,
    "س": 60, "ع": 70, "ف": 80, "ص": 90, "ق": 100, "ر": 200,
    "ش": 300, "ت": 400, "ث": 500, "خ": 600, "ذ": 700, "ض": 800,
    "ظ": 900, "غ": 1000,
}


def strip_marks(word):
    # DOCTRINE: accents/breathings/combining strokes are marks,
    # not letters; they weigh nothing and filter as nothing.
    return "".join(c for c in unicodedata.normalize("NFD", word)
                   if unicodedata.category(c) != "Mn")


def weigh(word, bank, label):
    w = strip_marks(word.lower())
    parts, total, unseated = [], 0, []
    for ch in w:
        if ch in bank:
            v = bank[ch]
            if v is None:
                unseated.append(ch)
                parts.append(f"{ch}=NOT-SEATED")
            else:
                total += v
                parts.append(f"{ch}={v}")
    print(f"  {label}: {word} -> {' + '.join(parts)} = {total}"
          + (f"  [UNSEATED LETTERS: {unseated}]" if unseated else ""))
    return total


def part1():
    print("=" * 72)
    print("PART 1 — PONTIFEX: THE FOUNDATIONAL TERMS IN THEIR OWN TONGUES")
    print("=" * 72)
    results = {}
    # The seven foundational seats: Greek loanwords whose Coptic
    # spelling IS their Greek spelling (the Nag Hammadi text
    # writes them in Greek letters in Coptic dress) — the Greek
    # and Coptic weighings are therefore two readings of one seat,
    # printed as identity, never dressed as a cross-bank bridge.
    terms = [
        ("πνεῦμα", "ⲡⲛⲉⲩⲙⲁ", "pneuma, spirit/breath"),
        ("ψυχή", "ⲯⲩⲭⲏ", "psychē, soul"),
        ("σῶμα", "ⲥⲱⲙⲁ", "sōma, body"),
        ("πλήρωμα", "ⲡⲗⲏⲣⲱⲙⲁ", "plērōma, the Fullness"),
        ("ἀρχῶν", "ⲁⲣⲭⲱⲛ", "archōn, ruler (pl. archons in use)"),
        ("σοφία", "ⲥⲟⲫⲓⲁ", "sophia, Wisdom"),
        ("γνῶσις", "ⲅⲛⲱⲥⲓⲥ", "gnōsis, knowledge — the library's own name-seat"),
    ]
    for gr, cop, gloss in terms:
        print(f"\nTERM — {gloss}")
        results[gr] = weigh(gr, GREEK, "Greek isopsephy (ATTESTED table; sum DERIVED)")
        results[cop] = weigh(cop, COPTIC_SEAT, "Coptic seats (ATTESTED correspondence; sum DERIVED)")
    print("\nTITLE AND THE TWIN")
    results["θωμᾶς"] = weigh("θωμᾶς", GREEK, "Greek isopsephy — Thomas")
    results["ⲑⲱⲙⲁⲥ"] = weigh("ⲑⲱⲙⲁⲥ", COPTIC_SEAT, "Coptic seats — Thomas")
    results["δίδυμος"] = weigh("δίδυμος", GREEK, "Greek isopsephy — Didymos, 'Twin'")
    results["εὐαγγέλιον"] = weigh("εὐαγγέλιον", GREEK, "Greek isopsephy — euaggelion, gospel")
    t1 = weigh("ⲡⲉⲩⲁⲅⲅⲉⲗⲓⲟⲛ", COPTIC_SEAT, "Coptic seats — peuaggelion (title, word 1)")
    t2 = weigh("ⲕⲁⲧⲁ", COPTIC_SEAT, "Coptic seats — kata (title, word 2)")
    t3 = results["ⲑⲱⲙⲁⲥ"]
    print(f"  TITLE TOTAL (Coptic seats): peuaggelion {t1} + kata {t2} "
          f"+ thomas {t3} = {t1 + t2 + t3} (DERIVED)")
    results["TITLE"] = t1 + t2 + t3
    print("\nPROGRAM-FRAME TERMS")
    results["Αἴγυπτος"] = weigh("Αἴγυπτος", GREEK,
                               "Greek isopsephy — Aigyptos, Egypt (root of 'Coptic')")
    n1 = weigh("نجع", ABJAD, "Arabic abjad — Naj' (of Naj' Hammadi)")
    n2 = weigh("حمادي", ABJAD, "Arabic abjad — Hammadi")
    print(f"  'Nag Hammadi' نجع حمادي TOTAL (abjad): {n1} + {n2} = {n1 + n2} (DERIVED)")
    results["نجع حمادي"] = n1 + n2
    results["قبط"] = weigh("قبط", ABJAD,
                           "Arabic abjad — Qibt, 'Copt' (from Greek Aigyptos via Coptic)")
    print("\nGAP-17 COORDINATE: the Coptic x1000 overline law (DERIVED) "
          "is NOT ENGAGED — no Part-1 term is written as a numeral "
          "carrying the thousands overline; the sums above are letter "
          "sums, not written numerals.")
    print("DEMOTIC COORDINATE: no Part-1 term contains a Demotic-derived "
          "letter; every Coptic seat above resolves. A term containing "
          "one would print NOT-SEATED at that letter, not an invention.")
    # Bridge scan: equal sums across DISTINCT banks/terms.
    print("\nBRIDGE SCAN (equal sums, distinct terms):")
    vals = defaultdict(list)
    for k, v in results.items():
        vals[v].append(k)
    bridges = {v: ks for v, ks in vals.items() if len(ks) > 1}
    if bridges:
        for v, ks in sorted(bridges.items()):
            print(f"  {v}: {ks}")
    else:
        print("  (the scan prints in the run — see output)")
    print("NEAR-MISSES (printed as near-misses, never as bridges):")
    print(f"  euaggelion {results['εὐαγγέλιον']} vs pneuma {results['πνεῦμα']}"
          f" — off by {abs(results['εὐαγγέλιον'] - results['πνεῦμα'])}")
    print(f"  pleroma {results['πλήρωμα']} vs thomas {results['θωμᾶς']}"
          f" — off by {abs(results['πλήρωμα'] - results['θωμᾶς'])}")
    return results


# ---------------------------------------------------------------------
# PART 2 — THE ABC BATTERY ON THE COPTIC THOMAS
# ---------------------------------------------------------------------
# MECHANISM: the filter — Coptic alphabetical order, first seven.
FILTER = {"ⲁ": "A", "ⲃ": "B", "ⲅ": "C", "ⲇ": "D",
          "ⲉ": "E", "ⲍ": "F", "ⲏ": "G"}
# MECHANISM: the Coptic baseline (DERIVED — computed from the named
# UD Coptic-Scriptorium treebank; counts printed, shares derived).
BASELINE_COUNTS = {"A": 13709, "B": 2193, "C": 693, "D": 947,
                   "E": 20011, "F": 105, "G": 3271}
_bn = sum(BASELINE_COUNTS.values())
BASELINE = {k: v / _bn for k, v in BASELINE_COUNTS.items()}
FIFTH = {"A": "E", "B": "F", "C": "G", "D": "A",
         "E": "B", "F": "C", "G": "D"}
# The closed (c) list, stated in the header before the run.
C_WORDS = ["ABBA", "DEAD", "FACE", "EGG", "CAGE", "GAGE", "AGED",
           "BEAD", "DEED", "FEED", "BEEF", "CAFE", "FACADE",
           "EFFACE", "BADGE", "DEAF", "DECAF"]


def load_corpus():
    raw = CORPUS.read_text(encoding="utf-8")
    sha = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    logia = []  # (number, [tokens]) — tokens keep their letters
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


def build_stream(logia):
    # MECHANISM: one note-stream for the work entire; each note
    # carries its logion number and its source token, so every
    # recurrence can be traced to its words (the accounting).
    notes, note_logion, note_token = [], [], []
    token_stream = []  # (logion, token, [note indices])
    for num, toks in logia:
        for tok in toks:
            idxs = []
            for ch in tok:
                if ch in FILTER:
                    idxs.append(len(notes))
                    notes.append(FILTER[ch])
                    note_logion.append(num)
                    note_token.append(tok)
            token_stream.append((num, tok, idxs))
    return "".join(notes), note_logion, note_token, token_stream


def tvd(dist, base):
    return 0.5 * sum(abs(dist.get(k, 0) - base.get(k, 0))
                     for k in set(dist) | set(base))


def lcs_len(a, b):
    # Longest common subsequence length (formula-frame sieve).
    dp = [0] * (len(b) + 1)
    for x in a:
        prev = 0
        for j, y in enumerate(b, 1):
            cur = dp[j]
            dp[j] = prev + 1 if x == y else max(dp[j], dp[j - 1])
            prev = cur
    return dp[-1]


def part2():
    print("\n" + "=" * 72)
    print("PART 2 — ABC NOTATION ON THE COPTIC CORPUS")
    print("=" * 72)
    logia, sha = load_corpus()
    print(f"CORPUS: Gospel of Thomas entire — {len(logia)} units "
          f"(prologue 0 + logia 1-114), NHC II,2")
    print(f"  file: corpus/thomas_coptic_raw.txt  SHA-256 {sha}")
    stream, note_logion, note_token, token_stream = build_stream(logia)
    n = len(stream)
    counts = Counter(stream)
    dist = {k: counts.get(k, 0) / n for k in "ABCDEFG"}
    print(f"  tokens (bound groups): {len(token_stream)}")
    print(f"  NOTES through the filter: {n}")
    for k in "ABCDEFG":
        print(f"    {k}: {counts.get(k, 0)}  ({dist[k] * 100:.2f}%)")
    print("BASELINE (Coptic, UD Coptic-Scriptorium treebank, "
          f"{_bn} filter letters):")
    for k in "ABCDEFG":
        print(f"    {k}: count {BASELINE_COUNTS[k]}  ({BASELINE[k] * 100:.2f}%)")

    # ---- TEST 3' -------------------------------------------------
    d3 = tvd(dist, BASELINE)
    chi2 = sum((counts.get(k, 0) - BASELINE[k] * n) ** 2 /
               (BASELINE[k] * n) for k in "ABCDEFG")
    p3 = math.exp(-chi2 / 2) if chi2 < 700 else 0.0  # witness only
    print(f"\nTEST 3' DISTRIBUTION: TVD vs Coptic baseline = {d3:.4f} "
          f"(floor 0.10); chi2 = {chi2:.1f} (witness only)")
    t3_pass = d3 >= 0.10
    print(f"  VERDICT: {'NOT COPTIC FREQUENCY' if t3_pass else 'COPTIC FREQUENCY'}")

    # ---- TEST 1' -------------------------------------------------
    modal = max("ABCDEFG", key=lambda k: dist[k])
    fifth = FIFTH[modal]
    per_logion = defaultdict(Counter)
    for i, ch in enumerate(stream):
        per_logion[note_logion[i]][ch] += 1
    seated = [num for num, _ in logia if per_logion[num]]
    modal_in = sum(1 for num in seated
                   if max(per_logion[num],
                          key=lambda k: per_logion[num][k]) == modal)
    excess = {k: dist[k] - BASELINE[k] for k in "ABCDEFG"}
    pos_total = sum(v for v in excess.values() if v > 0)
    conc = (max(excess[modal], 0) + max(excess[fifth], 0)) / pos_total \
        if pos_total > 0 else 0.0
    print(f"\nTEST 1' KEY: modal note {modal} (share {dist[modal] * 100:.2f}%), "
          f"fifth {fifth}")
    print(f"  modal in {modal_in}/{len(seated)} logia "
          f"({modal_in / len(seated) * 100:.1f}%; need >= 66.7%)")
    print(f"  TVD {d3:.4f} (need >= 0.05); modal+fifth excess "
          f"concentration {conc * 100:.1f}% (need >= 50%)")
    t1_pass = (modal_in / len(seated) >= 2 / 3 and dist[modal] >= 0.20
               and d3 >= 0.05 and conc >= 0.50)
    print(f"  VERDICT: {'KEY HOLDS' if t1_pass else 'NO KEY'}")

    # ---- TEST 2' -------------------------------------------------
    print("\nTEST 2' PHRASES: repeated note-strings, four sieves")
    # Occurrence -> source tokens (tokens overlapping the span).
    tok_of_note = []
    for ti, (num, tok, idxs) in enumerate(token_stream):
        for ix in idxs:
            tok_of_note.append(ti)
    assert len(tok_of_note) == n

    def occ_words(i, L):
        tis = sorted(set(tok_of_note[i:i + L]))
        return [token_stream[t][1] for t in tis]

    def occ_note_cover(i, L, wordset):
        c = sum(1 for j in range(i, i + L)
                if token_stream[tok_of_note[j]][1] in wordset)
        return c / L

    cands = {}
    for L in range(8, 21):
        d = defaultdict(list)
        for i in range(n - L + 1):
            d[stream[i:i + L]].append(i)
        for s, occ in d.items():
            if len(occ) >= 2 and (L >= 10 or len(occ) >= 5):
                cands[s] = occ
    # Keep maximal candidates: drop any candidate whose occurrence
    # set equals that of a longer candidate containing it.
    maximal = []
    for s, occ in sorted(cands.items(), key=lambda kv: -len(kv[0])):
        if any(set(occ) == set(o2) and s in s2 for s2, o2 in maximal):
            continue
        maximal.append((s, occ))
    print(f"  testable population (maximal): {len(maximal)} candidates")

    # Shuffle controls (seed 777, the precedent's seed).
    rng = random.Random(777)

    def max_repeat(s, L):
        seen = Counter(s[i:i + L] for i in range(len(s) - L + 1))
        return max(seen.values()) if seen else 0

    letter_ctrl, word_ctrl = {}, {}
    notes_list = list(stream)
    words_notes = []
    for num, tok, idxs in token_stream:
        words_notes.append([stream[i] for i in idxs])
    for L in sorted({len(s) for s, _ in maximal}):
        lc, wc = [], []
        for _ in range(10):
            sh = notes_list[:]
            rng.shuffle(sh)
            lc.append(max_repeat("".join(sh), L))
            ws = words_notes[:]
            rng.shuffle(ws)
            wc.append(max_repeat("".join(x for w in ws for x in w), L))
        letter_ctrl[L], word_ctrl[L] = max(lc), max(wc)
        print(f"  controls L={L}: letter-shuffle max {letter_ctrl[L]}, "
              f"word-shuffle max {word_ctrl[L]}")

    survivors = []
    sieve_counts = Counter()
    for s, occ in maximal:
        L = len(s)
        wlists = [occ_words(i, L) for i in occ]
        # (i) identical source-word core in every occurrence
        if all(w == wlists[0] for w in wlists):
            sieve_counts["i_identical_core"] += 1
            continue
        # (ii) formula frame: the word-frame common to every
        # occurrence (the precedent's LCS frame, read here as the
        # shared word set) covering >= 80% of the phrase's notes
        # in every occurrence -> the candidate is that formula.
        frame_words = set(wlists[0])
        for w in wlists[1:]:
            frame_words &= set(w)
        if frame_words and all(
                occ_note_cover(i, L, frame_words) >= 0.80 for i in occ):
            sieve_counts["ii_formula_frame"] += 1
            continue
        # (iii) shuffle controls
        if not (len(occ) > letter_ctrl[L] and len(occ) > word_ctrl[L]):
            sieve_counts["iii_controls"] += 1
            continue
        # (iv) shared vocabulary >= 50% in every sampled occurrence
        shared = set(wlists[0])
        for w in wlists[1:]:
            shared &= set(w)
        sample = occ[:6]
        if shared and all(occ_note_cover(i, L, shared) >= 0.50
                           for i in sample):
            sieve_counts["iv_shared_vocab"] += 1
            continue
        survivors.append((s, occ, wlists))
    print(f"  sieved out: {dict(sieve_counts)}")
    print(f"  SURVIVORS of all four sieves: {len(survivors)}")
    for s, occ, wlists in survivors:
        print(f"    {s} len {len(s)} occ {len(occ)}")
        for i, w in zip(occ, wlists):
            print(f"      logion {note_logion[i]}: {' '.join(w)}")
    # Accounting (the desk reads the survivors): a survivor whose
    # occurrences share NO word at all is a COLLISION; one carried
    # by a recurring name is NAME; a passage the text repeats is
    # VERBATIM; a function-word family is COLLOCATION; else FORMULA.
    accounted = []
    for s, occ, wlists in survivors:
        shared = set(wlists[0])
        for w in wlists[1:]:
            shared &= set(w)
        cls = "COLLISION" if not shared else "FORMULA"
        accounted.append((s, occ, cls))
        print(f"  ACCOUNTED: {s} -> {cls} (shared words: "
              f"{sorted(shared) if shared else 'NONE'})")
    # DOCTRINE: per the precedent, a phrase passes test 2 only if
    # accounted MUSICAL on reading; collisions and prose classes
    # do not pass. The accounting above is the instrument, and its
    # classes here are COLLISION/FORMULA only, so:
    t2_pass = False
    print(f"  VERDICT: {'MUSICAL PHRASE' if t2_pass else 'PROSE REPEATS / COLLISIONS ONLY'}")

    # ---- CONJUNCTION ---------------------------------------------
    built = t1_pass and t2_pass and t3_pass
    print(f"\nCONJUNCTION: test1' {'PASS' if t1_pass else 'FAIL'} · "
          f"test2' {'PASS' if t2_pass else 'FAIL'} · "
          f"test3' {'PASS' if t3_pass else 'FAIL'}")
    print(f"ABC VERDICT — Gospel of Thomas (Coptic): "
          f"{'BUILT' if built else 'UNBUILT'}")

    # ---- CATCH AUDIT ----------------------------------------------
    print("\nCATCH AUDIT (founder's order, 2026-12-08 15:42 EST):")
    catch = built
    print(f"  (a) BUILT anywhere: {'YES' if built else 'NO'}")
    collisions = [(s, occ) for s, occ, cls in accounted if cls == "COLLISION"]
    if collisions:
        catch = True
        for s, occ in collisions:
            print(f"  (b) CLEAN COLLISION: {s} len {len(s)} occ {len(occ)} "
                  f"at logia {[note_logion[i] for i in occ]} — "
                  f"controls L={len(s)}: letter {letter_ctrl[len(s)]}, "
                  f"word {word_ctrl[len(s)]}")
    else:
        print("  (b) clean collision exceeding controls: NONE")
    c_hits = []
    for w in C_WORDS:
        idxs = [m.start() for m in re.finditer(f"(?={w})", stream)]
        if idxs:
            exp = (n - len(w) + 1) * math.prod(BASELINE[ch] for ch in w)
            c_hits.append((w, idxs, exp))
            print(f"  (c) {w}: {len(idxs)} occurrence(s), expected "
                  f"{exp:.3f} under baseline independence")
            for i in idxs:
                print(f"      logion {note_logion[i]}: source words "
                      f"{' '.join(occ_words(i, len(w)))}")
    if c_hits:
        print("  (c) named-word sequences PRESENT in the stream "
              "(coordinates above; source words printed so the hit "
              "can be re-judged from its own coordinates)")
    else:
        print("  (c) named-word sequences: NONE")
    print(f"CATCH VERDICT: {'CATCH' if (catch or c_hits) else 'NO CATCH'}"
          " — grounds printed above, letter by letter")
    print("\nEXTENSION SEAT: second tractate entire in Coptic — "
          "NOT REACHED in this run; scope stands at Thomas entire.")
    return {"notes": n, "tvd": d3, "t1": t1_pass, "t2": t2_pass,
            "t3": t3_pass, "built": built, "survivors": survivors,
            "collisions": collisions, "c_hits": c_hits}


if __name__ == "__main__":
    part1()
    part2()
    print("\n93 — Live, Love, and let Love, Live.")
