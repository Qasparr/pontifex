#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
    -- the house motto, seated above every instrument this desk builds

CHINESE NATIVE ARM -- phonology-native ABC on the Mandarin reading seat
=======================================================================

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

THE MAP AND ITS SEAT, PRINTED PLAIN. The texts are Old
Chinese; no Old Chinese reconstruction lexicon seats at this desk,
so the historical-phonology arm prints CAN'T-SEAT (reasoning: a
reconstruction invented here would be a foreign bank in native
dress; proof: corpus seat carries characters + modern readings
only; lift: a seated Baxter-Sagart or equivalent lexicon). What
BUILDS is the reading-seat arm: Mandarin phonology of the seated
Unihan kMandarin readings (tone marks seated, where the prior
pypinyin seat folded tone away). Syllable = initial chair + final
chair bearing tone. Initial place -> pitch (labial C, alveolar D,
retroflex E, palatal F, velar G); aspiration breath rises,
frication sharpens, nasals flatten. Final main vowel sub-anchor,
medial register -3, coda accidental (open natural, glide ^, -n _,
-ng =); TONE IS DURATION, never folded: T1 level held 2, T2
rising 3, T3 dipping 4, T4 falling /2, T5 neutral 1 (CONSTRUCTED
contour-duration seat, printed). Apical vowels (zhi/zi) seat
distinct from i. Roundtrip exact to the pinyin syllable sequence;
homophone characters collapse -- printed, that is the reading
seat's nature. Tier: readings ATTESTED (Unihan), map CONSTRUCTED.

INPUTS / PROCESSES / OUTPUTS / TOLERANCES (the four-element spec)
Inputs:     Unihan kMandarin readings of the seated characters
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
from native_core import Arm, note
INITIALS = {
 "b": ("C","b unaspirated labial stop plain C"), "p": ("c","p aspirated: breath rises"),
 "m": ("_C","m labial nasal flattened"), "f": ("^C","f labiodental fricative sharpened"),
 "d": ("D","d unaspirated alveolar plain D"), "t": ("d","t aspirated: breath rises"),
 "n": ("_D","n alveolar nasal flattened"), "l": ("_D,","l lateral flattened below D"),
 "g": ("G","g unaspirated velar plain G"), "k": ("g","k aspirated: breath rises"),
 "h": ("^G","h velar fricative sharpened G"),
 "j": ("F","j unaspirated palatal affricate plain F"), "q": ("f","q aspirated palatal: breath rises"),
 "x": ("^F","x palatal fricative sharpened F"),
 "zh": ("E","zh unaspirated retroflex affricate plain E"), "ch": ("e","ch aspirated retroflex: breath rises"),
 "sh": ("^E","sh retroflex fricative sharpened E"), "r": ("_E,","r retroflex approximant flattened below E"),
 "z": ("=D","z unaspirated alveolar affricate natural-signed D"),
 "c": ("=d","c aspirated alveolar affricate natural-signed raised"),
 "s": ("^D","s alveolar fricative sharpened D"),
 "y": ("_F,","y palatal glide flattened below F"), "w": ("_G,,","w labial-velar glide flattened sub-anchor"),
}
# final -> (pitch, medial?, coda accidental, reasoning)
FINALS = {
 "a": ("A",0,"","a open"), "o": ("F",0,"","o back rounded"), "e": ("E",0,"","e mid"),
 "ai": ("A",0,"^","ai glide coda sharpened"), "ei": ("E",0,"^","ei glide coda"),
 "ao": ("A",0,"^^","ao u-glide coda double-sharpened"), "ou": ("F",0,"_","ou glide coda flattened"),
 "an": ("A",0,"_","an nasal coda flattened"), "en": ("E",0,"_","en nasal coda"),
 "ang": ("A",0,"=","ang velar nasal coda natural-signed"), "eng": ("E",0,"=","eng velar coda"),
 "ong": ("F",0,"=","ong velar coda"), "er": ("B",0,"^","er r-colored: liquid band B sharpened"),
 "i": ("C",0,"","i front close"), "ia": ("A",1,"","ia medial i register -3"),
 "ie": ("E",1,"","ie medial i"), "iao": ("A",1,"_=","iao medial i, u-glide coda flat-natural"),
 "iu": ("F",1,"_","iu medial i, glide coda"), "ian": ("A",1,"_","ian medial i nasal coda"),
 "in": ("C",1,"_","in medial-seat nasal coda"), "iang": ("A",1,"=","iang medial i velar coda"),
 "ing": ("C",1,"=","ing velar coda"), "iong": ("F",1,"=","iong medial i velar coda"),
 "u": ("D",0,"","u back close"), "ua": ("A",2,"","ua medial u register -3 sharpened"),
 "uo": ("F",2,"","uo medial u"), "uai": ("A",2,"^","uai medial u, glide coda sharpened"),
 "ui": ("E",2,"^","ui medial u glide coda"), "uan": ("A",2,"_","uan medial u nasal coda"),
 "un": ("E",2,"_","un medial u nasal coda"), "uang": ("A",2,"=","uang medial u velar coda"),
 "ueng": ("E",2,"=","ueng medial u velar coda"),
 "ü": ("C",0,"^","ü front rounded: i sharpened"), "üe": ("E",3,"","üe medial ü register -3 flat"),
 "üan": ("A",3,"_","üan medial ü nasal coda"), "ün": ("C",3,"_","ün medial ü nasal coda"),
 "ii": ("B",0,"_","apical vowel after retroflex/alveolar sibilants: B flattened, NOT i"),
}
TONE_DUR = {1: "2", 2: "3", 3: "4", 4: "/2", 5: ""}
TONE_WHY = {1:"T1 high level held duration 2",2:"T2 rising duration 3",
 3:"T3 dipping duration 4",4:"T4 falling cut /2",5:"T5 neutral duration 1"}
