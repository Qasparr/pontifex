#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Method of Science, Aim of Religion."
    -- the house motto, seated above every instrument this desk builds

GUARANI (AVAÑE'Ẽ) -- NATIVE ARM -- phonology-native ABC arm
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

GUARANI (Avañe'ẽ), achegety 33 chairs as seated in the audit
(guarani_corpus.py GT33). Six oral vowels a e i o u y (y = /ɨ/, the
central chair Latin arms fold or drop) each with a phonemic nasal
counterpart ã ẽ ĩ õ ũ ỹ: nasalization is NEVER folded -- oral anchor
plain, nasal anchor sharpened (^), same duration, because nasality
is resonance colour, not time. Prenasalized stops mb nd ng nt and
the nasalized fricative g̃ are chairs entire; puso (') is the
glottal stop, seated at the back of the mouth (G), not dropped as
VALUE dropped it. Acute stress marks fold to the vowel chair
(declared, counted): stress is not a chair distinction here.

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
    'a': ('A,,', 'open low vowel, first anchor of the sub-anchor drone'),
    'e': ('B,,', 'mid front vowel, second anchor'),
    'i': ('C,,', 'close front vowel, third anchor'),
    'o': ('D,,', 'mid back rounded vowel, fourth anchor'),
    'u': ('E,,', 'close back rounded vowel, fifth anchor'),
    'y': ('F,,', 'close central /ɨ/, sixth anchor -- its own chair, never folded to i or u'),
    'ã': ('^A,,', 'nasal a: sharpened anchor, nasalization sounded, never folded'),
    'ẽ': ('^B,,', 'nasal e: sharpened anchor'),
    'ĩ': ('^C,,', 'nasal i: sharpened anchor'),
    'õ': ('^D,,', 'nasal o: sharpened anchor'),
    'ũ': ('^E,,', 'nasal u: sharpened anchor'),
    'ỹ': ('^F,,', 'nasal /ɨ/: sharpened anchor'),
    'p': ('C', 'bilabial plain stop, place C mid register'),
    't': ('D', 'alveolar plain stop, place D'),
    'ch': ('E', 'palatal affricate /tʃ~ʃ/, place E'),
    'k': ('F', 'velar plain stop, place F'),
    "'": ('G', 'puso, glottal stop: backmost place G -- seated, VALUE dropped it'),
    'mb': ('^C', 'prenasalized bilabial: sharpened C, nasal onset inflection'),
    'nd': ('^D', 'prenasalized voiced alveolar: sharpened D'),
    'nt': ('_D', 'prenasalized voiceless alveolar: flattened D, parted from nd by voicing'),
    'ng': ('^F', 'prenasalized velar: sharpened F'),
    'g': ('_F', 'velar fricative/approximant /ɣ/: flattened F, continuant leaning from stop'),
    'g̃': ('^^F', 'nasalized velar fricative: double-sharp F, nasal colour on the continuant'),
    'j': ('^E', 'palatal fricative/affricate voiced: sharpened E'),
    'h': ('^G,', 'glottal fricative: sharpened G low, breath below the glottal stop seat'),
    'v': ('_C', 'labiodental fricative: flattened C, labial continuant'),
    's': ('_D,', 'alveolar fricative: flattened D low, parted from nt by register'),
    'm': ('A,', 'bilabial nasal, class A low'),
    'n': ('A', 'alveolar nasal, class A mid'),
    'ñ': ('a', 'palatal nasal, class A high -- register climbs front-to-back'),
    'l': ('B,', 'lateral liquid, class B low'),
    'r': ('B', 'alveolar tap, class B mid'),
    'rr': ('b', 'alveolar trill: class B high, vibrant series ascent over the tap'),
}

ARM = NativeArm(
    name="guarani",
    title="Guarani (Avañe'ẽ) -- native arm",
    chairs=CHAIRS,
    normalize=make_normalize(acute_fold={"á":"a","é":"e","í":"i","ó":"o","ú":"u","ý":"y"}),
    dress="achegety unified orthography (gn-witness)",
)

# 93 -- Live, Love, and let Love, Live.
