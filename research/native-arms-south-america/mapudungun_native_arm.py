#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Method of Science, Aim of Religion."
    -- the house motto, seated above every instrument this desk builds

MAPUDUNGUN (MAPUZUGUN) -- NATIVE ARM -- phonology-native ABC arm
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

MAPUDUNGUN (Mapuzugun), 27 Unificado chairs as seated in the audit
(mapudungun_corpus.py CHAIRS). Six vowels a e i o u ü (ü = /ɨ/, the
sixth mother VALUE dropped entire). The interdental series ḻ ṉ ṯ
and d /ð/ are chairs entire, seated flattened against their
alveolar kin -- dental place is forward of alveolar, so the note
flattens toward the front. ng is the velar nasal /ŋ/, one chair.
Dress conversion (Raguileo witness, Lenz 1897) is seated below as
declared normalization, credited to the audit's normalize(); the
arm itself sounds Unificado chairs. Accents fold except ü/ñ and
the interdentals, which are phonemic chairs, never folded.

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
    'a': ('A,,', 'open vowel, first anchor'),
    'e': ('B,,', 'mid front, second anchor'),
    'i': ('C,,', 'close front, third anchor'),
    'o': ('D,,', 'mid back rounded, fourth anchor'),
    'u': ('E,,', 'close back rounded, fifth anchor'),
    'ü': ('F,,', 'close central /ɨ/, sixth anchor -- VALUE dropped it, here it sounds'),
    'p': ('C', 'bilabial stop, place C'),
    't': ('D', 'alveolar stop, place D'),
    'ṯ': ('_D,', 'interdental stop: flattened D low, dental place forward of alveolar'),
    'ch': ('E', 'palatal affricate, place E'),
    'k': ('F', 'velar stop, place F'),
    'tr': ('^D', 'retroflex affricate: sharpened D, place curled back from alveolar'),
    'f': ('^C,', 'labiodental fricative: sharpened C low'),
    's': ('^D,', 'alveolar fricative: sharpened D low'),
    'd': ('_D', 'interdental fricative /ð/: flattened D, continuant kin of ṯ'),
    'g': ('_F', 'velar fricative /ɣ/: flattened F'),
    'm': ('A,', 'bilabial nasal, class A low'),
    'n': ('A', 'alveolar nasal, class A mid'),
    'ṉ': ('_A', 'interdental nasal: flattened A, dental forward of n'),
    'ñ': ('a', 'palatal nasal, class A high'),
    'ng': ('^a', 'velar nasal /ŋ/: sharpened a, backmost nasal above the palatal seat'),
    'ḻ': ('_B,,', 'interdental lateral: flattened B sub-anchor, dental forward of l'),
    'l': ('B,', 'alveolar lateral, class B low'),
    'll': ('B', 'palatal lateral, class B mid'),
    'r': ('b', 'retroflex approximant /ɻ/: class B high, vibrant seat'),
    'w': ('_B,', 'labial-velar glide leaning to u: flattened B low'),
    'y': ('_a', 'palatal glide leaning to i: flattened a, front and raised'),
}

ARM = NativeArm(
    name="mapudungun",
    title="Mapudungun (Mapuzugun) -- native arm",
    chairs=CHAIRS,
    normalize=make_normalize(strip_diacritics_except="üñḻṉṯ"),
    dress="Alfabeto Unificado (Raguileo/Lenz converted, declared)",
)

# MECHANISM: dress conversion onto Unificado chairs, credited to the
# audit seat (mapudungun_corpus.normalize). DOCTRINE: conversion is
# declared and happens before sounding; the arm never sounds a
# Raguileo or Lenz letter as if it were a Unificado chair.
def convert_dress(text, dress):
    """Raguileo/Lenz dress -> Unificado text (audit conversion)."""
    s = ARM.normalize(text)[0]
    if dress == "raguileo":
        s = (s.replace("c", "\x03").replace("x", "\x04")
              .replace("j", "\x05").replace("g", "\x06")
              .replace("v", "ü").replace("z", "d")
              .replace("b", "ḻ").replace("h", "ṉ")
              .replace("\x03", "ch").replace("\x04", "tr")
              .replace("\x05", "ll").replace("\x06", "ng"))
    elif dress == "lenz":
        s = (s.replace("t'", "tr").replace("v", "g").replace("q", "r"))
    return s

# 93 -- Live, Love, and let Love, Live.
