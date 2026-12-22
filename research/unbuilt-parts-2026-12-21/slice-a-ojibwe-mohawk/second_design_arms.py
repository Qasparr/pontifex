#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
SECOND_DESIGN_ARMS.PY -- sonority-strata arms, Ojibwe and Mohawk
================================================================
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXI day of December, Dies Lunae, Sol in Capricorn,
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

MECHANISM: Design II, frozen in DESIGN-FREEZE.md section II before
any strike. Pitch class = sonority stratum (A low vowel, B mid
vowels, C high vowel, D sonorant consonants, E fricatives,
F lenis/plain stops, G fortis stops + glottal closure); register
= place front-low to back-high; accidental = secondary setting
(^ frication, _ nasalization/glide-lean, = affricate release);
duration 2 = phonemic length. Same chair inventories as Design I
(25 Ojibwe / 21 Mohawk), same NativeArm core, same tokenizer,
same roundtrip law. Only the axis assignment parts.
DOCTRINE: Design I seats pitch = place and pools vowel quality
with consonant place (Ojibwe a/m/n/y all A; Mohawk E vacant
entire). Sonority is the tongues' other primary axis -- syllable
nucleus over sonorant over fricative over stop -- and the Aymara
court seated this variant in principle ("register =
sonority-family, accidental = laryngeal setting, vowels as
triad", aymara-native-arm MAGVS section II). One second design
per tongue, struck once, verdict honest either way; a third
design dealt after seeing results would break NA-09. Design I
stands of record, marked, never vanished.
Inputs: chair inventories of record. Processes: NativeArm
construction (token uniqueness asserted by the core).
Outputs: OJIBWE_II, MOHAWK_II arms. Tolerances: roundtrip exact;
foreign counted, never sounded.
93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

import pathlib
import sys

# MECHANISM: import the shared grammar from the leg of record.
# DOCTRINE: reuse, never copy -- a copied core can drift from the
# seated law; an imported one cannot (BATTERY-SPEC V.2 pattern).
_LEG = (pathlib.Path(__file__).resolve().parents[2]
        / "native-arms-north-america")
sys.path.insert(0, str(_LEG))
from native_arm_core import NativeArm  # noqa: E402

# ------------------------------------------------------------------
# OJIBWE DESIGN II -- 25 chairs, reasoning per stratum.
# A low vowel: a/aa, the anchor mother, sub-anchor register.
#   Length is duration 2, never a new stratum (agim/aagim law).
# B mid vowels: e (front, lower register, long-only so duration
#   2 as seated in Design I), o/oo (back, one register above e).
# C high vowel: i/ii. Vowel strata descend A-B-C as height rises:
#   intrinsic intensity falls, and the pitch letter falls with it.
# D sonorant consonants: m labial lowest, n alveolar, w labial
#   glide flattened (lips lean to u), y palatal glide flattened.
# E fricatives sharpened: z alveolar lenis, zh palatal lenis,
#   s/sh fortis one register band above their lenis pair, h
#   glottal lowest of the stratum.
# F lenis stops/affricate: b labial, d alveolar, g velar,
#   j affricate natural-marked at palatal register.
# G fortis stops/affricate + glottal: p labial, t alveolar,
#   k velar, ch affricate natural-marked, ' glottal closure
#   lowest -- least sonorous seat in the tongue.
_OJIBWE_II_CHAIRS = {
    "a": "A,,,", "aa": "A,,,2",
    "e": "B,,,2", "o": "B,,", "oo": "B,,2",
    "i": "C,,,", "ii": "C,,,2",
    "m": "D,,", "n": "D,", "w": "_D,", "y": "_D",
    "z": "^E,", "zh": "^E", "s": "^e", "sh": "^e'", "h": "^E,,",
    "b": "F,,", "d": "F,", "g": "F", "j": "=F",
    "p": "G,,", "t": "G,", "k": "G", "ch": "=G", "'": "G,,,",
}

# ------------------------------------------------------------------
# MOHAWK DESIGN II -- 21 chairs, same strata law.
# A low vowel a/a:. B mid vowels e/o with nasal en/on flattened
#   at their oral counterpart's register -- nasalization is
#   accidental, never a stratum, never folded into e/o.
# C high vowel i/i:. D sonorants n (the one nasal consonant; no
#   m chair, the gap is the tongue's own), r liquid, w/y glides
#   flattened. E fricatives s alveolar, h glottal, sharpened.
# F the two stops t alveolar, k velar -- Mohawk seats no
#   lenis/fortis series, so the stop stratum is F entire.
# G glottal ' alone, lowest: rarity in the 1880 spelling prints
#   honest, no chair invented to fill the stratum.
_MOHAWK_II_CHAIRS = {
    "a": "A,,,", "a:": "A,,,2",
    "e": "B,,,", "e:": "B,,,2", "o": "B,,", "o:": "B,,2",
    "en": "_B,,,", "en:": "_B,,,2", "on": "_B,,", "on:": "_B,,2",
    "i": "C,,,", "i:": "C,,,2",
    "n": "D,,", "r": "D,", "w": "_D,", "y": "_D",
    "s": "^E,", "h": "^E,,",
    "t": "F,", "k": "F",
    "'": "G,,,",
}

OJIBWE_II = NativeArm(
    "ojibwe-design-ii",
    "Ojibwe (Anishinaabemowin) -- Design II sonority-strata arm",
    _OJIBWE_II_CHAIRS)
MOHAWK_II = NativeArm(
    "mohawk-design-ii",
    "Mohawk (Kanien'keha) -- Design II sonority-strata arm",
    _MOHAWK_II_CHAIRS)

if __name__ == "__main__":
    # MECHANISM: smoke seat -- chair counts and one roundtrip each.
    # DOCTRINE: an instrument proves itself before any court sits.
    for arm, word in ((OJIBWE_II, "anishinaabe"),
                      (MOHAWK_II, "kanien'keha")):
        abc, _ = arm.encode(word)
        chairs = arm.chairs_of(arm.tokenize(word)["phrases"])
        assert arm.chairs_of(arm.decode(abc)) == chairs
        print(arm.name, "chairs", len(arm.chairs),
              "roundtrip exact", word)
# 93 -- Live, Love, and let Love, Live.
