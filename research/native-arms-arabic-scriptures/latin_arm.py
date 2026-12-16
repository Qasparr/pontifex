#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Method of Science, Aim of Religion."

LATIN (CLASSICAL) NATIVE ARM -- INSTRUMENT ONLY (Picatrix NOT-SEATED)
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

Scientific Illuminism: reasoning inline. CAN'T, with proof: the
Picatrix own tongues are Arabic (Ghaya, Ritter) and Latin
(Pingree); both stand NOT REACHED in the audit -- no open digital
edition seated, and the seated layers are modern English
translations (Atallah 2002, Attrell-Porreca 2019) whose use as a
Latin/Arabic corpus would be false and whose copyright gate is
never crossed here. This Latin arm is BUILT as instrument
(inventory + synthetic roundtrip); composition battery NOT-SEATED.
Lift: a lawful seated Pingree Latin text (or Ritter Arabic for
arabic_arm) in the corpus seat; battery.py then courts unchanged.
Classical values seated (c=/k/, v=/w/, i vowel/glide dual seat
printed); medieval/ecclesiastical partings (c before e/i, ti)
are printed as partings, not folded into the classical chairs.

THE MAP (place -> pitch, manner -> accidental/register,
vowel length & gemination -> duration 2, diphthong -> held 2)
------------------------------------------------------------
VOWEL ANCHORS: a A,, e D,, i C,, o E,, u B,, y _C,, (Greek
  front-rounded loan flattened toward i). Long macron vowels
  duration 2: a-long A,,2 etc. -- quantity phonemic, never folded.
DIPHTHONGS held sharpened anchors: ae ^D,,2, oe ^E,,2,
  au ^A,,2, ei ^C,,2, eu ^B,,2, ui _C,,2 (rare, flattened).
STOPS: p C b c, t D d d, c F (always /k/ classical), g f,
  qu _F (/kw/ labialized flattened), k =F, (rare loan chair).
  Greek aspirate loans sharpened+sunk: ph ^C,, th ^D,, ch ^F,,.
FRICATIVES: f ^C, s ^E, h ^A (glottal breath), z ^e (Greek
  loan voiced), x ^F, (/ks/ cluster sunk), v _B, (/w/ glide
  flattened toward u; u/v orthographic parting printed -- v is
  its own chair, u the vowel anchor), j _a (post-classical
  consonantal-i chair seated distinct where editions print it).
NASALS A: m A, n A. LIQUIDS B: l B, r b (trill).
GEMINATES duration 2 by doubling law (ll, ss, tt... phonemic).
Case-fold declared; u/v and i/j NOT folded into each other.

Inputs: Latin UTF-8 (macrons optional; absence is the edition's).
Outputs: ABC/chairs/stats. Tolerances: synthetic roundtrip exact;
battery NOT-SEATED above with lift.

93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

import re

import engine

CHAIR_INFO = {
    "a": ("A,,", "/a/", "open anchor"), "e": ("D,,", "/e/", "mid front"),
    "i": ("C,,", "/i~j/", "close front, glide dual seat printed"),
    "o": ("E,,", "/o/", "mid back round"), "u": ("B,,", "/u/", "close back"),
    "y": ("_C,,", "/y/ Greek loan", "front-rounded flattened toward i"),
    "ā": ("A,,2", "/a:/", "long a duration 2"), "ē": ("D,,2", "/e:/", "long e"),
    "ī": ("C,,2", "/i:/", "long i"), "ō": ("E,,2", "/o:/", "long o"),
    "ū": ("B,,2", "/u:/", "long u"), "ȳ": ("_C,,2", "/y:/", "long y loan"),
    "ae": ("^D,,2", "/ai/", "diphthong held sharpened"),
    "oe": ("^E,,2", "/oi/", "diphthong held"), "au": ("^A,,2", "/au/", "diphthong held"),
    "ei": ("^C,,2", "/ei/", "diphthong held"), "eu": ("^B,,2", "/eu/", "diphthong held"),
    "ui": ("=C,,2", "/ui/", "rare diphthong flattened held"),
    "æ": ("^D,,3", "/ai/ ligature", "ae ligature own chair held 3"),
    "œ": ("^E,,3", "/oi/ ligature", "oe ligature own chair held 3"),
    "p": ("C", "/p/", "bilabial stop"), "b": ("c", "/b/", "voiced rises"),
    "t": ("D", "/t/", "dental stop"), "d": ("d", "/d/", "voiced rises"),
    "c": ("F", "/k/ classical", "velar stop, always hard classical"),
    "g": ("f", "/g/", "voiced velar rises"),
    "qu": ("_F", "/kw/", "labialized flattened"),
    "k": ("=F,", "/k/ rare loan", "natural-marked sunk"),
    "ph": ("^C,,", "/pʰ/ Greek loan", "aspirate sharpened+sunk"),
    "th": ("^D,,", "/tʰ/ Greek loan", "aspirate sharpened+sunk"),
    "ch": ("^F,,", "/kʰ/ Greek loan", "aspirate sharpened+sunk"),
    "f": ("^C", "/f/", "labiodental fricative"), "s": ("^E", "/s/", "alveolar fricative"),
    "h": ("^A", "/h/", "glottal breath"), "z": ("^e", "/z/ Greek loan", "voiced rises"),
    "x": ("^F,", "/ks/", "cluster sunk"), "v": ("_B,", "/w/", "glide flattened to u"),
    "j": ("_a", "/j/ post-classical", "consonantal i own chair"),
    "m": ("A,", "/m/", "bilabial nasal low"), "n": ("A", "/n/", "alveolar nasal"),
    "l": ("B", "/l/", "lateral"), "r": ("b", "/r/", "trill vibrant"),
}
for _b in list(CHAIR_INFO):
    if _b not in "aeiouyāēīōūȳæœ" and len(_b) == 1:
        _n, _p, _w = CHAIR_INFO[_b]
        CHAIR_INFO[_b + _b] = (_n + "2", _p + " geminate",
                               _w + "; gemination duration 2")
CHAIR_TO_NOTE = {c: v[0] for c, v in CHAIR_INFO.items()}


def tokenize(text):
    return engine.tokenize_generic(text, CHAIR_TO_NOTE.keys(),
                                   case_fold=True)
