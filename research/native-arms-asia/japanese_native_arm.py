#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
    -- the house motto, seated above every instrument this desk builds

JAPANESE NATIVE ARM -- phonology-native ABC for the Kojiki kana seat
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

THE MAP. Kana parsed to morae: onset chair + vowel chair.
The prior iroha arm stripped dakuten, raised small kana, silenced
sokuon, long-vowel mark, and moraic n -- every one seats here:
voicing (dakuten) sounds from below, handakuten p its own chair,
sokuon Q a closure chair, N a moraic nasal chair, long vowel
duration 2, palatalized onsets (ky sh ch ny hy my ry gy j by py)
their own chairs, wi/we/wo and dji/dzu classical seats distinct.
Onset place -> pitch (labial C, alveolar D, palatal F, velar G,
glottal A); manner register/accidental as house law. Vowels
sub-anchor a A, i C, u flattened D (unrounded), e E, o F.
Pitch accent: NOT-SEATED in kana orthography -- lift: an
accent-marked seat. Corpus seat is the Aozora kana Kojiki (3
volumes); the kanbun wikitext seat carries no kana phonology and
prints as seat limit, not sounded. Tier: inventory ATTESTED,
map CONSTRUCTED.

INPUTS / PROCESSES / OUTPUTS / TOLERANCES (the four-element spec)
Inputs:     Aozora kana runs of the seated Kojiki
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
from native_core import Arm
# MECHANISM: onset table (note, reasoning); vowel table likewise.
ONSETS = {
 "k": ("G","k velar stop plain mid G"), "g": ("G,","g voiced (dakuten) from below"),
 "s": ("^D","s alveolar fricative sharpened D"), "z": ("^D,","z voiced fricative sharpened below"),
 "sh": ("^F","sh palatal fricative sharpened F"), "j": ("^F,","j voiced palatal sharpened below"),
 "t": ("D","t alveolar stop plain mid D"), "d": ("D,","d voiced from below"),
 "ch": ("F","ch palatal affricate plain mid F"), "ts": ("=D","ts alveolar affricate natural-signed D"),
 "n": ("_D","n alveolar nasal flattened D"), "ny": ("_F","ny palatal nasal flattened F"),
 "h": ("^A,","h glottal breath sharpened below A"), "b": ("C,","b voiced labial from below"),
 "p": ("C","p labial stop (handakuten) plain mid C"), "f": ("^C","f labiodental fricative sharpened C"),
 "m": ("_C","m labial nasal flattened C"), "y": ("_F,","y palatal glide flattened below F"),
 "r": ("^E,","r alveolar tap sharpened below E band"), "w": ("_G,,","w labial-velar glide flattened sub-anchor G"),
 "ky": ("_G","ky palatalized velar flattened G"), "gy": ("_G,","gy voiced palatalized flattened below"),
 "hy": ("^A","hy palatalized breath sharpened A"), "by": ("_C,","by voiced palatalized labial flattened below"),
 "py": ("_C,,","py palatalized labial flattened sub-anchor C"),
 "my": ("=C","my palatalized labial nasal natural-signed C"),
 "ry": ("^E","ry palatalized tap sharpened E band"),
 "dji": ("F,","dji (ぢ) classical seat: voiced palatal affricate below F, distinct from j"),
 "dzu": ("=D,","dzu (づ) classical seat: voiced affricate natural-signed below D, distinct from z"),
 "N": ("_A,","moraic nasal N: flattened A below mid, a full mora"),
 "Q": ("^A,,","sokuon Q: glottal closure sharpened sub-anchor, a full mora"),
}
VOWELS = {
 "a": ("A,,","a open anchor"), "i": ("C,,","i front close C"),
 "u": ("_D,,","u close flattened D: unrounded, seated distinct"),
 "e": ("E,,","e mid front E"), "o": ("F,,","o mid back rounded F"),
}
CHAIRS, REASONING = {}, {}
for _t in (ONSETS, VOWELS):
    for _k, (_n, _w) in _t.items(): CHAIRS[_k] = _n; REASONING[_k] = _w
for _v in VOWELS:  # long vowel: same anchor, duration 2
    CHAIRS[_v + "ː"] = CHAIRS[_v] + "2"
    REASONING[_v + "ː"] = REASONING[_v] + "; long vowel duration 2, never folded"
# Kana -> (onset or None, vowel). Rows in gojuon order.
_ROWS = [("", "あいうえお"), ("k","かきくけこ"), ("g","がぎぐげご"),
 ("s","さしすせそ"), ("z","ざじずぜぞ"), ("t","たちつてと"), ("d","だぢづでど"),
 ("n","なにぬねの"), ("h","はひふへほ"), ("b","ばびぶべぼ"), ("p","ぱぴぷぺぽ"),
 ("m","まみむめも"), ("y","やゆよ"), ("r","らりるれろ"), ("w","わゐゑを")]
_V = "aiueo"
KANA = {}
for _on, _row in _ROWS:
    _vs = "aiueo" if len(_row) == 5 else ("auo" if _on == "y" else "aieo")
    for _kana, _v in zip(_row, _vs):
        _o = _on
        if _kana == "し": _o = "sh"
        if _kana == "じ": _o = "j"
        if _kana == "ち": _o = "ch"
        if _kana == "つ": _o = "ts"
        if _kana == "ふ": _o = "f"
        if _kana == "ぢ": _o = "dji"
        if _kana == "づ": _o = "dzu"
        KANA[_kana] = (_o or None, _v)
_SMALL_Y = {"ゃ": "a", "ゅ": "u", "ょ": "o"}
_PAL = {"k":"ky","g":"gy","s":"sh","z":"j","t":"ch","d":"j","n":"ny",
        "h":"hy","b":"by","p":"py","m":"my","r":"ry"}
_SMALL_V = {"ぁ":"a","ぃ":"i","ぅ":"u","ぇ":"e","ぉ":"o"}
def tokenize_word(word):
    # MECHANISM: katakana folded to hiragana (script, not phonology;
    # declared), dakuten KEPT as voiced kana seats. DOCTRINE: what
    # the iroha arm stripped, this arm seats.
    w = "".join(chr(ord(c) - 0x60) if "ァ" <= c <= "ヶ" else c for c in word)
    chairs, foreign, i = [], collections.Counter(), 0
    while i < len(w):
        c = w[i]
        if c == "っ": chairs.append("Q"); i += 1; continue
        if c == "ん": chairs.append("N"); i += 1; continue
        if c == "ー":  # lengthen previous vowel chair
            if chairs and chairs[-1] in VOWELS: chairs[-1] = chairs[-1] + "ː"
            else: foreign[c] += 1
            i += 1; continue
        if c in _SMALL_Y: chairs.extend(["y", _SMALL_Y[c]]); i += 1; continue
        if c in _SMALL_V: chairs.append(_SMALL_V[c]); i += 1; continue
        if c in KANA:
            onset, vowel = KANA[c]; i += 1
            if i < len(w) and w[i] in _SMALL_Y and onset in _PAL:
                onset, vowel = _PAL[onset], _SMALL_Y[w[i]]; i += 1
            elif i < len(w) and w[i] in _SMALL_V and onset:
                vowel = _SMALL_V[w[i]]; i += 1
            if onset: chairs.append(onset)
            chairs.append(vowel); continue
        if c.isalpha() or ord(c) > 127: foreign[c] += 1
        i += 1
    return chairs, foreign
ARM = Arm("Japanese (kana seat)", CHAIRS, REASONING, tokenize_word)
