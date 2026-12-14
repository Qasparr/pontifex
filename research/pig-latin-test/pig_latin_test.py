#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Method of Science, Aim of Religion." — the house
# classification line, seated on every Doctrine instrument.
#
# PIG_LATIN_TEST.PY — TASK A of THE PIG LATIN TEST (founder order
# 2026-12-14): the Pig Latin instrument built and run on the
# Black's Law Dictionary 2nd Edition (1910, public domain) OCR
# corpus, measured results only. This battery does NOT write the
# final PDF, push, or announce; it returns a data report to the
# coordinator. Method tier: CONSTRUCTED (the Pig Latin seating,
# the chunking, and the path-pushed reference are the desk's
# constructions, printed whole, before any run).
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-14 e.v. — no Thelemic date face is struck here: the
# house date mechanism was not importable in the run shell, so no
# face is invented (the native-tongue battery's precedent).
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# ---------------------------------------------------------------------
# THE INSTRUMENT OF RECORD, REPRODUCED (not re-invented)
# ---------------------------------------------------------------------
# Source: THE NATIVE-TONGUE NOTATION TEST (2026-12-08) and its
# battery native_tongue_abc.py, with the Counter-Intuitive Arms
# record (counter_intuitive_arms.py, same date) for the Reference
# Law. This battery IMPORTS that battery's UnitStream,
# distribution, test_key, and test_phrases entire, so the courts
# are the precedent's courts byte-for-byte:
#   ARM 1 ORDER / ARM 2 VALUE: in Latin the arms COINCIDE (the
#     ordinal IS the alphabet order counted): letter n takes seat
#     (n-1) mod 7 on A-G. One map, printed as one map, twice
#     struck in the precedent; here struck once and labelled.
#   TEST 3' distribution: seat distribution vs the tongue's own
#     letter frequency (standard English table of record) pushed
#     through the arm; NOT ENGLISH FREQUENCY only if chi-square
#     p < 0.05/n_units (Bonferroni) AND TVD >= 0.10.
#   TEST 1' key: modal seat modal in >= 2/3 of segments, share
#     >= 20%, TVD >= 0.05, and >= 50% of positive excess over the
#     reference carried by modal + its fifth (A->E cycle).
#   TEST 2 phrase: maximal repeats >= 8 through sieves (i)
#     identical core, (ii) formula LCS >= 80%, (iii) 10 letter-
#     shuffles + 10 word-shuffles of the unit (seed 777), (iv)
#     shared vocabulary >= 50%. Survivors printed for accounting;
#     a survivor is not a tune until read.
#   CONJUNCTION: BUILT only where all three legs pass in the
#     SAME unit. Otherwise UNBUILT.
# THE REFERENCE LAW (Counter-Intuitive Arms, seated mid-strike
# 2026-12-08 after five manufactured BUILT verdicts fell): a
# path's distribution test weighs the stream against the tongue's
# OWN frequencies pushed through THE PATH'S ENTIRE mapping. Pig
# Latin is not a letter mapping; it is a word permutation plus a
# suffix injection. Two courts therefore sit, both printed:
#   COURT NAIVE: the precedent form literally — English frequency
#     through the seat map, as if the transformed text were
#     English. Printed because the precedent prints it; labelled
#     a Reference-Law violation if read alone, because the -ay
#     suffix injects one A and one Y per word by construction.
#   COURT PATH (the verdict court): the reference letter
#     distribution is English frequency for the original letters
#     PLUS the exact suffix-letter counts the path injects, at
#     the corpus's structural rates (letters, words, vowel-
#     initial words), then pushed through the seat map. Formula
#     printed in code (path_reference). Identity, stated before
#     the run: PL seat counts = original seat counts + suffix
#     seat counts exactly, so TVD under COURT PATH equals
#     (L/(L+suffix letters)) x TVD of the original against
#     English — the distribution leg can only SHRINK under the
#     correct reference; it cannot be manufactured by the path.
#     The key leg is not a pure identity (the suffix can move
#     the modal seat), and the phrase leg is where genuinely new
#     structure could in principle appear. Those two legs are
#     the live questions; the distribution leg is arithmetic.
# Permuted-path controls are judged against their correct
# reference by the same law: word-shuffle and letter-shuffle-
# within-word preserve the letter multiset exactly, so their
# correct reference IS the English reference; the onset-shift
# control injects the identical suffix, so it shares Pig Latin's
# path reference exactly (its letter multiset per word is Pig
# Latin's letter multiset per word — both are a permutation of
# the word plus -ay/-way).
#
# ---------------------------------------------------------------------
# UNITS (printed, with reasoning)
# ---------------------------------------------------------------------
# The corpus file carries no form feeds (0 counted) and its entry
# parse is OCR-fragile (running heads duplicate headwords; the
# TRVVTH method forbids calling a section audited before scan
# verification), so pages and entries cannot seat as units
# honestly. Units are 48 FIXED-SIZE CHUNKS of consecutive words
# (equal word count, boundaries fixed on the ORIGINAL word list
# and identical for every arm — the transform is word-for-word,
# the shuffles act within the chunk), generalizing the Picatrix
# precedent's 24 equal blocks. Segments for the key test are 8
# equal sub-blocks per chunk (a proxy segmentation, printed as
# such; the dictionary's own grain is not recoverable from this
# OCR layer). Bonferroni p < 0.05/48. Pooled-entire Tests 3'/1'
# print as witnesses; pooled Test 2 does NOT run — the pooled
# stream (~5.0M notes original, ~7.5M transformed) stands over
# the Counter-Intuitive Arms giant-unit bound (250,000 notes),
# and a phrase that lives only pooled is outside the sieve.
# Lift condition: a scan-verified entry parse seats entry units,
# and the battery re-runs at that grain unchanged.
#
# ---------------------------------------------------------------------
# ARMS
# ---------------------------------------------------------------------
#   original        corpus as-is (entire file: Google front
#                   matter, prefaces, tables, body, running heads
#                   — scope printed; the verdict binds the OCR
#                   layer, not Black's page).
#   piglatin-way    PRIMARY transform (rules below).
#   onset-shift     non-Pig-Latin onset control: move exactly the
#                   FIRST letter to the end + ay (vowel-initial
#                   +way). Same suffix injection, same letter
#                   multiset as Pig Latin; differs only in onset
#                   maximality. If Pig Latin builds and this
#                   builds alike, the signal is suffix, not onset.
#   word-shuffle    words shuffled within chunk (seed 777+chunk).
#   letter-shuffle  letters shuffled within each word (seed
#                   777+chunk). Distribution and key identical to
#                   original BY CONSTRUCTION (letter multiset per
#                   segment preserved); only the phrase leg moves.
#   piglatin-yay / piglatin-hay   vowel-suffix sensitivity arms.
#   piglatin-latin-exempt         closed-list Latin function
#                   words exempt (heuristic, printed; NOT a true
#                   Latin exemption — see rules).
# Phrase sieve runs FULL (48 chunks) for original, piglatin-way,
# onset-shift. For the remaining arms the conjunction is already
# decided at the distribution/key legs or the arm is a
# sensitivity arm, so the phrase sieve runs on 12 spread chunks
# (every 4th) as a bound, printed as a bound: word-shuffle and
# letter-shuffle inherit the original's distribution leg exactly,
# so their BUILT count is 0 or the original's regardless of
# phrase survivors — the sample exists to print survivor counts,
# not to decide a verdict arithmetic already decided.
#
# ---------------------------------------------------------------------
# THE FALSIFIER, NAMED IN ADVANCE (before any result)
# ---------------------------------------------------------------------
# Decoder claim under test: Pig Latin transformation reveals ABC
# structure (BUILT units) in the Black's 2e corpus beyond what
# the corpus and the controls show. FALSIFIER: if piglatin-way
# BUILT units (COURT PATH) number no more than the original's
# and no more than each control's (onset-shift, word-shuffle,
# letter-shuffle), the decoder claim FAILS at this instrument.
# Survivor counts are reported beside BUILT counts; survivors
# without the conjunction are collisions/prose until accounted
# by reading, per the precedent.
#
# ---------------------------------------------------------------------
# PIG LATIN RULES SEATED EXACT (each choice reasoned inline)
# ---------------------------------------------------------------------
# R1 ONSET: maximal onset cluster — every initial consonant up
#    to the first vowel moves to the end, then -ay. Digraphs
#    ch/sh/th/wh/ph and clusters str/scr/sch move whole because
#    they are consonant sequences (school -> oolschay). Reasoning:
#    maximal onset is the standard spoken rule; a digraph-only
#    rule would split str and invent a second dialect.
# R2 QU: u after q is onset, not nucleus (queen -> eenquay,
#    squeal -> ealsquay). Reasoning: /kw/ is one onset in speech;
#    treating u as the vowel strands q as a false coda.
# R3 Y: word-initial y is a consonant (yes -> esyay); non-initial
#    y is the vowel nucleus and stops the onset (my -> ymay,
#    rhythm -> ythmrhay, bylaw -> ylawbay). Reasoning: y's seat
#    is positional in English; the rule is deterministic and
#    printed, the bylaw coordinate included, not hidden.
# R4 NO NUCLEUS: a word with no vowel and no non-initial y takes
#    -ay whole (v -> vay, nth -> nthay). Reasoning: the decoder
#    claim is universal; exempting fragments would hide OCR
#    single-letter tokens (v. citations) from the count.
# R5 VOWEL-INITIAL SUFFIX: PRIMARY -way (eat -> eatway).
#    Dialect parting printed: -way / -yay / -hay are all living
#    variants; no variant is attested as THE rule, so the seat
#    is CONSTRUCTED: -way is the commonest textbook form and is
#    seated primary by convention, -yay and -hay run as
#    sensitivity arms so the parting is measured, not asserted.
# R6 CAPITALIZATION: pattern class preserved — ALL-CAPS stays
#    ALL-CAPS (SOVEREIGN -> OVEREIGNSAY, headwords keep their
#    face), Capitalized stays Capitalized, lower stays lower,
#    mixed case folds to lower (printed; OCR mixed case is
#    mostly noise). The ABC stream case-folds anyway; the rule
#    binds the text face and the TVRRIS seat.
# R7 PUNCTUATION: the alphabetic core transforms; surrounding
#    punctuation stays in place (law, -> awlay,). Apostrophe:
#    possessive 's rides after the transformed stem
#    (grandfather's -> andfathergray's); other internal
#    apostrophes drop in the stream form (don't -> ontday).
# R8 NUMBERS / CITATIONS / SECTION SYMBOL: unchanged. Numerals,
#    section symbols, and mixed alphanumeric tokens are not
#    words; transforming them would destroy citation identity
#    by fiat and then "discover" the destruction. Their
#    alteration rate is measured in the TVRRIS seat instead.
# R9 HYPHENATED WORDS: each component transforms separately,
#    hyphen retained (great-great -> eatgray-eatgray). End-of-
#    line OCR hyphenation breaks are NOT rejoined: the TRVVTH
#    method rejoins only against the scan, so fragments
#    transform as fragments and the limit prints.
# R10 LATIN: transform-all is PRIMARY. Reasoning: the decoder
#    claim is universal — a decoder that must first be told
#    which words are Latin has already been handed the answer.
#    The exempt sensitivity arm exempts a closed list of Latin
#    function words only (heuristic; true Latin detection in
#    this OCR layer is NOT-SEATED — reasoning: no seated Latin
#    lexicon or scan-verified entry parse exists in the house
#    record for this corpus; proof: the headword parse below
#    recovers ~12.5k candidates against the independent 12,941
#    count with front-matter contamination; lift condition: a
#    scan-verified parse with language tags per entry).
#
# HOUSE RULE: TRVVTH BUILT vs UNBUILT — RAW == RECONSTRUCTED.
# Pooled note streams for original / piglatin-way / onset-shift
# are published gzipped under streams/ with chunk boundaries in
# the results JSON, so every Stage A number reconstructs.
# =====================================================================

