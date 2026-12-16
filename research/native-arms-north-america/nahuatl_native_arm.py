#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
NAHUATL NATIVE ARM -- phonology-native ABC for Nahuatl (19 phonemes)
===================================================================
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

THE SEAT (full inquiry)
-----------------------
Who: founder order 2026-12-16. What: native arm replacing ORDER-19
mod7 (BUILT at Nahuatlahtolli, Deep-Dived: the tlahtolli formula,
composition FAILS) and VALUE Agrippa (kw/w unseated, 2,882 notes
dropped, G chair empty entire) -- nahuatl/ABC-ANALYSIS.md.
Where: seated lawful corpus = nah-witness CC BY-SA, 14 units,
82,087 chairs, colonial orthography. Restricted gate uncrossed.
Why/How: four vowels with phonemic length (macron-seated 520x,
elsewhere unwritten -- boundary printed, never invented), saltillo
h, the tl lateral affricate no Latin bank seats, kw labialized.

THE MAP (reasoning inline)
--------------------------
VOWELS sub-anchor ,,, a=A e=B i=C o=D (no u mother -- u in the
  corpus is Spanish dress, counted foreign, NA-05/10 court);
  macron long = duration 2 (a-macron=A,,,2 ...), length never
  folded where written; acute stress-marked variants sharpened
  (^A,,, -- Spanish-dress stress seat, preserved not folded).
STOPS place=pitch: p=C t=D k=F; kw=_F labialized velar flattened
  toward u (VALUE dropped all 473).
AFFRICATES = release: tz==D ch==E tl==D, (lateral affricate low
  band -- the signature chair, seated distinct from t and l).
FRICATIVES sharpened: s=^D, x=^E, (palatal), h=^G,, saltillo
  glottal breath low band (2,798 chairs VALUE sounded as h=8).
NASALS m=A,, n=A,. LIQUID l=B,,. GLIDES w=_B, y=_a (w 2,409
  chairs VALUE never sounded, seated entire here).
TOKENIZER LAW (colonial graphemes -> phoneme chairs, audit seat):
  ch/tl/tz one chair; hu/uh-final = w; cu/qu+a = kw; qu = k;
  c before e/i and z/cedilla = s; c else = k. Roundtrip exact on
  chair sequences; grapheme dress is declared, not recovered --
  the same boundary the audit printed. Foreign (u r d j g b f v
  n-tilde, Greek/Hebrew residue) counted, never sounded.
Inputs: colonial/modern orthography UTF-8. Processes: grapheme
law above, longest-match. Outputs: ABC, stats. Tolerances:
roundtrip exact on chairs; unknown note hard-errors by name.
93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

import collections
import unicodedata

from native_arm_core import NativeArm

_CHAIRS = {
    "a": "A,,,", "e": "B,,,", "i": "C,,,", "o": "D,,,",
    "ā": "A,,,2", "ē": "B,,,2", "ī": "C,,,2", "ō": "D,,,2",
    "á": "^A,,,", "é": "^B,,,", "í": "^C,,,", "ó": "^D,,,",
    "p": "C", "t": "D", "k": "F", "kw": "_F",
    "tz": "=D", "ch": "=E", "tl": "=D,",
    "s": "^D,", "x": "^E,", "h": "^G,,",
    "m": "A,,", "n": "A,", "l": "B,,", "w": "_B,", "y": "_a",
}
_PHRASE_END = set(".;:?!\n")
_SEPARATORS = set(" \t\r\"()[]{}<>«»“”‘’—–-/\\|_=+*&%$#@~^°…,¡¿")


def _tokenize(arm, text):
    """Colonial grapheme law -> chair phrases (audit tokenizer seat).

    MECHANISM: two-letter graphemes first (ch/tl/tz/hu/cu/qu/uh),
    then c/z/cedilla law, then single chairs. DOCTRINE: the
    phoneme is the chair; Spanish dress is read through, declared.
    """
    t = unicodedata.normalize("NFC", text).lower()
    norm = 0
    for variant in ("’", "‘", "`", "ʼ"):
        norm += t.count(variant)
        t = t.replace(variant, "'")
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
    while i < len(t):
        ch = t[i]
        if ch in _PHRASE_END:
            end_phrase()
            i += 1
            continue
        if ch in _SEPARATORS:
            end_word()
            i += 1
            continue
        two = t[i:i + 2]
        if two in ("ch", "tl", "tz"):
            word.append(two)
            i += 2
        elif two == "hu":
            word.append("w")
            i += 2
        elif two == "cu":
            word.append("kw")
            i += 2
        elif two == "qu":
            word.append("kw" if i + 2 < len(t) and t[i + 2] == "a"
                        else "k")
            i += 2
        elif two == "uh" and (i + 2 >= len(t)
                              or not t[i + 2].isalpha()):
            word.append("w")
            i += 2
        elif ch == "c":
            word.append("s" if i + 1 < len(t) and t[i + 1] in "ei"
                        else "k")
            i += 1
        elif ch in "zç":
            word.append("s")
            i += 1
        elif ch in arm.chairs:
            word.append(ch)
            i += 1
        else:
            foreign[ch] += 1
            end_word()
            i += 1
    end_phrase()
    return {"phrases": phrases, "foreign": foreign,
            "normalizations": norm}


ARM = NativeArm("nahuatl", "Nahuatl -- native arm", _CHAIRS,
                tokenize_hook=_tokenize)

if __name__ == "__main__":
    raise SystemExit(ARM.cli())
# 93 -- Live, Love, and let Love, Live.
