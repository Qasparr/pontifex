#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
CHAMORRO_NATIVE_ARM.PY -- phonology-native ABC arm for Chamorro (CHamoru).
MECHANISM: SPEC below (chair -> ABC token, reasoning inline per chair)
seated on native_arm_engine axes: place -> pitch class, manner ->
register/accidental, vowel -> sub-anchor band, length -> duration.
DOCTRINE: ORDER mod7 / VALUE Agrippa parted from this tongue (foreign
bank, chairs dropped/folded); this arm is dug from its own phonology.
Source seat: chamorro-micronesian (23 seats incl. ch/ng/glottal).
Caveat of record: Gemination and stress are not separate chairs in the seated orthography; doubled letters sound as two notes, preserved, not folded. Marshallese/Carolinian seats in the same source print CAN'T in ROSTER (no inventory or lawful running text seated; exhibit letters only).
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XVI day of December, Dies Mercurii, Sol in Sagittarius,
Anno V:xii e.n. (2026 e.v.)
Scientific Illuminism -- Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
Inputs: UTF-8 Chamorro (CHamoru) text. Processes: longest-match chairs, ABC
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
    'å': ('F,,', 'a-ring vowel /ae/-like, sixth vowel anchor past u: its own seat, never folded to a'),
    'b': ('C,', 'voiced bilabial stop: place C, low register'),
    'p': ('C', 'voiceless bilabial stop: place C, mid'),
    'd': ('D,', 'voiced alveolar stop: place D, low'),
    't': ('D', 'voiceless alveolar stop: place D, mid'),
    'ch': ('^E', 'alveolar affricate /ts/: sharpened at postalveolar class E'),
    'g': ('F,', 'voiced velar stop: place F, low'),
    'k': ('F', 'voiceless velar stop: place F, mid'),
    "'": ('G', 'glottal stop: place G, the back seat entire'),
    'f': ('^C', 'labiodental fricative: sharpened labial class C'),
    's': ('^D', 'alveolar fricative: sharpened class D'),
    'h': ('^G', 'glottal fricative: sharpened class G, breath beside the stop'),
    'm': ('A,', 'bilabial nasal: class A low'),
    'n': ('A', 'alveolar nasal: class A mid'),
    'ñ': ('a', 'palatal nasal: class A high, place ascent'),
    'ng': ('^a', 'velar nasal, one chair: fourth nasal, sharpened high A'),
    'l': ('B,', 'lateral: liquid class B low'),
    'r': ('b', 'tap/trill rhotic: class B high'),
    'y': ('_a', 'palatal glide leaning to i: flattened high A'),
}

ARM = NativeArm('Chamorro (CHamoru)', 'Chamorro -- native arm', SPEC, glottal="'")
SAMPLE = "håfa adai maolek guahu finu' chamoru inafamaolek taotaomo'na"
encode, decode, tokenize, stats = ARM.encode, ARM.decode, ARM.tokenize, ARM.stats
# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