import collections
import gzip
import hashlib
import json
import math
import random
import re
import sys
import threading
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESEARCH = HERE.parent
CORPUS = Path.home() / "workspace/blacks-2e/source/blacks-2e-1910_djvu.txt"
sys.path.insert(0, str(RESEARCH / "arabic-scriptures-audit/native-tongue-abc"))
import native_tongue_abc as nt          # the instrument of record

WORD_RE = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")
VOWELS = set("aeiou")
N_CHUNKS = 48
N_SEGMENTS = 8
PHRASE_FULL_ARMS = ("original", "piglatin-way", "onset-shift")
PHRASE_SAMPLE_CHUNKS = list(range(0, N_CHUNKS, 4))   # 12 spread chunks
LATIN_CLOSED_LIST = set(
    "et in de ad per cum non est lex jus res ab ex pro sub super inter "
    "intra contra sine vel aut nec sed ut si qui quae quod ejus eius "
    "idem ibidem videlicet scilicet alia inter".split())

# ---------------------------------------------------------------------
# MECHANISM: the transform. DOCTRINE: rules R1-R10 above, seated
# before the run; every example in the selftest is a rule's proof.
# ---------------------------------------------------------------------
def pig_latin(word, vowel_suffix="way"):
    """Lowercase alphabetic word -> Pig Latin (rules R1-R5)."""
    if not word:
        return word
    if word[0] in VOWELS:
        return word + vowel_suffix
    i = 0
    while i < len(word):
        c = word[i]
        if c in VOWELS:
            break
        if c == "y" and i > 0:          # R3: non-initial y = nucleus
            break
        if c == "q" and i + 1 < len(word) and word[i + 1] == "u":
            i += 2                      # R2: qu is one onset
            continue
        i += 1
    if i >= len(word):                  # R4: no nucleus
        return word + "ay"
    return word[i:] + word[:i] + "ay"


