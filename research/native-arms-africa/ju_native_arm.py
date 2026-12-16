#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
JU NATIVE ARM (VOWEL PHONATION COURSE) -- open grid, parametric seat
REASONING: Ju seats as an OPEN grid in the audit (no closed list;
three parting orthographies, tone unmarked in all): five mothers
crossed with nasal/glottal/murmur/combined series and
pharyngeal-strident a/o only, most long and short. This module seats
that parametric grid with the same phonation axes as Taa (each tongue
in its own restrictions, map not copied blind) and prints the open
boundary: combinations beyond the describers' series are not claimed
attested. Click influx inventory not seated in the record -- gate
in ROSTER. No corpus: battery NOT-SEATED.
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
CHAIRS = {'i': 'C,,', 'e': 'D,,', 'a': 'F,,', 'o': 'A,,', 'u': 'B,,', 'i[nasalised]': '^C,,', 'e[nasalised]': '^D,,', 'a[nasalised]': '^F,,', 'o[nasalised]': '^A,,', 'u[nasalised]': '^B,,', 'i[glottalised]': '^^C,,', 'e[glottalised]': '^^D,,', 'a[glottalised]': '^^F,,', 'o[glottalised]': '^^A,,', 'u[glottalised]': '^^B,,', 'i[murmured]': '_C,,', 'e[murmured]': '_D,,', 'a[murmured]': '_F,,', 'o[murmured]': '_A,,', 'u[murmured]': '_B,,', 'i[glottalised+murmured]': '__C,,', 'e[glottalised+murmured]': '__D,,', 'a[glottalised+murmured]': '__F,,', 'o[glottalised+murmured]': '__A,,', 'u[glottalised+murmured]': '__B,,', 'a[pharyngealised/strident]': '^F,,,', 'o[pharyngealised/strident]': '^A,,,'}
MERGE_DOUBLES = []
ALIASES = {}
ARM = Arm('ju-vowel-phonation', 'Ju vowel phonation -- native arm', CHAIRS, MERGE_DOUBLES,
          merge_max=2, aliases=ALIASES)
# 93 -- Live, Love, and let Love, Live.
