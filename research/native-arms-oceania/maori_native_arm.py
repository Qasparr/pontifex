#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
MAORI_NATIVE_ARM.PY -- phonology-native ABC arm for Maori (te reo Maori).
MECHANISM: SPEC below (chair -> ABC token, reasoning inline per chair)
seated on native_arm_engine axes: place -> pitch class, manner ->
register/accidental, vowel -> sub-anchor band, length -> duration.
DOCTRINE: ORDER mod7 / VALUE Agrippa parted from this tongue (foreign
bank, chairs dropped/folded); this arm is dug from its own phonology.
Source seat: maori (modern 15 chairs, Grey 1854 + mi-witness).
Caveat of record: 15 chairs + macron long vowels (witness seat; Grey 1854 unmarked, under-specification printed). wh /f/ one chair, ng /ng/ one chair -- VALUE dropped wh entire; here both sound.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XVI day of December, Dies Mercurii, Sol in Sagittarius,
Anno V:xii e.n. (2026 e.v.)
Scientific Illuminism -- Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
Inputs: UTF-8 Maori (te reo Maori) text. Processes: longest-match chairs, ABC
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
    'k': ('F', 'voiceless velar stop: place F mid'),
    'wh': ('^C', 'labiodental fricative /f/, one chair: sharpened labial C'),
    'h': ('^G', 'glottal fricative: sharpened G'),
    'm': ('A,', 'bilabial nasal: class A low'),
    'n': ('A', 'alveolar nasal: class A mid'),
    'ng': ('a', 'velar nasal, one chair: class A high'),
    'r': ('b', 'tap rhotic: liquid class B high (no l chair native)'),
    'w': ('_B,', 'labial-velar glide to u: flattened B low'),
}

ARM = NativeArm('Maori (te reo Maori)', 'Maori -- native arm', SPEC, glottal=None)
SAMPLE = 'whakapapa ranginui aotearoa māori marae tapu'
encode, decode, tokenize, stats = ARM.encode, ARM.decode, ARM.tokenize, ARM.stats
# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
