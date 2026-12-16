#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Method of Science, Aim of Religion."
    -- the house motto, seated above every instrument this desk builds

OCEANIA NATIVE ARMS -- shared phonology-native ABC engine
==========================================================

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

WHY (full inquiry): Who -- founder order 2026-12-16, "Build them
until its finished or you can't", every UNBUILT native arm, Aymara
pattern. What -- one engine, eleven tongue modules, each map dug
from that tongue's own phonology (place -> pitch class, manner ->
register/accidental, vowel -> sub-anchor band, phonemic length ->
duration, never folded). Where -- this folder; corpora of record in
../oceania-traditions-audit/, read only. When -- XVI Dec 2026.
Why -- ORDER mod7 / VALUE Agrippa are foreign banks poured over
these tongues; w, ng, wh, 'eta, fakau'a, okina and every macron
were dropped or folded there. How -- longest-match chair
tokenization, unique (pitch, register, accidental, duration) token
per chair, exact inverse decode, foreign glyphs counted and
reported, never sounded, never silently dropped.

THE SHARED AXES (each tongue module seats its own chairs on them,
reasoning inline per chair -- the 777 law):
  Vowels: sub-anchor band A,,..F,, (a e i o u, +a-ring where the
    tongue seats it); the mothers sound below every consonant.
    Long vowel (macron) = same anchor, duration 2. Length is time.
  Stops: place -> pitch class front-to-back (bilabial C, alveolar
    D, palatal/postalveolar E, velar F, glottal G); voiceless =
    mid register, voiced = low register (comma: voicing seated
    below its voiceless pair), prenasalized = sharpened (^: the
    nasal onset inflects the stop), labialized likewise ^.
  Nasals: class A, register by place ascent (m A, < n A < ng/ny a;
    a fourth nasal chair takes ^a, accidental marking the extra
    place the band has no register left for).
  Liquids: class B (l B, low; r b high -- the tap/trill vibrant
    above the lateral).
  Fricatives: sharpened (^: frication noise), pitch class by
    place (labial C, dental/alveolar D, glottal G); voiced member
    of a pair drops a register (^C, beside ^C).
  Affricates: sharpened at their place class (E postalveolar).
  Glides: flattened (_: leaning toward their vowel), w _B, (to u),
    y _a (to i) -- the Aymara seats, kept where the tongue agrees.

INPUTS: UTF-8 text in the tongue's orthography (NFC, case-folded;
  apostrophe variants read as the tongue's glottal chair, counted).
PROCESSES: longest-match chairs; barline per word; line per phrase.
OUTPUTS: ABC 2.1 (M:none L:1/8 K:C), decoded chairs, stats.
TOLERANCES: roundtrip EXACT on chair sequences or the test fails;
  unknown ABC note on decode is a hard error, named. Instrument
  BUILT is not composition BUILT: the battery courts that apart.

93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

import collections
import re
import unicodedata

# MECHANISM: apostrophe variants -> the tongue's glottal chair.
# DOCTRINE: counted as normalizations, never silent (Aymara law).
_APOS = {"’", "‘", "`", "ʼ", "ʻ", "'"}
_PHRASE_END = set(".;:?!\n")
_SEPARATORS = set(" \t\r\"()[]{}<>«»“”—–-/\\|_=+*&%$#@~^°…,")
_NOTE_RE = re.compile(r"(\^|_|=)?([A-Ga-g])([',]*)(\d*)(/\d*)?")


