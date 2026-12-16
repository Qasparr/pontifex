#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Method of Science, Aim of Religion."

ITALIAN NATIVE ARM -- INSTRUMENT ONLY (Barnabas own tongue NOT-SEATED)
=====================================================================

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

Scientific Illuminism: reasoning inline. CAN'T, with proof: the
Gospel of Barnabas own tongue is Italian, but no lawful seated
Italian corpus exists in the audit -- the corpus of record is the
Ragg 1907 English layer; the reachable Italian is interleaved OCR
in the 1907 parallel edition, a parted corpus road printed in the
audit and never smoothed. So this arm is BUILT as instrument
(inventory, tokenization, synthetic roundtrip) and its composition
battery stands NOT-SEATED. Lift: a seated Italian manuscript-
tradition text (Vienna MS transcription or lawful edition) placed
in the corpus seat; then battery.py courts it unchanged. Running
the Italian arm over English Ragg text would be a category error
and is refused with this reasoning printed.

THE MAP (place -> pitch, manner -> accidental/register,
gemination -> duration 2, stress accent -> duration 3)
------------------------------------------------------------
VOWEL ANCHORS: a A,, e D,, i C,, o E,, u B,, (a-u-i-e-o
  traversal). Grave stress held duration 3: a-grave A,,3 etc.;
  acute close e/i sharpened+held: e-acute ^D,,3 (close e is a
  distinct phoneme seat from open e-grave).
STOPS: p C b c (voiced rises), t D d d, c/k F (c before a/o/u;
  k loan chair =F, natural-marked foreign seat), g f (before
  a/o/u), ch =F (hard-c marker before e/i, own chair), gh =f
  (hard-g marker), qu _F (labialized /kw/ flattened).
AFFRICATES palatal E: c before e/i E (tS), g before e/i e
  (dZ voiced rises), z ^e (ts~dz; voicing not orthographic,
  parting printed, one chair).
FRICATIVES sharpened: f ^C, v ^c (voiced rises), s ^E
  (intervocalic voicing not orthographic, printed), sc before
  e/i ^F (S; sc before a/o/u is s+k, tokenized so), h =G,,
  (silent etymological seat, sounded as chair, never dropped),
  x ^E, (ks loan), j _a (glide loan), w _B, (loan), y _a,
  (loan front glide sunk).
NASALS A: m A,,? NO m A, n A, gn a (palatal nasal rises --
  own chair, not g+n). LIQUIDS B: l B, gli _B (palatal lateral
  flattened toward glide, own chair not g+l+i), r b (trill).
GEMINATES duration 2: bb cc dd ff gg ll mm nn pp rr ss tt vv zz
  and digraph geminates (cch, ggh, ssc...) via doubling law --
  Italian length is phonemic, never folded. Context chairs
  (cE = c before e/i etc.) are internal chair ids; decode emits
  the grapheme, vowel remains its own chair.
