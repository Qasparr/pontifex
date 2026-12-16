#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
TAA NATIVE ARM (VOWEL PHONATION COURSE) -- 31 seats, restrictions intact
REASONING: the seated inventory is Traill's 31 vowel seats: five
qualities i e a o u crossed with phonation series, restrictions
attested (no pharyngealised i/e, combined series a/o/u only) --
missing cells are shape, never filled. Quality takes pitch
traversal; phonation takes accidental/register: murmured flat _,
glottalised double-sharp ^^, glottal+murmur double-flat __,
pharyngealised sharp and sunk, strident sharp and raised, nasalised
sharp at anchor. Length (most seats long/short) would be duration;
the seat list does not mark it per chair, printed. CLICK INFLUX
consonants are NOT in the seated record: that arm cannot seat here
-- reasoning/proof/lift in ROSTER, clicks never folded or invented.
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
CHAIRS = {'i': 'C,,', 'e': 'D,,', 'a': 'F,,', 'o': 'A,,', 'u': 'B,,', 'i[murmured]': '_C,,', 'e[murmured]': '_D,,', 'a[murmured]': '_F,,', 'o[murmured]': '_A,,', 'u[murmured]': '_B,,', 'i[glottalised]': '^^C,,', 'e[glottalised]': '^^D,,', 'a[glottalised]': '^^F,,', 'o[glottalised]': '^^A,,', 'u[glottalised]': '^^B,,', 'a[glottalised+murmured]': '__F,,', 'o[glottalised+murmured]': '__A,,', 'u[glottalised+murmured]': '__B,,', 'a[pharyngealised]': '^F,,,', 'o[pharyngealised]': '^A,,,', 'u[pharyngealised]': '^B,,,', 'a[strident]': '^F,', 'o[strident]': '^A,', 'u[strident]': '^B,', 'a[glottalised+pharyngealised/strident]': '^^F,,,', 'u[glottalised+pharyngealised/strident]': '^^B,,,', 'i[nasalised plain]': '^C,,', 'e[nasalised plain]': '^D,,', 'a[nasalised plain]': '^F,,', 'o[nasalised plain]': '^A,,', 'u[nasalised plain]': '^B,,'}
MERGE_DOUBLES = []
ALIASES = {}
ARM = Arm('taa-vowel-phonation', 'Taa vowel phonation -- native arm', CHAIRS, MERGE_DOUBLES,
          merge_max=2, aliases=ALIASES)
# 93 -- Live, Love, and let Love, Live.
