#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
MOHAWK NATIVE ARM -- phonology-native ABC for Kanien'keha
========================================================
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
Who: founder order 2026-12-16. What: native arm for the Mohawk
seat (15 ORDER chairs; HA-31 vowel seat oral a e i o, nasal en on,
length ':'), replacing ORDER-15 / VALUE Agrippa word-seat readings.
Where: the leg seats NO Mohawk running-text corpus -- word seats
only (kanienkeha, skennen, kariwiio...). Instrument BUILT;
composition battery NOT-SEATED: reasoning, no lawful native
corpus in the leg; proof, corpus seat = Parker 1916 English +
alphabet seat; lift, holder-published / openly licensed Mohawk
text seated whole. Other Haudenosaunee tongues (Oneida, Onondaga,
Cayuga, Seneca, Tuscarora) seat no inventory in the leg and are
NOT-SEATED arms entire -- lift: their inventories seated from
holder-published sources. Inventing them here would break the
seated-lawful rule, so the gap prints.
Why/How: a consonant-light tongue -- two stops, two fricatives,
sonorants -- over oral/nasal vowels with phonemic length. The
vowel system is the architecture; the arm sounds it so.

THE MAP (reasoning inline)
--------------------------
VOWELS sub-anchor ,,, quality pitch a=A e=B i=C o=D:
  oral plain, nasal flattened at its oral counterpart's pitch
  (en=_B,,, beside e, on=_D,,, beside o), length ':' = duration 2
  (a:=A,,,2, en:=_B,,,2 ...). Reasoning: nasalization flattens,
  never folds en into e; length holds the anchor twice as long.
STOPS place=pitch mid: t=D k=F. FRICATIVES sharpened: s=^D,
  h=^G, (glottal breath). NASAL n=A,, (the one nasal consonant;
  no m chair -- the gap is the tongue's own). LIQUID r=B,
  (tap/lateral seat). GLIDES flattened w=_B, y=_a.
GLOTTAL '=G,, seated entire -- Kanien'keha carries it in its name.
BOUNDARY: Mohawk stress, marked acute in some orthographies, is
not seated in the leg's units; acute vowels count foreign here
rather than fold silently. Lift: stress-marked seat supplied.
Inputs: standard orthography UTF-8. Processes: longest-match
(en/on/colon-length before singles). Outputs: ABC, stats.
Tolerances: roundtrip exact; foreign counted, never sounded.
93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

from native_arm_core import NativeArm

_CHAIRS = {
    # vowels: nasal flattened, length colon = duration 2
    "a": "A,,,", "e": "B,,,", "i": "C,,,", "o": "D,,,",
    "en": "_B,,,", "on": "_D,,,",
    "a:": "A,,,2", "e:": "B,,,2", "i:": "C,,,2", "o:": "D,,,2",
    "en:": "_B,,,2", "on:": "_D,,,2",
    # consonants: place pitch, fricatives sharpened, glides flat
    "t": "D", "k": "F", "s": "^D,", "h": "^G,",
    "n": "A,,", "r": "B,", "w": "_B,", "y": "_a", "'": "G,,",
}

ARM = NativeArm("mohawk", "Mohawk (Kanien'keha) -- native arm",
                _CHAIRS)

if __name__ == "__main__":
    raise SystemExit(ARM.cli())
# 93 -- Live, Love, and let Love, Live.
