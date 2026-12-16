#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
    -- the house motto, seated above every instrument this desk builds

PALI NATIVE ARM -- phonology-native ABC for the Pali Canon
==========================================================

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

THE MAP. Place -> pitch front-to-back (labial C, dental D,
retroflex E, palatal F, velar G): the varnamala grid is ATTESTED
phonetics, its sounding CONSTRUCTED. Manner -> register/accidental:
voiceless unaspirated mid, aspirated breath rises (+1 octave),
voiced from below (-1), voiced aspirated below+sharpened, nasal
flattened mid. Vowels sub-anchor (,,): a A (open), syllabic r B,
i C (front close), u D (back close), e E, o F, diphthongs G
sharpened/flattened; length is DURATION 2, never folded. Glides
flatten, fricatives sharpen, h pure breath ^A,, anusvara _A,,.
Every chair of the prior ORDER inventory sounds, plus chairs it
folded (see module seats). Tier: inventory ATTESTED, map CONSTRUCTED.
Pali seats: e/o long by nature (duration 2, no short chairs);
ḷ seats (rare); niggahita ṃ; no ś/ṣ/ai/au/ṛ chairs -- their
absence IS Pali phonology (sibilant merger to s), printed not
filled. Geminates sound as written double chairs (length in the
consonant stream, never folded).

INPUTS / PROCESSES / OUTPUTS / TOLERANCES (the four-element spec)
Inputs:     roman (IAST) words of the seated corpus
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
from native_core import Arm, indic_chairs, indic_tokenizer, INDIC_SONORANTS

VOWELS = {
 "a": ("A","","","a open low: anchor A"), "ā": ("A","","2","ā long: duration 2"),
 "i": ("C","","","i front close: C"), "ī": ("C","","2","ī long: duration 2"),
 "u": ("D","","","u back close: D"), "ū": ("D","","2","ū long: duration 2"),
 "e": ("E","","2","e long by nature in Pali: duration 2, no short chair"),
 "o": ("F","","2","o long by nature in Pali: duration 2, no short chair"),
}
SON = {k: INDIC_SONORANTS[k] for k in ("y","r","l","v","s","h","ṃ")}
EXTRA = {"ḷ": ("_E,", "retroflex lateral: flattened below retroflex E")}
CHAIRS, REASONING = indic_chairs(VOWELS, SON, EXTRA)
def normalize(w):
    return unicodedata.normalize("NFC", w.lower()).replace("ṁ", "ṃ")
ARM = Arm("Pali", CHAIRS, REASONING, indic_tokenizer(CHAIRS, normalize))
