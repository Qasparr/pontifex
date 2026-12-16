#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Method of Science, Aim of Religion."
    -- the house motto, seated above every instrument this desk builds

MUISCA (MUYSCCUBUN) -- NATIVE ARM -- phonology-native ABC arm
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

MUISCA (Muysccubun), colonial-dress seat: the audit's 19 grapheme
chairs (muisca_corpus.py CHAIRS) plus the two colonial digraphs
ch /tʃ/ and qu /k/ seated as single chairs, because sounding them
as letter pairs was the old arms' parting. Six vowels a e i o u y
(y = Lugo's seat for /ɨ/). c and qu are allographs of /k/ parted
by the following vowel in colonial spelling: same pitch class F,
accidental marks the allograph, so roundtrip stays exact on the
grapheme record. PARTING PRINTED: Muisca is extinct as a spoken
tongue; this inventory is DERIVED from colonial graphemes, not
seated from speakers -- instrument built on the record that
exists, phonology courted at grapheme tier, never upgraded.
Lugo 1619 units are Spanish-heavy grammar dress (audit seat);
foreign/Spanish letters in chair dress sound as chairs -- the
battery verdict is scoped to that seat and printed so.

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
    'y': ('F,,', "/ɨ/ anchor, Lugo's inverse-ipsilon seat"),
    'p': ('C', 'bilabial stop, place C'),
    'b': ('^C', 'voiced bilabial: sharpened C'),
    'v': ('_C', 'labiodental/β allograph: flattened C, continuant kin of b'),
    't': ('D', 'alveolar stop, place D'),
    'ch': ('E', 'palatal affricate digraph, one chair, place E'),
    'c': ('F', 'velar stop allograph (before a/o/u), place F'),
    'qu': ('_F,', 'velar stop digraph allograph (before e/i): flattened F low, grapheme-faithful'),
    'g': ('_F', 'voiced velar: flattened F'),
    's': ('^D,', 'alveolar fricative: sharpened D low'),
    'z': ('^D', 'colonial z, affricate /ts/ seat: sharpened D'),
    'x': ('^E,', 'postalveolar fricative seat: sharpened E low'),
    'h': ('^G,', 'glottal/aspirate seat: sharpened G low'),
    'm': ('A,', 'bilabial nasal, class A low'),
    'n': ('A', 'alveolar nasal, class A mid'),
}

ARM = NativeArm(
    name="muisca",
    title="Muisca (Muysccubun) -- native arm",
    chairs=CHAIRS,
    normalize=make_normalize(strip_diacritics_except=''),
    dress="colonial grapheme dress (Lugo 1619 + witness lexicon)",
)

# 93 -- Live, Love, and let Love, Live.
