#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Method of Science, Aim of Religion."
    -- the house motto, seated above every instrument this desk builds

NATIVE ARM CORE -- the shared grammar of the North America native arms
=====================================================================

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

WHY THIS CORE EXISTS (the full inquiry, answered at this coordinate)
-------------------------------------------------------------------
Who:   Johnathan 'Qasparr' Monroe, founder, ordering 2026-12-16:
       "Build them until its finished or you can't" -- every UNBUILT
       native arm of the North America leg, Aymara pattern.
What:  One shared ABC grammar, twelve per-tongue modules seated on
       it. ORDER mod7 dealt chairs by arithmetic; VALUE laid a Latin
       bank over tongues that never seated it. Neither is native.
       This grammar is dug from each tongue's own phonology.
Where: ~/workspace/pontifex/research/native-arms-north-america/,
       beside the leg of record at
       ../north-america-traditions-audit/ (8 sources, 12 tongues)
       and the pattern arm at ../aymara-native-arm/.
When:  XVI December 2026 e.v.
Why:   The Wells law -- a notation arm must be dug from the tongue's
       own phonology, not poured over it from another tongue's
       alphabet. Phonemic tone, length, and nasalization are never
       folded: each takes its own ABC axis and sounds in full.
How:   Place -> pitch class. Manner -> register. Frication and
       nasalization -> accidental inflection. Length -> duration.
       Tone/stress -> register or sharpening, per tongue, reasoning
       printed in each module. Every chair recoverable: lossless
       roundtrip on chair sequences, proven by the test file.

THE SHARED GRAMMAR (each axis with its reasoning)
-------------------------------------------------
PITCH CLASS = place of articulation / family, front of mouth to back:
  C labial   D alveolar   E palatal/postalveolar   F velar   G uvular
  A nasal family (register climbs with place)   B liquid/sonorant
  family. Reasoning: place is the consonant system's primary axis,
  so it takes the primary musical axis, in the mouth's own order --
  the Aymara pattern (p=C t=D ch=E k=F q=G) generalized.
REGISTER = manner / sonority height:
  plain or lenis = mid (C) -- the unmarked seat.
  aspirated or fortis = high (c) -- breath released upward.
  ejective / glottalized = low (C,) -- glottal drive from below.
  Reasoning: manner is the second axis of every laryngeal series in
  this leg (Diné, Lakota, K'iche', Tlingit, Haida all seat it).
ACCIDENTAL = secondary articulation / noise:
  ^ sharpened: frication noise sharpens the tone (s, sh, x, h...);
    in vowel seats, high tone / stress sharpens likewise where the
    module prints that reasoning.
  _ flattened: nasalization (nasal coupling flattens the resonance),
    labialization (lips lean toward u), glides leaning to vowels.
  = natural-marked: affricate release or voicing, where a tongue
    needs a third inflection beside plain and fricative; reasoning
    printed at each seat, never assumed.
DURATION = phonemic length: long vowel/consonant chair = 2 units,
  the same anchor held twice as long -- which is what length IS.
VOWELS = sub-anchor drone (,, and below): the mothers sound beneath
  every consonant, quality as pitch-class traversal, tone as
  register/sharpening, nasalization flattened, length as duration.
  Reasoning: the exact inversion of the Latin filter, which kept
  a/e and drowned every leg corpus in them (A up to 75.1%).

Per-tongue modules seat their own inventories from the audit of
record and print every departure from this grammar with reasoning.
Foreign glyphs are counted and reported, never silently dropped,
never sounded as native chairs. Instrument BUILT is not composition
BUILT: the frozen battery (battery_native.py) courts the tune
separate, and its verdict prints honest either way.

INPUTS / PROCESSES / OUTPUTS / TOLERANCES (the four-element spec)
-----------------------------------------------------------------
Inputs:     UTF-8 text in each tongue's seated orthography (NFC,
            case-folded to chairs where the module declares it;
            apostrophe variants read as the glottal/ejective mark
            and counted as normalizations).
Processes:  longest-match chair tokenization; chair -> ABC note;
            barline per word; phrase line per sentence/newline.
Outputs:    valid ABC 2.1 (X: T: C: M:none L:1/8 K:C), decoded
            chair text, stats (notes, distributions, foreign,
            roundtrip exact %).
Tolerances: roundtrip EXACT on chair sequences (100.0%); unknown
            ABC note on decode is a hard error, named. Foreign
            material reported, never tolerated silently.

