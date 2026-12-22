#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
PHRASE_SEGMENTER.PY -- bilingual segmentation + phrase diagnostics
==================================================================
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXI day of December, Dies Lunae, Sol in Capricorn,
Anno V:xii e.n. (2026 e.v.)
Classification: Enterprise - Educational - Research & Development
Method of Science, Aim of Religion
Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

MECHANISM: three instruments, frozen in DESIGN-FREEZE.md IV.
(1) Hale 1883 Canienega line classifier: Mohawk / English /
apparatus by declared evidence -- English stopword density
against Mohawk orthographic marks (gh, kw, onh, enh, ny) and the
English-letter inventory (l u c f m p b v, letters the Mohawk
spelling does not seat). (2) Hale transliteration, the declared
map gh->h, j->ts, d->t, g->k, replacements counted. (3) Phrase
diagnostics: phrase lengths in notes and 8-gram boundary
accounting (the frozen battery's grams cross phrase boundaries,
BATTERY-SPEC II; this prints how much of a top gram is
boundary-made).
DOCTRINE: segmentation is an instrument, not a verdict. Its
errors are not hidden: kept/dropped counts, samples, and the
foreign-letter accounting of whatever it keeps all print beside
any battery that eats its output. Diagnostics never gate the
conjunction (SPEC II.6). The Onondaga Book is excluded entire:
it is not Mohawk, and counting it would manufacture a unit.
Inputs: cihm_06388_djvu.txt (Hale 1883, PD); arm + units for
diagnostics. Processes: classify, transliterate, measure.
Outputs: Mohawk text + audit dict; per-unit phrase diagnostics.
Tolerances: deterministic rules, no learned weights, no tuning
against battery outcomes.
93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

import collections
import pathlib
import re

# MECHANISM: English evidence. Stopwords are the facing-page
# translation's fingerprint; Mohawk lines seat none of them.
# DOCTRINE: evidence declared in the open, weights printed here,
# so any reader can re-run the classification by hand.
_ENGLISH_STOPWORDS = {
    "the", "of", "and", "to", "in", "is", "you", "that", "it",
    "he", "was", "for", "on", "are", "with", "as", "i", "his",
    "they", "be", "at", "one", "have", "this", "from", "or",
    "had", "by", "word", "but", "what", "some", "we", "can",
    "out", "other", "were", "all", "there", "when", "up", "use",
    "your", "how", "said", "an", "each", "she", "which", "their",
    "will", "how", "if", "my", "our", "me", "him", "her", "them",
    "us", "now", "great", "thanks", "have", "been", "not", "no",
    "so", "do", "did", "shall", "may", "must", "let", "upon",
    "into", "over", "under", "before", "after", "who", "whom",
    "whose", "than", "then", "thus", "also", "very", "much",
}
# MECHANISM: Mohawk evidence -- digraphs and clusters the 1883
# Canienega spelling seats and English prose does not.
_MOHAWK_MARKS = ("gh", "kw", "onh", "enh", "ny", "tsini",
                 "yond", "ronw", "konw", "sewery", "onkwe")
# Letters English seats and this Mohawk spelling does not.
_ENGLISH_LETTERS = set("lucfmpbvqxz")
_PAGE_NUM = re.compile(r"^\s*[\dS]{1,4}\s*$")
_RUNNING_HEAD = re.compile(
    r"(?i)book of rites|ancient rites|condoling council|"
    r"preliminary ceremony|introduction|the onondaga|"
    r"notes on|^\s*chapter\b")
_WORD = re.compile(r"[A-Za-z']+")


def classify_line(line):
    """One OCR line -> 'mohawk' | 'english' | 'apparatus'.

    MECHANISM: apparatus first (blank, page number, running
    head, all-caps heading); then English if stopword evidence
    is present (>=2 stopwords, or >=15% of words); then Mohawk
    if a Mohawk mark sounds or the English-letter ratio is low
    (<8% of letters) with no stopwords; else English.
    DOCTRINE: the burden sits on keeping a line as Mohawk --
    an English line kept would sound English letter economy in
    Mohawk dress, the Bertonio lesson (SPEC IV.1).
    """
    s = line.strip()
    if not s or _PAGE_NUM.match(s) or _RUNNING_HEAD.search(s):
        return "apparatus"
    words = [w.lower().strip("'") for w in _WORD.findall(s)]
    if not words:
        return "apparatus"
    letters = [c for c in s.lower() if c.isalpha()]
    if len(letters) >= 8 and s == s.upper():
        return "apparatus"          # printed heading, either tongue
    stops = sum(1 for w in words if w in _ENGLISH_STOPWORDS)
    if stops >= 2 or (words and stops / len(words) >= 0.15):
        return "english"
    low = s.lower()
    marks = sum(low.count(m) for m in _MOHAWK_MARKS)
    eng_ratio = (sum(1 for c in letters if c in _ENGLISH_LETTERS)
                 / max(1, len(letters)))
    if stops == 0 and (marks >= 1 or eng_ratio < 0.08):
        return "mohawk"
    return "english"


