#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Method of Science, Aim of Religion."
    -- the house motto, seated above every instrument this desk builds

SELK'NAM -- NATIVE ARM -- phonology-native ABC arm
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

SELK'NAM, attested-grapheme seat from the audit's published-
record wordlist units only. Restricted gate held entire: Hain
material bounded to published ethnography at public-description
level; no operative, initiatory, or restricted detail seated,
reconstructed, or performed. Descendant community living
(recognised Chile Law 21.606, 2023); 'extinct' names a language-
transmission seat only, never a people. Ejective/glottal series
folded in transliteration -- can't-seat axis and lift as
Tehuelche module. Instrument on attested inventory; composition
at wordlist scale only.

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
    'p': ('C', 'bilabial stop, place C'),
    't': ('D', 'alveolar stop, place D'),
    'ch': ('E', 'palatal affricate, place E'),
    'k': ('F', 'velar stop, place F'),
    's': ('^D,', 'alveolar fricative: sharpened D low'),
    'h': ('^G,', 'glottal fricative: sharpened G low'),
    'm': ('A,', 'bilabial nasal, class A low'),
    'n': ('A', 'alveolar nasal, class A mid'),
    'l': ('B,', 'lateral, class B low'),
    'r': ('B', 'tap liquid, class B mid'),
    'w': ('_B,', 'labial-velar glide, flattened B low'),
}

ARM = NativeArm(
    name="selknam",
    title="Selk'nam -- native arm",
    chairs=CHAIRS,
    normalize=make_normalize(),
    dress="published-record transliteration (wordlist seat)",
)

# 93 -- Live, Love, and let Love, Live.
