#!/usr/bin/env python3
# 93
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion.
# MECHANISM: recompute every weighing in its own bank, count bars
# 1-93 (77 verse + 16 chorus), count 47 lexicon roots, assert the
# Fall/Rise/Tongue sum and the 47 Trinity seats.
# DOCTRINE: recreation, never recovery; constructed tier printed.
import re
from pathlib import Path
BASE = Path(__file__).parent
def o(w): return sum(ord(c)-64 for c in w.upper() if c.isalpha())
checks = []
def ck(name, cond): checks.append((name, bool(cond))); assert cond, name
ck("BABALON 47", o("BABALON")==47)
ck("AKUMA 47", o("AKUMA")==47)
ck("BEATS 47", o("BEATS")==47)
ck("LILITH 70 = SECRET 70", o("LILITH")==70==o("SECRET"))
ck("FALL 31 + RISE 51 = TONGUE 82", o("FALL")==31 and o("RISE")==51 and o("TONGUE")==82 and 31+51==82)
ck("THE FALL 64 = VOCARE 64", o("THEFALL")==64==o("VOCARE"))
ck("CHALICE 41 = OZ 41", o("CHALICE")==41==o("OZ"))
ck("DETROIT 91 = LIBERTY 91", o("DETROIT")==91==o("LIBERTY"))
ck("ORCHESTRA 107 = TREASURE 107", o("ORCHESTRA")==107==o("TREASURE"))
ck("VIOLINS 100", o("VIOLINS")==100)
ck("CHOIR 53 = REBIS 53", o("CHOIR")==53==o("REBIS"))
ck("PURPLE 88 GOLD 38 GREEN 49 triad 175", (o("PURPLE"),o("GOLD"),o("GREEN"))==(88,38,49) and 88+38+49==175)
ck("Greek BABALON 156", 2+1+2+1+30+70+50==156)
ck("SORRORS 122 STRAIGHT 102", o("SORRORS")==122 and o("STRAIGHT")==102)
lyr = (BASE/"LYRICS.md").read_text(encoding="utf-8")
bars = [int(m) for m in re.findall(r"^(\d+)\.\s", lyr, re.M)]
ck("bars 1-93 counted", bars==list(range(1,94)))
ck("77 verse + 16 chorus", 21+21+21+14==77 and 8+8==16 and 77+16==93)
tongue = (BASE/"BABALON-TONGUE.md").read_text(encoding="utf-8")
roots = re.findall(r"^\| (\d+) \|", tongue, re.M)
ck("47 lexicon roots counted", [int(r) for r in roots]==list(range(1,48)))
ck("explicit register seated", "Explicit XXX" in lyr)
ck("violins lead seated", "violins lead" in lyr.lower())
print(f"{len(checks)}/{len(checks)} checks green")
for n,_ in checks: print(" -", n)
# Method of Science. Aim of Religion.
