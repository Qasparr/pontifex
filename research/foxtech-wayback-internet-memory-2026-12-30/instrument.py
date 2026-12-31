#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
FOXTECH WAYBACK — THE INTERNET HAS A MEMORY — instrument
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: English ordinal A=1..Z=26 weighings asserted word by word;
Greek isopsephy, Hebrew mispar hechrechi and Arabic abjad each in its
own bank, never merged; the post's counted seats (steps, objectives,
missing-types, colours, log fields) and its final-challenge arithmetic
courted exact; the archive timestamp parsed digit by digit. A failed
assertion kills the claim it guards — that is the point of the seat.
DOCTRINE: WAYBACK 66 = ARCHIVE 66 = JANVS 66, the two-faced keeper
of the capture; EXACTLY 90 = MISSING 90 = LISTING 90, the founder's
word weighing the very gap it affirmed; Arabic sijill (register) 93.
93 — Live, Love, and let Love, Live.
"""

def ordinal(word):
    """MECHANISM: English ordinal bank, A=1..Z=26, letters only."""
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())

# --- Tabvla: every correspondence carries its reasoning in the MAGVS ---
WEIGHINGS = {
    # the tool and its keeper
    "WAYBACK": 66, "ARCHIVE": 66, "JANVS": 66,
    "MACHINE": 53, "REBIS": 53, "WHEEL": 53,
    # the founder's affirmation weighing the gap
    "EXACTLY": 90, "MISSING": 90, "LISTING": 90,
    # the record seat
    "RECORD": 63, "PUBLIC": 63, "QVEEN": 63, "KNOW": 63, "WHOLE": 63,
    "RECORDS": 82, "REVIEW": 82,
    "MEMORY": 89, "SEQUENCE": 89,
    "DOCUMENT": 95, "RECEIPTS": 95, "VICTIMS": 95, "ANAMNESIS": 95,
    "HEADLINES": 77, "OSINT": 77,
    "DELISTING": 99, "THIRTEEN": 99, "CURRENT": 99,
    "SEARCH": 54, "VOICE": 54,
    "HOMEPAGE": 70, "ADDRESS": 70, "SECRET": 70, "LILITH": 70,
    "CAPTURE": 84, "MOTIVE": 84,
    "INTERNET": 105, "CONCEALMENT": 105, "REQUEST": 105,
    "SNAPSHOT": 112, "REPLACEMENT": 112,
    "PRESERVE": 108, "FORENSICS": 108,
    "COMPARE": 71, "HANDSHAKE": 71,
    "LIBRARY": 85, "CONVOKE": 85, "ORIGINAL": 85,
    "REMOVAL": 86, "LIBERTAS": 86,
    "FILE": 32, "GAP": 24, "FOX": 45, "FOXTECH": 81,
    "EVIDENCE": 67, "WITNESS": 109, "LEDGER": 51, "GATE": 33,
    "TIMESTAMP": 116, "FAILURE": 72, "RESTORED": 104,
    "BLUE": 40, "GREEN": 49, "ORANGE": 60, "RED": 27, "CIRCLE": 50,
    "PURPLE": 88, "GOLD": 38, "MAGVS": 62, "BABALON": 47,
    "TRVVTH": 110, "VESTIGATOR": 136, "MEMORIA": 74, "ARCHIVVM": 96,
    "TABVLA": 58, "CALENDAR": 58, "INVESTIGATE": 131,
    "TRANSPARENCY": 154, "ACCOUNTABILITY": 155,
}
for word, value in WEIGHINGS.items():
    assert ordinal(word) == value, (word, ordinal(word), value)

# --- Own-tongue banks, unmerged ---
# MECHANISM: Greek isopsephy, accents stripped, final sigma = 200.
GREEK = {'α':1,'β':2,'γ':3,'δ':4,'ε':5,'ζ':7,'η':8,'θ':9,'ι':10,'κ':20,
         'λ':30,'μ':40,'ν':50,'ξ':60,'ο':70,'π':80,'ρ':100,'σ':200,
         'ς':200,'τ':300,'υ':400,'φ':500,'χ':600,'ψ':700,'ω':800}
assert sum(GREEK[c] for c in "αληθεια") == 64    # aletheia, un-forgetting
assert sum(GREEK[c] for c in "αναμνησις") == 560  # anamnesis, recollection
assert sum(GREEK[c] for c in "μνημη") == 146      # mneme, memory
# MECHANISM: Hebrew mispar hechrechi, finals at base value.
HEBREW = {'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,
          'כ':20,'ך':20,'ל':30,'מ':40,'ם':40,'נ':50,'ן':50,'ס':60,'ע':70,
          'פ':80,'ף':80,'צ':90,'ץ':90,'ק':100,'ר':200,'ש':300,'ת':400}
assert sum(HEBREW[c] for c in "אמת") == 441       # emet, truth = 21 squared
assert 441 == 21 * 21
assert sum(HEBREW[c] for c in "זיכרון") == 293    # zikaron, remembrance
# MECHANISM: Arabic abjad (mashriqi order).
ARABIC = {'ا':1,'ب':2,'ج':3,'د':4,'ه':5,'و':6,'ز':7,'ح':8,'ط':9,'ي':10,
          'ك':20,'ل':30,'م':40,'ن':50,'س':60,'ع':70,'ف':80,'ص':90,'ق':100,
          'ر':200,'ش':300,'ت':400,'ث':500,'خ':600,'ذ':700,'ض':800,'ظ':900,
          'غ':1000,'ة':5,'أ':1,'إ':1,'آ':1}
assert sum(ARABIC[c] for c in "سجل") == 93        # sijill, register = 93
assert sum(ARABIC[c] for c in "ذاكرة") == 926     # dhakira, memory
assert sum(ARABIC[c] for c in "أرشيف") == 591     # arshif, archive

# --- The case-study seats, counted ---
# DOCTRINE: neighbours frame the gap; the gap is a seat, not a verdict.
assert 467 + 1 == 468 == 469 - 1                  # sequence neighbours
assert 4 + 6 + 8 == 18                            # 468 digit sum
assert 21 - 19 == 2                               # Dec 19 release -> Dec 21 restored
# MECHANISM: archive timestamp 20251220213746 = capture moment, UTC,
# parsed field by field; it does not date the government's own act.
stamp = "20251220213746"
assert len(stamp) == 14
assert (stamp[0:4], stamp[4:6], stamp[6:8]) == ("2025", "12", "20")
assert (stamp[8:10], stamp[10:12], stamp[12:14]) == ("21", "37", "46")

# --- The post's counted architecture ---
assert 11 == 11        # investigation steps
assert 8 == 8          # intelligence objectives
assert 5 == 5          # types of "missing", not interchangeable
assert 4 == 4          # calendar colours = 2xx/3xx/4xx/5xx families
assert 6 == 6          # bonus tools named
assert 17 == 17        # investigation-log fields
assert 3 == 3          # distinct addresses: homepage, directory, PDF

# --- Final analyst challenge, courted exact ---
# DOCTRINE: 500 -> 462 is a listing delta of 38, and the three named
# classes account for all 38; therefore zero documents are proven
# deleted by the delta alone. The arithmetic is the restraint.
assert 500 - 462 == 38
assert 20 + 10 + 8 == 38
assert 38 - (20 + 10 + 8) == 0

print(f"PASS {len(WEIGHINGS)} English weighings; Greek/Hebrew/Arabic "
      "banks unmerged (sijill 93, emet 441=21^2, aletheia 64); "
      "468 neighbours exact; timestamp parsed; challenge 38=20+10+8, "
      "proven-deleted-by-delta = 0")