def onset_shift(word):
    """Control: first letter only to the end + ay; vowel +way."""
    if not word:
        return word
    if word[0] in VOWELS:
        return word + "way"
    return word[1:] + word[0] + "ay"


def transform_token(token, vowel_suffix="way", latin_exempt=False):
    """Text-face transform of one WORD_RE token (rules R6-R7).
    Returns the transformed token with case class preserved."""
    possessive = ""
    stem = token
    if token.lower().endswith("'s") and len(token) > 2:
        stem, possessive = token[:-2], "'s"
    core = stem.replace("'", "")
    if latin_exempt and core.lower() in LATIN_CLOSED_LIST:
        return token
    out = pig_latin(core.lower(), vowel_suffix)
    if core.isupper():                  # R6: ALL-CAPS (incl. 1 letter)
        out = out.upper()
    elif core[:1].isupper() and core[1:].islower():
        out = out.capitalize()
    return out + possessive


def transform_text(text, vowel_suffix="way", latin_exempt=False):
    """Whole-text face: alpha tokens transform, all else in place
    (R7 punctuation, R8 numerals/section symbol, R9 hyphens split
    components because each side is its own token)."""
    return WORD_RE.sub(
        lambda m: transform_token(m.group(0), vowel_suffix, latin_exempt),
        text)


def stream_words(text):
    """The precedent's Latin word rule: WORD_RE tokens, case-folded,
    apostrophe dropped from the stream form (printed, R7)."""
    return [w.replace("'", "").lower() for w in WORD_RE.findall(text)]


