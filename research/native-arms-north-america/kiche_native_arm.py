#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
K'ICHE' NATIVE ARM -- phonology-native ABC for K'iche' (Maya seat)
=================================================================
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
Who: founder order 2026-12-16. What: native arm for the 27 ALMG
K'iche' chairs, replacing ORDER-27 mod7 and VALUE Agrippa whose
collisions (CH=CH', K=K', Q=Q', T=T', TZ=TZ', B'=B) folded the
ejective contrast entire (maya-popol-vuh/ABC-ANALYSIS.md, both
UNBUILT). Where: seated lawful corpus = Spence 1908 PD English
retelling, 12 chunks -- boundary printed entire: English-dress
vocabulary through K'iche' chairs; the battery measures notation
shape, never a hidden tune in translation. No K'iche' running
text is seated in the leg; Goetz/Morley gate and restricted
ceremonial gate stand uncrossed. Yucatec and other Maya tongues
seat no inventory in the leg: NOT-SEATED arms, lift = inventories
seated from holder-published sources.
Why/How: plain/ejective stop series to the uvular q, implosive
b', affricates ch/tz, five vowels -- the laryngeal architecture
VALUE erased is the architecture this arm sounds.

THE MAP (reasoning inline)
--------------------------
VOWELS sub-anchor ,,, traversal a=A e=B i=C o=D u=E.
STOPS place=pitch: p=C t=D k=F q=G (uvular highest back seat);
  ejectives low register t'=D, k'=F, q'=G, (glottal drive below);
  implosive b'==C, voicing/implosion mark low band beside p --
  reasoning: b' is the one voiced-series chair, seated distinct
  from p, never collapsed as VALUE collapsed it.
AFFRICATES = release: ch==E tz==D (mid), ch'==E, tz'==D, (low).
FRICATIVES sharpened: s=^D, x=^E, (palatal fricative), j=^G,
  (uvular/glottal fricative breath).
NASALS m=A,, n=A,. LIQUIDS l=B,, r=b (tap high seat).
GLIDES w=_B, y=_a flattened toward u/i. GLOTTAL '=G,, entire.
Inputs: ALMG orthography UTF-8. Processes: longest-match
(ch'/tz' before ch/tz). Outputs: ABC, stats. Tolerances:
roundtrip exact; foreign counted, never sounded.
93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

from native_arm_core import NativeArm

_CHAIRS = {
    "a": "A,,,", "e": "B,,,", "i": "C,,,", "o": "D,,,", "u": "E,,,",
    # stops plain mid / ejective low / implosive marked low
    "p": "C", "t": "D", "k": "F", "q": "G",
    "t'": "D,", "k'": "F,", "q'": "G,", "b'": "=C,",
    # affricates = release
    "ch": "=E", "tz": "=D", "ch'": "=E,", "tz'": "=D,",
    # fricatives sharpened
    "s": "^D,", "x": "^E,", "j": "^G,",
    # nasals, liquids, glides, glottal
    "m": "A,,", "n": "A,", "l": "B,,", "r": "b",
    "w": "_B,", "y": "_a", "'": "G,,",
}

ARM = NativeArm("kiche", "K'iche' -- native arm", _CHAIRS)

if __name__ == "__main__":
    raise SystemExit(ARM.cli())
# 93 -- Live, Love, and let Love, Live.
