#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
OPENING GATE — YANG CHENGFU OPENS THE FORM
XXV day of December, Dies Veneris, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: fail-closed court for the Deep Dive's literal seams —
gate-already-ajar check (JANVS), descendant-form identity, age
conventions, and preserve/dilute verdicts refused without stated
criteria. Every FAIL carries proof + lift; unproven prints OBJECTION.
DOCTRINE: opening-with-method preserves; dilution seated, not refuted.
93 — Live, Love, and let Love, Live.
"""
from datetime import date

def completed_age(birth, death):
    """MECHANISM: Western completed years; nominal age is +1 seat."""
    if death < birth:
        raise ValueError("refused: death before birth; proof dates; lift supply ordered dates")
    years = death.year - birth.year
    if (death.month, death.day) < (birth.month, birth.day):
        years -= 1
    return {"completed_years": years, "nominal_age": years + 1}

def stance(load, height):
    """MECHANISM: same form, scaled load — high/middle/low stance."""
    scale = {"high": 0.5, "middle": 1.0, "low": 1.5}
    if height not in scale:
        raise ValueError("refused: unknown stance height; proof high/middle/low; lift name one")
    if load < 0:
        raise ValueError("refused: negative load; proof load>=0; lift supply load>=0")
    return load * scale[height]

def court(claim, criteria=None):
    if claim == "family secret until Chengfu":
        return {"verdict": "PARTED",
                "proof": "Yang Luchan taught Beijing elites from c.1850; Yang Jianhou widened before Chengfu",
                "lift": "restate as opened to the general public"}
    if claim == "park form is Chengfu long form":
        return {"verdict": "PARTED",
                "proof": "modal park routine is often 1956 Simplified 24 or Cheng 37, Yang-derived descendants",
                "lift": "global practice census by form/lineage"}
    if claim == "died aged 53 completed years":
        return {"verdict": "PARTED",
                "proof": "July 1883 to 1936-03-03 is 52 completed years; 53 is obituary nominal age",
                "lift": "primary birth record plus age convention"}
    if claim == "opening preserves":
        if not criteria:
            return {"verdict": "NOT-SEATED",
                    "proof": "normative verdict without stated criteria",
                    "lift": "state criteria (combat function, fidelity, public reach) or founder pen"}
        return {"verdict": "COURTABLE", "proof": f"criteria stated: {criteria}",
                "lift": "court evidence under the stated criteria"}
    if claim == "use intention not force":
        return {"verdict": "HOLDS", "proof": "Ten Essentials item six, yong yi bu yong li"}
    return {"verdict": "OBJECTION", "proof": "no proof supplied", "lift": "supply evidence"}

if __name__ == "__main__":
    assert completed_age(date(1883, 7, 11), date(1936, 3, 3)) == {"completed_years": 52, "nominal_age": 53}
    assert court("opening preserves")["verdict"] == "NOT-SEATED"
    print("opening gate ok")
# 93 — Live, Love, and let Love, Live.