CHAIRS, REASONING = {}, {}
for _k, (_n, _w) in INITIALS.items(): CHAIRS[_k] = _n; REASONING[_k] = _w
for _f, (_p, _med, _acc, _w) in FINALS.items():
    for _t in range(1, 6):
        _reg = -2 if _med == 0 else -3
        _a = _acc if _med in (0, 1) else ("^" + _acc if _med == 2 else "_" + _acc if _acc else "_")
        if _med == 3 and _acc == "_": _a = "__"
        CHAIRS[f"{_f}{_t}"] = note(_p, _reg, _a, TONE_DUR[_t])
        REASONING[f"{_f}{_t}"] = f"final {_f}: {_w}; {TONE_WHY[_t]}; tone never folded"
_TONE_MARKS = {"\u0304":1,"\u0301":2,"\u030c":3,"\u0300":4}
def parse_syllable(py):
    """pinyin with tone mark -> [initial?, final+tone] chairs."""
    tone, base = 5, ""
    py = py.lower().replace("ü", "\ue000")  # protect ü from NFD strip
    for ch in unicodedata.normalize("NFD", py):
        if ch in _TONE_MARKS: tone = _TONE_MARKS[ch]
        elif unicodedata.category(ch) != "Mn": base += ch
    base = base.replace("\ue000", "ü").replace("u:", "ü").replace("v", "ü")
    init = ""
    for cand in ("zh","ch","sh","b","p","m","f","d","t","n","l","g","k","h",
                 "j","q","x","r","z","c","s","y","w"):
        if base.startswith(cand): init = cand; break
    final = base[len(init):]
    if init in ("j","q","x") and final.startswith("u"):
        final = "ü" + final[1:]  # orthographic u after j/q/x is ü
    if init in ("zh","ch","sh","r","z","c","s") and final == "i":
        final = "ii"  # apical vowel seat
    if init == "y":  # yi/ya/ye/yao/you/yan/yin/yang/ying/yong/yu...
        final = {"i":"i","a":"ia","e":"ie","ao":"iao","ou":"iu","an":"ian",
                 "in":"in","ang":"iang","ing":"ing","ong":"iong",
                 "u":"ü","ue":"üe","uan":"üan","un":"ün"}.get(final, final)
        init = ""
    if init == "w":
        final = {"u":"u","a":"ua","o":"uo","ai":"uai","ei":"ui","an":"uan",
                 "en":"un","ang":"uang","eng":"ueng"}.get(final, final)
        init = ""
    if final not in FINALS: return None
    return ([init] if init else []) + [f"{final}{tone}"]
def tokenize_word(word):
    # word = one pinyin syllable (reading seat); foreign counted.
    cs = parse_syllable(word)
    if cs is None: return [], collections.Counter({word: 1})
    return cs, collections.Counter()
ARM = Arm("Chinese (Mandarin reading seat)", CHAIRS, REASONING, tokenize_word)
