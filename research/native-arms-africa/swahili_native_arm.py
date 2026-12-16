#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
SWAHILI NATIVE ARM -- five vowels, prenasalized stops as chairs
REASONING: five vowels sub-anchor; no phonemic tone or length in
the standard tongue, none invented (doubled vowels in the 1915 dress
sound as two chairs, printed). Prenasalized stops mb nd nj ng are
single phonemic chairs and sink a register below their oral kin;
ng-apostrophe (velar nasal alone) seats apart from ng. Arabic-loan
fricatives th dh gh kh/sh seat in the loan register, marked by
height, never merged into native s/z. w sounds in full -- VALUE
dropped 612 of them.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice).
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
Tier: inventory ATTESTED as seated in the Africa audit of record;
mapping CONSTRUCTED (hypothesis, never attested antiquity).
Inputs: native-dress text. Processes: longest-match chairs ->
place/manner/register/duration ABC axes. Outputs: ABC 2.1, exact
decode, foreign counted. Tolerances: roundtrip exact or hard error.
93 -- Live, Love, and let Love, Live.
"""
from native_arm_engine import Arm, note

# MECHANISM: chair -> ABC note. DOCTRINE: reasoning in header above;
# every chair seated, none folded into a neighbour.
CHAIRS = {'i': 'C,,', 'e': 'D,,', 'a': 'F,,', 'o': 'A,,', 'u': 'B,,', 'b': '_C', 'p': 'C', 'f': '^C', 'v': '^C,', 't': 'D', 'd': '_D', 's': '^D', 'z': '^D,', 'ch': 'E', 'j': '_E', 'sh': '^E', 'k': 'F', 'g': '_F', 'h': '^A', 'm': '=C,', 'n': '_D,', 'l': '=B,', 'r': 'B', 'w': '__C,', 'y': '_e', 'th': '^d', 'dh': '^D,,', 'gh': '^G', 'kh': '^g', 'mb': '^^C,', 'nd': '^^D,', 'nj': '^^E,', 'ng': '^^F,', "ng'": '=F,'}
MERGE_DOUBLES = []
ALIASES = {}
ARM = Arm('swahili', 'Swahili -- native arm', CHAIRS, MERGE_DOUBLES,
          merge_max=2, aliases=ALIASES)
# 93 -- Live, Love, and let Love, Live.
