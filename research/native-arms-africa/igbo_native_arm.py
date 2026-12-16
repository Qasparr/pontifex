#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
IGBO NATIVE ARM -- Onwu chairs, ATR pairs and labial-velars
REASONING: eight vowels in ATR pairs: tense i e o u plain, lax
i/o/u-dot flattened (_) at the same pitch -- the dot is a chair,
never dress. a is the open anchor. Labial-velar double stops gb/kp
(and labialized gw/kw) rise a register above their single-place kin:
two closures sounded as one raised seat. Digraphs ch sh gh nw ny are
single chairs. Tone marks where written move register; unmarked
vowels print as unmarked, not as claimed mid tone. Long vowels by
doubling = duration 2.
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
CHAIRS = {'i': 'C,,', 'í': 'C,', 'ì': 'C,,,', 'ī': '=C,,', 'î': '^C,,', 'ị': '_C,,', 'ị́': '_C,', 'ị̀': '_C,,,', 'ị̄': '__C,,', 'ị̂': '^^C,,', 'e': 'D,,', 'é': 'D,', 'è': 'D,,,', 'ē': '=D,,', 'ê': '^D,,', 'a': 'F,,', 'á': 'F,', 'à': 'F,,,', 'ā': '=F,,', 'â': '^F,,', 'o': 'A,,', 'ó': 'A,', 'ò': 'A,,,', 'ō': '=A,,', 'ô': '^A,,', 'ọ': '_G,,', 'ọ́': '_G,', 'ọ̀': '_G,,,', 'ọ̄': '__G,,', 'ộ': '^^G,,', 'u': 'B,,', 'ú': 'B,', 'ù': 'B,,,', 'ū': '=B,,', 'û': '^B,,', 'ụ': '_B,,', 'ụ́': '_B,', 'ụ̀': '_B,,,', 'ụ̄': '__B,,', 'ụ̂': '^^B,,', 'b': '_C', 'p': 'C', 'f': '^C', 'v': '^C,', 't': 'D', 'd': '_D', 's': '^D', 'z': '^D,', 'ch': 'E', 'j': '_E', 'sh': '^E', 'k': 'F', 'g': '_F', 'gh': '^G', 'h': '^A', 'gb': '_c', 'kp': 'c', 'gw': '_f', 'kw': 'f', 'm': '=C,', 'n': '_D,', 'nw': '=c', 'ny': '=E,', 'ṅ': '=F,', 'l': '=B,', 'r': 'B', 'w': '__C,', 'y': '_e'}
MERGE_DOUBLES = ['a', 'e', 'i', 'ị', 'o', 'ọ', 'u', 'ụ']
ALIASES = {}
ARM = Arm('igbo', 'Igbo -- native arm', CHAIRS, MERGE_DOUBLES,
          merge_max=2, aliases=ALIASES)
# 93 -- Live, Love, and let Love, Live.
