#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Method of Science, Aim of Religion."
    -- the house motto, seated above every instrument this desk builds

QUECHUA (RUNA SIMI) -- NATIVE ARM -- phonology-native ABC arm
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

QUECHUA (Runa Simi), 28 Southern Quechua chairs as seated in the
audit (quechua_corpus.py Q28): three vowels a i u, five stop places
in three manners (plain/aspirated/ejective, the Aymara pattern
exactly -- sister tongues, same articulation grid, h seated as
glottal breath where Aymara seats j/x). w sounds entire (VALUE
dropped it). e/o in the witness are loans/Spanish dress: foreign,
counted, never sounded as native chairs (three-vowel seat).

KHIPU -- THE NON-ALPHABETIC SEAT, COURTED HONEST, CAN'T-SEAT:
khipu are knotted cords: knot type/position/colour carry decimal
numeric and categorical information; no phoneme inventory is
deciphered for any narrative layer (audit QQ-21--23), and no khipu
was fetched, handled, or reproduced for this build. A phonology-
native ABC arm requires a phonology; seating one on knots would
manufacture chairs the record does not carry. Reasoning: the
instrument's input spec (phoneme chairs) has no attested khipu
instance. Proof: corpus seat of record (witness is a tongue seat,
never a khipu seat entire); decipherment literature seats numeric
structure, not speech sounds. Lift: a deciphered, published
phonemic reading of a khipu layer, or a community-published
reading practice under open licence -- then chairs seat and this
arm extends. Until then khipu stands NOT-SEATED, marked, never
vanished, and no knot is sounded as a letter.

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
    'a': ('A,,', 'open vowel anchor'),
    'u': ('B,,', 'close back anchor'),
    'i': ('C,,', 'close front anchor -- a-u-i traversal, Aymara pattern'),
    'p': ('C', 'bilabial plain, place C'),
    't': ('D', 'alveolar plain, place D'),
    'ch': ('E', 'palatal affricate plain, place E'),
    'k': ('F', 'velar plain, place F'),
    'q': ('G', 'uvular plain, place G -- the chair Latin arms cannot seat'),
    'ph': ('c', 'bilabial aspirated: breath rises an octave'),
    'th': ('d', 'alveolar aspirated, high register'),
    'chh': ('e', 'palatal aspirated, high register'),
    'kh': ('f', 'velar aspirated, high register'),
    'qh': ('g', 'uvular aspirated, high register'),
    "p'": ('C,', 'bilabial ejective: glottal drive from below, low register'),
    "t'": ('D,', 'alveolar ejective, low register'),
    "ch'": ('E,', 'palatal ejective, low register'),
    "k'": ('F,', 'velar ejective, low register'),
    "q'": ('G,', 'uvular ejective, low register'),
    'm': ('A,', 'bilabial nasal, class A low'),
    'n': ('A', 'alveolar nasal, class A mid'),
    'ñ': ('a', 'palatal nasal, class A high'),
    'l': ('B,', 'alveolar lateral, class B low'),
    'll': ('B', 'palatal lateral, class B mid'),
    'r': ('b', 'alveolar tap, class B high'),
    's': ('^A,', 'alveolar fricative: sharpened A low, Aymara pattern'),
    'h': ('^a', 'glottal fricative: pure breath, sharpened a high'),
    'w': ('_B,', 'labial-velar glide leaning to u -- VALUE dropped it, here it sounds'),
    'y': ('_a', 'palatal glide leaning to i'),
}

ARM = NativeArm(
    name="quechua",
    title="Quechua (Runa Simi) -- native arm",
    chairs=CHAIRS,
    normalize=make_normalize(acute_fold={"á":"a","é":"e","í":"i","ó":"o","ú":"u","ý":"y"}, strip_diacritics_except='ñ'),
    dress="Southern Quechua unified orthography (qu-witness)",
)

# 93 -- Live, Love, and let Love, Live.
