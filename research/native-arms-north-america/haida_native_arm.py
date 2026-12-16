#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
HAIDA NATIVE ARM -- phonology-native ABC for Haida (Northern seat)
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
Who: founder order 2026-12-16. What: native arm for the Lachler
Northern Haida letter court (40 chairs: 8 vowel + 32 consonant),
replacing ORDER/VALUE wordlist readings (both UNBUILT, phrase 0).
Where: seated lawful corpus = 199 CC BY-SA lemma titles, wordlist
boundary printed; lemma dress parts from Lachler dress (acute
stress, uvular variants) and both seats print, never merged.
Restricted crest/ceremonial gate stands uncrossed.
Why/How: ejective series beside voiced stops, uvular nasal n-tilde
and its ejective twin, dental/uvular fricatives no Latin bank
seats, vowel length as alphabet chairs.

THE MAP (reasoning inline)
--------------------------
VOWELS a=A e=B i=C u=E sub-anchor ,,, (no o mother; u takes the
  back-close seat E); long aa/ee/ii/uu duration 2; stressed acute
  sharpened (^A,,,; a-acute-a = ^A,,,2) -- length and stress
  never folded.
VOICED/LENIS mid: b=C d=D g=F j==E affricate, dl==D, lateral
  low band. ASPIRATED high: k=f ch==e tl==d' lateral highest.
EJECTIVE low: p'=C,, t'=D,, k'=F,, ts'==D,, tl'==D,,,.
  Reasoning: p/t seat only as ejectives in this inventory --
  the gap prints in the map, not filled by invention.
FRICATIVES sharpened: s=^D, hl=^D,, lateral, x=^F, velar,
  c-cedilla=^G, uvular, h=^G,, glottal, thorn=^C, dental;
  voiced eth==C,,, y-acute==F,,, voicing mark sub band.
NASALS m=A,, n=A, ng=A velar ascent; n-tilde=_A uvular nasal
  flattened, n-tilde'=_A, its ejective twin low -- the pair no
  other arm in this leg seats.
LIQUID l=B,, glottalized 'l=B,,,, low band. GLIDES w=_B, y=_a.
GLOTTAL '=G,, entire.
CORPUS DRESS variants seated distinct: g-circumflex==G, voiced
  uvular, k-underdot=g uvular aspirated, g-underbar=G uvular
  plain, x-underbar=^g, x-circumflex=^G' uvular fricative dress.
Inputs: Lachler/lemma orthography UTF-8. Processes: longest-match
('l, tl', vowel length/stress before singles). Outputs: ABC,
stats. Tolerances: roundtrip exact; foreign counted.
93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

from native_arm_core import NativeArm

_CONSONANTS = {
    # voiced/lenis mid, aspirated high, ejective low
    "b": "C", "d": "D", "g": "F", "j": "=E", "dl": "=D,",
    "k": "f", "ch": "=e", "tl": "=d'",
    "p'": "C,,", "t'": "D,,", "k'": "F,,", "ts'": "=D,,",
    "tl'": "=D,,,",
    # fricatives sharpened; voiced sub-band =
    "s": "^D,", "hl": "^D,,", "x": "^F,", "ç": "^G,", "h": "^G,,",
    "þ": "^C,", "ð": "=C,,,", "ý": "=F,,,",
    # nasals class A + uvular pair flattened
    "m": "A,,", "n": "A,", "ng": "A", "ñ": "_A", "ñ'": "_A,",
    # liquid, glottalized liquid, glides, glottal
    "l": "B,,", "'l": "B,,,,", "w": "_B,", "y": "_a", "'": "G,,",
    # corpus dress variants, distinct bands
    "ĝ": "=G,", "ḵ": "g", "g̱": "G", "x̱": "^g,", "x̂": "^G'",
    "p": "c", "t": "d",  # plain dress seats, aspirated band
}

# MECHANISM: vowel chairs quality x length x stress, generated.
# DOCTRINE: length=duration, stress=sharpening, never folded.
_VOWELS = {}
for _q, _pitch, _acute in [("a", "A", "á"), ("e", "B", "é"),
                           ("i", "C", "í"), ("u", "E", "ú")]:
    _VOWELS[_q] = f"{_pitch},,,"
    _VOWELS[_q * 2] = f"{_pitch},,,2"
    _VOWELS[_acute] = f"^{_pitch},,,"
    _VOWELS[_acute + _q] = f"^{_pitch},,,2"

ARM = NativeArm("haida", "Haida -- native arm",
                {**_VOWELS, **_CONSONANTS})

if __name__ == "__main__":
    raise SystemExit(ARM.cli())
# 93 -- Live, Love, and let Love, Live.
