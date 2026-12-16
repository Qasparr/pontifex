#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Method of Science, Aim of Religion."

NATIVE-ARM ENGINE -- shared ABC machinery for the Arabic-Scriptures seats
=========================================================================

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XVI day of December, Dies Mercurii, Sol in Sagittarius,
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

Scientific Illuminism: this engine carries NO phonology. Each tongue
module (arabic_arm, coptic_arm, italian_arm, latin_arm) seats its own
chairs from its own place/manner/register/duration structure, with
reasoning inline per assignment (the 777 law). The engine only does
what is tongue-blind: longest-match chair tokenization, ABC 2.1
encode (barline per word, M:none -- the tongue's phrasing, not an
imposed meter), exact-inverse decode, and measured stats. ORDER
mod-7 and VALUE (abjad/Agrippa) arms are NOT phonology-native and are
not rebuilt here; they stand in the audit of record, marked.

Inputs:     UTF-8 text in the tongue's own script/orthography.
Processes:  NFC, declared case-fold where the tongue module declares
            it, longest-match chairs, foreign glyphs counted and
            reported (marked, never vanished, never sounded).
Outputs:    valid ABC 2.1, decoded chair sequence, stats dict.
Tolerances: roundtrip EXACT on chair sequences (100.0%) or the arm
            parts; an unseated ABC note on decode is a hard error,
            named. Instrument BUILT != composition BUILT: the battery
            (battery.py) courts composition separately, frozen.

93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

import collections
import re
import unicodedata

# MECHANISM: phrase ends and word separators, tongue-blind punctuation.
# DOCTRINE: punctuation phrases the line; it never sounds as a chair,
# and digits/foreign letters are counted, not silently dropped.
PHRASE_END = set(".;:?!؟؛\n")
SEPARATORS = set(" \t\r\"()[]{}<>«»“”‘’—–-/\\|_=+*&%$#@~^°…,،:;")
NOTE_RE = re.compile(r"(\^|_|=)?([A-Ga-g])([',]*)(\d*)(/\d*)?")


def tokenize_generic(text, chair_ids, *, case_fold=False,
                     normalizations=None, nfc=True):
    """Longest-match chair tokenization.

    chair_ids: iterable of chair strings as they appear in text
    (digraphs, geminates, base+shadda clusters are single chairs).
    normalizations: dict variant->canonical, counted, never silent.
    Returns {phrases, foreign Counter, normalizations int}.
    """
    if nfc:  # Arabic opts out: NFC reorders fatha before shadda,
        # splitting the geminate chair (canonical combining classes)
        text = unicodedata.normalize("NFC", text)
    if case_fold:
        text = text.lower()
    norm_count = 0
    for variant, plain in (normalizations or {}).items():
        n = text.count(variant)
        if n:
            norm_count += n
            text = text.replace(variant, plain)
    order = sorted(set(chair_ids), key=len, reverse=True)
    by_first = collections.defaultdict(list)
    for c in order:
        by_first[c[0]].append(c)
    phrases, phrase, word = [], [], []
    foreign = collections.Counter()

    def end_word():
        nonlocal word
        if word:
            phrase.append(word)
            word = []

    def end_phrase():
        nonlocal phrase
        end_word()
        if phrase:
            phrases.append(phrase)
            phrase = []

    i = 0
    while i < len(text):
        ch = text[i]
        if ch in PHRASE_END:
            end_phrase(); i += 1; continue
        if ch in SEPARATORS:
            end_word(); i += 1; continue
        matched = None
        for chair in by_first.get(ch, ()):
            if text.startswith(chair, i):
                matched = chair
                break
        if matched is not None:
            word.append(matched); i += len(matched)
        else:
            foreign[ch] += 1
            end_word(); i += 1
    end_phrase()
    return {"phrases": phrases, "foreign": foreign,
            "normalizations": norm_count}


def chairs_of(phrases):
    return [c for phrase in phrases for word in phrase for c in word]


