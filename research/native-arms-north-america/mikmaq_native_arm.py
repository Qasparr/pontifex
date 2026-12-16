#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
MI'KMAQ NATIVE ARM -- phonology-native ABC for Mi'kmaq
=====================================================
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
Who: founder order 2026-12-16. What: native arm for the Francis-
Smith/Listuguj seat (18 ORDER chairs, 6 vowels, 13 consonant
phonemes incl. kw/qw), replacing ORDER-18 and VALUE Agrippa
(w/' unseated, 1,028 notes dropped) and the Latin filter whose
a/e flood manufactured BUILT at Article 18 (tlingit-haida-mikmaq/
ABC-ANALYSIS.md; native arms UNBUILT, 9,022 notes).
Where: seated lawful corpus = UDHR Mi'kmaq prose, 21 article
units, translation register printed; lemma wordlist beside.
Restricted gate stands uncrossed; hieroglyph seat described in
the audit, never redrawn here.
Why/How: five full vowels + schwa, phonemic length written by
apostrophe, labialized kw/qw, uvular q -- the length chair VALUE
dropped 553 times is the architecture.

THE MAP (reasoning inline)
--------------------------
VOWELS sub-anchor ,,, a=A e=B i=C o=D u=E, schwa i-bar=F sixth
  mother own class; LONG vowel+apostrophe = duration 2 (a'=
  A,,,2 ...): the apostrophe is length, sounded as time, never
  dropped. Stray apostrophe (schwa seat) = G,,, under the chart.
STOPS place=pitch: p=C t=D k=F q=G uvular back seat;
  kw=_F qw=_G labialized flattened toward u.
AFFRICATE j==E. FRICATIVE s=^D, sharpened.
NASALS m=A,, n=A,. LIQUID l=B,,. GLIDES w=_B, y=_a flattened.
  w seated entire (475 UDHR chairs VALUE never sounded).
Inputs: Francis-Smith/Listuguj orthography UTF-8. Processes:
longest-match (vowel-length, kw/qw before singles). Outputs:
ABC, stats. Tolerances: roundtrip exact; foreign (g Listuguj
dress counted apart, r c loans) counted, never sounded.
93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

from native_arm_core import NativeArm

_CHAIRS = {
    # vowels + schwa; length apostrophe = duration 2
    "a": "A,,,", "e": "B,,,", "i": "C,,,", "o": "D,,,", "u": "E,,,",
    "ɨ": "F,,,",
    "a'": "A,,,2", "e'": "B,,,2", "i'": "C,,,2", "o'": "D,,,2",
    "u'": "E,,,2", "ɨ'": "F,,,2",
    "'": "G,,,",  # stray apostrophe: schwa-length seat
    # stops place pitch, labialized flattened, affricate =, fric ^
    "p": "C", "t": "D", "k": "F", "q": "G", "kw": "_F", "qw": "_G",
    "j": "=E", "s": "^D,",
    # nasals, liquid, glides
    "m": "A,,", "n": "A,", "l": "B,,", "w": "_B,", "y": "_a",
}

ARM = NativeArm("mikmaq", "Mi'kmaq -- native arm", _CHAIRS)

if __name__ == "__main__":
    raise SystemExit(ARM.cli())
# 93 -- Live, Love, and let Love, Live.
