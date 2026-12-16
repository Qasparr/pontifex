#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
MANDING NATIVE ARM -- seven vowels, palatal/velar nasals
REASONING: the seven-vowel course i e open-e a open-o o u takes
the full pitch traversal C D E F G A B sub-anchor -- epsilons are
chairs, not e/o variants (VALUE seated them at base value). Nasals
climb place m n palatal-n velar-n at C, D, E, F low register.
Length by doubling = duration 2. Tone phonemic, largely unmarked in
the exhibit dress: marks where written move register, absence
printed as boundary. Corpus seat is exhibit scale only (audit
MD-23/24): instrument built, composition battery NOT-SEATED.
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
CHAIRS = {'i': 'C,,', 'í': 'C,', 'ì': 'C,,,', 'ī': '=C,,', 'î': '^C,,', 'e': 'D,,', 'é': 'D,', 'è': 'D,,,', 'ē': '=D,,', 'ê': '^D,,', 'ɛ': 'E,,', 'ɛ́': 'E,', 'ɛ̀': 'E,,,', 'ɛ̄': '=E,,', 'ɛ̂': '^E,,', 'a': 'F,,', 'á': 'F,', 'à': 'F,,,', 'ā': '=F,,', 'â': '^F,,', 'ɔ': 'G,,', 'ɔ́': 'G,', 'ɔ̀': 'G,,,', 'ɔ̄': '=G,,', 'ɔ̂': '^G,,', 'o': 'A,,', 'ó': 'A,', 'ò': 'A,,,', 'ō': '=A,,', 'ô': '^A,,', 'u': 'B,,', 'ú': 'B,', 'ù': 'B,,,', 'ū': '=B,,', 'û': '^B,,', 'b': '_C', 'p': 'C', 'f': '^C', 't': 'D', 'd': '_D', 's': '^D', 'c': 'E', 'j': '_E', 'k': 'F', 'g': '_F', 'h': '^A', 'm': '=C,', 'n': '_D,', 'ɲ': '=E,', 'ŋ': '=F,', 'l': '=B,', 'r': 'B', 'w': '__C,', 'y': '_e'}
MERGE_DOUBLES = ['i', 'e', 'ɛ', 'a', 'ɔ', 'o', 'u']
ALIASES = {}
ARM = Arm('manding', 'Manding -- native arm', CHAIRS, MERGE_DOUBLES,
          merge_max=2, aliases=ALIASES)
# 93 -- Live, Love, and let Love, Live.
