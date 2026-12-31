#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
RISE AND SHINE — NEW YEAR 2027 — MAGVS instrument
XXXI day of December, Dies Iovis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: English ordinal weighings asserted exact; year-hours
counted 365x24=8760 for 2027; dawn gate counted 4x3=12 plus XIII.
DOCTRINE: RISE 51 = MORE; TIME 47 = BABALON; MORNING 90 =
QASPARR = CONSENT = JANUARY; CUNT 58 = TABVLA; UPBEAT 65 =
METHOD; HEMAN 41 = OZ; NEW 42 = DAWN = SELF; YEAR 49 = GREEN.
93 — Live, Love, and let Love, Live.
"""
def o(w):
    """MECHANISM: English ordinal A=1..Z=26, letters only."""
    return sum(ord(c)-64 for c in w.upper() if c.isalpha())
CHECKS=[("RISE",51),("MORE",51),("TEGRA",51),("LEDGER",51),
("SHINE",55),("EARLY",61),("TOMORROW",137),("MORNING",90),
("QASPARR",90),("CONSENT",90),("JANUARY",90),("NEW",42),
("DAWN",42),("SELF",42),("FEMALE",42),("YEAR",49),("GREEN",49),
("TIME",47),("BABALON",47),("RADIO",47),("CUNT",58),
("TABVLA",58),("POOL",58),("UPBEAT",65),("METHOD",65),
("CARRY",65),("HEMAN",41),("OZ",41),("ASCII",41),("WAKE",40),
("EMAIL",40),("KIT",40),("DECREE",40),("FOLKS",63),("QVEEN",63),
("KNOW",63),("RECORD",63),("BITCHES",66),("JANVS",66),
("TWIN",66),("HONOR",70),("LILITH",70),("SECRET",70),
("MIDNIGHT",84),("FIRST",72),("MARRIAGE",72),("SUNRISE",105),
("LOCALHOST",105),("FREE",34),("SLAVE",59),("BLEATS",59)]
for w,v in CHECKS: assert o(w)==v,(w,o(w),v)
assert o("RISE")+o("SHINE")==106==o("RHAPSODY")
assert o("NEW")+o("YEAR")==91==o("MAESTRO")==o("LIBERTY")
assert o("HE")+o("MAN")==41==o("OZ")
# MECHANISM: 2027 is not a leap year; total hours fixed.
assert 2027%4!=0 and 365*24==8760
assert sum(int(d) for d in "2027")==11
assert sum(int(d) for d in "2026")==10
# Waking 05:00 vs 09:00 on Jan 1 gains 4 waking hours that day,
# allocation shifted, total year unchanged.
assert 9-5==4
grid=[(r,c) for r in range(4) for c in range(3)]
assert len(grid)==12 and len(grid)+1==13
print(f"PASS {len(CHECKS)} weighings; RISE= MORE 51; TIME=BABALON 47; "
      f"2027 hours 8760 fixed; dawn gate 12 + XIII = 13")
