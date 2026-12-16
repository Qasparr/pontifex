#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
DAN NATIVE ARM -- twelve oral + nine nasal vowels, implosive digraphs
REASONING: Dan's vowel course is the instrument: 12 oral qualities
plus nasal series (tilde holds duration 3 at same pitch -- nasalization
sounded, never folded), tone marks move register, length by doubling
is duration 2. Implosive digraphs bh/dh double-flatten below b/d;
labial-velars gb/kp rise; syllabic ng seats tone-bearing. VALUE left
bh dh kw w unseated (26 empty chairs in the exhibit): here every
chair sounds. Corpus exhibit scale only: battery NOT-SEATED.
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
CHAIRS = {'i': 'C,,', 'í': 'C,', 'ì': 'C,,,', 'ī': '=C,,', 'î': '^C,,', 'ĩ': 'C,,3', 'ĩ́': 'C,3', 'ĩ̀': 'C,,,3', 'ɩ': '_C,,', 'ɩ́': '_C,', 'ɩ̀': '_C,,,', 'ɩ̄': '__C,,', 'ɩ̂': '^^C,,', 'ɩ̃': '_C,,3', 'ɩ̃́': '_C,3', 'ɩ̃̀': '_C,,,3', 'e': 'D,,', 'é': 'D,', 'è': 'D,,,', 'ē': '=D,,', 'ê': '^D,,', 'ẽ': 'D,,3', 'ẽ́': 'D,3', 'ẽ̀': 'D,,,3', 'ɛ': 'E,,', 'ɛ́': 'E,', 'ɛ̀': 'E,,,', 'ɛ̄': '=E,,', 'ɛ̂': '^E,,', 'ɛ̃': 'E,,3', 'ɛ̃́': 'E,3', 'ɛ̃̀': 'E,,,3', 'æ': '__E,,', 'ǽ': '__E,', 'æ̀': '__E,,,', 'ǣ': '_E,,', 'æ̂': '^^E,,', 'æ̃': '__E,,3', 'æ̃́': '__E,3', 'æ̃̀': '__E,,,3', 'a': 'F,,', 'á': 'F,', 'à': 'F,,,', 'ā': '=F,,', 'â': '^F,,', 'ã': 'F,,3', 'ã́': 'F,3', 'ã̀': 'F,,,3', 'ʌ': '__F,,', 'ʌ́': '__F,', 'ʌ̀': '__F,,,', 'ʌ̄': '_F,,', 'ʌ̂': '^^F,,', 'ʌ̃': '__F,,3', 'ʌ̃́': '__F,3', 'ʌ̃̀': '__F,,,3', 'ɔ': 'G,,', 'ɔ́': 'G,', 'ɔ̀': 'G,,,', 'ɔ̄': '=G,,', 'ɔ̂': '^G,,', 'ɔ̃': 'G,,3', 'ɔ̃́': 'G,3', 'ɔ̃̀': 'G,,,3', 'ɤ': '__G,,', 'ɤ́': '__G,', 'ɤ̀': '__G,,,', 'ɤ̄': '_G,,', 'ɤ̂': '^^G,,', 'ɤ̃': '__G,,3', 'ɤ̃́': '__G,3', 'ɤ̃̀': '__G,,,3', 'o': 'A,,', 'ó': 'A,', 'ò': 'A,,,', 'ō': '=A,,', 'ô': '^A,,', 'õ': 'A,,3', 'ṍ': 'A,3', 'õ̀': 'A,,,3', 'ɯ': '__B,,', 'ɯ́': '__B,', 'ɯ̀': '__B,,,', 'ɯ̄': '_B,,', 'ɯ̂': '^^B,,', 'ɯ̃': '__B,,3', 'ɯ̃́': '__B,3', 'ɯ̃̀': '__B,,,3', 'u': 'B,,', 'ú': 'B,', 'ù': 'B,,,', 'ū': '=B,,', 'û': '^B,,', 'ũ': 'B,,3', 'ṹ': 'B,3', 'ũ̀': 'B,,,3', 'ʋ': '_A,,', 'ʋ́': '_A,', 'ʋ̀': '_A,,,', 'ʋ̄': '__A,,', 'ʋ̂': '^^A,,', 'ʋ̃': '_A,,3', 'ʋ̃́': '_A,3', 'ʋ̃̀': '_A,,,3', 'b': '_C', 'bh': '__C', 'p': 'C', 'f': '^C', 'v': '^C,', 't': 'D', 'd': '_D', 'dh': '__D', 's': '^D', 'z': '^D,', 'k': 'F', 'g': '_F', 'gb': '_c', 'kp': 'c', 'gw': '_f', 'kw': 'f', 'h': '^A', 'm': '=C,', 'n': '_D,', 'l': '=B,', 'r': 'B', 'w': '__C,', 'y': '_e', 'ŋ́': '=F', 'ŋ': '=F,'}
MERGE_DOUBLES = ['i', 'ɩ', 'e', 'ɛ', 'æ', 'a', 'ʌ', 'ɔ', 'ɤ', 'o', 'ɯ', 'u', 'ʋ']
ALIASES = {}
ARM = Arm('dan', 'Dan -- native arm', CHAIRS, MERGE_DOUBLES,
          merge_max=2, aliases=ALIASES)
# 93 -- Live, Love, and let Love, Live.
