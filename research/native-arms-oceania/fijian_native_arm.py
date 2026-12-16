#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
FIJIAN_NATIVE_ARM.PY -- phonology-native ABC arm for Fijian (Standard / Bauan).
MECHANISM: SPEC below (chair -> ABC token, reasoning inline per chair)
seated on native_arm_engine axes: place -> pitch class, manner ->
register/accidental, vowel -> sub-anchor band, length -> duration.
DOCTRINE: ORDER mod7 / VALUE Agrippa parted from this tongue (foreign
bank, chairs dropped/folded); this arm is dug from its own phonology.
Source seat: fijian-melanesian (23-letter alphabet, FM-07..16).
Caveat of record: Alphabet 23 + dr chair (prenasalized postalveolar, FM-07) + macron long vowels (FM-10/11: length phonemic, usually unmarked -- unmarked text under-specifies, printed; doubled vowels sound as two chairs, not folded). p/f/j are loan chairs (FM-16), seated because the alphabet seats them, tier printed. No running PD text seated (Gate 1): instrument BUILT, composition NOT-SEATED.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XVI day of December, Dies Mercurii, Sol in Sagittarius,
Anno V:xii e.n. (2026 e.v.)
Scientific Illuminism -- Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
Inputs: UTF-8 Fijian (Standard / Bauan) text. Processes: longest-match chairs, ABC
encode, exact decode. Outputs: ABC 2.1, chairs, stats. Tolerances:
roundtrip exact; foreign counted, never sounded or vanished.
"""
from native_arm_engine import NativeArm

# MECHANISM: chair -> (ABC token, reasoning). DOCTRINE: every chair
# seated, every assignment reasoned; engine proves tokens unique.
SPEC = {
    'a': ('A,,', 'open vowel anchor, lowest mother'),
    'e': ('B,,', 'front-mid vowel anchor'),
    'i': ('C,,', 'front-close vowel anchor'),
    'o': ('D,,', 'back-mid rounded vowel anchor'),
    'u': ('E,,', 'back-close rounded vowel anchor'),
    'ā': ('A,,2', 'long a: same anchor held twice -- phonemic length is duration, never folded to short'),
    'ē': ('B,,2', 'long e: same anchor held twice -- phonemic length is duration, never folded to short'),
    'ī': ('C,,2', 'long i: same anchor held twice -- phonemic length is duration, never folded to short'),
    'ō': ('D,,2', 'long o: same anchor held twice -- phonemic length is duration, never folded to short'),
    'ū': ('E,,2', 'long u: same anchor held twice -- phonemic length is duration, never folded to short'),
    'b': ('^c', 'prenasalized bilabial [mb]: sharpened place C high, nasal onset lifts -- bula is [mbula]'),
    'd': ('^d', 'prenasalized alveolar [nd]: sharpened place D high, nasal onset lifts'),
    'dr': ('^e', 'prenasalized postalveolar [ndr]: sharpened place E high, one chair'),
    'q': ('^f', 'prenasalized velar [ng-g]: sharpened place F high, nasal onset lifts'),
    'p': ('C', 'voiceless bilabial stop, loan chair: place C mid'),
    't': ('D', 'voiceless alveolar stop: place D mid'),
    'k': ('F', 'voiceless velar stop: place F mid'),
    'j': ('^E', 'postalveolar affricate, loan chair: sharpened E mid, below prenasal dr'),
    'c': ('^D,', 'voiced dental fricative [dh]: sharpened D, voiced low beside s'),
    'f': ('^C,', 'labiodental fricative, loan chair: sharpened C low (no native pair)'),
    'v': ('^C,,', 'voiced bilabial fricative [beta]: sharpened C sub-low, apart from f'),
    's': ('^D', 'alveolar fricative: sharpened D mid'),
    'm': ('A,', 'bilabial nasal: class A low'),
    'n': ('A', 'alveolar nasal: class A mid'),
    'g': ('a', 'velar nasal [ng] in g dress: class A high -- letter is not English g'),
    'l': ('B,', 'lateral: liquid class B low'),
    'r': ('b', 'trill rhotic: class B high'),
    'w': ('_B,', 'labial-velar glide to u: flattened B low'),
    'y': ('_a', 'palatal glide to i: flattened A high'),
}

ARM = NativeArm('Fijian (Standard / Bauan)', 'Fijian -- native arm', SPEC, glottal=None)
SAMPLE = 'ni sa bula vinaka vakalevu vanua tabu mana yaqona'
encode, decode, tokenize, stats = ARM.encode, ARM.decode, ARM.tokenize, ARM.stats
# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