93 -- Live, Love, and let Love, Live.
"""

from __future__ import annotations

import argparse
import collections
import json
import re
import sys
import unicodedata
from pathlib import Path

# MECHANISM: phrase boundaries and silent separators, Aymara pattern.
# DOCTRINE: barline per word, line per phrase -- the tongue's own
# phrasing (M:none), never an imposed meter.
_PHRASE_END = set(".;:?!\n")
_SEPARATORS = set(" \t\r\"()[]{}<>«»“”‘’—–-/\\|_=+*&%$#@~^°…,¡¿")
_APOSTROPHE_VARIANTS = {"’": "'", "‘": "'", "`": "'", "ʼ": "'",
                        "ꞌ": "'", "´": "'"}
_NOTE_RE = re.compile(r"(\^\^|__|[\^_=])?([A-Ga-g])([',]*)(\d*)(/\d*)?")


class NativeArm:
    """One tongue's phonology-native ABC arm.

    MECHANISM: chairs dict (chair -> ABC note token) is the law;
    tokenize longest-match; decode is the exact inverse table.
    DOCTRINE: uniqueness is asserted at construction -- two chairs
    sounding one token would fold a phonemic contrast, and the arm
    refuses to seat itself until the collision is resolved.
    """

    def __init__(self, name, title, chairs, normalize=None,
                 tokenize_hook=None):
        self.name = name
        self.title = title
        self.chairs = dict(chairs)
        notes = list(self.chairs.values())
        if len(set(notes)) != len(notes):
            dup = [n for n, c in collections.Counter(notes).items()
                   if c > 1]
            raise ValueError(f"{name}: note collision {dup}")
        self.note_to_chair = {v: k for k, v in self.chairs.items()}
        self._order = sorted(self.chairs, key=len, reverse=True)
        self._normalize = normalize
        self._hook = tokenize_hook

    # -- normalization -------------------------------------------------
    def normalize(self, text):
        """NFC + case-fold + apostrophe unification (declared fold).

        Returns (text, normalization_count). A module may override
        via its own normalize function (e.g. Cherokee case, Nahuatl
        colonial graphemes are handled in its tokenize hook).
        """
        if self._normalize is not None:
            return self._normalize(text)
        text = unicodedata.normalize("NFC", text).lower()
        count = 0
        for variant, plain in _APOSTROPHE_VARIANTS.items():
            n = text.count(variant)
            if n:
                count += n
                text = text.replace(variant, plain)
        return text, count

    # -- tokenization --------------------------------------------------
    def tokenize(self, text):
        """Text -> {phrases, foreign, normalizations}.

        phrases: list of phrases; phrase = list of words; word =
        list of chairs. foreign: Counter of glyphs that are not
        chairs -- counted, reported, never sounded, never dropped
        silently. MECHANISM: greedy longest match (ch' beats ch
        beats stray c). DOCTRINE: digraphs are one chair because
        the orthography seats them so.
        """
        if self._hook is not None:
            return self._hook(self, text)
        text, norm_count = self.normalize(text)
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
            if ch in _PHRASE_END:
                end_phrase()
                i += 1
                continue
            if ch in _SEPARATORS:
                end_word()
                i += 1
                continue
            matched = None
            for chair in self._order:
                if text.startswith(chair, i):
                    matched = chair
                    break
            if matched is not None:
                word.append(matched)
                i += len(matched)
            else:
                foreign[ch] += 1
                end_word()
                i += 1
        end_phrase()
        return {"phrases": phrases, "foreign": foreign,
                "normalizations": norm_count}

    # -- encode / decode ----------------------------------------------
    def chair_to_abc(self, chair):
        return self.chairs[chair]

    def pitch_class(self, chair):
        """Pitch-class letter A-G of a chair (battery stream seat)."""
        note = self.chairs[chair]
        return [c for c in note if c.isalpha()][0].upper()

    def encode(self, text, title=None):
        tok = self.tokenize(text)
        lines = ["X:1", f"T:{title or self.title}",
                 "C:Johnathan 'Qasparr' Monroe -ARR "
                 "(native arm, XVI Dec 2026)",
                 "M:none", "L:1/8", "K:C"]
        if tok["foreign"]:
            report = ", ".join(f"{c!r}x{n}" for c, n in
                               sorted(tok["foreign"].items()))
            lines.append(f"% foreign counted, not sounded: {report}")
        if tok["normalizations"]:
            lines.append("% apostrophe/case variants read as seated "
                         f"chairs: {tok['normalizations']}")
        for phrase in tok["phrases"]:
            bars = [" ".join(self.chair_to_abc(c) for c in word)
                    for word in phrase]
            lines.append(" | ".join(bars) + " |")
        if lines[-1].startswith("%") or lines[-1].startswith("K:"):
            lines.append("z |")
        else:
            lines[-1] = lines[-1][:-1] + "|]"
        return "\n".join(lines) + "\n", tok

    def decode(self, abc_text):
        """ABC body -> phrases/words/chairs. Exact inverse.

        Every note token must be a seated chair token or decode
        fails loudly naming it. No silent drops on the way back.
        """
        phrases, phrase, word = [], [], []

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
                        end_phrase()
                        i += 2
                    else:
                        end_word()
                        i += 1
                    continue
                if ch in " \t":
                    i += 1
                    continue
                if ch == "z":
                    i += re.match(r"z\d*(/\d*)?", line[i:]).end()
                    continue
                m = _NOTE_RE.match(line, i)
                if not m or m.end() == i:
                    raise ValueError(
                        f"undecodable ABC glyph {ch!r} in {line!r}")
                token = m.group(0)
                bare = token[:-1] if token.endswith("1") else token
                chair = (self.note_to_chair.get(token)
                         or self.note_to_chair.get(bare))
                if chair is None:
                    raise ValueError(
                        f"ABC note {token!r} is not a seated "
                        f"{self.name} chair (line {line!r})")
                word.append(chair)
                i = m.end()
            end_phrase()
        end_phrase()
        return phrases

    # -- stats ---------------------------------------------------------
    @staticmethod
    def chairs_of(phrases):
        return [c for p in phrases for w in p for c in w]

    def stats(self, text, title=None):
        abc, tok = self.encode(text, title)
        original = self.chairs_of(tok["phrases"])
        decoded = self.chairs_of(self.decode(abc))
        exact = sum(1 for a, b in zip(original, decoded) if a == b)
        total = max(len(original), len(decoded))
        same = original == decoded
        return {
            "arm": self.name,
            "title": title or self.title,
            "notes": len(original),
            "words": sum(len(p) for p in tok["phrases"]),
            "phrases": len(tok["phrases"]),
            "chairs_seated": len(self.chairs),
            "chairs_present": sorted(set(original)),
            "chair_distribution": dict(sorted(
                collections.Counter(original).items())),
            "pitch_class_distribution": dict(sorted(
                collections.Counter(
                    self.pitch_class(c) for c in original).items())),
            "foreign_counted": dict(sorted(tok["foreign"].items())),
            "foreign_total": sum(tok["foreign"].values()),
            "normalizations": tok["normalizations"],
            "roundtrip_exact_percent": (
                100.0 * exact / total
                if total and same else (100.0 if total == 0 else 0.0)),
            "roundtrip_sequence_identical": same,
        }

    def cli(self, argv=None):
        """encode / decode / stats CLI. Stdlib only, by house law."""
        parser = argparse.ArgumentParser(
            description=f"{self.title} (phonology-native, lossless)")
        sub = parser.add_subparsers(dest="cmd", required=True)
        for cmd, helptext in [("encode", "text -> ABC"),
                              ("decode", "ABC -> chair text"),
                              ("stats", "stats JSON")]:
            p = sub.add_parser(cmd, help=helptext)
            p.add_argument("input", help="input path, or - for stdin")
            p.add_argument("-o", "--output", help="output path")
            if cmd == "encode":
                p.add_argument("--title", default=None)
        args = parser.parse_args(argv)

        def read_input(path):
            return (sys.stdin.read() if path == "-"
                    else Path(path).read_text(encoding="utf-8"))

        def emit(content, output):
            if output:
                Path(output).write_text(content, encoding="utf-8")
            else:
                sys.stdout.write(content)

        if args.cmd == "encode":
            abc, tok = self.encode(read_input(args.input),
                                   title=args.title)
            emit(abc, args.output)
            if tok["foreign"]:
                print("foreign counted, not sounded: "
                      f"{dict(sorted(tok['foreign'].items()))}",
                      file=sys.stderr)
        elif args.cmd == "decode":
            phrases = self.decode(read_input(args.input))
            emit("\n".join(" ".join("".join(w) for w in p)
                           for p in phrases) + "\n", args.output)
        else:
            path = Path(args.input)
            emit(json.dumps(self.stats(read_input(args.input),
                                       title=path.stem),
                            ensure_ascii=False, indent=2) + "\n",
                 args.output)
        return 0
