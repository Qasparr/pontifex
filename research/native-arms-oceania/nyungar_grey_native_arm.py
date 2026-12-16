#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
NYUNGAR_GREY_NATIVE_ARM.PY -- phonology-native ABC arm for Nyungar (Grey 1841 chairs).
MECHANISM: SPEC below (chair -> ABC token, reasoning inline per chair)
seated on native_arm_engine axes: place -> pitch class, manner ->
register/accidental, vowel -> sub-anchor band, length -> duration.
DOCTRINE: ORDER mod7 / VALUE Agrippa parted from this tongue (foreign
bank, chairs dropped/folded); this arm is dug from its own phonology.
Source seat: aboriginal-australian (Grey 1841 headwords, 23 chairs).
Caveat of record: Grey's 23 orthographic chairs, NOT a modern phoneme inventory: B/P, D/T, G/K are doubled chairs for single phonemes (voicing not contrastive), five vowel letters for three vowels, one L/R for lateral/rhotic forests (TABVLA II). The arm sounds the chairs as seated, voiced dress low register beside voiceless mid, so the parting itself is audible and roundtrip exact. Modern community orthographies (Warlpiri, Pitjantjatjara seats) are NOT built here -- no lawful corpus seated, community gate stands; lift: community-seated text + inventory.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XVI day of December, Dies Mercurii, Sol in Sagittarius,
Anno V:xii e.n. (2026 e.v.)
Scientific Illuminism -- Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
Inputs: UTF-8 Nyungar (Grey 1841 chairs) text. Processes: longest-match chairs, ABC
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
    'b': ('C,', 'bilabial stop, voiced dress of the p/b phoneme: low beside p'),
    'p': ('C', 'bilabial stop, voiceless dress: mid register, place C'),
    'd': ('D,', 'alveolar stop, voiced dress of d/t: low beside t'),
    't': ('D', 'alveolar stop, voiceless dress: mid, place D'),
    'ch': ('E', "palatal stop (c only before h, Grey's rule): place E, one chair"),
    'j': ('E,', 'palatal stop through English ears (Jeena/Tjeena): low beside ch'),
    'g': ('F,', 'velar stop, voiced dress of g/k (hard g always): low beside k'),
    'k': ('F', 'velar stop, voiceless dress: mid, place F'),
    'q': ('^F', "Grey: 'does not belong, but rather kw' -- labialized velar, sharpened"),
    'm': ('A,', 'bilabial nasal: nasal class A, low seat'),
    'n': ('A', 'alveolar nasal: class A, mid seat'),
    'ng': ('a', "velar nasal, Grey's distinct letter, one chair: class A high"),
    'l': ('B,', 'lateral seat (one chair for the lateral forest): liquid class B low'),
    'r': ('b', 'rhotic seat (flap/trill/approximant in one chair): class B high'),
    'w': ('_B,', 'labial-velar glide leaning to u: flattened, liquid side low'),
    'y': ('_a', 'palatal glide leaning to i: flattened, class A high'),
    'h': ('^G', 'rare glottal fricative (final, after c/vowel): sharpened glottal G'),
    'v': ('^C,', 'labial fricative dress, 14 letters in witness: sharpened labial, voiced low'),
}

ARM = NativeArm('Nyungar (Grey 1841 chairs)', 'Nyungar -- Grey chairs native arm', SPEC, glottal=None)
SAMPLE = 'ngalle nganya yoongar boola wommerra kalla meerra'
encode, decode, tokenize, stats = ARM.encode, ARM.decode, ARM.tokenize, ARM.stats
# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