Case-fold declared. Apostrophe elision separator counted in
normalizations? It separates words (l'amico); printed here.

Inputs: Italian UTF-8. Outputs: ABC/chairs/stats. Tolerances:
roundtrip exact on synthetic inventory; battery NOT-SEATED above.

93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

import collections
import re
import unicodedata

import engine

CHAIR_INFO = {
    "a": ("A,,", "/a/", "open anchor"), "e": ("D,,", "/e~ɛ/", "mid front"),
    "i": ("C,,", "/i/", "close front"), "o": ("E,,", "/o~ɔ/", "mid back round"),
    "u": ("B,,", "/u/", "close back"),
    "à": ("A,,3", "/ˈa/", "stressed held 3"), "è": ("D,,3", "/ˈɛ/", "open stressed"),
    "é": ("^D,,3", "/ˈe/", "close e sharpened+held, distinct phoneme"),
    "ì": ("C,,3", "/ˈi/", "stressed held"), "ò": ("E,,3", "/ˈɔ/", "open stressed"),
    "ó": ("^E,,3", "/ˈo/", "close o sharpened+held"),
    "ù": ("B,,3", "/ˈu/", "stressed held"), "í": ("^C,,3", "/ˈi/", "acute i seat"),
    "p": ("C", "/p/", "bilabial stop"), "b": ("c", "/b/", "voiced rises"),
    "t": ("D", "/t/", "dental stop"), "d": ("d", "/d/", "voiced rises"),
    "c": ("F", "/k/ before a/o/u", "velar stop"),
    "cʃ": ("E", "/tʃ/ c before e/i", "palatal affricate, context chair"),
    "g": ("f", "/g/ before a/o/u", "voiced velar rises"),
    "gʤ": ("e", "/dʒ/ g before e/i", "voiced affricate rises"),
    "ch": ("=F", "/k/ ch before e/i", "hard marker own chair"),
    "gh": ("=f", "/g/ gh before e/i", "hard marker own chair"),
    "qu": ("_F", "/kw/", "labialized velar flattened"),
    "k": ("=F,", "/k/ loan", "foreign chair natural-marked sunk"),
    "f": ("^C", "/f/", "labiodental fricative"),
    "v": ("^c", "/v/", "voiced fricative rises"),
    "s": ("^E", "/s~z/", "alveolar; voicing parting printed"),
    "scʃ": ("^F", "/ʃ/ sc before e/i", "postalveolar, context chair"),
    "z": ("^e", "/ts~dz/", "affricate; voicing parting printed"),
    "h": ("=G,,", "silent h", "etymological seat, not dropped"),
    "x": ("^E,", "/ks/ loan", "cluster loan sunk"),
    "j": ("_a", "/j/ loan glide", "flattened to i"),
    "w": ("_B,", "/w/ loan", "flattened to u, sunk"),
    "y": ("_a,", "/j~i/ loan", "front loan sunk"),
    "m": ("A,", "/m/", "bilabial nasal low"), "n": ("A", "/n/", "alveolar nasal"),
    "gn": ("a", "/ɲ/", "palatal nasal rises, own chair"),
    "l": ("B", "/l/", "lateral"), "gli": ("_B", "/ʎ/", "palatal lateral flattened"),
    "r": ("b", "/r/", "trill vibrant"),
}
# Geminates: doubling law, duration 2 (phonemic length).
for _b in list(CHAIR_INFO):
    if _b not in "aeiouàèéìòóùíh":
        _n, _p, _w = CHAIR_INFO[_b]
        _g = {"cʃ": "ccʃ", "gʤ": "ggʤ", "scʃ": "sscʃ"}.get(_b, _b + _b)
        CHAIR_INFO[_g] = (re.sub(r"(\d+)$", lambda m: str(int(m.group(1))*2), _n)
                          if re.search(r"\d$", _n) else _n + "2",
                          _p + " geminate", _w + "; gemination duration 2")
CHAIR_TO_NOTE = {c: v[0] for c, v in CHAIR_INFO.items()}
CHAIR_TEXT = {c: {"cʃ": "c", "gʤ": "g", "scʃ": "sc", "ccʃ": "cc",
                  "ggʤ": "gg", "sscʃ": "ssc"}.get(c, c) for c in CHAIR_INFO}


def tokenize(text):
    """Context-aware longest match: c/g/sc value by following vowel,
    gli/gn/ch/gh/qu digraphs, geminates before singles."""
    text = unicodedata.normalize("NFC", text).lower()
    phrases, phrase, word = [], [], []
    foreign = collections.Counter()

    def end_word():
        nonlocal word
        if word:
            phrase.append(word); word = []

    def end_phrase():
        nonlocal phrase
        end_word()
        if phrase:
            phrases.append(phrase); phrase = []

    i = 0
    while i < len(text):
        ch = text[i]
        if ch in engine.PHRASE_END:
            end_phrase(); i += 1; continue
        if ch in engine.SEPARATORS or ch == "'":
            end_word(); i += 1; continue
        rest = text[i:]
        chair = take = None
        # Ordered rules, longest/context first; reasoning in header.
        for pat, cid in ((r"ssc(?=[ei])", "sscʃ"), (r"sc(?=[ei])", "scʃ"),
                         (r"cc(?=[ei])", "ccʃ"), (r"gg(?=[ei])", "ggʤ"),
                         (r"cch", "cch"), (r"ggh", "ggh"),
                         (r"gli(?=[aeiouàèéìòù\s\.,;:!?]|$)", "gli"),
                         (r"gn", "gn"), (r"ch", "ch"), (r"gh", "gh"),
                         (r"qu", "qu"), (r"c(?=[ei])", "cʃ"),
                         (r"g(?=[ei])", "gʤ")):
            m = re.match(pat, rest)
            if m and cid in CHAIR_TO_NOTE:
                chair, take = cid, m.end(); break
        if chair is None and len(rest) >= 2 and rest[:2] in CHAIR_TO_NOTE \
                and rest[0] == rest[1]:
            chair, take = rest[:2], 2
        if chair is None and ch in CHAIR_TO_NOTE:
            chair, take = ch, 1
        if chair is None:
            foreign[ch] += 1; end_word(); i += 1
        else:
            word.append(chair); i += take
    end_phrase()
    return {"phrases": phrases, "foreign": foreign, "normalizations": 0}
