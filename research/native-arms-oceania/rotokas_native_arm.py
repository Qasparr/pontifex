#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
ROTOKAS_NATIVE_ARM.PY -- phonology-native ABC arm for Rotokas (Central).
MECHANISM: SPEC below (chair -> ABC token, reasoning inline per chair)
seated on native_arm_engine axes: place -> pitch class, manner ->
register/accidental, vowel -> sub-anchor band, length -> duration.
DOCTRINE: ORDER mod7 / VALUE Agrippa parted from this tongue (foreign
bank, chairs dropped/folded); this arm is dug from its own phonology.
Source seat: papuan-new-guinea (12 letters, 11 phonemes, inventory math).
Caveat of record: INSTRUMENT ONLY: inventory seated in audit, no Rotokas corpus claimed or seated -- composition NOT-SEATED, lift: lawful Rotokas text. s/t are allographs of one phoneme /t/ (s before i/e): same pitch class D, register marks the dress, spelling roundtrips exact. Sample is the tongue's name only; no words invented.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XVI day of December, Dies Mercurii, Sol in Sagittarius,
Anno V:xii e.n. (2026 e.v.)
Scientific Illuminism -- Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
Inputs: UTF-8 Rotokas (Central) text. Processes: longest-match chairs, ABC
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
    'p': ('C', 'voiceless bilabial stop: place C mid'),
    't': ('D', 'voiceless alveolar stop /t/: place D mid'),
    's': ('D,', 's-dress of /t/ before i/e: same class D, low register marks allograph'),
    'k': ('F', 'voiceless velar stop: place F mid'),
    'g': ('F,', 'voiced velar fricative/stop: place F low beside k'),
    'v': ('^C,', 'voiced bilabial fricative: sharpened C low'),
    'r': ('b', 'rhotic/lateral liquid: class B high'),
}

ARM = NativeArm('Rotokas (Central)', 'Rotokas -- native arm (inventory seat)', SPEC, glottal=None)
SAMPLE = 'rotokas'
encode, decode, tokenize, stats = ARM.encode, ARM.decode, ARM.tokenize, ARM.stats
# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
