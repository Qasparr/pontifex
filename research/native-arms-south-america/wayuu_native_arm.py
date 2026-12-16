#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Method of Science, Aim of Religion."
    -- the house motto, seated above every instrument this desk builds

WAYUU (WAYUUNAIKI) -- NATIVE ARM -- phonology-native ABC arm
======================================================================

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

Scientific Illuminism: every chair assignment below carries its
reasoning inline (the 777 law); the mapping is CONSTRUCTED, the
inventory is seated as declared, counts are DERIVED by running it.

WAYUU (Wayuunaiki), 20 ALIV chairs as seated in the audit
(wayuu_corpus.py WA20) plus the length axis the audit counted but
the old arms folded: vowel length is phonemic in Wayuunaiki and
written double (aa ee ii oo uu üü) -- seated here as long chairs,
same anchor, duration 2, never folded into the short chair. Six
vowels a e i o u ü (ü = /ɨ/). The glottal chair (') is a phoneme,
seated at G; VALUE dropped it and w both. Acute stress folds
(declared, counted).

Inputs:     UTF-8 text in the dress declared below.
Processes:  normalize (declared, counted) -> longest-match chair
            tokenization -> place/manner/register/duration map ->
            barline per word, M:none.
Outputs:    ABC 2.1 tune, exact decode, stats (engine).
Tolerances: roundtrip EXACT or the tests fail; foreign glyphs
            counted and reported, never sounded, never vanished.
            Instrument BUILT != composition BUILT (battery courts
            in battery_native.py, frozen criteria, honest verdict).

93 -- Live, Love, and let Love, Live.
"""
from native_arm_engine import NativeArm, make_normalize

# MECHANISM: chair -> (ABC note, reasoning). DOCTRINE: place carries
# pitch class, manner carries register/accidental, phonemic length
# carries duration, nasalization carries the sharpened anchor --
# the tongue's own axes, not dictionary seat (ORDER mod7) and not a
# Latin value bank (VALUE/Agrippa). No chair dropped to fit.
CHAIRS = {
    'a': ('A,,', 'open anchor'),
    'e': ('B,,', 'mid front anchor'),
    'i': ('C,,', 'close front anchor'),
    'o': ('D,,', 'mid back anchor'),
    'u': ('E,,', 'close back anchor'),
    'ü': ('F,,', 'close central /ɨ/ anchor'),
    'aa': ('A,,2', 'long a: same anchor held twice -- length is duration, never folded'),
    'ee': ('B,,2', 'long e, duration 2'),
    'ii': ('C,,2', 'long i, duration 2'),
    'oo': ('D,,2', 'long o, duration 2'),
    'uu': ('E,,2', 'long u, duration 2'),
    'üü': ('F,,2', 'long /ɨ/, duration 2'),
    'p': ('C', 'bilabial stop, place C'),
    't': ('D', 'alveolar stop, place D'),
    'ch': ('E', 'palatal affricate, place E'),
    'k': ('F', 'velar stop, place F'),
    "'": ('G', 'glottal stop, backmost place G -- seated, VALUE dropped it'),
    's': ('^D,', 'alveolar fricative: sharpened D low'),
    'sh': ('^E,', 'postalveolar fricative: sharpened E low'),
    'j': ('^G,', 'glottal fricative /h/: sharpened G low, breath below glottal seat'),
    'm': ('A,', 'bilabial nasal, class A low'),
    'n': ('A', 'alveolar nasal, class A mid'),
    'l': ('B,', 'lateral, class B low'),
    'r': ('B', 'tap/trill liquid, class B mid'),
    'w': ('_B,', 'labial-velar glide leaning to u -- VALUE dropped it'),
    'y': ('_a', 'palatal glide leaning to i'),
}

ARM = NativeArm(
    name="wayuu",
    title="Wayuu (Wayuunaiki) -- native arm",
    chairs=CHAIRS,
    normalize=make_normalize(acute_fold={"á":"a","é":"e","í":"i","ó":"o","ú":"u","ý":"y"}),
    dress="ALIV orthography (guc-witness)",
)

# 93 -- Live, Love, and let Love, Live.
