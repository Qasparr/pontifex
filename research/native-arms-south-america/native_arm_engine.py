#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Method of Science, Aim of Religion."
    -- the house motto, seated above every instrument this desk builds

NATIVE ARM ENGINE -- shared machinery for the South America
phonology-native ABC arms
======================================================================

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

Scientific Illuminism: every assignment in every tongue module
carries its reasoning inline (the 777 law: a value without its
reasoning is not shippable), and every claim is testable by running
the tests beside this file.

WHY THIS ENGINE EXISTS (the full inquiry, answered at this coordinate)
---------------------------------------------------------------------
Who:   Johnathan 'Qasparr' Monroe, founder, ordering 2026-12-16
       "Build them until its finished or you can't" -- every UNBUILT
       native arm of the South America leg, Aymara pattern.
What:  The shared encode/decode/tokenize machinery, generalized from
       the seated Aymara native arm
       (../aymara-native-arm/aymara_native_arm.py, DONE, counted in
       ROSTER.md, not rebuilt). Each tongue module supplies only its
       own phonology: chair inventory, chair->note map with reasoning
       per chair, and its orthography normalization.
Where: ~/workspace/pontifex/research/native-arms-south-america/
When:  XVI December 2026 e.v.
Why:   ORDER mod7 and VALUE (Agrippa foreign bank) are not native:
       chairs dealt by dictionary seat or Latin value, phonemic
       length/nasalization folded, w/n-tilde/puso/glottal dropped.
       A native arm is dug from the tongue's own phonology --
       place -> pitch class, manner/register -> octave band,
       laryngeal/nasal/voicing inflection -> accidental,
       phonemic length -> duration, never folded.
