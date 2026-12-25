#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
REBIS SINVSYSV — STATE GATE (fail-closed)
XXV day of December, Dies Veneris, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

MECHANISM: a development-state claim seats only when it carries its
seat (charter / engine / bridge / arsenal), its standing
(BUILT / DESCRIBED / PROPOSED / PLANNED / NOT-SEATED), its evidence
(path or test count), its tier, and — for every standing below BUILT —
its lift. A FAIL without proof downgrades to OBJECTION in code; a
NOT-SEATED without lift refuses. Built in a dive directory is not
wired into REBIS: the gate refuses any claim that conflates them.
DOCTRINE: charter holds, engine holds, the bridge is the open work.
Jung credited — Psychological Types 1921 — Personality lettering
system used with attestation, not theft. REBIS SINVSYSV builds upon
Jung + SINVSYSV.
93 — Live, Love, and let Love, Live.
"""

SEATS = {"charter", "engine", "bridge", "arsenal"}
STANDINGS = {"BUILT", "DESCRIBED", "PROPOSED", "PLANNED", "NOT-SEATED"}
TIERS = {"ATTESTED", "DERIVED", "CONSTRUCTED"}


class GateRefusal(Exception):
    """Refusal carries reasoning, proof, and lift — never a bare claim."""

    def __init__(self, reasoning, proof, lift):
        super().__init__(reasoning)
        self.reasoning, self.proof, self.lift = reasoning, proof, lift


def ordinal(word):
    """English ordinal bank, correspondence tier only."""
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())


def seat_claim(claim):
    """Seat one state claim or refuse fail-closed.

    claim keys: name, seat, standing, evidence, tier, lift (required
    unless BUILT), wired_into_rebis (bool, only meaningful if BUILT).
    """
    for key in ("name", "seat", "standing", "evidence", "tier"):
        if not claim.get(key):
            raise GateRefusal(
                f"claim missing {key}",
                "state gate requires name/seat/standing/evidence/tier",
                f"supply {key} with its source")
    if claim["seat"] not in SEATS:
        raise GateRefusal(f"unknown seat {claim['seat']!r}",
                          f"seats are {sorted(SEATS)}",
                          "name the seat the claim actually sits in")
    if claim["standing"] not in STANDINGS:
        raise GateRefusal(f"unknown standing {claim['standing']!r}",
                          f"standings are {sorted(STANDINGS)}",
                          "use a seated standing word")
    if claim["tier"] not in TIERS:
        raise GateRefusal(f"unknown tier {claim['tier']!r}",
                          f"tiers are {sorted(TIERS)}",
                          "tier the claim honestly")
    if claim["standing"] != "BUILT" and not claim.get("lift"):
        raise GateRefusal(
            f"{claim['name']}: {claim['standing']} without lift",
            "every seat below BUILT prints its lift (house law 2026-12-14)",
            "name what evidence or ruling would seat it")
    if claim.get("wired_into_rebis") and claim["standing"] != "BUILT":
        raise GateRefusal(
            f"{claim['name']}: wired claim on {claim['standing']} standing",
            "built in a dive directory is not wired into REBIS; "
            "described is not built",
            "show the wiring (import, route, test) or withdraw the claim")
    return {"seated": True, "name": claim["name"], "seat": claim["seat"],
            "standing": claim["standing"], "tier": claim["tier"]}


def verdict(word, proof=None):
    """A FAIL without proof is an OBJECTION (founder rule 2026-12-24)."""
    if word == "FAILS" and not proof:
        return "OBJECTION"
    return word


# The state of record, 2026-12-25 — every row evidence-backed in MAGVS.
STATE = [
    dict(name="REBIS SINVSYSV charter + RSV roster", seat="charter",
         standing="DESCRIBED", tier="ATTESTED",
         evidence="REBIS-SINVSYSV-CHARTER.md seated 2026-11-29",
         lift="code seat: rebis.py / roster YAML wired to assignment"),
    dict(name="Persona V engine v0.21.0", seat="engine",
         standing="BUILT", tier="ATTESTED",
         evidence="persona_v 7,255 lines; 440 checks green 2026-12-25, "
                  "2 proofed fixture/drift fails"),
    dict(name="RSV roster in code", seat="bridge",
         standing="NOT-SEATED", tier="ATTESTED",
         evidence="grep AUDITVS..JANVS/REBIS in persona_v: zero hits",
         lift="founder pen, then roster module + tests"),
    dict(name="Personality formula lettering/taro/anchors", seat="bridge",
         standing="NOT-SEATED", tier="ATTESTED",
         evidence="charter S.V formula 2/5 seated (sense+gender)",
         lift="founder seats lettering table, taro authority, anchors"),
    dict(name="Dec 24-25 gate kit (timeline/composite/path/completeness)",
         seat="arsenal", standing="BUILT", tier="DERIVED",
         evidence="tests 10/10, 12/12, 27/27, 12/12 in dive dirs",
         wired_into_rebis=False),
    dict(name="Parabola Test", seat="arsenal", standing="PROPOSED",
         tier="DERIVED", evidence="limit-that-isnt MAGVS S.VI proposal seat",
         lift="founder pen seats it, then build + tests"),
    dict(name="Sensory/motor impairment modeling", seat="bridge",
         standing="PLANNED", tier="ATTESTED",
         evidence="GOAL.md future work 2026-10-13, no design committed",
         lift="founder red pen rules the modeling"),
    dict(name="QVBR mechanism", seat="charter", standing="NOT-SEATED",
         tier="ATTESTED", evidence="expansion only in charter/enterprise record",
         lift="founder seats office, mechanism, measurement"),
]

if __name__ == "__main__":
    for row in STATE:
        print(seat_claim(row))
    print("REBIS", ordinal("REBIS"), "SINVSYSV", ordinal("SINVSYSV"),
          "VESTIGATOR", ordinal("VESTIGATOR"), "JANVS", ordinal("JANVS"))
