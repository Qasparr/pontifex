#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
THE UNJUST LAW — AQUINAS CLASSIFIER INSTRUMENT
XXIV day of December, Dies Iovis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: fail-closed classifier on Aquinas ST I-II q.96 a.4 classes:
(1) unjust by end/author/form -> does not bind in conscience, scandal
exception; (2) commands contrary to divine/natural law -> must not obey.
Unknown class refuses with reasoning/proof/lift. Weighings English ordinal.
DOCTRINE: a FAIL without proof is an objection (founder ruling 2026-12-24);
every refusal here carries its proof and lift inline.
93 — Live, Love, and let Love, Live.
"""

def weigh(word):
    """MECHANISM: English ordinal bank, A=1..Z=26, non-letters unweighed."""
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())

def classify(commands_injustice=None, unjust_by=None, scandal_risk=False):
    """DOCTRINE: obligation seats only where compliance makes the actor an
    agent of injustice; elsewhere right-with-exception. Fail closed."""
    if commands_injustice is None and unjust_by is None:
        return {"verdict": "REFUSED", "reasoning": "class unknown",
                "proof": "Aquinas q.96 a.4 seats two classes only",
                "lift": "name commands_injustice or unjust_by"}
    if commands_injustice:
        return {"verdict": "MUST_NOT_OBEY", "class": 2,
                "proof": "Aquinas class two; Acts 5:29; Qur'an obedience "
                         "only in righteousness; King 1963"}
    if unjust_by in ("end", "author", "form"):
        v = "NOT_BINDING_IN_CONSCIENCE"
        if scandal_risk:
            v = "NOT_BINDING_BUT_YIELD_TO_AVOID_SCANDAL"
        return {"verdict": v, "class": 1, "unjust_by": unjust_by,
                "proof": "Aquinas q.96 a.4 class one + scandal exception"}
    return {"verdict": "REFUSED", "reasoning": f"unjust_by={unjust_by!r} unseated",
            "proof": "classes are end/author/form", "lift": "name a seated class"}

if __name__ == "__main__":
    for w in ["LAW","NATURE","DISOBEY","UNJUST","OBLIGATION","JEFFERSON",
              "CONSCIENCE","CONSENT","RESISTANCE","NATVRA"]:
        print(w, weigh(w))
# 93 — Live, Love, and let Love, Live.