How:   Longest-match chair tokenization (digraphs/trigraphs are one
       chair, never letter pairs); barline per word, M:none (the
       tongue's own phrasing, no imposed meter); foreign glyphs
       counted and reported, never silently dropped, never sounded
       as native chairs; decode is the exact inverse or it fails
       loudly naming the token.

THE AXES (the Aymara pattern, stated once, seated per tongue)
-------------------------------------------------------------
Vowels: sub-anchor band (,,), pitch class by quality traversal
  (open -> back -> front / height), the sustained drone below every
  consonant. Phonemic length = duration 2, same anchor held twice
  as long -- which is what length IS. Nasalization = sharpened
  anchor (^), same duration -- nasality is resonance colour, not
  time, and is never folded into the oral chair.
Stops/affricates: place front-to-back -> pitch class C-D-E-F-G
  (bilabial, alveolar, palatal, velar, uvular/glottal); plain =
  mid register, aspirated = high register (breath rises), ejective
  = low register (glottal drive from below), voiced = flattened
  inflection, prenasalized = sharpened inflection -- each tongue
  seats only the manners its own phonology attests.
Nasals: pitch class A, register climbs front-to-back.
Liquids: pitch class B, register climbs by series.
Fricatives: sharpened (^) -- frication noise sharpening the tone,
  pitch class by place, low register unless the tongue seats more.
Glides: flattened (_) -- leaning toward their vowel (w->u back/low,
  y->i front/high).

INPUTS / PROCESSES / OUTPUTS / TOLERANCES (the four-element spec)
-----------------------------------------------------------------
Inputs:     UTF-8 text in the tongue's seated orthography dress
            (each module declares its dress and normalization).
Processes:  normalize -> longest-match chair tokenization ->
            chair->note map -> barline per word, line per phrase.
Outputs:    valid ABC 2.1 (X: T: C: M:none L:1/8 K:C), decoded
            chair text, stats dict (notes, distributions, foreign
            counts, roundtrip exact %).
Tolerances: roundtrip EXACT on chair sequences (100.0%) or the
            build fails its own tests; unknown ABC note on decode
            is a hard error, named. Foreign material reported,
            never tolerated silently. Instrument BUILT (this map,
            lossless, every chair seated) is not composition BUILT
            (the frozen battery conjunction) -- the two verdicts
            are printed apart, always.

93 -- Live, Love, and let Love, Live.
"""

from __future__ import annotations

import collections
import re
import unicodedata

# MECHANISM: phrase boundaries end an ABC line; separators end a word
# without sounding. DOCTRINE: word = bar, phrase = line -- the
# tongue's own phrasing, no imposed meter (M:none in every header).
_PHRASE_END = set(".;:?!\n")
_SEPARATORS = set(" \t\r\"()[]{}<>«»“”‘’—–-/\\|_=+*&%$#@~^°…,0123456789")

# MECHANISM: one ABC note token -- accidental (incl. double ^ ^ / _ _),
# pitch letter, register marks, duration. DOCTRINE: decode accepts
# exactly the seated tokens; anything else is named and refused.
_NOTE_RE = re.compile(r"(\^\^|__|[_^=])?([A-Ga-g])([',]*)(\d*)(/\d*)?")


class NativeArm:
    """One tongue's phonology-native ABC arm.

    MECHANISM: the module seats `chairs` as an ordered dict
    chair -> (abc_note, reasoning); the engine derives token order
    (longest match first), the inverse map, and refuses construction
    on any note collision. DOCTRINE: a collision is two phonemes
    sharing one sound -- the VALUE-arm erasure -- and it cannot be
    seated here; construction failure is the proof gate.
    """

    def __init__(self, name, title, chairs, normalize, dress):
        self.name = name            # module/tongue slug
        self.title = title          # human title for ABC header
        self.dress = dress          # orthography dress of record
        self.normalize = normalize  # text -> (text, norm_count)
        self.chair_to_note = {c: note for c, (note, _r) in chairs.items()}
        self.reasoning = {c: r for c, (_n, r) in chairs.items()}
        notes = list(self.chair_to_note.values())
        if len(set(notes)) != len(notes):
            dupes = [n for n, k in collections.Counter(notes).items() if k > 1]
            raise ValueError(f"{name}: note collisions {dupes} -- "
                             "two chairs, one sound; not seatable")
        self.note_to_chair = {v: k for k, v in self.chair_to_note.items()}
        self._token_order = sorted(self.chair_to_note, key=len, reverse=True)

    # -- tokenize ----------------------------------------------------
    def tokenize(self, text):
        """Chairs, words, phrases, foreign -- counted, never vanished.

        MECHANISM: greedy longest match at each position (chh beats
        ch beats stray c; aa long vowel beats a+a where length is
        phonemic). DOCTRINE: reading a digraph as letter pairs was
        the old arms' parting; it does not repeat here.
        """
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
                end_phrase(); i += 1; continue
            if ch in _SEPARATORS:
                end_word(); i += 1; continue
            matched = None
            for chair in self._token_order:
                if text.startswith(chair, i):
                    matched = chair
                    break
            if matched is not None:
                word.append(matched)
                i += len(matched)
            else:
                # Foreign glyph: counted and reported, word boundary
                # kept honestly (a loan letter splits sounded chairs).
                foreign[ch] += 1
                end_word()
                i += 1
        end_phrase()
        return {"phrases": phrases, "foreign": foreign,
                "normalizations": norm_count}

    @staticmethod
    def chairs_of(phrases):
        """Flatten phrases/words to the chair sequence."""
        return [c for phrase in phrases for word in phrase for c in word]

    # -- encode ------------------------------------------------------
    def encode(self, text, title=None):
        """Tongue text -> valid ABC 2.1 tune + tokenization record."""
        tok = self.tokenize(text)
        lines = ["X:1", f"T:{title or self.title}",
                 "C:Johnathan 'Qasparr' Monroe -ARR (native arm, XVI Dec 2026)",
                 "M:none", "L:1/8", "K:C",
                 f"% dress: {self.dress}; mapping CONSTRUCTED, "
                 "inventory as seated in module"]
        if tok["foreign"]:
            report = ", ".join(f"{c!r}x{n}" for c, n in
                               sorted(tok["foreign"].items()))
            lines.append(f"% foreign counted, not sounded: {report}")
        if tok["normalizations"]:
            lines.append(f"% declared normalizations applied: "
                         f"{tok['normalizations']}")
        for phrase in tok["phrases"]:
            bars = [" ".join(self.chair_to_note[c] for c in word)
                    for word in phrase]
            lines.append(" | ".join(bars) + " |")
        if lines[-1].startswith("%") or lines[-1].startswith("K:"):
            lines.append("z |")  # empty input still yields a valid body
        else:
            lines[-1] = lines[-1][:-1] + "|]"
        return "\n".join(lines) + "\n", tok

    # -- decode ------------------------------------------------------
    def decode(self, abc_text):
        """ABC body -> phrases/words/chairs. Exact inverse, or loud."""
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
                        end_phrase(); i += 2
                    else:
                        end_word(); i += 1
                    continue
                if ch in " \t":
                    i += 1; continue
                if ch == "z":
                    i += re.match(r"z\d*(/\d*)?", line[i:]).end()
                    continue
                m = _NOTE_RE.match(line, i)
                if not m or m.end() == i:
                    raise ValueError(
                        f"undecodable ABC glyph {ch!r} in line {line!r}")
                token = m.group(0)
                bare = token[:-1] if token.endswith("1") else token
                chair = (self.note_to_chair.get(token)
                         or self.note_to_chair.get(bare))
                if chair is None:
                    raise ValueError(
                        f"ABC note {token!r} is not a seated {self.name} "
                        f"chair (line {line!r})")
                word.append(chair)
                i = m.end()
            end_phrase()
        end_phrase()
        return phrases

    # -- measurement -------------------------------------------------
    def pitch_class(self, chair):
        """Chair -> pitch-class letter A-G (register/accidental aside).

        MECHANISM: the battery courts read this stream, byte-same
        courts as the audit. DOCTRINE: pitch class is place/family;
        register and accidental carry manner -- the battery sees the
        place skeleton, the roundtrip proves the whole chair.
        """
        return [c for c in self.chair_to_note[chair] if c.isalpha()][0].upper()

    def pitch_stream(self, text):
        tok = self.tokenize(text)
        return "".join(self.pitch_class(c)
                       for c in self.chairs_of(tok["phrases"])), tok

    def stats(self, text, title=None):
        """Measured stats: notes, distributions, foreign, roundtrip %."""
        abc, tok = self.encode(text, title)
        original = self.chairs_of(tok["phrases"])
        decoded = self.chairs_of(self.decode(abc))
        identical = original == decoded
        pitch_dist = collections.Counter(self.chair_to_note[c]
                                         for c in original)
        pitch_class = collections.Counter(self.pitch_class(c)
                                          for c in original)
        return {
            "arm": self.name, "title": title or self.title,
            "notes": len(original),
            "words": sum(len(p) for p in tok["phrases"]),
            "phrases": len(tok["phrases"]),
            "chairs_seated": len(self.chair_to_note),
            "chairs_present": sorted(set(original)),
            "chair_distribution": dict(sorted(
                collections.Counter(original).items())),
            "pitch_distribution": dict(sorted(pitch_dist.items())),
            "pitch_class_distribution": dict(sorted(pitch_class.items())),
            "foreign_counted": dict(sorted(tok["foreign"].items())),
            "foreign_total": sum(tok["foreign"].values()),
            "normalizations": tok["normalizations"],
            "roundtrip_chairs_original": len(original),
            "roundtrip_chairs_decoded": len(decoded),
            "roundtrip_sequence_identical": identical,
            "roundtrip_exact_percent": 100.0 if identical else 0.0,
        }


# ----------------------------------------------------------------------
# Shared normalization builders. MECHANISM: each returns a callable
# text -> (text, count) so declared folds are counted, never silent.
# DOCTRINE: case is not a chair distinction in these orthographies;
# stress acutes fold only where stress is not the chair (declared
# per tongue); nasal tildes, diaereses on vowel chairs, ejective
# marks and glottal chairs are NEVER folded.
# ----------------------------------------------------------------------
APOSTROPHE_VARIANTS = {"’": "'", "‘": "'", "`": "'", "ʼ": "'",
                       "ꞌ": "'", "´": "'"}


def make_normalize(acute_fold=None, apostrophes=True, extra=None,
                   strip_diacritics_except=""):
    """Build a normalization: NFC, lower, declared folds, counted."""
    acute_fold = acute_fold or {}
    extra = extra or {}

    def normalize(text):
        text = unicodedata.normalize("NFC", text).lower()
        count = 0
        table = dict(extra)
        table.update(acute_fold)
        if apostrophes:
            table.update(APOSTROPHE_VARIANTS)
        for src, dst in table.items():
            n = text.count(src)
            if n:
                count += n
                text = text.replace(src, dst)
        if strip_diacritics_except:
            keep = {unicodedata.normalize("NFC", c)
                    for c in strip_diacritics_except}
            protected = {}
            for idx, c in enumerate(sorted(keep)):
                ph = chr(0xE000 + idx)
                protected[ph] = c
                text = text.replace(c, ph)
            text = "".join(
                c for c in unicodedata.normalize("NFD", text)
                if not unicodedata.combining(c))
            text = unicodedata.normalize("NFC", text)
            for ph, c in protected.items():
                text = text.replace(ph, c)
        return text, count

    return normalize


# 93 -- Live, Love, and let Love, Live.
