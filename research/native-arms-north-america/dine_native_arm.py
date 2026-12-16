#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
DINE NATIVE ARM -- phonology-native ABC for Dine Bizaad (Navajo)
===============================================================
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
Who: founder order 2026-12-16. What: native arm replacing ORDER-36
mod7 (a/i/' all dealt to A, the modal flood) and VALUE Agrippa
(w/hw/kw/' unseated, 7,298 notes dropped) -- both UNBUILT on the
14-unit nv-witness (95,465 chairs; dine-navajo/ABC-ANALYSIS.md).
The audit tokenizer FOLDED tone and nasalization to base vowels;
this arm never folds them. Where: seated lawful corpus = nv-witness
CC BY-SA entire. Restricted ceremonial gate stands uncrossed.
Why/How: Dine phonology is a laryngeal series system -- lenis /
aspirated / ejective at each place -- over four vowels carrying
phonemic tone, nasalization, and length. Each contrast, one axis.

THE MAP (reasoning inline)
--------------------------
VOWELS a e i o = pitch A B C D, sub-anchor drone:
  low tone ,,,   high tone (acute) ,,   nasal (ogonek) flattened _
  Reasoning: tone IS pitch height, so high tone rises a register;
  nasal coupling flattens; quality traverses A-D open-to-close.
  16 vowel chairs (4 qualities x tone x nasalization), each seated:
  a=A,,, a-acute=A,, a-ogonek=_A,,, a-ogonek-acute=_A,, etc.
  LENGTH: orthography writes it by doubling (aa, a-acute-a-acute,
  falling a-acute-a, rising a-a-acute); both chairs sound in full,
  contour preserved chair by chair -- length never folded, and
  the note count stays the audit's chair count.
STOPS place=pitch, manner=register: b=C d=D g=F (lenis mid);
  t=d k=f (aspirated high, breath rises); t'=D, k'=F, (ejective
  low, glottal drive below). No p-series: the gap is the tongue's.
AFFRICATES = release mark: dz==D j==E (lenis mid), dl==D, (lateral
  lenis, low band -- lateral release seat, = distinguishes it
  from ejective t'); ts==d ch==e (aspirated high), tl==d' (lateral
  aspirated highest); ts'==D,, ch'==E,, tl'==D,,,, (ejective low,
  lateral lowest). Reasoning: affricate = stop+frication release,
  the = mark seats that compound manner entire.
FRICATIVES sharpened ^: s=^D sh=^E (place pitch), l-bar=^D,
  (lateral fricative low band), x=^F, (velar), h=^G, (glottal
  breath), hw=_G, (labialized breath flattened toward u).
  Voiced fricatives z zh gh = =D,,, =E,,, =F,,, : voicing mark in
  the sub band, reasoning: voiced frication sounds under its
  voiceless twin, never folded into it.
NASALS class A: m=A, n=a (place ascent, above the vowel
  drone). LIQUID l=B,.
GLIDES flattened: w=_B, (leans u), y=_a (leans i, front raised).
GLOTTAL ' = G,, : a chair entire in Dine, dropped by VALUE,
  seated here at the glottal class below h.
Foreign (r p c u, Spanish/English names) counted, never sounded.
Inputs: Young & Morgan orthography UTF-8. Processes: longest-match
chairs (tl' before tl before t). Outputs: ABC 2.1, stats.
Tolerances: roundtrip exact; unknown note hard-errors by name.
93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

from native_arm_core import NativeArm

# MECHANISM: vowel chairs generated quality x tone x nasalization.
# DOCTRINE: tone=register, nasalization=flattening; the audit's
# fold (a-acute/a-ogonek -> a) is exactly what this arm refuses.
_VOWELS = {}
for _q, _pitch, _acute, _ogonek in [
        ("a", "A", "á", "ą"), ("e", "B", "é", "ę"),
        ("i", "C", "í", "į"), ("o", "D", "ó", "ǫ")]:
    _VOWELS[_q] = f"{_pitch},,,"
    _VOWELS[_acute] = f"{_pitch},,"            # high tone rises
    _VOWELS[_ogonek] = f"_{_pitch},,,"         # nasal flattened
    _VOWELS[_ogonek + "́"] = f"_{_pitch},,"  # nasal + high

_CONSONANTS = {
    # stops: lenis mid / aspirated high / ejective low
    "b": "C", "d": "D", "g": "F",
    "t": "d", "k": "f",
    "t'": "D,", "k'": "F,",
    # affricates: = release mark, manner register
    "dz": "=D", "j": "=E", "dl": "=D,",
    "ts": "=d", "ch": "=e", "tł": "=d'",
    "ts'": "=D,,", "ch'": "=E,,", "tł'": "=D,,,,",
    # fricatives sharpened; voiced fricatives sub-band =
    "s": "^D", "sh": "^E", "ł": "^D,", "x": "^F,", "h": "^G,",
    "hw": "_G,",
    "z": "=D,,,", "zh": "=E,,,", "gh": "=F,,,",
    # nasals class A, liquid class B, glides flattened, glottal
    "m": "A,", "n": "a", "l": "B,",
    "w": "_B,", "y": "_a", "'": "G,,",
    # labialized velar kw: flattened velar, seated (VALUE dropped it)
    "kw": "_f", "ń": "a'",  # stressed-n dress seat
}

ARM = NativeArm("dine", "Dine Bizaad -- native arm",
                {**_VOWELS, **_CONSONANTS})

if __name__ == "__main__":
    raise SystemExit(ARM.cli())
# 93 -- Live, Love, and let Love, Live.
