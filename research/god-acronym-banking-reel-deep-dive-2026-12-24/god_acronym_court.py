#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
GOD ACRONYM COURT — fail-closed backronym classifier
XXIV day of December, Dies Iovis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: an expansion claim seats as etymology only with (1) initials
matching every word, no dropped letters, (2) a phrase-first primary
document dated at or before the word's first attestation, (3) no rival
expansion claiming the same origin. Anything else is BACKRONYM
(rhetoric) or NOT-SEATED. Refusals carry reasoning/proof/lift.
DOCTRINE: fails without proof are objections; literature is read
literally. Acronym FAILS. Warning HOLDS.
93 — Live, Love, and let Love, Live.
"""

WORD_FIRST_ATTESTED = 900  # English god pre-900 (Slice A); conservative bound


def court(word, expansion, primary_doc_year=None, rivals=0):
    """Return verdict dict; fail-closed on missing proof."""
    initials = "".join(w[0].upper() for w in expansion.split()
                       if w[0].isalpha())
    if initials != word.upper():
        return {"verdict": "FAILS", "reason": "initials do not match; "
                "a dropped letter is a re-fit, not a derivation",
                "proof": f"{initials} != {word.upper()}",
                "lift": "an expansion whose every word seats a letter"}
    if primary_doc_year is None:
        return {"verdict": "BACKRONYM", "reason": "no phrase-first "
                "primary document; word-first fitting is a backronym",
                "proof": "aggregator listings are reception, not origin",
                "lift": "a dated primary document naming the phrase first"}
    if primary_doc_year > WORD_FIRST_ATTESTED:
        return {"verdict": "FAILS", "reason": "chronology: word predates "
                "phrase and acronym process by ~a millennium",
                "proof": f"word pre-{WORD_FIRST_ATTESTED}, document "
                         f"{primary_doc_year}",
                "lift": "a primary document at or before first attestation"}
    if rivals:
        return {"verdict": "FAILS", "reason": "mutual exclusivity: rival "
                "expansions cannot all be the one origin",
                "proof": f"{rivals} rival expansion(s) seated",
                "lift": "evidence seating one and retiring the rest"}
    return {"verdict": "HOLDS", "reason": "initials, chronology and "
            "uniqueness all seat", "proof": "primary document in hand",
            "lift": "n/a"}


def weigh(word):
    """English ordinal weighing, reasoning in Slice A Tabvla."""
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())


if __name__ == "__main__":
    for exp in ["Government Obligation Discharge",
                "Gold Oil Drugs", "Guns Oil Drugs",
                "Government Ordinance Department"]:
        print(exp, court("GOD", exp, rivals=3)["verdict"])
    print("GOD", weigh("GOD"), "OFFSET", weigh("OFFSET"),
          "SETOFF", weigh("SETOFF"))
# 93 — Live, Love, and let Love, Live.
