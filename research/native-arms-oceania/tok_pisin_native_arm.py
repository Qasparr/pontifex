#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
TOK_PISIN_NATIVE_ARM.PY -- phonology-native ABC arm for Tok Pisin.
MECHANISM: SPEC below (chair -> ABC token, reasoning inline per chair)
seated on native_arm_engine axes: place -> pitch class, manner ->
register/accidental, vowel -> sub-anchor band, length -> duration.
DOCTRINE: ORDER mod7 / VALUE Agrippa parted from this tongue (foreign
bank, chairs dropped/folded); this arm is dug from its own phonology.
Source seat: papuan-new-guinea (21-letter inventory + ng).
Caveat of record: 21 inventory letters + ng digraph chair (/ng/ in long, singsing; spelling seats it, inventory list parted -- printed). Battery units are the audit's six wiki exhibits, mixed-topic; foreign letters counted.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XVI day of December, Dies Mercurii, Sol in Sagittarius,
Anno V:xii e.n. (2026 e.v.)
Scientific Illuminism -- Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
Inputs: UTF-8 Tok Pisin text. Processes: longest-match chairs, ABC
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
    'b': ('C,', 'voiced bilabial stop: place C low'),
    'p': ('C', 'voiceless bilabial stop: place C mid'),
    'd': ('D,', 'voiced alveolar stop: place D low'),
    't': ('D', 'voiceless alveolar stop: place D mid'),
    'j': ('E,', 'voiced postalveolar affricate: place E low'),
    'g': ('F,', 'voiced velar stop: place F low'),
    'k': ('F', 'voiceless velar stop: place F mid'),
    'v': ('^C,', 'voiced labiodental fricative: sharpened C low'),
    's': ('^D', 'alveolar fricative: sharpened D'),
    'h': ('^G', 'glottal fricative: sharpened G'),
    'm': ('A,', 'bilabial nasal: class A low'),
    'n': ('A', 'alveolar nasal: class A mid'),
    'ng': ('a', 'velar nasal digraph, one chair: class A high'),
    'l': ('B,', 'lateral: liquid class B low'),
    'r': ('b', 'rhotic: class B high'),
    'w': ('_B,', 'labial-velar glide to u: flattened B low'),
    'y': ('_a', 'palatal glide to i: flattened A high'),
}

ARM = NativeArm('Tok Pisin', 'Tok Pisin -- native arm', SPEC, glottal=None)
SAMPLE = 'tok pisin gutpela moning tenkyu long singsing'
encode, decode, tokenize, stats = ARM.encode, ARM.decode, ARM.tokenize, ARM.stats
# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