def encode(arm, text, title):
    """arm: module with tokenize(text) and CHAIR_TO_NOTE."""
    tok = arm.tokenize(text)
    lines = ["X:1", f"T:{title}",
             "C:Johnathan 'Qasparr' Monroe -ARR (native arm, XVI Dec 2026)",
             "M:none", "L:1/8", "K:C"]
    if tok["foreign"]:
        report = ", ".join(f"{c!r}x{n}" for c, n in
                           sorted(tok["foreign"].items()))
        lines.append(f"% foreign counted, not sounded: {report}")
    if tok["normalizations"]:
        lines.append(f"% declared normalizations: {tok['normalizations']}")
    for phrase in tok["phrases"]:
        bars = [" ".join(arm.CHAIR_TO_NOTE[c] for c in word)
                for word in phrase]
        lines.append(" | ".join(bars) + " |")
    if lines[-1].startswith("%") or lines[-1].startswith("K:"):
        lines.append("z |")
    else:
        lines[-1] = lines[-1][:-1] + "|]"
    return "\n".join(lines) + "\n", tok


def decode(arm, abc_text):
    """Exact inverse of encode; unseated note = hard error, named."""
    note_to_chair = {v: k for k, v in arm.CHAIR_TO_NOTE.items()}
    phrases, phrase, word = [], [], []

    def end_word():
        nonlocal word
        if word:
            phrase.append(word); word = []

    def end_phrase():
        nonlocal phrase
        end_word()
        if phrase:
            phrases.append(phrase); phrase = []

    for raw in abc_text.splitlines():
        line = raw.strip()
        if not line or line.startswith("%"):
            continue
        if re.match(r"^[A-Za-z]:", line):
            continue
        i = 0
        while i < len(line):
            ch = line[i]
            if ch == "%":
                break
            if ch == "|":
                if i + 1 < len(line) and line[i + 1] == "]":
                    end_phrase(); i += 2
                else:
                    end_word(); i += 1
                continue
            if ch in " \t":
                i += 1; continue
            if ch == "z":
                i += re.match(r"z\d*(/\d*)?", line[i:]).end(); continue
            m = NOTE_RE.match(line, i)
            if not m or m.end() == i:
                raise ValueError(f"undecodable ABC glyph {ch!r} in {line!r}")
            token = m.group(0)
            chair = note_to_chair.get(token)
            if chair is None:
                raise ValueError(
                    f"ABC note {token!r} is not a seated chair ({line!r})")
            word.append(chair); i = m.end()
        end_phrase()
    end_phrase()
    return phrases


def pitch_class(arm, chair):
    note = arm.CHAIR_TO_NOTE[chair]
    return [c for c in note if c.isalpha()][0].upper()


def pitch_stream(arm, text):
    """Pitch-class stream A-G for the frozen battery courts."""
    tok = arm.tokenize(text)
    chairs = chairs_of(tok["phrases"])
    return "".join(pitch_class(arm, c) for c in chairs), tok, chairs


def stats(arm, text, title):
    abc, tok = encode(arm, text, title)
    original = chairs_of(tok["phrases"])
    decoded = chairs_of(decode(arm, abc))
    exact = sum(1 for a, b in zip(original, decoded) if a == b)
    total = max(len(original), len(decoded))
    return {
        "title": title, "notes": len(original),
        "words": sum(len(p) for p in tok["phrases"]),
        "phrases": len(tok["phrases"]),
        "chairs_present": sorted(set(original)),
        "chair_distribution": dict(sorted(
            collections.Counter(original).items())),
        "pitch_class_distribution": dict(sorted(collections.Counter(
            pitch_class(arm, c) for c in original).items())),
        "foreign_counted": dict(sorted(tok["foreign"].items())),
        "foreign_total": sum(tok["foreign"].values()),
        "normalizations": tok["normalizations"],
        "roundtrip_sequence_identical": original == decoded,
        "roundtrip_exact_percent": (
            100.0 * exact / total if total and len(original) == len(decoded)
            else (100.0 if total == 0 else 0.0)),
    }
