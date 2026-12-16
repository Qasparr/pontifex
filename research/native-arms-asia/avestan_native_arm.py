#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
    -- the house motto, seated above every instrument this desk builds

AVESTAN NATIVE ARM -- phonology-native ABC for the Avesta
=========================================================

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

THE MAP. Vowels sub-anchor: a A, ə flattened A (centralized),
å sharpened A (rounded a), ą natural-signed A (nasal a), i C, u D,
e E, o F; length duration 2 never folded (ā ə̄ ē ō ī ū). Consonant
place -> pitch front-to-back (labial C, dental/alveolar D, palatal
F, velar G, glottal A; E is the alveolar sibilant band, Avestan
seating no retroflex series); voicing from below (-1), frication
sharpened, voiced fricatives flattened below, nasals flattened
mid, glides flattened below, labialization (ʷ) a second sharpening
or lowered seat as printed per chair. All 44 alphabet chairs of
the ORDER inventory sound; none dropped. Tier: inventory ATTESTED
(Geldner/TITUS seat), map CONSTRUCTED. Normalization carries the
prior seat's declared glyph unifications (θ variants, ŋʷ, xʷ,
ṣ̌, ii->y, uu->w glide spellings) -- printed, counted as
normalization, not silent.

INPUTS / PROCESSES / OUTPUTS / TOLERANCES (the four-element spec)
Inputs:     TITUS roman words of the seated corpus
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
from native_core import Arm, indic_tokenizer
# MECHANISM: explicit chair table; reasoning per chair inline.
TABLE = {
 # vowels: sub-anchor band, length = duration
 "a": ("A,,","a open: anchor A"), "ā": ("A,,2","ā long: duration 2"),
 "ə": ("_A,,","ə central mid: flattened anchor"), "ə̄": ("_A,,2","ə̄ long: duration 2"),
 "e": ("E,,","e front mid: E"), "ē": ("E,,2","ē long: duration 2"),
 "o": ("F,,","o back mid rounded: F"), "ō": ("F,,2","ō long: duration 2"),
 "å": ("^A,,","å rounded a: sharpened anchor"), "ą": ("=A,,","ą nasal a: natural-signed anchor, nasalization seated"),
 "i": ("C,,","i front close: C"), "ī": ("C,,2","ī long: duration 2"),
 "u": ("D,,","u back close: D"), "ū": ("D,,2","ū long: duration 2"),
 # velar stops/fricatives: pitch G
 "k": ("G","k voiceless velar stop: plain mid G"), "g": ("G,","g voiced: from below"),
 "γ": ("_G,","γ voiced velar fricative: flattened below"), "x": ("^G","x voiceless velar fricative: sharpened"),
 "xʷ": ("^^G","xʷ labialized: second sharpening for lip rounding"),
 # palatal affricates: pitch F
 "č": ("F","č voiceless palatal affricate: plain mid F"), "ǰ": ("F,","ǰ voiced: from below"),
 # dental/alveolar: pitch D
 "ṱ": ("=D","ṱ dental fricative seat: natural-signed D"), "θ": ("^D","θ voiceless dental fricative: sharpened"),
 "d": ("D,","d voiced dental stop: from below"), "δ": ("_D,","δ voiced dental fricative: flattened below"),
 "t": ("D","t voiceless dental stop: plain mid D"),
 # labial: pitch C
 "p": ("C","p voiceless labial stop: plain mid C"), "f": ("^C","f labiodental fricative: sharpened"),
 "b": ("C,","b voiced labial stop: from below"), "β": ("_C,","β voiced labial fricative: flattened below"),
 # nasals: flattened, place pitch
 "ŋ": ("_G","ŋ velar nasal: flattened G"), "ŋ́": ("_F","ŋ́ palatal nasal: flattened F"),
 "ŋʷ": ("_g","ŋʷ labialized velar nasal: flattened G raised by lip rounding"),
 "n": ("_D","n dental nasal: flattened D"), "m": ("_C","m labial nasal: flattened C"),
 # glides/liquid
 "y": ("_F,","y palatal glide: flattened below F, leaning to i"),
 "w": ("_G,,","w labial-velar glide: flattened in sub-anchor G, leaning to u"),
 "v": ("_C,,","v labiodental approximant: flattened sub-anchor C"),
 "r": ("^D,","r tap/trill: sharpened below D"),
 # sibilants: E band alveolar, F palatal
 "s": ("^E","s alveolar fricative: sharpened E band"), "z": ("^E,","z voiced: sharpened below"),
 "š": ("^F","š palatal fricative: sharpened F"), "ž": ("^F,","ž voiced: sharpened below"),
 "ṣ̌": ("=F","ṣ̌ sibilant seat: natural-signed F"),
 "h": ("^A,","h glottal breath: sharpened A below mid"),
 # chairs the ORDER inventory dropped, seated here with reasoning:
 "c": ("=f","c voiceless palatal stop: natural-signed F, distinct from affricate č"),
 "j": ("=F,","j voiced palatal stop: natural-signed below F, distinct from ǰ"),
 "l": ("_d","l lateral (loan seat): flattened below D"),
 "ṇ": ("_E","ṇ retroflex nasal: flattened E band"),
 "š\u0301": ("^f","š́ palatalized sibilant (Geldner acute): sharpened F raised"),
 "x\u0301": ("^g","x́ palatalized velar fricative: sharpened G raised"),
 "ś": ("^f,","ś palatal fricative loan seat: sharpened below raised F"),
 "ṣ": ("=E","ṣ retroflex fricative loan seat: natural-signed E"),
 "ṭ": ("E","ṭ retroflex stop loan seat: plain E band"),
 "ḥ": ("^^A,,","ḥ visarga loan seat: sharpened sub-anchor A"),
 "ṃ": ("__A,,","ṃ anusvara loan seat: flattened sub-anchor A"),
 "ġ": ("=G,","ġ voiced velar fricative loan seat: natural-signed below G"),
 "ẏ": ("_f","ẏ glide variant seat: flattened raised F"),
 "q": ("G,,","q uvular stop loan seat: sub-anchor G, back of mouth"),
}
CHAIRS = {k: v[0] for k, v in TABLE.items()}
REASONING = {k: v[1] for k, v in TABLE.items()}
def normalize(w):
    # DOCTRINE: prior seat's declared glyph unifications, carried.
    w = unicodedata.normalize("NFC", w.lower())
    w = w.replace("\u03d1","θ").replace("\u03f4","θ")
    w = w.replace("t\u0330","ṱ").replace("š\u0323","ṣ̌")
    w = w.replace("x\u1d65","xʷ").replace("ŋ\u1d65","ŋʷ")
    w = w.replace("ā\u030a","å").replace("a\u030a","å")
    w = "".join(ch for ch in w if unicodedata.category(ch) != "Mn"
                or ch in "\u0304\u0301\u030c")
    return unicodedata.normalize("NFC", w.replace("ii","y").replace("uu","w"))
ARM = Arm("Avestan", CHAIRS, REASONING, indic_tokenizer(CHAIRS, normalize))
