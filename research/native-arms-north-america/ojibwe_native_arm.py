#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
OJIBWE NATIVE ARM -- phonology-native ABC for Anishinaabemowin
=============================================================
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
Who: founder order 2026-12-16. What: native arm for the Ojibwe
double-vowel seat (25 chairs, UMN Ojibwe People's Dictionary),
replacing ORDER-25 / VALUE Agrippa word-seat readings
(haudenosaunee-anishinaabe/ABC-ANALYSIS.md). Where: the leg seats
NO Ojibwe running-text corpus -- word seats only (anishinaabe,
aagim/agim minimal pair, miigwech...). The instrument is BUILT;
the composition battery is NOT-SEATED at this coordinate:
reasoning, no lawful native corpus in the leg to court; proof,
corpus seat lists Parker 1916 (English) + dictionary alphabet;
lift, a holder-published / openly licensed Ojibwe text corpus
seated whole. Restricted Midewiwin gate stands uncrossed.
Why/How: Ojibwe phonology = lenis/fortis consonant pairs over
seven vowels (3 short, 3 long, long e with no short pair, HA-21).

THE MAP (reasoning inline)
--------------------------
VOWELS sub-anchor ,,, quality pitch traversal a=A e=B i=C o=D:
  a=A,,, aa=A,,,2  e=B,,,2  i=C,,, ii=C,,,2  o=D,,, oo=D,,,2
  Reasoning: length is duration, never folded -- agim/aagim is
  the minimal pair the whole seat turns on; e sounds long (2)
  because the tongue seats no short e to pair it with.
LENIS (voiced/unaspirated) mid register: b=C d=D g=F,
  affricate j==E, fricatives low band sharpened z=^D, zh=^E,.
FORTIS (voiceless, long/aspirated) high register: p=c t=d k=f,
  affricate ch==e, fricatives sharpened high s=^d sh=^e.
  Reasoning: fortis breath/length rises a register over lenis,
  the same manner axis as aspiration in the sister arms.
NASALS class A: m=A,, n=A,. GLIDES flattened: w=_B, y=_a.
BREATH h=^G, sharpened glottal. GLOTTAL '=G,, seated entire.
Inputs: double-vowel orthography UTF-8. Processes: longest-match
(aa before a, zh/sh/ch before singles). Outputs: ABC, stats.
Tolerances: roundtrip exact; foreign counted, never sounded.
93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

from native_arm_core import NativeArm

_CHAIRS = {
    # vowels: length = duration 2, e long-only
    "a": "A,,,", "aa": "A,,,2", "e": "B,,,2",
    "i": "C,,,", "ii": "C,,,2", "o": "D,,,", "oo": "D,,,2",
    # lenis mid / fortis high, place = pitch
    "b": "C", "d": "D", "g": "F", "j": "=E",
    "p": "c", "t": "d", "k": "f", "ch": "=e",
    # fricatives sharpened, lenis low band / fortis high
    "z": "^D,", "zh": "^E,", "s": "^d", "sh": "^e",
    # nasals, glides, breath, glottal
    "m": "A,,", "n": "A,", "w": "_B,", "y": "_a",
    "h": "^G,", "'": "G,,",
}

ARM = NativeArm("ojibwe", "Ojibwe (Anishinaabemowin) -- native arm",
                _CHAIRS)

if __name__ == "__main__":
    raise SystemExit(ARM.cli())
# 93 -- Live, Love, and let Love, Live.
