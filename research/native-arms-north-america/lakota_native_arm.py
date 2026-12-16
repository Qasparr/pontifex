#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
LAKOTA NATIVE ARM -- phonology-native ABC for Lakota (Standard Orthography)
==========================================================================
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
Who: founder order 2026-12-16. What: native arm replacing ORDER-41
mod7 and VALUE Agrippa (nasal/ejective/w/' unseated, 1,977 notes
dropped -- "the very chairs that make Lakota Lakota") and the
Latin filter whose a-flood manufactured BUILT at P-hahi-n
(lakota/ABC-ANALYSIS.md; both native arms UNBUILT, 14,709 notes).
Where: seated lawful corpus = Wp/lkt witness CC BY-SA, 16 units,
Standard Lakota Orthography. Restricted ceremonial gate uncrossed.
The audit folded stress accents; this arm preserves them.
Why/How: five oral + three nasal vowels, plain/aspirated/
uvular-release/ejective stop series, fricative voicing pairs.

THE MAP (reasoning inline)
--------------------------
VOWELS sub-anchor ,,, traversal a=A e=B i=C o=D u=E:
  oral plain; nasal a-ng/i-ng/u-ng flattened (_A,,, _C,,, _E,,,);
  stressed (acute) sharpened (^A,,,); stressed nasal vowel keeps
  the flattening and rises a register (_A,,), reasoning: two
  marks, two axes -- nasalization accidental, stress register.
  Reasoning: nasalization flattens, stress sharpens/rises, neither
  folds -- 5 oral + 3 nasal + 8 stressed chairs seated entire.
STOPS place=pitch (p=C t=D c-hacek=E k=F), manner=register:
  plain mid; aspirated ph/th/ch-hacek/kh high (breath rises);
  uvular-release p-hbar/t-hbar/k-hbar high sharpened (^c ^d ^f --
  breath through uvular frication); ejective p'/t'/c'/k' low.
  Voiced b/g marginal: =C, =F, voicing mark low band.
FRICATIVES sharpened: s=^D, s-hacek=^E, hbar=^G, (uvular),
  h=^G,,, (glottal below uvular); ejective fricatives low
  s'=^D,, s-hacek'=^E,, hbar'=^G,,. Voiced z/zh/g-hacek =
  =D,,, =E,,, =F,,, voicing mark sub band.
NASALS m=A,, n=A,. LIQUID l=B,,. GLIDES w=_B, y=_a.
GLOTTAL '=G,, seated entire.
Inputs: Standard Orthography UTF-8. Processes: longest-match
(ch-hacek-h, a-ng, stressed-nasal before singles). Outputs: ABC,
stats. Tolerances: roundtrip exact; foreign (r c d English tails)
counted, never sounded -- d itself is the Dakota dialect seat.
93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

from native_arm_core import NativeArm

_CHAIRS = {
    # vowels: oral / nasal flattened / stressed sharpened-or-raised
    "a": "A,,,", "e": "B,,,", "i": "C,,,", "o": "D,,,", "u": "E,,,",
    "aŋ": "_A,,,", "iŋ": "_C,,,", "uŋ": "_E,,,",
    "á": "^A,,,", "é": "^B,,,", "í": "^C,,,", "ó": "^D,,,",
    "ú": "^E,,,",
    "áŋ": "_A,,", "íŋ": "_C,,", "úŋ": "_E,,",
    # stops: plain / aspirated / uvular-release / ejective / voiced
    "p": "C", "t": "D", "č": "E", "k": "F",
    "ph": "c", "th": "d", "čh": "e", "kh": "f",
    "pȟ": "^c", "tȟ": "^d", "kȟ": "^f",
    "p'": "C,", "t'": "D,", "č'": "E,", "k'": "F,",
    "b": "=C,", "g": "=F,",
    # fricatives sharpened, ejectives low, voiced sub-band =
    "s": "^D,", "š": "^E,", "ȟ": "^G,", "h": "^G,,,",
    "s'": "^D,,", "š'": "^E,,", "ȟ'": "^G,,",
    "z": "=D,,,", "ž": "=E,,,", "ǧ": "=F,,,",
    # nasals, liquid, glides, glottal
    "m": "A,,", "n": "A,", "l": "B,,", "w": "_B,", "y": "_a",
    "'": "G,,",
}

ARM = NativeArm("lakota", "Lakota -- native arm", _CHAIRS)

if __name__ == "__main__":
    raise SystemExit(ARM.cli())
# 93 -- Live, Love, and let Love, Live.