class NativeArm:
    """One tongue's arm: SPEC chairs -> unique ABC tokens, lossless.

    MECHANISM: spec is {chair: (note, reasoning)}; construction
    proves token uniqueness or refuses to seat. DOCTRINE: a chair
    without reasoning, or two chairs on one token, is not shippable.
    """

    def __init__(self, tongue: str, title: str, spec: dict,
                 glottal: str | None = None):
        self.tongue, self.title, self.spec = tongue, title, spec
        self.glottal = glottal
        notes = [v[0] for v in spec.values()]
        if len(notes) != len(set(notes)):
            dup = [n for n, c in collections.Counter(notes).items() if c > 1]
            raise ValueError(f"{tongue}: duplicate ABC tokens {dup}")
        if any(not v[1].strip() for v in spec.values()):
            raise ValueError(f"{tongue}: chair without reasoning")
        self.chair_to_note = {k: v[0] for k, v in spec.items()}
        self.note_to_chair = {v: k for k, v in self.chair_to_note.items()}
        self._order = sorted(spec, key=len, reverse=True)

    def normalize(self, text: str) -> tuple[str, int]:
        """NFC + case-fold + glottal-apostrophe unification, counted."""
        text = unicodedata.normalize("NFC", text).lower()
        count = 0
        if self.glottal:
            for variant in _APOS - {self.glottal}:
                n = text.count(variant)
                if n:
                    count += n
                    text = text.replace(variant, self.glottal)
        return text, count

    def tokenize(self, text: str) -> dict:
        """Longest-match chairs; foreign glyphs counted, not sounded."""
        text, norm = self.normalize(text)
        phrases, phrase, word = [], [], []
        foreign: collections.Counter = collections.Counter()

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
            matched = next((c for c in self._order
                            if text.startswith(c, i)), None)
            if matched is not None:
                word.append(matched); i += len(matched)
            else:
                foreign[ch] += 1; end_word(); i += 1
        end_phrase()
        return {"phrases": phrases, "foreign": foreign,
                "normalizations": norm}

    def encode(self, text: str, title: str | None = None) -> tuple[str, dict]:
        """Text -> ABC 2.1; barline per word, foreign report in % line."""
        tok = self.tokenize(text)
        lines = ["X:1", f"T:{title or self.title}",
                 "C:Johnathan 'Qasparr' Monroe -ARR (native arm, XVI Dec 2026)",
                 "M:none", "L:1/8", "K:C"]
        if tok["foreign"]:
            report = ", ".join(f"{c!r}x{n}" for c, n in
                               sorted(tok["foreign"].items()))
            lines.append(f"% foreign counted, not sounded: {report}")
        if tok["normalizations"]:
            lines.append("% apostrophe variants read as glottal chair: "
                         f"{tok['normalizations']}")
        for phrase in tok["phrases"]:
            bars = [" ".join(self.chair_to_note[c] for c in w) for w in phrase]
            lines.append(" | ".join(bars) + " |")
        if lines[-1].startswith(("%", "K:")):
            lines.append("z |")
        else:
            lines[-1] = lines[-1][:-1] + "|]"
        return "\n".join(lines) + "\n", tok

    def decode(self, abc_text: str) -> list:
        """ABC -> phrases/words/chairs; exact inverse, loud on error."""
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
            if not line or line.startswith("%") or re.match(r"^[A-Za-z]:", line):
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
                m = _NOTE_RE.match(line, i)
                if not m or m.end() == i:
                    raise ValueError(f"undecodable ABC glyph {ch!r} in {line!r}")
                token = m.group(0)
                bare = token[:-1] if token.endswith("1") else token
                chair = self.note_to_chair.get(token) or \
                    self.note_to_chair.get(bare)
                if chair is None:
                    raise ValueError(
                        f"ABC note {token!r} is not a seated {self.tongue} "
                        f"chair (line {line!r})")
                word.append(chair); i = m.end()
            end_phrase()
        end_phrase()
        return phrases

    @staticmethod
    def chairs_of(phrases) -> list:
        return [c for p in phrases for w in p for c in w]

    def pitch_class(self, chair: str) -> str:
        return [c for c in self.chair_to_note[chair] if c.isalpha()][0].upper()

    def stats(self, text: str, title: str | None = None) -> dict:
        abc, tok = self.encode(text, title)
        original = self.chairs_of(tok["phrases"])
        decoded = self.chairs_of(self.decode(abc))
        return {
            "tongue": self.tongue, "title": title or self.title,
            "notes": len(original),
            "words": sum(len(p) for p in tok["phrases"]),
            "phrases": len(tok["phrases"]),
            "chairs_present": sorted(set(original)),
            "chair_distribution": dict(sorted(
                collections.Counter(original).items())),
            "pitch_class_distribution": dict(sorted(collections.Counter(
                self.pitch_class(c) for c in original).items())),
            "long_vowels": sum(1 for c in original
                               if self.chair_to_note[c].endswith("2")),
            "foreign_counted": dict(sorted(tok["foreign"].items())),
            "foreign_total": sum(tok["foreign"].values()),
            "roundtrip_sequence_identical": original == decoded,
            "roundtrip_exact_percent": 100.0 if original == decoded else 0.0,
        }
# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
