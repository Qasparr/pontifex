#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
SAMOAN_NATIVE_ARM.PY -- phonology-native ABC arm for Samoan (gagana Samoa).
MECHANISM: SPEC below (chair -> ABC token, reasoning inline per chair)
seated on native_arm_engine axes: place -> pitch class, manner ->
register/accidental, vowel -> sub-anchor band, length -> duration.
DOCTRINE: ORDER mod7 / VALUE Agrippa parted from this tongue (foreign
bank, chairs dropped/folded); this arm is dug from its own phonology.
Source seat: samoan-tongan (Pratt 14 + break, Tusi Paia 1887).
Caveat of record: 14 proper letters + break + macron long vowels (modern seat; 1887 text unmarked, printed). g is /ng/, never English g. No h/k native chairs; foreign counted.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XVI day of December, Dies Mercurii, Sol in Sagittarius,
Anno V:xii e.n. (2026 e.v.)
Scientific Illuminism -- Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
Inputs: UTF-8 Samoan (gagana Samoa) text. Processes: longest-match chairs, ABC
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
    'p': ('C', 'voiceless bilabial stop: place C mid'),
    't': ('D', 'voiceless alveolar stop: place D mid'),
    "'": ('G', 'break (koma liliu), glottal stop: place G, fifteenth seat sounded'),
    'f': ('^C', 'labiodental fricative: sharpened C mid'),
    'v': ('^C,', 'voiced labiodental fricative: sharpened C low beside f'),
    's': ('^D', 'alveolar fricative: sharpened D'),
    'l': ('B,', 'lateral: liquid class B low'),
    'm': ('A,', 'bilabial nasal: class A low'),
    'n': ('A', 'alveolar nasal: class A mid'),
    'g': ('a', 'velar nasal /ng/ in g dress: class A high'),
}

ARM = NativeArm('Samoan (gagana Samoa)', 'Samoan -- native arm', SPEC, glottal="'")
SAMPLE = "talofa lava fa'afetai samoa gagana matai"
encode, decode, tokenize, stats = ARM.encode, ARM.decode, ARM.tokenize, ARM.stats
# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