def arm_words(words, arm, chunk_index):
    """One chunk's word list under one arm. Shuffles seed 777+chunk
    (printed parting: the precedent's sieve controls seed 777 per
    unit inside test_phrases, reused exact; these arm-level
    shuffles are this battery's controls and carry their seed)."""
    if arm == "original":
        return list(words)
    if arm == "piglatin-way":
        return [pig_latin(w, "way") for w in words]
    if arm == "piglatin-yay":
        return [pig_latin(w, "yay") for w in words]
    if arm == "piglatin-hay":
        return [pig_latin(w, "hay") for w in words]
    if arm == "piglatin-latin-exempt":
        return [w if w in LATIN_CLOSED_LIST else pig_latin(w, "way")
                for w in words]
    if arm == "onset-shift":
        return [onset_shift(w) for w in words]
    if arm == "word-shuffle":
        out = list(words)
        random.Random(777 + chunk_index).shuffle(out)
        return out
    if arm == "letter-shuffle":
        rng = random.Random(777 + chunk_index)
        out = []
        for w in words:
            letters = list(w)
            rng.shuffle(letters)
            out.append("".join(letters))
        return out
    raise ValueError(arm)


ARMS = ("original", "piglatin-way", "onset-shift", "word-shuffle",
        "letter-shuffle", "piglatin-yay", "piglatin-hay",
        "piglatin-latin-exempt")


def suffix_letter_counts(words, vowel_suffix, latin_exempt=False):
    """Exact suffix letters the path injects over a word list."""
    counts = collections.Counter()
    for w in words:
        if latin_exempt and w in LATIN_CLOSED_LIST:
            continue
        suffix = vowel_suffix if w[0] in VOWELS else "ay"
        counts.update(suffix)
    return counts


def path_reference(words, vowel_suffix, latin_exempt=False):
    """COURT PATH reference: English frequency over the original
    letters + the path's exact suffix letters, at corpus
    structural rates, pushed through the Latin seat map.
    DOCTRINE: the Reference Law — the reference travels the whole
    path or it manufactures the leg it purports to measure."""
    letters = sum(len(w) for w in words)
    suffix = suffix_letter_counts(words, vowel_suffix, latin_exempt)
    total = letters + sum(suffix.values())
    freq_total = sum(nt.ENGLISH_FREQ.values())
    letter_dist = {}
    for ch, pct in nt.ENGLISH_FREQ.items():
        letter_dist[ch] = (pct / freq_total) * letters / total
    for ch, n in suffix.items():
        letter_dist[ch.upper()] = letter_dist.get(ch.upper(), 0.0) + n / total
    mapping = nt.ARMS["latin"]["arm1"]
    ref = {n: 0.0 for n in nt.NOTES}
    for ch, share in letter_dist.items():
        ref[mapping[ch]] += share
    return ref


def chunk_bounds(n_words):
    per = math.ceil(n_words / N_CHUNKS)
    return [(i * per, min(n_words, (i + 1) * per))
            for i in range(N_CHUNKS)]


def segments_of(words, chunk_index):
    per = math.ceil(len(words) / N_SEGMENTS)
    return [(f"chunk {chunk_index + 1} seg {i + 1}",
             [w.upper() for w in words[i * per:(i + 1) * per]])
            for i in range(N_SEGMENTS) if words[i * per:(i + 1) * per]]