def hale_canienega(path):
    """Extract the Canienega (Mohawk) Book's Mohawk lines.

    MECHANISM: span from the OKAYONDONGHSERA title line to the
    Onondaga Book boundary line '(ONONDAGA DIALECT.)'; classify
    every line; keep Mohawk lines in source order.
    DOCTRINE: span seats are content-asserted -- if the landed
    file changes, this fails loud instead of segmenting air.
    Returns (text, audit) with counts and samples printed by
    the caller, never buried.
    """
    lines = pathlib.Path(path).read_text(
        encoding="utf-8", errors="replace").splitlines()
    start = next(i for i, l in enumerate(lines)
                 if "OKAYONDONGHSERA" in l)
    end = next(i for i, l in enumerate(lines)
               if i > start and "(ONONDAGA DIALECT.)" in l)
    kept, audit = [], collections.Counter()
    samples = {"mohawk": [], "english": []}
    for line in lines[start:end]:
        kind = classify_line(line)
        audit[kind] += 1
        if kind == "mohawk":
            kept.append(line.strip())
        if kind in samples and len(samples[kind]) < 4 \
                and len(line.strip()) > 30:
            samples[kind].append(line.strip())
    return "\n".join(kept), {
        "span_lines": [start, end],
        "line_counts": dict(audit),
        "kept_lines": len(kept),
        "samples": samples,
    }


# MECHANISM: the frozen transliteration map (DESIGN-FREEZE III).
# Order matters: gh before g, so the digraph is consumed whole.
_TRANSLITERATION = (("gh", "h"), ("j", "ts"), ("d", "t"),
                    ("g", "k"))


def transliterate_hale(text):
    """Hale spelling -> seated-arm chairs; counts printed.

    DOCTRINE: DERIVED tier. Each rule carries its reasoning in
    DESIGN-FREEZE III; no length or tone is invented, and every
    other foreign glyph stays foreign for the arm to count.
    """
    out = text.lower()
    counts = {}
    for old, new in _TRANSLITERATION:
        counts[f"{old}->{new}"] = out.count(old)
        out = out.replace(old, new)
    return out, counts


def phrase_diagnostics(arm, units):
    """Per-unit phrase lengths + top-8-gram boundary accounting.

    MECHANISM: tokenize through the arm (phrases as the core
    seats them: sentence/newline boundaries); stream = pitch
    classes; a gram occurrence crosses if a phrase boundary
    index falls strictly inside its 8-note span.
    DOCTRINE: beside the courts, never gating (SPEC II.6). A
    phrase leg built mostly of boundary-crossing grams is a
    different finding from one built inside phrases, and the
    reader is owed the split.
    """
    rows = []
    for label, text in units:
        tok = arm.tokenize(text)
        phrase_chairs = [[c for w in p for c in w]
                         for p in tok["phrases"]]
        lengths = [len(p) for p in phrase_chairs if p]
        stream = "".join(arm.pitch_class(c)
                         for p in phrase_chairs for c in p)
        bounds, acc = set(), 0
        for n in lengths[:-1]:
            acc += n
            bounds.add(acc)
        grams = collections.Counter(
            stream[i:i + 8] for i in range(len(stream) - 7))
        top, top_n = (grams.most_common(1)[0]
                      if grams else ("", 0))
        positions = [i for i in range(len(stream) - 7)
                     if stream[i:i + 8] == top]
        crossing = sum(
            1 for i in positions
            if any(i < b < i + 8 for b in bounds))
        rows.append({
            "unit": label, "notes": len(stream),
            "phrases": len(lengths),
            "phrase_notes_mean": (round(sum(lengths)
                                        / len(lengths), 1)
                                  if lengths else 0),
            "phrase_notes_max": max(lengths) if lengths else 0,
            "phrases_ge8_notes": sum(1 for n in lengths
                                     if n >= 8),
            "top8": top, "top8_n": top_n,
            "top8_crossing_boundary": crossing,
            "top8_within_phrase": top_n - crossing,
        })
    return rows


if __name__ == "__main__":
    # MECHANISM: smoke seat on the landed Hale file.
    # DOCTRINE: the segmenter shows its audit before any battery
    # is allowed to eat its output.
    import json
    here = pathlib.Path(__file__).resolve()
    hale = (here.parents[2] / "ojibwe-mohawk-corpus" / "mohawk"
            / "raw" / "cihm_06388_djvu.txt")
    text, audit = hale_canienega(hale)
    _, counts = transliterate_hale(text)
    print(json.dumps({"audit": audit,
                      "transliteration_counts": counts,
                      "kept_chars": len(text)}, indent=2))
# 93 -- Live, Love, and let Love, Live.
