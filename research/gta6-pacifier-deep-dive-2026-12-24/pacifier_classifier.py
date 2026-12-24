#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
PACIFIER CLASSIFIER — mechanism / agency / intent scored separately
XXIV day of December, Dies Iovis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: TABVLA gain from the GTA6 Pacifier Deep Dive (Slice B §IV):
a true mechanism must not smuggle a false timetable. Each claim is
scored on three independent seats — MECHANISM (does absorption
displace agency?), AGENCY (whose act: abdication / emergent market /
secret schedule?), INTENT (documented purpose?) — and a verdict
(HOLDS / FAILS / OBJECTION) is only seated with proof in hand;
a FAIL without proof prints OBJECTION (his rule, 2026-12-24).
DOCTRINE: the reel is the type specimen — mechanism HOLDS graded,
elite term NOT-SEATED, timetable FAILS on dates.
93 — Live, Love, and let Love, Live.
"""

SEATS = ("mechanism", "agency", "intent")
VERDICTS = ("HOLDS", "FAILS", "OBJECTION", "NOT-SEATED", "SPLIT")


def weigh(word):
    """MECHANISM: English ordinal bank A=1..Z=26, letters only."""
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())


def classify(claim):
    """MECHANISM: seat a claim dict {seat, verdict, proof, lift}.
    DOCTRINE: FAILS/HOLDS without proof downgrade to OBJECTION;
    NOT-SEATED requires a named lift."""
    seat, verdict = claim["seat"], claim["verdict"]
    proof, lift = claim.get("proof", ""), claim.get("lift", "")
    assert seat in SEATS, f"unknown seat {seat}"
    assert verdict in VERDICTS, f"unknown verdict {verdict}"
    if verdict in ("HOLDS", "FAILS") and not proof.strip():
        return {**claim, "verdict": "OBJECTION",
                "downgraded": "verdict without proof is an objection"}
    if verdict == "NOT-SEATED" and not lift.strip():
        return {**claim, "verdict": "OBJECTION",
                "downgraded": "NOT-SEATED without a named lift"}
    return {**claim, "downgraded": None}


def court(claims):
    """MECHANISM: classify all, tally per seat. A mechanism HOLDS
    never lifts an intent seat — seats are independent by design."""
    seated = [classify(c) for c in claims]
    tally = {s: {} for s in SEATS}
    for c in seated:
        tally[c["seat"]][c["verdict"]] = tally[c["seat"]].get(c["verdict"], 0) + 1
    return seated, tally


# The reel, courted (Slice A claims 1-8 mapped to seats).
REEL_COURT = [
    {"n": 1, "seat": "intent", "verdict": "NOT-SEATED",
     "proof": "no elite, document, or speaker named in caption/transcript",
     "lift": "primary source using 'pacifier' in this sense"},
    {"n": 2, "seat": "mechanism", "verdict": "HOLDS",
     "proof": "Lee & Chen 2023; autonomy/competence escapism, 1,785 gamers",
     "lift": ""},
    {"n": 2, "seat": "intent", "verdict": "NOT-SEATED",
     "proof": "substitution-as-designed-model asserted, not documented",
     "lift": "design/marketing documents showing substitution intent"},
    {"n": 3, "seat": "mechanism", "verdict": "FAILS",
     "proof": "universal form killed: play increased job-search efficacy (Lee & Chen 2023)",
     "lift": "contrary findings overturned, not outnumbered"},
    {"n": 4, "seat": "agency", "verdict": "FAILS",
     "proof": "literal 'not set by Rockstar' vs documented Rockstar-requests/parent-approves chain",
     "lift": "internal build records c.2024 or named decision-maker"},
    {"n": 5, "seat": "agency", "verdict": "FAILS",
     "proof": "base rate: major releases yearly; date fixed 2025-11-06 and held",
     "lift": "defined crisis list + window + rate above base rate"},
    {"n": 6, "seat": "mechanism", "verdict": "NOT-SEATED",
     "proof": "no comparative data on questioning by player status",
     "lift": "comparative civic-action data controlling age/income/access"},
    {"n": 7, "seat": "intent", "verdict": "HOLDS",
     "proof": "'for entertainment only' in the caption itself",
     "lift": "author seats claims as factual with sources"},
    {"n": 8, "seat": "agency", "verdict": "FAILS",
     "proof": "posted 2026-12-18, launched 2026-11-19: 29 days post-launch",
     "lift": "evidence of pre-launch recording/scheduling"},
]

if __name__ == "__main__":
    seated, tally = court(REEL_COURT)
    for c in seated:
        print(c["n"], c["seat"], c["verdict"], c["downgraded"] or "")
    print(tally)
    print("PACIFIER", weigh("PACIFIER"), "LOOK UP", weigh("LOOK UP"))
# 93 — Live, Love, and let Love, Live.
