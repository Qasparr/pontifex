#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
HAUSA NATIVE ARM -- Boko chairs, hooked implosives seated
REASONING: five vowels sub-anchor, long vowels by doubling sound
duration 2 (aa ee ii oo uu phonemic, never folded). Hooked chairs
are implosives/ejective and seat below/beside their plain kin:
b-implosive __C, d-implosive __D, k-ejective ^^F, y-glottalized
__e -- VALUE folded them to base letters. ts/sh are single chairs.
Tone is phonemic but Boko dress leaves it unmarked: the arm sounds
tone marks where written (register lift/sink) and prints the
unmarked boundary -- it does not invent tone the witness omits.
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
CHAIRS = {'i': 'C,,', 'í': 'C,', 'ì': 'C,,,', 'ī': '=C,,', 'î': '^C,,', 'e': 'D,,', 'é': 'D,', 'è': 'D,,,', 'ē': '=D,,', 'ê': '^D,,', 'a': 'F,,', 'á': 'F,', 'à': 'F,,,', 'ā': '=F,,', 'â': '^F,,', 'o': 'A,,', 'ó': 'A,', 'ò': 'A,,,', 'ō': '=A,,', 'ô': '^A,,', 'u': 'B,,', 'ú': 'B,', 'ù': 'B,,,', 'ū': '=B,,', 'û': '^B,,', 'b': '_C', 'ɓ': '__C', 'p': 'C', 'f': '^C', 't': 'D', 'd': '_D', 'ɗ': '__D', 's': '^D', 'z': '^D,', 'ts': '^d', 'sh': '^E', 'c': 'E', 'j': '_E', 'k': 'F', 'ƙ': '^^F', 'g': '_F', 'h': '^A', 'm': '=C,', 'n': '_D,', 'l': '=B,', 'r': 'B', 'w': '__C,', 'y': '_e', 'ƴ': '__e'}
MERGE_DOUBLES = ['a', 'e', 'i', 'o', 'u']
ALIASES = {"'y": 'ƴ', 'ʼy': 'ƴ'}
ARM = Arm('hausa', 'Hausa -- native arm', CHAIRS, MERGE_DOUBLES,
          merge_max=2, aliases=ALIASES)
# 93 -- Live, Love, and let Love, Live.
