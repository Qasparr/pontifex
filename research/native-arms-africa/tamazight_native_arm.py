#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
TAMAZIGHT NATIVE ARM -- IRCAM Tifinagh by place, emphasis and gemination
REASONING: three full vowels a i u sub-anchor plus schwa flattened
beside a (66 in 278,180 letters in the corpus -- the chair seats,
the corpus barely sounds it, printed). Emphatic/pharyngealized
chairs sink below their plain kin (d/t/s/z/r emphatics), labialized
k/g double-flatten, uvular q/x/gh and pharyngeal h/ayn take the G
back pitch. Consonant gemination is phonemic and written double:
sounded duration 2, never two chairs. Extended p seats (once in
corpus) though outside IRCAM 33. Ancient Libyco-Berber arm remains
NOT-SEATED (audit gate), printed in ROSTER.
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
CHAIRS = {'ⴰ': 'F,,', 'ⵉ': 'C,,', 'ⵓ': 'B,,', 'ⴻ': '_F,,', 'ⴱ': '_C', 'ⴼ': '^C', 'ⵒ': 'C', 'ⵜ': 'D', 'ⴷ': '_D', 'ⵙ': '^D', 'ⵣ': '^D,', 'ⵛ': '^E', 'ⵊ': '_E', 'ⴽ': 'F', 'ⴳ': '_F', 'ⴽⵯ': '__F', 'ⴳⵯ': '__F,', 'ⵇ': 'G', 'ⵅ': '^G', 'ⵖ': '^G,', 'ⵀ': '^A', 'ⵃ': '^g', 'ⵄ': '_G', 'ⴹ': '_D,', 'ⵟ': 'D,', 'ⵚ': '^D,,', 'ⵥ': '^D,,,', 'ⵕ': '^B,', 'ⵎ': '=C,', 'ⵏ': '=D,', 'ⵍ': '=B,', 'ⵔ': 'B', 'ⵡ': '__C,', 'ⵢ': '_e'}
MERGE_DOUBLES = ['ⴱ', 'ⴼ', 'ⵒ', 'ⵜ', 'ⴷ', 'ⵙ', 'ⵣ', 'ⵛ', 'ⵊ', 'ⴽ', 'ⴳ', 'ⴽⵯ', 'ⴳⵯ', 'ⵇ', 'ⵅ', 'ⵖ', 'ⵀ', 'ⵃ', 'ⵄ', 'ⴹ', 'ⵟ', 'ⵚ', 'ⵥ', 'ⵕ', 'ⵎ', 'ⵏ', 'ⵍ', 'ⵔ', 'ⵡ', 'ⵢ']
ALIASES = {}
ARM = Arm('tamazight', 'Tamazight (Tifinagh) -- native arm', CHAIRS, MERGE_DOUBLES,
          merge_max=2, aliases=ALIASES)
# 93 -- Live, Love, and let Love, Live.
