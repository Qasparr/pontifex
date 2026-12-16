#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
    -- the house motto, seated above every instrument this desk builds

SANSKRIT NATIVE ARM -- phonology-native ABC for the Vedas and Upanishads
========================================================================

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
Seats beyond ORDER's fold: ḻ (retroflex lateral approximant,
folded to ḷ by the prior normalization) sounds its own chair;
candrabindu nasalization (883 in the seated stream) seats as a
nasalized-vowel chair register -3, never stripped; ṁ unified to ṃ
(declared glyph unification, prior seat). Vedic accent: NOT-SEATED
in the seated stream (loader words carry no udatta/svarita marks;
measured) -- lift: an accent-marked Rigveda seat; the arm does not
invent accent. ai/au are diphthong chairs, duration 2.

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

# MECHANISM: vowel seats (pitch, accidental, duration, reasoning).
VOWELS = {
 "a": ("A","","","a open low: anchor A"), "ā": ("A","","2","ā = a held twice: length is duration"),
 "i": ("C","","","i front close: C"), "ī": ("C","","2","ī long: duration 2"),
 "u": ("D","","","u back close rounded: D"), "ū": ("D","","2","ū long: duration 2"),
 "ṛ": ("B","","","syllabic r: liquid band B in vowel seat"), "ṝ": ("B","","2","long syllabic r: duration 2"),
 "ḷ": ("B","^","","syllabic l: B sharpened from r"), "ḹ": ("B","^","2","long syllabic l: duration 2"),
 "e": ("E","","2","e mid front, long by nature: duration 2"),
 "o": ("F","","2","o mid back rounded, long by nature: duration 2"),
 "ai": ("G","^","2","ai diphthong rising to i: G sharpened, long"),
 "au": ("G","_","2","au diphthong rising to u: G flattened, long"),
}
SON = {k: v for k, v in INDIC_SONORANTS.items()}
EXTRA = {
 "ḥ": ("^A,,", "visarga: breath release sharpened in sub-anchor band"),
 "ḻ": ("_E,", "retroflex lateral approximant: flattened below retroflex E; NOT folded to ḷ"),
 "ḻh": ("_e", "aspirated retroflex lateral: breath rises an octave above ḻ"),
}
CHAIRS, REASONING = indic_chairs(VOWELS, SON, EXTRA)
# Nasalized vowels (candrabindu): register -3, resonance below anchor.
CHAIRS["m\u0310"] = "_A,,,"
REASONING["m\u0310"] = "candrabindu on m: nasalization seat below anusvara, never stripped"
for _v in list(VOWELS):
    CHAIRS[_v + "\u0310"] = CHAIRS[_v].replace(",,", ",,,")
    REASONING[_v + "\u0310"] = REASONING[_v] + "; candrabindu nasalization drops register to -3, never stripped"
def normalize(w):
    # DOCTRINE: case fold + ṁ->ṃ glyph unification declared; accent
    # marks are NOT stripped here -- none seat in the stream (above).
    return unicodedata.normalize("NFC", w.lower()).replace("ṁ", "ṃ")
ARM = Arm("Sanskrit", CHAIRS, REASONING, indic_tokenizer(CHAIRS, normalize))
