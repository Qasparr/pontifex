#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
    -- the house motto, seated above every instrument this desk builds

PUNJABI NATIVE ARM -- phonology-native ABC for the Guru Granth Sahib
====================================================================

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

Scientific Illuminism: every assignment carries its reasoning inline
(the 777 law: a value without its reasoning is not shippable), tiers
printed ATTESTED / DERIVED / CONSTRUCTED, dispositions marked never
vanished. Founder order 2026-12-16: "Build them until its finished
or you can't" -- the UNBUILT native arms of the Asia leg, Aymara
pattern (../aymara-native-arm/): ORDER (chairs dealt mod 7) and
VALUE (foreign bank) are not native; this arm is dug from the
tongue's own phonology.

THE MAP. Abugida parsed to phonemes: consonant chair + vowel
chair (inherent a sounded unless virama kills it or a matra seats
another vowel -- the prior arms dropped every matra; here vowel
quality AND length sound). Place/manner axes as the Indic grid;
nukta consonants seat distinct (ś x ġ z f ḷ -- prior arms folded
them to base); addak gemination seats as its own chair (ː) before
the geminate, length never folded; bindi/tippi nasalization seats
ṃ; ੴ seats as its own chair. Punjabi tone (from historical voiced
aspirates) is NOT written in Gurmukhi: gh/jh/ḍh/dh/bh sound as
written voiced-aspirate chairs and the tone seat prints NOT-SEATED
in orthography -- lift: a tone-marked transcription seat. Tier:
inventory ATTESTED, map CONSTRUCTED.

INPUTS / PROCESSES / OUTPUTS / TOLERANCES (the four-element spec)
Inputs:     Gurmukhi words of the seated corpus
Processes:  longest-match chair tokenization; chair -> ABC note by
            place/manner/register/duration axes; barline per word.
Outputs:    ABC 2.1 (X: T: M:none L:1/8 K:C), decoded chair text,
            pitch-class stream for the frozen battery courts.
Tolerances: roundtrip EXACT on chair sequences (100.0%); unknown
            ABC note on decode is a hard error, named; foreign
            material counted and reported, never sounded, never
            silently dropped.

