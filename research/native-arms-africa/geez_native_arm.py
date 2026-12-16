#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
GE'EZ NATIVE ARM -- fidal: consonant pitch, vowel order register
REASONING: the fidal sign IS consonant+vowel; ORDER/VALUE seated the
base and folded the vowel order away. Here consonant place/manner
takes pitch class + accidental (ejectives double-sharp ^^, frication
^, voicing _) and the seven vowel orders take REGISTER: order 6
(bare consonant) deepest ,,, then 1 a-umlaut, 2 u, 3 i, 4 a, 5 e,
7 o rising octave by octave -- the order dimension sounded, never
folded. Labiovelars (q/k/g/h with w) keep parent pitch/accidental
and hold duration 2 -- the w-closure as a beat. Eighth slot: zero usage in both corpora (audit
GK-35), architecture not usage -- unseated, printed.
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
CHAIRS = {'ሀ': '^A,,', 'ሁ': '^A,', 'ሂ': '^A', 'ሃ': '^a', 'ሄ': "^a'", 'ህ': '^A,,,', 'ሆ': "^a''", 'ለ': 'B,,', 'ሉ': 'B,', 'ሊ': 'B', 'ላ': 'b', 'ሌ': "b'", 'ል': 'B,,,', 'ሎ': "b''", 'ሐ': '^G,,', 'ሑ': '^G,', 'ሒ': '^G', 'ሓ': '^g', 'ሔ': "^g'", 'ሕ': '^G,,,', 'ሖ': "^g''", 'መ': 'C,,', 'ሙ': 'C,', 'ሚ': 'C', 'ማ': 'c', 'ሜ': "c'", 'ም': 'C,,,', 'ሞ': "c''", 'ሠ': '^E,,', 'ሡ': '^E,', 'ሢ': '^E', 'ሣ': '^e', 'ሤ': "^e'", 'ሥ': '^E,,,', 'ሦ': "^e''", 'ረ': '^B,,', 'ሩ': '^B,', 'ሪ': '^B', 'ራ': '^b', 'ሬ': "^b'", 'ር': '^B,,,', 'ሮ': "^b''", 'ሰ': '^D,,', 'ሱ': '^D,', 'ሲ': '^D', 'ሳ': '^d', 'ሴ': "^d'", 'ስ': '^D,,,', 'ሶ': "^d''", 'ቀ': 'G,,', 'ቁ': 'G,', 'ቂ': 'G', 'ቃ': 'g', 'ቄ': "g'", 'ቅ': 'G,,,', 'ቆ': "g''", 'በ': '_C,,', 'ቡ': '_C,', 'ቢ': '_C', 'ባ': '_c', 'ቤ': "_c'", 'ብ': '_C,,,', 'ቦ': "_c''", 'ተ': 'D,,', 'ቱ': 'D,', 'ቲ': 'D', 'ታ': 'd', 'ቴ': "d'", 'ት': 'D,,,', 'ቶ': "d''", 'ኀ': '__G,,', 'ኁ': '__G,', 'ኂ': '__G', 'ኃ': '__g', 'ኄ': "__g'", 'ኅ': '__G,,,', 'ኆ': "__g''", 'ነ': '=D,,', 'ኑ': '=D,', 'ኒ': '=D', 'ና': '=d', 'ኔ': "=d'", 'ን': '=D,,,', 'ኖ': "=d''", 'አ': 'A,,', 'ኡ': 'A,', 'ኢ': 'A', 'ኣ': 'a', 'ኤ': "a'", 'እ': 'A,,,', 'ኦ': "a''", 'ከ': 'F,,', 'ኩ': 'F,', 'ኪ': 'F', 'ካ': 'f', 'ኬ': "f'", 'ክ': 'F,,,', 'ኮ': "f''", 'ወ': '__C,,', 'ዉ': '__C,', 'ዊ': '__C', 'ዋ': '__c', 'ዌ': "__c'", 'ው': '__C,,,', 'ዎ': "__c''", 'ዐ': '_G,,', 'ዑ': '_G,', 'ዒ': '_G', 'ዓ': '_g', 'ዔ': "_g'", 'ዕ': '_G,,,', 'ዖ': "_g''", 'ዘ': '__D,,', 'ዙ': '__D,', 'ዚ': '__D', 'ዛ': '__d', 'ዜ': "__d'", 'ዝ': '__D,,,', 'ዞ': "__d''", 'የ': '_E,,', 'ዩ': '_E,', 'ዪ': '_E', 'ያ': '_e', 'ዬ': "_e'", 'ይ': '_E,,,', 'ዮ': "_e''", 'ደ': '_D,,', 'ዱ': '_D,', 'ዲ': '_D', 'ዳ': '_d', 'ዴ': "_d'", 'ድ': '_D,,,', 'ዶ': "_d''", 'ገ': '_F,,', 'ጉ': '_F,', 'ጊ': '_F', 'ጋ': '_f', 'ጌ': "_f'", 'ግ': '_F,,,', 'ጎ': "_f''", 'ጠ': '^^D,,', 'ጡ': '^^D,', 'ጢ': '^^D', 'ጣ': '^^d', 'ጤ': "^^d'", 'ጥ': '^^D,,,', 'ጦ': "^^d''", 'ጰ': '^^C,,', 'ጱ': '^^C,', 'ጲ': '^^C', 'ጳ': '^^c', 'ጴ': "^^c'", 'ጵ': '^^C,,,', 'ጶ': "^^c''", 'ጸ': '^^E,,', 'ጹ': '^^E,', 'ጺ': '^^E', 'ጻ': '^^e', 'ጼ': "^^e'", 'ጽ': '^^E,,,', 'ጾ': "^^e''", 'ፀ': '^^G,,', 'ፁ': '^^G,', 'ፂ': '^^G', 'ፃ': '^^g', 'ፄ': "^^g'", 'ፅ': '^^G,,,', 'ፆ': "^^g''", 'ፈ': '^C,,', 'ፉ': '^C,', 'ፊ': '^C', 'ፋ': '^c', 'ፌ': "^c'", 'ፍ': '^C,,,', 'ፎ': "^c''", 'ፐ': '=C,,', 'ፑ': '=C,', 'ፒ': '=C', 'ፓ': '=c', 'ፔ': "=c'", 'ፕ': '=C,,,', 'ፖ': "=c''", 'ቈ': 'G,,2', 'ቊ': 'G2', 'ቋ': 'g2', 'ቌ': "g'2", 'ቍ': 'G,,,2', 'ኈ': '__G,,2', 'ኊ': '__G2', 'ኋ': '__g2', 'ኌ': "__g'2", 'ኍ': '__G,,,2', 'ኰ': 'F,,2', 'ኲ': 'F2', 'ኳ': 'f2', 'ኴ': "f'2", 'ኵ': 'F,,,2', 'ጐ': '_F,,2', 'ጒ': '_F2', 'ጓ': '_f2', 'ጔ': "_f'2", 'ጕ': '_F,,,2'}
MERGE_DOUBLES = []
ALIASES = {}
ARM = Arm('geez', "Ge'ez -- native arm", CHAIRS, MERGE_DOUBLES,
          merge_max=2, aliases=ALIASES)
# 93 -- Live, Love, and let Love, Live.