# ---------------------------------------------------------------------
# MECHANISM: the ABC run. Stage A (Tests 3'/1', both courts) for
# every arm x chunk; Test 2 full or sampled per the bound above.
# ---------------------------------------------------------------------
def run_abc(words, emit):
    mapping = nt.ARMS["latin"]["arm1"]
    assert mapping == nt.ARMS["latin"]["arm2"], "Latin arms coincide"
    ref_naive = nt.reference_notes(nt.ENGLISH_FREQ, mapping)
    refs_path = {
        "piglatin-way": path_reference(words, "way"),
        "onset-shift": path_reference(words, "way"),
        "piglatin-yay": path_reference(words, "yay"),
        "piglatin-hay": path_reference(words, "hay"),
        "piglatin-latin-exempt": path_reference(words, "way", True),
    }
    # Shuffle/original arms: letter multiset preserved, so the
    # correct (path) reference IS the English reference.
    for arm in ("original", "word-shuffle", "letter-shuffle"):
        refs_path[arm] = ref_naive
    emit("Reference COURT NAIVE (English through seat map): " +
         " · ".join(f"{n} {100 * ref_naive[n]:.1f}%" for n in nt.NOTES))
    for arm in ("piglatin-way", "piglatin-yay", "piglatin-hay",
                "piglatin-latin-exempt"):
        emit(f"Reference COURT PATH [{arm}]: " +
             " · ".join(f"{n} {100 * refs_path[arm][n]:.1f}%"
                        for n in nt.NOTES))
    bounds = chunk_bounds(len(words))
    p_max = 0.05 / N_CHUNKS
    results = {"bounds": bounds, "p_max": p_max,
               "ref_naive": ref_naive, "refs_path": refs_path,
               "arms": {}}
    pooled_streams = {}
    for arm in ARMS:
        arm_rec = {"chunks": [], "built_path": [], "built_naive": [],
                   "notfreq_path": 0, "notfreq_naive": 0,
                   "key_path": 0, "key_naive": 0,
                   "musical_chunks": [], "survivors_total": 0,
                   "phrase_chunks_run": 0}
        pooled_notes = []
        pooled_segments = []
        for ci, (a, b) in enumerate(bounds):
            chunk = arm_words(words[a:b], arm, ci)
            segs = segments_of(chunk, ci)
            ss = nt.UnitStream(segs, mapping)
            pooled_notes.append(ss.notes)
            pooled_segments.extend(segs)
            rec = {"chunk": ci + 1, "words": b - a}
            for court, ref in (("path", refs_path[arm]),
                               ("naive", ref_naive)):
                dist = nt.distribution(ss.notes, ref, "ENGLISH", p_max)
                key_v, key_d = nt.test_key(ss.seg_streams, ss.notes,
                                           dist, ref)
                rec[court] = {"distribution": dist, "key_verdict": key_v,
                              "key": key_d}
                if dist["test3"].startswith("NOT"):
                    arm_rec[f"notfreq_{court}"] += 1
                if key_v == "KEY HOLDS":
                    arm_rec[f"key_{court}"] += 1
            run_phrase = (arm in PHRASE_FULL_ARMS or
                          ci in PHRASE_SAMPLE_CHUNKS)
            if run_phrase:
                phr_v, phr_d = nt.test_phrases(ss)
                rec["phrases_verdict"] = phr_v
                rec["phrases"] = phr_d
                arm_rec["phrase_chunks_run"] += 1
                arm_rec["survivors_total"] += len(phr_d["survivors"])
                if phr_v == "MUSICAL PHRASE":
                    arm_rec["musical_chunks"].append(ci + 1)
                for court in ("path", "naive"):
                    built = (rec[court]["distribution"]["test3"]
                             .startswith("NOT")
                             and rec[court]["key_verdict"] == "KEY HOLDS"
                             and phr_v == "MUSICAL PHRASE")
                    rec[f"built_{court}"] = built
                    if built:
                        arm_rec[f"built_{court}"].append(ci + 1)
            arm_rec["chunks"].append(rec)
        pooled = nt.UnitStream(pooled_segments, mapping)
        pooled_streams[arm] = "".join(pooled_notes)
        assert pooled.notes == pooled_streams[arm]
        arm_rec["pooled"] = {}
        for court, ref in (("path", refs_path[arm]),
                           ("naive", ref_naive)):
            dist = nt.distribution(pooled.notes, ref, "ENGLISH", p_max)
            key_v, key_d = nt.test_key(pooled.seg_streams, pooled.notes,
                                       dist, ref)
            arm_rec["pooled"][court] = {"distribution": dist,
                                        "key_verdict": key_v, "key": key_d}
        results["arms"][arm] = arm_rec
        emit(f"[{arm}] notes {len(pooled_streams[arm])} · "
             f"NOT-FREQ path {arm_rec['notfreq_path']}/48 naive "
             f"{arm_rec['notfreq_naive']}/48 · KEY path "
             f"{arm_rec['key_path']}/48 naive {arm_rec['key_naive']}/48 · "
             f"phrase chunks {arm_rec['phrase_chunks_run']} musical "
             f"{len(arm_rec['musical_chunks'])} survivors "
             f"{arm_rec['survivors_total']} · BUILT path "
             f"{len(arm_rec['built_path'])} {arm_rec['built_path']} naive "
             f"{len(arm_rec['built_naive'])} {arm_rec['built_naive']}")
        emit(f"[{arm}] pooled path TVD "
             f"{arm_rec['pooled']['path']['distribution']['tvd']} "
             f"{arm_rec['pooled']['path']['distribution']['test3']} "
             f"{arm_rec['pooled']['path']['key_verdict']} · pooled naive "
             f"TVD {arm_rec['pooled']['naive']['distribution']['tvd']} "
             f"{arm_rec['pooled']['naive']['distribution']['test3']} "
             f"{arm_rec['pooled']['naive']['key_verdict']}")
    return results, pooled_streams

# ---------------------------------------------------------------------
# MECHANISM: the Pontifex seat. English ordinal weights A=1..Z=26,
# original vs transformed. DOCTRINE: CONSTRUCTED tier, arithmetic
# shown, no doctrine claimed. The delta formula is the finding:
# ordinal sum is permutation-invariant, so moving the onset is
# weight-neutral and Pig Latin can only ADD suffix weight —
# consonant-initial +26 (A1+Y25); vowel-initial +49 (way:
# W23+A1+Y25), +51 (yay: Y25+A1+Y25), +34 (hay: H8+A1+Y25).
# ---------------------------------------------------------------------
def ordinal(word):
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())


PONTIFEX_TERMS = [
    "SOVEREIGN", "SOVEREIGNTY", "INDIVIDUAL", "LIVING", "MAN",
    "LIVING MAN", "FLAGPOLE", "CLAIM", "RESERVATION", "RIGHTS",
    "WITHOUT PREJUDICE", "ALL RIGHTS RESERVED", "PERSON", "CITIZEN",
    "LAW",
    # UCC seat (modern; the 1910 corpus predates the UCC — counted
    # in the census, expected zero): apt commercial terms.
    "UNIFORM COMMERCIAL CODE", "SECURED TRANSACTION",
    "NEGOTIABLE INSTRUMENT", "HOLDER IN DUE COURSE", "GOOD FAITH",
]


