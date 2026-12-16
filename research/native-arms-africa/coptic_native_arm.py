#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
COPTIC NATIVE ARM -- Sahidic chairs sounded by articulation
REASONING: vowels are the sub-anchor drone (i C,, e D,, a F,, o A,,
ou B,,); eta/omega are the LONG seats of e/o and sound as duration 2,
never folded. Place takes pitch class (labial C, dental D, palatal E,
velar F, uvular-guttural G/A), voicing flattens (_), frication
sharpens (^), Greek aspirate dress (phi/theta/khi) rises a register,
Demotic-derived chairs (shai fai hai khima djandja chima ti) seat in
full -- the VALUE arm dropped them. Supralinear stroke = syllabic
consonant: a beat held, duration 2, counted, never stripped as the old fold did.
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
CHAIRS = {'ⲓ': 'C,,', 'ⲉ': 'D,,', 'ⲏ': 'D,,2', 'ⲁ': 'F,,', 'ⲟ': 'A,,', 'ⲱ': 'A,,2', 'ⲩ': 'B,,', 'ⲃ': '_C', 'ⲡ': 'C', 'ⲫ': '^c', 'ϥ': '^C', 'ⲧ': 'D', 'ⲇ': '_D', 'ⲑ': '^d', 'ⲥ': '^D', 'ϣ': '^E', 'ϫ': '_E', 'ϭ': 'E', 'ϯ': 'd', 'ⲕ': 'F', 'ⲅ': '_F', 'ⲭ': '^f', 'ϧ': '^G', 'ϩ': '^A', 'ⲍ': '^D,', 'ⲝ': '^F,', 'ⲯ': '^C,', 'ⲙ': 'C,', 'ⲛ': 'D,', 'ⲗ': 'B,', 'ⲣ': 'B', 'ⲃ̅': '_C2', 'ⲃ̄': '_C3', 'ⲡ̅': 'C2', 'ⲡ̄': 'C3', 'ⲫ̅': '^c2', 'ⲫ̄': '^c3', 'ϥ̅': '^C2', 'ϥ̄': '^C3', 'ⲧ̅': 'D2', 'ⲧ̄': 'D3', 'ⲇ̅': '_D2', 'ⲇ̄': '_D3', 'ⲑ̅': '^d2', 'ⲑ̄': '^d3', 'ⲥ̅': '^D2', 'ⲥ̄': '^D3', 'ϣ̅': '^E2', 'ϣ̄': '^E3', 'ϫ̅': '_E2', 'ϫ̄': '_E3', 'ϭ̅': 'E2', 'ϭ̄': 'E3', 'ϯ̅': 'd2', 'ϯ̄': 'd3', 'ⲕ̅': 'F2', 'ⲕ̄': 'F3', 'ⲅ̅': '_F2', 'ⲅ̄': '_F3', 'ⲭ̅': '^f2', 'ⲭ̄': '^f3', 'ϧ̅': '^G2', 'ϧ̄': '^G3', 'ϩ̅': '^A2', 'ϩ̄': '^A3', 'ⲍ̅': '^D,2', 'ⲍ̄': '^D,3', 'ⲝ̅': '^F,2', 'ⲝ̄': '^F,3', 'ⲯ̅': '^C,2', 'ⲯ̄': '^C,3', 'ⲙ̅': 'C,2', 'ⲙ̄': 'C,3', 'ⲛ̅': 'D,2', 'ⲛ̄': 'D,3', 'ⲗ̅': 'B,2', 'ⲗ̄': 'B,3', 'ⲣ̅': 'B2', 'ⲣ̄': 'B3', 'ⲓ̈': '^C,,', 'ⲩ̈': '^B,,'}
MERGE_DOUBLES = []
ALIASES = {}
ARM = Arm('coptic', 'Coptic -- native arm', CHAIRS, MERGE_DOUBLES,
          merge_max=2, aliases=ALIASES)
# 93 -- Live, Love, and let Love, Live.
