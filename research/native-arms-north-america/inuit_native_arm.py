#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
INUIT NATIVE ARMS -- phonology-native ABC, syllabics (ike) + Roman (kal)
=======================================================================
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
Who: founder order 2026-12-16. What: native arms replacing ORDER-15
and VALUE Agrippa (both UNBUILT, 27,743 notes) and the Latin filter
whose A-flood (75.1%) manufactured BUILT at 6 units
(inuit-yupik/ABC-ANALYSIS.md). Where: seated lawful corpus = UDHR
Eastern Canadian Inuktitut syllabics (ike) + UDHR Greenlandic Roman
(kal), one text two scripts. Two arms, one grammar: the script
seats part because one token cannot sound two scripts honestly.
CAN'T-SEATS: Yup'ik and Unangan arms NOT-SEATED -- reasoning, the
leg seats no Yup'ik/Unangan inventory or running corpus (published
lists only, IU-13/14/30/31); proof, corpus seat II prints the gap;
lift, holder-published inventory + open text seated whole.
Restricted/shamanic gate stands uncrossed.
Why/How: three mothers i u a with phonemic length, consonant
length (geminates, nng), uvular series q/r/ng -- the chairs the
Latin filter silenced entire.

THE MAP (reasoning inline)
--------------------------
IKE SYLLABICS: glyph = onset row x vowel orientation, sounded as
the chart seats it. Vowel pitch i=C u=E a=A (front-close, back-
close, open traversal), dotted twin = duration 2 (length held).
Onset band (accidental+register): vowel-only ,,, drone; m ,,_
n ,_ ng mid_ nng lower_ (nasals flattened, place ascent, geminate
nng raised a band); l ,, liquid; j ,= palatal glide; v ,,= labial
approximant; r ,^ uvular fricative sharpened; s high^, lh highest^
(lateral fricative); stops plain, register by place ascent
p , / t mid / k high / q highest (uvular at the back, highest
seat); g high= voiced velar fricative under k. Finals (no vowel)
sound at pitch G in their onset band -- a chair with no mother
under the chart, as Cherokee bare s.
KAL ROMAN: vowels sub-anchor ,,, a=A e=B i=C o=D u=E, doubled =
duration 2. Reasoning: e/o are the lowered allophones of i/u
before uvulars, seated as own chairs, never folded into i/u --
the orthography distinguishes them and so does the arm.
Consonants place=pitch: p=C t=D k=F q=G stops mid; s=^D, r=^G,
fricatives sharpened (r uvular); ts==D affricate release;
m=A,, n=A, ng=A nasals class A place ascent; l=B,, liquid;
j=_a glide flattened; v==C, g==F,,, voiced fricatives
  sub band;
f=^C, labial fricative. GEMINATES pp tt kk qq mm nn ss ll ff rr
and nng = duration 2 of the single chair: consonant length is
phonemic and sounds as time, never folded.
Inputs: ike syllabics / kal Roman UTF-8. Processes: glyph chairs
(ike), longest-match roman chairs (kal). Outputs: ABC, stats.
Tolerances: roundtrip exact per script; foreign counted.
93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

from native_arm_core import NativeArm

# --- ike syllabics ---------------------------------------------------
# MECHANISM: rows as seated in inuit_corpus.py ROWS + nng row the
# corpus itself carries (46+2+8 glyphs the audit chart missed --
# counted here, seated here, marked never vanished).
_IKE_ROWS = [
    ("", "ᐃᐄᐅᐆᐊᐋ", ""), ("p", "ᐱᐲᐳᐴᐸᐹ", "ᑉ"),
    ("t", "ᑎᑏᑐᑑᑕᑖ", "ᑦ"), ("k", "ᑭᑮᑯᑰᑲᑳ", "ᒃ"),
    ("g", "ᒋᒌᒍᒎᒐᒑ", "ᒡ"), ("m", "ᒥᒦᒧᒨᒪᒫ", "ᒻ"),
    ("n", "ᓂᓃᓄᓅᓇᓈ", "ᓐ"), ("s", "ᓯᓰᓱᓲᓴᓵ", "ᔅ"),
    ("l", "ᓕᓖᓗᓘᓚᓛ", "ᓪ"), ("j", "ᔨᔩᔪᔫᔭᔮ", "ᔾ"),
    ("v", "ᕕᕖᕗᕘᕙᕚ", "ᕝ"), ("r", "ᕆᕇᕈᕉᕋᕌ", "ᕐ"),
    ("q", "ᕿᖀᖁᖂᖃᖄ", "ᖅ"), ("ng", "ᖏᖐᖑᖒᖓᖔ", "ᖕ"),
    ("lh", "ᖠᖡᖢᖣᖤᖥ", "ᖦ"), ("nng", "ᙱᙲᙳᙴᙵᙶ", "ᖖ"),
]
_IKE_VOWEL = [("C", ""), ("C", "2"), ("E", ""), ("E", "2"),
              ("A", ""), ("A", "2")]  # i ii u uu a aa
_IKE_BAND = {  # onset -> (accidental, register), reasoning above
    "": ("", ",,,"), "m": ("_", ",,"), "n": ("_", ","),
    "ng": ("_", ""), "nng": ("_", "'"), "l": ("", ",,"),
    "j": ("=", ","), "v": ("=", ",,"), "r": ("^", ","),
    "s": ("^", "'"), "lh": ("^", "''"),
    "p": ("", ","), "t": ("", ""), "k": ("", "'"), "q": ("", "''"),
    "g": ("=", "'"),
}


def _ike_chairs():
    chairs = {}
    for onset, glyphs, final in _IKE_ROWS:
        acc, reg = _IKE_BAND[onset]
        for glyph, (pitch, dur) in zip(glyphs, _IKE_VOWEL):
            chairs[glyph] = f"{acc}{pitch}{reg}{dur}"
        if final:
            chairs[final] = f"{acc}G{reg}"
    return chairs


# --- kal Roman -------------------------------------------------------
_KAL_SINGLE = {
    "a": "A,,,", "e": "B,,,", "i": "C,,,", "o": "D,,,", "u": "E,,,",
    "p": "C", "t": "D", "k": "F", "q": "G",
    "s": "^D,", "r": "^G,", "f": "^C,", "v": "=C,", "ts": "=D",
    "m": "A,,", "n": "A,", "ng": "A", "l": "B,,", "j": "_a",
    "g": "=F,,,",  # voiced velar fricative, sub band
}
# Geminate/long chairs: duration 2 of the single (length as time).
_KAL_LONG = {c * 2: n + "2" for c, n in _KAL_SINGLE.items()
             if c in "aeioupt kqsmnlfrg".replace(" ", "")}
_KAL_LONG["nng"] = "A2"  # long velar nasal, duration seat

ARM_IKE = NativeArm("inuit-ike",
                    "Inuktitut syllabics (ike) -- native arm",
                    _ike_chairs())
ARM_KAL = NativeArm("inuit-kal",
                    "Greenlandic Roman (kal) -- native arm",
                    {**_KAL_SINGLE, **_KAL_LONG})
ARMS = {"inuit-ike": ARM_IKE, "inuit-kal": ARM_KAL}
ARM = ARM_IKE

if __name__ == "__main__":
    raise SystemExit(ARM.cli())
# 93 -- Live, Love, and let Love, Live.
