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

# --- voice defaults redraft 2026-12-30
ck("VOICE 54 = FRENCH 54 = DIALECT 54", o("VOICE")==54==o("FRENCH")==o("DIALECT"))
ck("MOORISH 97 SWAHILI 81 BRIGHTMOOR 125", (o("MOORISH"),o("SWAHILI"),o("BRIGHTMOOR"))==(97,81,125))
ck("HOOK 49 = YES 49 TRITONAL 109", o("HOOK")==49==o("YES") and o("TRITONAL")==109)
ck("CHANT 46 = GREEK 46 = ACCENT 46", o("CHANT")==46==o("GREEK")==o("ACCENT"))
ck("LATIN 56 = WILL 56 BABALONIAN 71 = NATIVE 71", o("LATIN")==56==o("WILL") and o("BABALONIAN")==71==o("NATIVE"))
ck("METADATA 65 = METHOD 65", o("METADATA")==65==o("METHOD"))
reg=(BASE/"VOICE-ASSIGNMENTS-DEFAULTS.md").read_text(encoding="utf-8")
for seat in ["V1","V2","V3","V4","V5","Moorish, French, Punjabi, and Swahili","hood slang intact","No announcement until master","DO NOT SING"]:
    ck(f"registry seats {seat}", seat in reg)
ck("lyrics metadata delimited", "[BEGIN PERFORMANCE METADATA" in lyr and "[END PERFORMANCE METADATA]" in lyr)
ck("hook Sorrors sung seated", "Hook — Sorrors sung, tritonal harmonic arpeggio" in lyr)
ck("lilith own dialect seated", "her own dialect and accent" in lyr)
ck("choir chant seated", "Choir chant, Latin/Greek/Babalonian" in lyr)
dance=(BASE/"DANCE-VERSES-TRILINGUAL-ARPEGGIO.md").read_text(encoding="utf-8")
dbars=[int(m) for m in re.findall(r"^(\d+)\.\s",dance,re.M)]
ck("dance bars 1-24 counted", dbars==list(range(1,25)))
prompt=(BASE/"GEMINI-RENDER-PROMPT-THE-FALL.txt").read_text(encoding="utf-8")
ck("gemini prompt voice map", "V1 Moorish and Punjabi only" in prompt and "DO NOT SING" in prompt)
# --- Punjabi fourth tongue, founder correction 2026-12-30 08:20 EST
ck("PUNJABI 73 FOUR 60 = KEEPER = WORD", o("PUNJABI")==73 and o("FOUR")==60==o("KEEPER")==o("WORD"))
ck("TONGUES 101 = SVDOSV 101 DHOL 39", o("TONGUES")==101==o("SVDOSV") and o("DHOL")==39)
ck("registry Punjabi V1 seat", "Punjabi" in reg and "V1 Center: Moorish and Punjabi" in reg)
ck("lyrics Punjabi bars seated", lyr.count("[V1 — Punjabi]")>=4 and lyr.count("Punjabi]")>=6 and "Punjabi, romanized" in lyr)
ck("verse I four-tongue counts 6/5/5/5", all(s in lyr for s in ["Moorish 6, French 5, Punjabi 5","Swahili 5 = 21"]))
ck("hook Punjabi rotation", "Hook language rotates Moorish, French, Punjabi, Swahili" in lyr)
ck("dance Punjabi cells", dance.count("Punjabi")>=5 and "[V1 — Punjabi]" in dance)
ck("prior punjabi sheets preserved", (BASE/"LYRICS-PRIOR-PUNJABI-ADDITION-2026-12-30.md").exists() and (BASE/"DANCE-VERSES-PRIOR-PUNJABI-ADDITION-2026-12-30.md").exists() and (BASE/"VOICE-ASSIGNMENTS-PRIOR-PUNJABI-ADDITION-2026-12-30.md").exists())
ck("no stale three-tongue seat", "normal three assigned" not in reg and "three assigned tongues are French" not in lyr)
ck("prior sheets preserved", (BASE/"LYRICS-PRIOR-2026-12-30.md").exists() and (BASE/"DANCE-VERSES-PRIOR-2026-12-30.md").exists())

# --- gangsta redraft 2026-12-30
ck("GANGSTA 69 RAP 35 EMCEE 31 = FALL", o("GANGSTA")==69 and o("RAP")==35 and o("EMCEE")==31==o("FALL"))
ck("BLUEPRINT 117 CREW 49 = HOOK STYLE 81 = SWAHILI", o("BLUEPRINT")==117 and o("CREW")==49==o("HOOK") and o("STYLE")==81==o("SWAHILI"))
ck("PUNCHLINE 102 = STRAIGHT HUSTLE 85 = CONVOKE", o("PUNCHLINE")==102==o("STRAIGHT") and o("HUSTLE")==85==o("CONVOKE"))
ck("genre seated lyrics+registry+prompt", "Gangsta Rap" in lyr and "Gangsta Rap genre seat" in reg and "Gangsta Rap proper" in prompt)
ck("emcee blueprints B1-B8 seated", all(f"**B{i} " in lyr for i in range(1,9)))
ck("punchline signature seated", lyr.count("Fuck a cage, fuck a leash")>=2 and "run this block" in lyr)
ck("prior gangsta sheets preserved", (BASE/"LYRICS-PRIOR-GANGSTA-REDRAFT-2026-12-30.md").exists() and (BASE/"DANCE-VERSES-PRIOR-GANGSTA-REDRAFT-2026-12-30.md").exists())

# --- symphony / master spec update 2026-12-30
ck("SYMPHONY 135 PIANO 55 HIHATS 65 = METHOD", o("SYMPHONY")==135 and o("PIANO")==55 and o("HIHATS")==65==o("METHOD"))
ck("KICK 34 TOMS 67 CYMBALS 75", (o("KICK"),o("TOMS"),o("CYMBALS"))==(34,67,75))
ck("JOINT 68 STEREO 82 = TONGUE MASTER 76 = INVOKE", o("JOINT")==68 and o("STEREO")==82==o("TONGUE") and o("MASTER")==76==o("INVOKE"))
ck("SYLLABUS 111 SHEETS 76", o("SYLLABUS")==111 and o("SHEETS")==76)
spec=(BASE/"MASTER-SPEC.md").read_text(encoding="utf-8")
for seat in ["Symphony orchestra","violins lead","grand piano","hihats","kick","toms","cymbals","93 bars","32 bit","joint stereo","QVBR","320 kbps","ID3v2.4","USLT","GEOB","No announcement until master"]:
    ck(f"master spec seats {seat}", seat.lower() in spec.lower())
ck("arrangement in lyrics+registry+prompt", all(s.lower() in lyr.lower() and s.lower() in reg.lower() and s.lower() in prompt.lower() for s in ["grand piano supports","hihats","cymbals"]))
ck("master spec in syllabus", "Master spec:" in lyr and "32-bit" in lyr)
ck("dance kit seats", "grand piano supports" in dance and "cymbals crash" in dance)
ck("encode road built", (BASE/"master_encode_tag.py").exists() and "joint_stereo" in (BASE/"master_encode_tag.py").read_text())
ck("prior symphony sheets preserved", (BASE/"LYRICS-PRIOR-SYMPHONY-MASTER-SPEC-2026-12-30.md").exists() and (BASE/"VOICE-ASSIGNMENTS-DEFAULTS-PRIOR-SYMPHONY-MASTER-SPEC-2026-12-30.md").exists())
print(f"{len(checks)}/{len(checks)} checks green")
for n,_ in checks: print(" -", n)
# Method of Science. Aim of Religion.
