#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Method of Science, Aim of Religion."
    -- the house motto, seated above every instrument this desk builds

YANOMAMI -- NATIVE ARM -- phonology-native ABC arm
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

YANOMAMI, 19 chairs as seated in the audit (amazonian_corpus.py
YAN18 incl. witness f). Six vowels a e ë i o u (ë = central /ə/).
th is the aspirated alveolar, seated high register (breath rises).
CAN'T-SEAT AXIS, PRINTED: nasalization is phonemic in Yanomami
varieties, but the seated ASJP/Wiktionary dress folded nasal marks
before this desk received it (audit fold() strips combining marks);
the arm cannot recover what the seat folded and does not invent it.
Lift: a nasal-marked corpus in practical orthography under open
licence -- then nasal chairs seat as sharpened anchors, Guarani
pattern. ASJP code dress converts in the battery loader, declared.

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
    'ë': ('F,,', 'central /ə/ anchor, its own chair'),
    'p': ('C', 'bilabial stop, place C'),
    't': ('D', 'alveolar stop, place D'),
    'th': ('d', 'aspirated alveolar: breath rises, high register'),
    'k': ('F', 'velar stop, place F'),
    'f': ('^C,', 'labiodental fricative (witness chair): sharpened C low'),
    's': ('^D,', 'alveolar fricative: sharpened D low'),
    'sh': ('^E,', 'postalveolar fricative: sharpened E low'),
    'h': ('^G,', 'glottal fricative: sharpened G low'),
    'm': ('A,', 'bilabial nasal, class A low'),
    'n': ('A', 'alveolar nasal, class A mid'),
    'r': ('B', 'tap liquid, class B mid'),
    'w': ('_B,', 'labial-velar glide -- VALUE dropped it'),
    'y': ('_a', 'palatal glide leaning to i'),
}

ARM = NativeArm(
    name="yanomami",
    title="Yanomami -- native arm",
    chairs=CHAIRS,
    normalize=make_normalize(),
    dress="ASJP/Wiktionary dress converted (declared)",
)

# 93 -- Live, Love, and let Love, Live.
