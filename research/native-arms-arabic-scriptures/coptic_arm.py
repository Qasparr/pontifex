#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

    "Method of Science, Aim of Religion."

COPTIC (SAHIDIC) NATIVE ARM -- phonology-native ABC for Nag Hammadi
===================================================================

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

Scientific Illuminism: reasoning inline with every assignment.
Seat: Gospel of Thomas entire (NHC II,2), Coptic corpus of record.
ORDER mod-7 / VALUE Milesian arms are number, not phonology; the
Demotic-derived chairs (shei fei hori gangia shima dei, kha) which
VALUE left unseated sound here in full from their articulation.

THE MAP (Sahidic values; place -> pitch, manner -> accidental/
register, length -> duration, supralinear stroke -> duration 3)
----------------------------------------------------------------
VOWEL ANCHORS sub-register: alfa A,, (a), o E,, (short o),
  oou E,,2 (long oo -- duration, never folded), eie D,, (e),
  hate D,,2 (long e), iauda C,, (i), ua B,, (u/w dual seat
  printed: ua is vowel u and glide w in diphthongs).
STOPS place C-D-F, voiced rises: pi C (p), vida c (b/v voiced
  high), tau D (t), dalda d (d, Greek loans), kapa F (k),
  gamma f (g). Aspirated Greek-loan stops sharpened+sunk:
  fi ^C, (ph), thethe ^D, (th), khi ^F, (kh) -- aspiration is
  breath sharpening the stop, sunk under the fricative band.
AFFRICATES palatal E: gangia E (tS~dZ), shima ^E, (tS aspirated,
  sharpened+sunk), dei D' (ti, palatalized dental raised --
  its own chair, not t+i). Cluster chairs: ksi ^F,, (ks),
  psi ^C,, (ps) -- one glyph, one chair, sunk cluster seat.
FRICATIVES sharpened: fei ^C, (f, Demotic chair), sima ^E (s),
  zata ^e (z voiced rises), shei ^F (S), hori ^A (h glottal
  breath), kha ^G (x, Bohairic-leaning chair seated though
  absent in Thomas -- inventory complete, absence measured).
NASALS A: mi A, (m low), ni A (n). LIQUIDS B: laula B (l),
  ro b (r vibrant). Tau-ro symbol =D,, (abbreviation chair
  seated distinct, counted where it occurs).
SUPRALINEAR STROKE holds its seat in a duration band (+6):
  syllabic consonant / nomen-sacrum stroke, chair distinct,
  never folded. Diaeresis band +12 (separation held apart);
  macron band +18 (length held). Bands disjoint from base <=2. Generated chairs inherit base
  reasoning + stroke law.
Case-fold declared (capitals are display, not chairs).
Foreign glyphs counted, never sounded.

Inputs: Coptic Unicode text. Processes: longest-match chairs
(base+stroke one chair). Outputs: ABC, chairs, stats.
Tolerances: roundtrip exact 100.0%; uniqueness asserted.

93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

import engine

CHAIR_INFO = {
    "ⲁ": ("A,,", "/a/ alfa", "open anchor"),
    "ⲟ": ("E,,", "/o/ o", "short round anchor"),
    "ⲱ": ("E,,2", "/o:/ oou", "long o, duration 2"),
    "ⲉ": ("D,,", "/e/ eie", "mid front anchor"),
    "ⲏ": ("D,,2", "/e:/ hate", "long e, duration 2"),
    "ⲓ": ("C,,", "/i/ iauda", "close front anchor"),
    "ⲩ": ("B,,", "/u~w/ ua", "u/w dual seat printed"),
    "ⲡ": ("C", "/p/ pi", "bilabial stop C"),
    "ⲃ": ("c", "/b~v/ vida", "voiced labial rises"),
    "ⲧ": ("D", "/t/ tau", "dental stop D"),
    "ⲇ": ("d", "/d/ dalda", "voiced dental rises (loans)"),
    "ⲕ": ("F", "/k/ kapa", "velar stop F"),
    "ⲅ": ("f", "/g/ gamma", "voiced velar rises (loans)"),
    "ⲫ": ("^C,", "/pʰ/ fi", "aspirated stop sharpened+sunk"),
    "ⲑ": ("^D,", "/tʰ/ thethe", "aspirated dental sharpened+sunk"),
    "ⲭ": ("^F,", "/kʰ/ khi", "aspirated velar sharpened+sunk"),
    "ϫ": ("E", "/tʃ~dʒ/ gangia", "palatal affricate E, Demotic chair"),
    "ϭ": ("^E,", "/tʃʰ/ shima", "aspirated affricate sharpened+sunk"),
    "ϯ": ("D'", "/ti/ dei", "palatalized dental raised, own chair"),
    "ⲝ": ("^F,,", "/ks/ ksi", "cluster glyph, sunk seat"),
    "ⲯ": ("^C,,", "/ps/ psi", "cluster glyph, sunk seat"),
    "ϥ": ("^C", "/f/ fei", "labial fricative, Demotic chair"),
    "ⲥ": ("^E", "/s/ sima", "alveolar fricative"),
    "ⲍ": ("^e", "/z/ zata", "voiced fricative rises"),
    "ϣ": ("^F", "/ʃ/ shei", "postalveolar fricative, Demotic chair"),
    "ϩ": ("^A", "/h/ hori", "glottal breath, Demotic chair"),
    "ϧ": ("^G", "/x/ kha", "velar fricative; seated though absent in Thomas"),
    "ⲙ": ("A,", "/m/ mi", "bilabial nasal low"),
    "ⲛ": ("A", "/n/ ni", "alveolar nasal"),
    "ⲗ": ("B", "/l/ laula", "lateral liquid"),
    "ⲣ": ("b", "/r/ ro", "vibrant high"),
    "⳨": ("=D,,", "tau-ro symbol", "abbreviation chair seated distinct"),
}

# Stroke chairs: duration-code bands disjoint from base durations
# (base <=2; overline +6, diaeresis +12, macron +18) so every
# base+mark chair is unique and decode exact. Reasoning: the stroke
# holds its seat beyond ordinary length -- syllabic consonants and
# nomina sacra are held seats; diaeresis holds vowels apart longer;
# macron is length itself. Bands printed, never folded.
import re as _re


def _stroke(note, add):
    m = _re.search(r"(\d+)$", note)
    if m:
        return note[:m.start()] + str(int(m.group(1)) + add)
    return note + str(1 + add)


for _mark, _add, _name in (("̅", 6, "supralinear stroke (syllabic held seat)"),
                           ("̈", 12, "diaeresis (separation held apart)"),
                           ("̄", 18, "macron (length held)")):
    for _b in list(CHAIR_INFO):
        if len(_b) == 1:
            _note, _phon, _why = CHAIR_INFO[_b]
            CHAIR_INFO[_b + _mark] = (
                _stroke(_note, _add), _phon + " + " + _name,
                _why + f"; {_name}, duration band +{_add}, never folded")

CHAIR_TO_NOTE = {c: v[0] for c, v in CHAIR_INFO.items()}


def tokenize(text):
    return engine.tokenize_generic(text, CHAIR_TO_NOTE.keys(),
                                   case_fold=True)
