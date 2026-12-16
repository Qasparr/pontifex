#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
CHEROKEE NATIVE ARM -- phonology-native ABC for the Sequoyah syllabary
=====================================================================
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
Who: founder order 2026-12-16, North America leg. What: native arm
replacing ORDER-85 dealt mod7 and VALUE Agrippa-on-transliteration
(both UNBUILT, 508,406 notes; cherokee-syllabary/ABC-ANALYSIS.md).
Where: seated corpus = 1860 New Testament entire (PD), 85 modern
chairs present, mv 0. Why: the syllabary IS a phonology chart --
onset rows x vowel columns -- so the arm sounds the chart itself.
How: vowel column -> pitch class; onset row -> register+accidental
band; every one of 86 chairs (85 modern + archaic mv) seated.

THE MAP (reasoning inline, 777 law)
-----------------------------------
VOWEL COLUMN = pitch class, the six mothers in chart order:
  a=A  e=B  i=C  o=D  u=E  v=F
  Reasoning: v is the nasalized central vowel /a-tilde-schwa/, a
  sixth mother no Latin bank seats; she takes her own class F,
  nasalization never folded into a.
ONSET ROW = register band + accidental, sonority height:
  vowel-only  ,,, plain   sub-anchor drone, no onset above it
  l           ,,  plain   liquid seat
  m           ,,  _       nasal flattened (bilabial)
  w           ,,  =       labial glide, marked seat beside m
  y           ,   plain   palatal glide, raised toward i
  n           ,   _       nasal flattened, alveolar above m
  h           ,   ^       breath fricative sharpened
  d (=/t/)    ,,, =       unaspirated alveolar stop, low band
  t (=/t-h/)  ,,, ^       aspirated twin sharpened by breath
  dl          ,   =       unaspirated lateral affricate (= release)
  tl          mid =       aspirated lateral affricate rises a band
  ts          high =      aspirated alveolar affricate highest band
  s           high ^      fricative sharpened, high band
  g (=/k/)    mid plain   velar stop plain seat
  k (ka only) mid ^       the aspirated-ka sign, sharpened
  qu (=/kw/)  mid _       labialized velar flattened toward u
  Reasoning: manner contrasts the syllabary actually seats
  (d/t, dl/tl aspiration; s frication; qu labialization; m/n
  nasal place) each take an axis; nothing is dealt mod anything.
SPECIALS: bare s (no vowel, commonest sign entire, 35,065) = ^G,,
  fricative class G below the vowel classes, reasoning: a chair
  with no mother sounds under the chart. hna/nah (n-row a-column
  variants) = _A' / _a, nasal band raised, distinct chairs.
  mv (archaic 86th, 0 in 1860 print) = _F,, by the m-row rule
  entire -- seated in the instrument, absent in the corpus,
  both printed.
BOUNDARY (can't-seat inside the arm): Cherokee phonemic tone and
vowel length are NOT written in the syllabary; no arm can recover
them from this corpus. Reasoning: the orthography seats no tone/
length chair. Proof: audit corpus seat counts syllables only;
1860 print carries no tone marks. Lift: a tone-marked Cherokee
corpus seated lawful (e.g. holder-published linguistic text)
would seat tone as register/sharpening without moving this map.
Case: Unicode lowercase Cherokee (Supplement) folds to the upper
chair, counted; 1860 corpus has 0 lowercase.
Inputs: syllabary UTF-8. Processes: glyph = chair, longest match
trivially exact. Outputs: ABC 2.1, stats. Tolerances: roundtrip
exact on chair sequence; foreign counted, never sounded.
93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

import unicodedata

from native_arm_core import NativeArm

# MECHANISM: chart built from Unicode order U+13A0..U+13F5, names
# give transliteration; onset = translit minus vowel column.
# DOCTRINE: the chart is the phonology; we sound rows x columns.
_VOWEL_PITCH = {"a": "A", "e": "B", "i": "C", "o": "D", "u": "E",
                "v": "F"}
# onset -> (accidental, register suffix) with reasoning in header.
_ONSET_BAND = {
    "": ("", ",,,"),      # vowel-only drone
    "l": ("", ",,"),      # liquid
    "m": ("_", ",,"),     # bilabial nasal flattened
    "w": ("=", ",,"),     # labial glide marked seat
    "y": ("", ","),       # palatal glide raised
    "n": ("_", ","),      # alveolar nasal, place ascent over m
    "h": ("^", ","),      # breath sharpened
    "d": ("=", ",,,"),    # /t/ unaspirated, low band
    "t": ("^", ",,,"),    # /t-h/ aspirated sharpened
    "dl": ("=", ","),     # lateral affricate unaspirated
    "tl": ("=", ""),      # lateral affricate aspirated, band up
    "ts": ("=", "'"),     # alveolar affricate aspirated, highest
    "s": ("^", "'"),      # fricative sharpened high
    "g": ("", ""),        # /k/ plain mid
    "k": ("^", ""),       # ka, aspirated sign sharpened
    "qu": ("_", ""),      # /kw/ labialized flattened
}


def _build_chairs():
    chairs = {}
    for code in range(0x13A0, 0x13F6):  # 85 modern + mv archaic
        glyph = chr(code)
        trans = unicodedata.name(glyph).replace(
            "CHEROKEE LETTER ", "").lower()
        if trans == "s":        # bare s, no vowel mother
            chairs[glyph] = "^G,,"
        elif trans == "hna":    # n-row variant, raised nasal band
            chairs[glyph] = "_A'"
        elif trans == "nah":    # n-row variant, high nasal band
            chairs[glyph] = "_a"
        elif trans == "mv":     # m-row rule entire: _ + F + ,,
            chairs[glyph] = "_F,,"
        else:
            onset, vowel = trans[:-1], trans[-1]
            acc, reg = _ONSET_BAND[onset]
            chairs[glyph] = f"{acc}{_VOWEL_PITCH[vowel]}{reg}"
    return chairs


def _normalize(text):
    """Fold Supplement lowercase to upper chairs, counted."""
    text = unicodedata.normalize("NFC", text)
    count = 0
    out = []
    for ch in text:
        if 0xAB70 <= ord(ch) <= 0xABBF:  # Cherokee Supplement
            out.append(chr(ord(ch) - 0xAB70 + 0x13A0)
                       if ord(ch) - 0xAB70 < 86 else ch)
            count += 1
        else:
            out.append(ch)
    return "".join(out), count


ARM = NativeArm("cherokee",
                "Cherokee syllabary -- native arm",
                _build_chairs(), normalize=_normalize)

if __name__ == "__main__":
    raise SystemExit(ARM.cli())
# 93 -- Live, Love, and let Love, Live.
