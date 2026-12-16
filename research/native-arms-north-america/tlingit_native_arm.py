#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
TLINGIT NATIVE ARM -- phonology-native ABC for Lingit
====================================================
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
Who: founder order 2026-12-16. What: native arm for the Tlingit
inventory court (core 42 + marginal 5, vowels 4 x length, tone by
dialect), replacing ORDER/VALUE wordlist readings (both UNBUILT,
phrase 0 -- titles are not prose; tlingit-haida-mikmaq/
ABC-ANALYSIS.md). Where: seated lawful corpus = 613 CC BY-SA lemma
titles, wordlist boundary printed entire. Restricted crest/
ceremonial gate (at.oow property) stands uncrossed, unredrawn.
Why/How: the largest laryngeal architecture in the leg --
unaspirated/aspirated/ejective at five places, labialization,
ejective fricatives (14 ejectives, gap sh' only). Place, manner,
labialization, frication each take an axis; nothing folds.

THE MAP (reasoning inline)
--------------------------
PLACE pitch: alveolar D, palatal E, velar F, uvular G, glottal G
  low band, labial C (marginal m only -- the gap is the tongue's).
MANNER register: unaspirated mid, aspirated high, ejective low.
AFFRICATE = release mark; lateral series low/highest bands
  (dl==D, tl==d', tl'==D,,,). LABIALIZED flattened _ (gw=_F,
  kw=_f, k'w=_F,, ... lips lean toward u at every manner).
FRICATIVES sharpened ^: s=^D, l/ł lateral fricative ^D,,/^d,,
  (two dress seats, distinct bands, never folded), sh=^E, x=^F,
  xw=^F' labialized raised band, x-bar=^G, x-bar-w=^G', h=^G,,.
EJECTIVE FRICATIVES low sharpened: s'=^D,, l'=^D,,, x'=^F,,
  x'w=^F,,, x-bar'=^G,,, x-bar'w=^G,,,,.
SONORANTS n=A, y=_a w=_B,. MARGINAL seated entire: .w=_G,,,,
  hw=_G, m=A,, ll=B, y-diaeresis=_a, -- marginal is a seat,
  not a deletion. GLOTTAL .=G,,, below the ejective band.
CORPUS DRESS variants seated distinct: kh/kh'/kh'w (uvular
  dress), dł (dl dress), s-hacek (sh dress) -- counted in stats.
VOWELS a=A e=B i=C o=D u=E sub-anchor ,,,, (below every
  consonant band); long doubled = duration 2; high tone acute
  register ,,,; grave flattened;
  circumflex sharpened (falling seat); ei/e-acute-i diphthong
  chairs duration 2. Tone and length never folded.
Inputs: popular orthography UTF-8. Processes: longest-match
(k'w, x-bar'w, vowel-length/tone chairs before singles).
Outputs: ABC, stats. Tolerances: roundtrip exact on chairs;
foreign counted, never sounded.
93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

from native_arm_core import NativeArm

_CONSONANTS = {
    # unaspirated mid: place pitch, affricate =, labialized _
    "d": "D", "dz": "=D", "dl": "=D,", "j": "=E",
    "g": "F", "gw": "_F", "g̱": "G", "g̱w": "_G", ".": "G,,,",
    # aspirated high
    "t": "d", "ts": "=d", "tl": "=d'", "ch": "=e",
    "k": "f", "kw": "_f", "ḵ": "g", "ḵw": "_g",
    # ejective low
    "t'": "D,,", "ts'": "=D,,", "tl'": "=D,,,", "ch'": "=E,,",
    "k'": "F,,", "k'w": "_F,,", "ḵ'": "G,,", "ḵ'w": "_G,,",
    # fricatives sharpened; labialized raised band
    "s": "^D,", "l": "^D,,", "ł": "^d,,", "sh": "^E,",
    "x": "^F,", "xw": "^F'", "x̱": "^G,", "x̱w": "^G'", "h": "^G,,",
    # ejective fricatives low sharpened
    "s'": "^D,,,", "l'": "^D,,,,", "ł'": "^d,,,",
    "x'": "^F,,", "x'w": "^F,,,", "x̱'": "^G,,,", "x̱'w": "^G,,,,",
    # sonorants + marginal seats entire
    "n": "A,", "y": "_a", "w": "_B,",
    ".w": "_G,,,,", "hw": "_G,", "m": "A,,", "ll": "B,", "ÿ": "_a,",
    # corpus dress variants, distinct bands
    "kh": "G'", "kh'": "G''", "kh'w": "_G''", "dł": "=d,",
    "š": "^e,", "xh": "^g,", "xh'": "^g,,",
    "ḻ": "^d,,,,", "y̱": "_a,,",
}

# MECHANISM: vowel chairs quality x length x tone, generated.
# DOCTRINE: length=duration, high tone=register rise, grave=
# flattening, circumflex=sharpening; no mark folds into another.
_VOWELS = {}
for _q, _pitch, _acute, _grave, _circ in [
        ("a", "A", "á", "à", "â"), ("e", "B", "é", "è", "ê"),
        ("i", "C", "í", "ì", "î"), ("o", "D", "ó", "ò", "ô"),
        ("u", "E", "ú", "ù", "û")]:
    _VOWELS[_q] = f"{_pitch},,,,"
    _VOWELS[_q * 2] = f"{_pitch},,,,2"
    _VOWELS[_acute] = f"{_pitch},,,"
    _VOWELS[_acute + _q] = f"{_pitch},,,2"
    _VOWELS[_grave] = f"_{_pitch},,,,,"
    _VOWELS[_circ] = f"^{_pitch},,,,,"
_VOWELS["ei"] = "=B,,,,2"    # diphthong seat, duration held
_VOWELS["éi"] = "=B,,,2"     # high-tone diphthong

ARM = NativeArm("tlingit", "Tlingit (Lingit) -- native arm",
                {**_VOWELS, **_CONSONANTS})

if __name__ == "__main__":
    raise SystemExit(ARM.cli())
# 93 -- Live, Love, and let Love, Live.
