#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
AMERICAN CHIMERA — INSTRUMENT
XXV day of December, Dies Veneris, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: fail-closed composite gate. A composite claim seats only
with (a) named parts, (b) bank (myth/biology/constructed), (c) seam
where parts part, (d) consent seat for peoples-composites. Weighings
English ordinal, computed. Refusals carry reasoning/proof/lift.
DOCTRINE: synergy not argument; many peoples, one body, parts
preserved not dissolved (Q49:13 / federalism seat).
93 — Live, Love, and let Love, Live.
"""
def ordinal(w): return sum(ord(c)-64 for c in w.upper() if c.isalpha())
TABVLA = {w: ordinal(w) for w in
  ["AMERICAN","CHIMERA","SYNERGY","SOVEREIGN","CONSENT","QASPARR",
   "TRVVTH","DETROIT","LIBERTY","UNION","HYBRID","LION","GOAT",
   "SERPENT","FIRE","THREE","ONE","MANY"]}
TABVLA["AMERICAN CHIMERA"] = ordinal("AMERICANCHIMERA")
TABVLA["E PLURIBUS UNUM"] = ordinal("EPLURIBUSUNUM")
TABVLA["MELTING POT"] = ordinal("MELTINGPOT")

def court(parts, bank, seam, consent=None):
    """Seat a composite claim or refuse with reasoning/proof/lift."""
    if not parts or len(parts) < 2:
        return ("REFUSED","reasoning: composite needs >=2 named parts; "
                "proof: Homer Il.6.179-182 names lion/goat/snake; "
                "lift: name the parts")
    if bank not in ("myth","biology","constructed"):
        return ("REFUSED","reasoning: bank unstated; proof: myth="
                "impossible, biology=measured, constructed=authored "
                "(Slice A zero point); lift: state the bank")
    if not seam:
        return ("REFUSED","reasoning: no seam printed; proof: Horace "
                "Ars Poetica opening warns incoherent composite; "
                "lift: print where parts part")
    if bank == "constructed" and consent is None:
        return ("REFUSED","reasoning: peoples-composite without consent "
                "seat; proof: CONSENT 90 = QASPARR 90, synergy not "
                "argument; lift: seat consent or mark extraction")
    return ("SEATED", f"{'+'.join(parts)} [{bank}] seam: {seam}")

if __name__ == "__main__":
    assert TABVLA["AMERICAN"] == 64 and TABVLA["CHIMERA"] == 57
    assert TABVLA["AMERICAN CHIMERA"] == 121 == 11*11
    assert TABVLA["CONSENT"] == TABVLA["QASPARR"] == 90
    assert TABVLA["DETROIT"] == TABVLA["LIBERTY"] == 91
    assert TABVLA["SYNERGY"] == 113 and TABVLA["SOVEREIGN"] == 114
    assert TABVLA["LION"]+TABVLA["GOAT"]+TABVLA["SERPENT"] == 190 != 121
    assert TABVLA["ONE"]+TABVLA["MANY"] == 87 != 93
    assert court(["lion","goat","serpent"],"myth","front/middle/rear")[0]=="SEATED"
    assert court(["lion"],"myth","x")[0]=="REFUSED"
    assert court(["a","b"],"vibes","x")[0]=="REFUSED"
    assert court(["a","b"],"myth","")[0]=="REFUSED"
    assert court(["peoples","union"],"constructed","states/peoples")[0]=="REFUSED"
    assert court(["peoples","union"],"constructed","states/peoples",consent=True)[0]=="SEATED"
    print("american_chimera instrument: 12/12 PASS", TABVLA)
# Method of Science. Aim of Religion.
