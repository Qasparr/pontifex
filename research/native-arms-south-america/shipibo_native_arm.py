#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Method of Science, Aim of Religion."
    -- the house motto, seated above every instrument this desk builds

SHIPIBO-KONIBO -- NATIVE ARM -- phonology-native ABC arm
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

SHIPIBO-KONIBO, 19 official chairs as seated in the audit
(amazonian_corpus.py SHI19). Four vowel chairs a e i o in the seated official inventory (no u chair). ts alveolar
affricate and ch palatal affricate are distinct chairs; x is the
retroflex fricative /ʂ/, seated double-sharp against sh /ʃ/ --
place curled further back, inflection doubled. j is glottal /h/.
b voiced bilabial flattened against p. Nasalization: the seated
ASJP dress carries no nasal-vowel chairs; none invented (same
can't-seat axis and lift as Yanomami). VALUE dropped j and w;
both sound here.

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
    'p': ('C', 'bilabial voiceless stop, place C'),
    'b': ('_C', 'voiced bilabial: flattened C, voicing inflection'),
    't': ('D', 'alveolar stop, place D'),
    'ts': ('^D', 'alveolar affricate: sharpened D, frication release'),
    'ch': ('E', 'palatal affricate, place E'),
    'k': ('F', 'velar stop, place F'),
    's': ('^D,', 'alveolar fricative: sharpened D low'),
    'sh': ('^E,', 'postalveolar fricative /ʃ/: sharpened E low'),
    'x': ('^^E,', 'retroflex fricative /ʂ/: double-sharp E low, place curled back'),
    'j': ('^G,', 'glottal fricative /h/: sharpened G low -- VALUE dropped it'),
    'm': ('A,', 'bilabial nasal, class A low'),
    'n': ('A', 'alveolar nasal, class A mid'),
    'r': ('B', 'tap liquid, class B mid'),
    'w': ('_B,', 'labial-velar glide -- VALUE dropped it'),
    'y': ('_a', 'palatal glide leaning to i'),
}

ARM = NativeArm(
    name="shipibo",
    title="Shipibo-Konibo -- native arm",
    chairs=CHAIRS,
    normalize=make_normalize(),
    dress="official alphabet / ASJP dress converted (declared)",
)

# 93 -- Live, Love, and let Love, Live.