def run_pontifex():
    rows = []
    for term in PONTIFEX_TERMS:
        parts = term.split()
        row = {"term": term, "ordinal": ordinal(term), "variants": {}}
        for suffix in ("way", "yay", "hay"):
            transformed = " ".join(pig_latin(p.lower(), suffix).upper()
                                   for p in parts)
            row["variants"][suffix] = {
                "transformed": transformed,
                "ordinal": ordinal(transformed),
                "delta": ordinal(transformed) - ordinal(term)}
        rows.append(row)
    return rows


# ---------------------------------------------------------------------
# MECHANISM: the TVRRIS seat — measured preservation/destruction
# of audit-used structures. Headwords are a candidate parse
# (line-initial ALL-CAPS phrase + period, body of the dictionary
# only), labelled candidate: the scan decides, per TRVVTH method.
# ---------------------------------------------------------------------
HEADWORD_RE = re.compile(
    r"(?m)^([A-Z][A-Z'’\-]{1,}(?: +[A-Z][A-Z'’\-]+){0,5})\.\s")


def spearman(xs, ys):
    def ranks(vals):
        order = sorted(range(len(vals)), key=lambda i: vals[i])
        out = [0.0] * len(vals)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and vals[order[j + 1]] == vals[order[i]]:
                j += 1
            avg = (i + j) / 2.0 + 1
            for k in range(i, j + 1):
                out[order[k]] = avg
            i = j + 1
        return out
    rx, ry = ranks(xs), ranks(ys)
    n = len(xs)
    mx, my = sum(rx) / n, sum(ry) / n
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx) *
                    sum((b - my) ** 2 for b in ry))
    return num / den if den else 0.0


