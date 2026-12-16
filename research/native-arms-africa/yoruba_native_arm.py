#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
YORUBA NATIVE ARM -- tone is register, subdots are chairs
REASONING: seven oral vowels (subdot open e/o at E/G pitches,
chairs not dress) sub-anchor; THREE TONES ARE REGISTER -- high
acute rises an octave, low grave sinks, mid unmarked/macron between
-- tone never folded as every prior arm folded it. Syllabic nasals
bear tone likewise. p is the labial-velar voiceless stop kp in
Yoruba dress and rises beside gb; gb one chair. Nasal vowels written
Vn sound vowel+n (audit YI-24 parting printed). Long vowels by
doubling = duration 2. w sounds -- VALUE dropped 2,478.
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
CHAIRS = {'i': 'C,,', 'í': 'C,', 'ì': 'C,,,', 'ī': '=C,,', 'î': '^C,,', 'e': 'D,,', 'é': 'D,', 'è': 'D,,,', 'ē': '=D,,', 'ê': '^D,,', 'ẹ': 'E,,', 'ẹ́': 'E,', 'ẹ̀': 'E,,,', 'ẹ̄': '=E,,', 'ệ': '^E,,', 'a': 'F,,', 'á': 'F,', 'à': 'F,,,', 'ā': '=F,,', 'â': '^F,,', 'ọ': 'G,,', 'ọ́': 'G,', 'ọ̀': 'G,,,', 'ọ̄': '=G,,', 'ộ': '^G,,', 'o': 'A,,', 'ó': 'A,', 'ò': 'A,,,', 'ō': '=A,,', 'ô': '^A,,', 'u': 'B,,', 'ú': 'B,', 'ù': 'B,,,', 'ū': '=B,,', 'û': '^B,,', 'b': '_C', 'p': 'c', 'f': '^C', 't': 'D', 'd': '_D', 's': '^D', 'ṣ': '^E', 'j': '_E', 'k': 'F', 'g': '_F', 'gb': '_c', 'h': '^A', 'm': '=C,', 'n': '_D,', 'l': '=B,', 'r': 'B', 'w': '__C,', 'y': '_e', 'ń': '=D', 'ǹ': '=D,,2', 'ḿ': '=C', 'm̀': '=C,,2'}
MERGE_DOUBLES = ['i', 'e', 'ẹ', 'a', 'ọ', 'o', 'u']
ALIASES = {}
ARM = Arm('yoruba', 'Yoruba -- native arm', CHAIRS, MERGE_DOUBLES,
          merge_max=2, aliases=ALIASES)
# 93 -- Live, Love, and let Love, Live.
