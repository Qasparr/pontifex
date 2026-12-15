#!/usr/bin/env python3
# 93 — THE LAWS AS USER RESTRICTIONS: Vestigator court script.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism. Method of Science, Aim of Religion.
#
# MECHANISM: ordinal weighing (A=1..Z=26) recomputed from raw strings;
# inscriptional dress (V for U) applied at the weighing seat only, +1 per
# U turned V (V=22, U=21); denunciation = house Pig Latin calibration
# transform (onset moved + AY; vowel onset + WAY). Every expected value
# below is an assertion: a mismatch prints FAIL and exits nonzero.
# DOCTRINE: flanks are never rounded to 93; no manufactured convergence.
# A value without its reasoning is not shippable — reasoning rides in the
# MAGVS Tabvla beside each seat. Correspondence tier entire.
import json, os, sys

def weigh(word):  # MECHANISM: ordinal bank, letters only
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())

def denounce(word):  # MECHANISM: Denunciation Reference transform
    w = word.upper(); vowels = "AEIOU"
    if w[0] in vowels: return w + "WAY"
    i = 0
    while i < len(w) and w[i] not in vowels: i += 1
    return w[i:] + w[:i] + "AY"

# DOCTRINE: seats frozen before recomputation; expected values are the
# coordinator's hand seats, courted here, never rubber-stamped.
SEATS = {"PHYSICS":99,"LAWS":55,"USER":63,"RESTRICTIONS":169,
         "PERMISSIONS":156,"GATE":33,"GRAVITY":102,"SIMULATION":133,
         "AZAZELLE":88,"VSER":64,"SIMVLATION":134,"ROOT":68,"ADMIN":41,
         "NOETHER":85,"INVARIANCE":96,"CONSTANT":106,"SYMMETRY":138,
         "DESCRIPTIVE":130,"PRESCRIPTIVE":160,"SOVEREIGN":114}
rows, fails = [], 0
for word, expected in SEATS.items():
    got = weigh(word); ok = got == expected; fails += (not ok)
    rows.append({"word":word,"ordinal":got,"expected":expected,
                 "verdict":"PASS" if ok else "FAIL",
                 "denunciation":denounce(word),
                 "denunciation_ordinal":weigh(denounce(word))})
    print(f"{word:14s} {got:4d} expected {expected:4d} "
          f"{'PASS' if ok else 'FAIL'}  denounced {denounce(word)}")
# MECHANISM: inscriptional delta law — each U->V adds exactly one.
assert weigh("VSER") - weigh("USER") == 1
assert weigh("SIMVLATION") - weigh("SIMULATION") == 1
print(f"VESTIGATOR: {len(rows)-fails}/{len(rows)} PASS")
audit = {"source":"El Azazelle public post 2026-12-15 09:24 EST, caption-only; image NOT-SEATED",
         "claims":14,"tally":{"VERIFIED":4,"PARTED":4,"DESCRIBED":2,"NOT-SEATED":2,"FAILS":2},
         "weighings":rows,"vestigator_pass":len(rows)-fails,"vestigator_total":len(rows)}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(audit, open(os.path.join(here,"audit.json"),"w"), indent=2)
sys.exit(1 if fails else 0)
# Colophon: ARR/WP. 93 — Live, Love, and let Love, Live.