93 -- Live, Love, and let Love, Live.
"""

import collections, unicodedata
from native_core import Arm, indic_chairs, INDIC_SONORANTS
VOWELS = {
 "a": ("A","","","inherent a open: anchor A"), "ā": ("A","","2","ā long: duration 2"),
 "i": ("C","","","i front close: C"), "ī": ("C","","2","ī long: duration 2"),
 "u": ("D","","","u back close: D"), "ū": ("D","","2","ū long: duration 2"),
 "e": ("E","","2","e long by nature: duration 2"),
 "ai": ("G","^","2","ai diphthong: G sharpened long"),
 "o": ("F","","2","o long by nature: duration 2"),
 "au": ("G","_","2","au diphthong: G flattened long"),
}
SON = {k: INDIC_SONORANTS[k] for k in ("y","r","l","v","s","h","ṃ")}
EXTRA = {
 "ṛ": ("_E,", "ੜ retroflex flap: flattened below retroflex E"),
 "ḷ": ("_e", "ਲ਼ retroflex lateral: flattened E raised, lateral resonance"),
 "ś": ("^F", "ਸ਼ palatal fricative (nukta): sharpened F, NOT folded to s"),
 "x": ("^G", "ਖ਼ velar fricative (nukta): sharpened G, NOT folded to kh"),
 "ġ": ("_G,", "ਗ਼ voiced velar fricative (nukta): flattened below G"),
 "z": ("^d", "ਜ਼ voiced alveolar fricative (nukta): sharpened D raised, frication above"),
 "f": ("^C", "ਫ਼ labiodental fricative (nukta): sharpened C"),
 "ː": ("=A,", "addak gemination: natural-signed A, length seated before geminate"),
 "ੴ": ("=A,,2", "ੴ ikk oankar: natural-signed anchor held long, its own chair"),
 "ḥ": ("^A,,", "ਃ visarga: breath release sharpened sub-anchor"),
 "udaat": ("^a", "ੑ udaat sign: raised-tone mark sharpened below A, seated not dropped"),
 "yakash": ("_A,", "ੵ yakash: subjoined ya seat flattened below A"),
}
CHAIRS, REASONING = indic_chairs(VOWELS, SON, EXTRA)
CONS = {"ਕ":"k","ਖ":"kh","ਗ":"g","ਘ":"gh","ਙ":"ṅ","ਚ":"c","ਛ":"ch","ਜ":"j","ਝ":"jh","ਞ":"ñ",
 "ਟ":"ṭ","ਠ":"ṭh","ਡ":"ḍ","ਢ":"ḍh","ਣ":"ṇ","ਤ":"t","ਥ":"th","ਦ":"d","ਧ":"dh","ਨ":"n",
 "ਪ":"p","ਫ":"ph","ਬ":"b","ਭ":"bh","ਮ":"m","ਯ":"y","ਰ":"r","ਲ":"l","ਵ":"v","ਸ":"s","ਹ":"h","ੜ":"ṛ","ਲ਼":"ḷ"}
NUKTA = {"ਸ":"ś","ਖ":"x","ਗ":"ġ","ਜ":"z","ਫ":"f","ਲ":"ḷ"}
IND_V = {"ਅ":"a","ਆ":"ā","ਇ":"i","ਈ":"ī","ਉ":"u","ਊ":"ū","ਏ":"e","ਐ":"ai","ਓ":"o","ਔ":"au"}
MATRA = {"ਾ":"ā","ਿ":"i","ੀ":"ī","ੁ":"u","ੂ":"ū","ੇ":"e","ੈ":"ai","ੋ":"o","ੌ":"au"}
VIRAMA, ADDAK, NUK = "\u0a4d", "\u0a71", "\u0a3c"
NASAL = {"\u0a02", "\u0a70"}  # bindi, tippi
def tokenize_word(word):
    # MECHANISM: akshara parse -- consonant, optional nukta, then
    # virama (no vowel) / matra (that vowel) / inherent a.
    # DOCTRINE: every written distinction sounds; digits and danda
    # counted foreign, never sounded.
    w = unicodedata.normalize("NFC", word)
    chairs, foreign, i = [], collections.Counter(), 0
    while i < len(w):
        ch = w[i]
        if ch == "ੴ": chairs.append("ੴ"); i += 1; continue
        if ch in IND_V:
            chairs.append(IND_V[ch]); i += 1
            if i < len(w) and w[i] in NASAL: chairs.append("ṃ"); i += 1
            continue
        if ch == ADDAK: chairs.append("ː"); i += 1; continue
        if ch == "\u0a51": chairs.append("udaat"); i += 1; continue
        if ch == "\u0a75": chairs.append("yakash"); i += 1; continue
        if ch == "\u0a03": chairs.append("ḥ"); i += 1; continue
        if ch in ("ੲ", "ੳ"): chairs.append("i" if ch == "ੲ" else "u"); i += 1; continue
        if ch in MATRA:  # matra after udaat/vowel: replaces inherent a
            if chairs and chairs[-1] == "a": chairs[-1] = MATRA[ch]
            elif chairs and chairs[-1] == "udaat" and len(chairs) > 1 and chairs[-2] == "a":
                chairs[-2] = MATRA[ch]
            else: chairs.append(MATRA[ch])
            i += 1; continue
        if ch in CONS:
            base = ch; i += 1
            if i < len(w) and w[i] == NUK:
                chairs.append(NUKTA.get(base, CONS[base])); i += 1
            else:
                chairs.append(CONS[base])
            if i < len(w) and w[i] == VIRAMA:
                i += 1  # vowel killed; next consonant is subjoined
            elif i < len(w) and w[i] in MATRA:
                chairs.append(MATRA[w[i]]); i += 1
            else:
                chairs.append("a")
            if i < len(w) and w[i] in NASAL: chairs.append("ṃ"); i += 1
            continue
        if ch in NASAL: chairs.append("ṃ"); i += 1; continue
        if ch.isalpha() or ord(ch) > 127: foreign[ch] += 1
        i += 1
    return chairs, foreign
ARM = Arm("Punjabi (Gurmukhi)", CHAIRS, REASONING, tokenize_word)
