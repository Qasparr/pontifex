#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
RAPA_NUI_NATIVE_ARM.PY -- phonology-native ABC arm for Rapa Nui.
MECHANISM: SPEC below (chair -> ABC token, reasoning inline per chair)
seated on native_arm_engine axes: place -> pitch class, manner ->
register/accidental, vowel -> sub-anchor band, length -> duration.
DOCTRINE: ORDER mod7 / VALUE Agrippa parted from this tongue (foreign
bank, chairs dropped/folded); this arm is dug from its own phonology.
Source seat: tahitian-rapa-nui (15 chairs, g = ng seat; lexeme exhibit).
Caveat of record: 15 chairs + macron long vowels; k/ng kept where Tahitian parted. Rongorongo glyphs print CAN'T (undeciphered, ROSTER) -- this arm sounds the spoken tongue's chairs, never Barthel catalogue numbers. Lexeme exhibit only: composition NOT-SEATED.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XVI day of December, Dies Mercurii, Sol in Sagittarius,
Anno V:xii e.n. (2026 e.v.)
Scientific Illuminism -- Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
Inputs: UTF-8 Rapa Nui text. Processes: longest-match chairs, ABC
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
    'k': ('F', 'voiceless velar stop, kept seat: place F mid'),
    "'": ('G', 'glottal stop: place G beside k, both dorsals seated'),
    'v': ('^C,', 'voiced labiodental fricative: sharpened C low'),
    'h': ('^G', 'glottal fricative: sharpened G'),
    'r': ('b', 'tap rhotic: liquid class B high'),
    'm': ('A,', 'bilabial nasal: class A low'),
    'n': ('A', 'alveolar nasal: class A mid'),
    'g': ('a', 'velar nasal /ng/ in g dress, kept seat: class A high'),
}

ARM = NativeArm('Rapa Nui', 'Rapa Nui -- native arm', SPEC, glottal="'")
SAMPLE = 'makemake moai rongorongo tangata henua ariki'
encode, decode, tokenize, stats = ARM.encode, ARM.decode, ARM.tokenize, ARM.stats
# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