def run_tvrris(text, words, emit):
    body_start = text.find("AB  AOTIS")
    body = text[body_start:] if body_start >= 0 else text
    headwords = [re.sub(r" +", " ", h).strip()
                 for h in HEADWORD_RE.findall(body)]
    transformed_text = transform_text(text)
    out = {"body_start_offset": body_start,
           "headword_candidates": len(headwords)}

    # (a) headword initial-letter distribution + dictionary order
    def initial_dist(forms):
        c = collections.Counter(f[0] for f in forms)
        n = len(forms)
        return {chr(k): round(100.0 * c.get(chr(k), 0) / n, 2)
                for k in range(65, 91)}
    transformed_hw = [" ".join(pig_latin(p.lower()).upper()
                               for p in h.split()) for h in headwords]
    changed_initial = sum(1 for h, t in zip(headwords, transformed_hw)
                          if h[0] != t[0])
    out["headword_initial_before_pct"] = initial_dist(headwords)
    out["headword_initial_after_pct"] = initial_dist(transformed_hw)
    out["headword_initial_changed"] = changed_initial
    out["headword_initial_changed_pct"] = round(
        100.0 * changed_initial / len(headwords), 2)
    out["headword_unchanged_identity"] = sum(
        1 for h, t in zip(headwords, transformed_hw) if h == t)
    tvd_initial = 0.5 * sum(
        abs(out["headword_initial_before_pct"][chr(k)] -
            out["headword_initial_after_pct"][chr(k)])
        for k in range(65, 91)) / 100.0
    out["headword_initial_tvd"] = round(tvd_initial, 4)
    for label, forms in (("before", headwords), ("after", transformed_hw)):
        pairs = [(forms[i], forms[i + 1]) for i in range(len(forms) - 1)]
        ordered = sum(1 for a, b in pairs if a <= b)
        out[f"adjacent_pairs_ordered_{label}_pct"] = round(
            100.0 * ordered / len(pairs), 2)
    rng = random.Random(777)
    sample_idx = sorted(rng.sample(range(len(headwords)),
                                   min(2000, len(headwords))))
    orig_rank_source = [headwords[i] for i in sample_idx]
    trans_rank_source = [transformed_hw[i] for i in sample_idx]
    # Spearman between alphabetical rank before and after.
    def alpha_ranks(forms):
        order = sorted(range(len(forms)), key=lambda i: forms[i])
        ranks = [0] * len(forms)
        for rank, i in enumerate(order):
            ranks[i] = rank
        return ranks
    out["headword_alpha_spearman_sample2000"] = round(spearman(
        alpha_ranks(orig_rank_source), alpha_ranks(trans_rank_source)), 4)
    out["headword_initial_AG_before_pct"] = round(sum(
        out["headword_initial_before_pct"][c] for c in "ABCDEFG"), 2)
    out["headword_initial_AG_after_pct"] = round(sum(
        out["headword_initial_after_pct"][c] for c in "ABCDEFG"), 2)
    emit(f"[tvrris] headword candidates {len(headwords)} · initial "
         f"changed {changed_initial} "
         f"({out['headword_initial_changed_pct']}%) · initial TVD "
         f"{out['headword_initial_tvd']} · adjacent ordered before "
         f"{out['adjacent_pairs_ordered_before_pct']}% after "
         f"{out['adjacent_pairs_ordered_after_pct']}% · spearman "
         f"{out['headword_alpha_spearman_sample2000']}")

    # (b) defined-term integrity: exact string recovery
    sample_terms = [headwords[i] for i in
                    sorted(random.Random(777).sample(
                        range(len(headwords)), 1000))]
    # Substring recovery is a prefix artifact (vowel-initial terms
    # survive as prefixes of their own transform: ABANDON inside
    # ABANDONWAY); the boundary-exact count is the integrity seat.
    recovered = sum(1 for t in sample_terms if t in transformed_text)
    # Boundary-exact = the term's token sequence stands consecutive
    # in the transformed token stream (case preserved; OCR double
    # spacing makes raw-string boundary search the wrong court).
    trans_seq = WORD_RE.findall(transformed_text)
    max_n = max(len(t.split()) for t in sample_terms)
    ngrams = set()
    for n in range(1, max_n + 1):
        for i in range(len(trans_seq) - n + 1):
            ngrams.add(tuple(trans_seq[i:i + n]))
    boundary = sum(1 for t in sample_terms
                   if tuple(t.split()) in ngrams)
    out["defined_term_sample"] = 1000
    out["defined_term_substring_recovered"] = recovered
    out["defined_term_exact_recovered"] = boundary
    out["defined_term_exact_recovered_pct"] = round(boundary / 10.0, 2)
    trans_tokens = set(stream_words(transformed_text))
    term_token_recovered = 0
    for t in sample_terms:
        if all(p.lower() in trans_tokens for p in t.split()):
            term_token_recovered += 1
    out["defined_term_all_tokens_present"] = term_token_recovered
    emit(f"[tvrris] defined terms boundary-exact {boundary}/1000 · "
         f"substring (prefix artifact) {recovered}/1000 · "
         f"all-tokens-present {term_token_recovered}/1000")

    # (c) citation forms
    cite_patterns = {
        "section_sign_number": r"§\s*\d+",
        "case_cite_volume_reporter_page": r"\b\d+\s+[A-Z][A-Za-z]*\.,?\s*\d+",
        "versus_v": r"\bv\.\s",
        "lat_marker": r"\bLat\.",
        "quod_vide": r"\bq\.\s*v\.",
        "digest": r"\bDig\.",
        "institutes": r"\bInst\.",
        "ucc": r"\bUCC\b",
    }
    out["citations"] = {}
    for name, pat in cite_patterns.items():
        before = re.findall(pat, text)
        after = re.findall(pat, transformed_text)
        sample = before[::max(1, len(before) // 500)][:500] if before else []
        exact = sum(1 for s in sample if s in transformed_text)
        out["citations"][name] = {
            "before_count": len(before), "after_pattern_count": len(after),
            "sample_exact_preserved": exact, "sample_n": len(sample)}
        emit(f"[tvrris] citation {name}: before {len(before)} · pattern "
             f"after {len(after)} · exact preserved {exact}/{len(sample)}")
    out["section_sign_total_before"] = text.count("§")
    out["section_sign_total_after"] = transformed_text.count("§")
    digit_tokens_before = re.findall(r"\S*\d\S*", text)
    out["digit_token_count"] = len(digit_tokens_before)

    # (d) reversibility / collision rate on corpus vocabulary
    vocab = collections.Counter(words)
    by_transformed = collections.defaultdict(set)
    for w in vocab:
        by_transformed[pig_latin(w)].add(w)
    ambiguous_forms = {t: s for t, s in by_transformed.items() if len(s) > 1}
    ambiguous_types = sum(len(s) for s in ambiguous_forms.values())
    ambiguous_tokens = sum(vocab[w] for s in ambiguous_forms.values()
                           for w in s)
    out["vocab_types"] = len(vocab)
    out["transformed_types"] = len(by_transformed)
    out["ambiguous_transformed_forms"] = len(ambiguous_forms)
    out["ambiguous_source_types"] = ambiguous_types
    out["ambiguous_source_types_pct"] = round(
        100.0 * ambiguous_types / len(vocab), 2)
    out["uniquely_decodable_types_pct"] = round(
        100.0 * (len(vocab) - ambiguous_types) / len(vocab), 2)
    out["ambiguous_tokens"] = ambiguous_tokens
    out["ambiguous_tokens_pct"] = round(
        100.0 * ambiguous_tokens / sum(vocab.values()), 2)
    out["uniquely_decodable_tokens_pct"] = round(
        100.0 * (1 - ambiguous_tokens / sum(vocab.values())), 2)
    examples = sorted(ambiguous_forms.items(),
                      key=lambda kv: -sum(vocab[w] for w in kv[1]))[:15]
    out["collision_examples"] = [
        {"transformed": t, "sources": sorted(s),
         "tokens": sum(vocab[w] for w in s)} for t, s in examples]
    emit(f"[tvrris] vocab {len(vocab)} types -> {len(by_transformed)} "
         f"transformed · ambiguous forms {len(ambiguous_forms)} · "
         f"source types ambiguous {ambiguous_types} "
         f"({out['ambiguous_source_types_pct']}%) · tokens ambiguous "
         f"{out['ambiguous_tokens_pct']}%")
    # (e) acrostic seat: initial-letter ABC structure of headwords
    out["acrostic_note"] = (
        "Headword initials are the dictionary's ABC key structure; "
        "before/after distributions, A-G share, adjacent order, and "
        "Spearman above are its measurement.")
    return out, transformed_text


def corpus_census(text, words):
    vocab = collections.Counter(words)
    return {
        "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
        "bytes": len(text.encode("utf-8")), "chars": len(text),
        "lines": text.count("\n"), "form_feeds": text.count("\f"),
        "word_tokens": len(words),
        "letters": sum(len(w) for w in words),
        "vocab_types": len(vocab),
        "hapax_types": sum(1 for n in vocab.values() if n == 1),
        "vowel_initial_words": sum(1 for w in words if w[0] in VOWELS),
        "vowel_initial_pct": round(100.0 * sum(
            1 for w in words if w[0] in VOWELS) / len(words), 2),
        "mean_word_length": round(
            sum(len(w) for w in words) / len(words), 3),
        "single_letter_tokens": sum(1 for w in words if len(w) == 1),
        "double_space_runs": text.count("  "),
        "hyphen_newline_breaks": len(re.findall(r"-\s*\n", text)),
        "digit_chars": sum(c.isdigit() for c in text),
        "section_signs": text.count("§"),
        "non_ascii_chars": sum(1 for c in text if ord(c) > 127),
        "digitized_by_lines": len(re.findall(r"Digitized\s+by", text)),
        "ucc_occurrences": len(re.findall(r"\bUCC\b", text)),
        "latin_closed_list_tokens": sum(
            1 for w in words if w in LATIN_CLOSED_LIST),
    }


def selftests():
    cases = {"school": "oolschay", "queen": "eenquay",
             "squeal": "ealsquay", "yes": "esyay", "my": "ymay",
             "rhythm": "ythmrhay", "bylaw": "ylawbay", "v": "vay",
             "nth": "nthay", "eat": "eatway", "law": "awlay",
             "string": "ingstray", "chair": "airchay",
             "sovereign": "overeignsay"}
    for w, expected in cases.items():
        assert pig_latin(w) == expected, (w, pig_latin(w), expected)
    assert pig_latin("eat", "yay") == "eatyay"
    assert pig_latin("eat", "hay") == "eathay"
    assert transform_token("SOVEREIGN") == "OVEREIGNSAY"
    assert transform_token("Sovereign") == "Overeignsay"
    assert transform_text("law, § 1301; 8 Ohio, 408.") == \
        "awlay, § 1301; 8 Ohioway, 408."
    assert transform_text("great-great") == "eatgray-eatgray"
    # Delta formula: onset move weight-neutral, suffix adds weight.
    assert ordinal("overeignsay") - ordinal("sovereign") == 26
    assert ordinal("eatway") - ordinal("eat") == 49
    assert ordinal("eatyay") - ordinal("eat") == 51
    assert ordinal("eathay") - ordinal("eat") == 34
    print("SELFTESTS PASS: rules R1-R9 examples, delta formula 26/49/51/34")


def main():
    selftests()
    raw = CORPUS.read_bytes()
    text = raw.decode("utf-8", errors="replace")
    words = stream_words(text)
    lines = []

    def emit(s=""):
        lines.append(s)
        print(s, flush=True)

    census = corpus_census(text, words)
    emit(f"CORPUS {CORPUS} sha256 {census['sha256'][:16]}… "
         f"{census['word_tokens']} words {census['letters']} letters "
         f"vocab {census['vocab_types']} vowel-initial "
         f"{census['vowel_initial_pct']}% form-feeds "
         f"{census['form_feeds']}")
    abc, pooled_streams = run_abc(words, emit)
    pontifex = run_pontifex()
    for row in pontifex:
        v = row["variants"]["way"]
        emit(f"[pontifex] {row['term']} {row['ordinal']} -> "
             f"{v['transformed']} {v['ordinal']} (delta {v['delta']})")
    tvrris, _ = run_tvrris(text, words, emit)

    stream_dir = HERE / "streams"
    stream_dir.mkdir(exist_ok=True)
    for arm in PHRASE_FULL_ARMS:
        with gzip.open(stream_dir / f"{arm}_pooled_notes.txt.gz",
                       "wt", encoding="utf-8") as fh:
            fh.write(pooled_streams[arm])
    results = {"census": census, "abc": abc, "pontifex": pontifex,
               "tvrris": tvrris}
    out_dir = HERE / "results"
    out_dir.mkdir(exist_ok=True)
    (out_dir / "pig_latin_results.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=1, default=str),
        encoding="utf-8")
    (out_dir / "pig_latin_output.txt").write_text(
        "\n".join(lines) + "\n", encoding="utf-8")
    emit("WROTE results/pig_latin_results.json + pig_latin_output.txt "
         "+ streams/*.gz")


if __name__ == "__main__":
    # maximal_repeats recurses by repeat length (precedent bound).
    sys.setrecursionlimit(300000)
    threading.stack_size(1024 * 1024 * 1024)
    t = threading.Thread(target=main)
    t.start()
    t.join()
