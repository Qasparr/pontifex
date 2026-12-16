#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
DINKA NATIVE ARM -- breathy register, three lengths, tone boundary
REASONING: seven qualities (open e/o beyond the five mothers) plus
breathy series flattened (_) -- u unpaired, the attested hole kept.
Length short/mid/long is DURATION 1/2/3 by doubling/tripling in
dress, never folded. Alphabet chairs dh nh ny th single seats;
dental/alveolar place partings ride register. Tone is phonemic and
UNWRITTEN in the orthography of record: printed boundary, no tone
invented. No seated running corpus (audit gate): instrument built,
battery NOT-SEATED.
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
CHAIRS = {'i': 'C,,', 'e': 'D,,', 'ɛ': 'E,,', 'a': 'F,,', 'ɔ': 'G,,', 'o': 'A,,', 'u': 'B,,', 'ï': '^C,,', 'ë': '^D,,', 'ɛ̈': '_E,,', 'ä': '^F,,', 'ɔ̈': '_G,,', 'ö': '^A,,', 'b': '_C', 'p': 'C', 't': 'D', 'th': '^d', 'd': '_D', 'dh': '_d', 'c': 'E', 'j': '_E', 'k': 'F', 'g': '_F', 'ɣ': '^G', 'm': '=C,', 'n': '_D,', 'nh': 'd', 'ny': '=E,', 'ŋ': '=F,', 'l': '=B,', 'r': 'B', 'w': '__C,', 'y': '_e'}
MERGE_DOUBLES = ['i', 'e', 'ɛ', 'a', 'ɔ', 'o', 'u', 'ï', 'ë', 'ɛ̈', 'ä', 'ɔ̈', 'ö', 'ä', 'ë', 'ï', 'ö']
ALIASES = {}
ARM = Arm('dinka', 'Dinka -- native arm', CHAIRS, MERGE_DOUBLES,
          merge_max=3, aliases=ALIASES)
# 93 -- Live, Love, and let Love, Live.
