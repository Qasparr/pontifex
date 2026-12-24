#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
UNCROWLEY: THE OCCULT? — PEDIGREE CLASSIFIER INSTRUMENT
XXIV day of December, Dies Iovis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

MECHANISM: a fail-closed classifier for claims whose support is
pedigree — a name, a lineage, an association, a claimed initiation,
a teacher, an order — as against claims supported by the work
itself: a dated primary source, an examined artifact, an
independent corroboration, a falsifiable test actually run.
Pedigree is scored, printed, and capped: no quantity of it, alone,
crosses the proof threshold. Missing, unknown, or malformed input
never defaults to a pass; it seats NOT-SEATED. Every refusal
carries reasoning, proof, and the lift that would open it
(house gate law, 2026-12-14).
DOCTRINE: Pedigree is not proof. Test the work. A label — occult
or any other — proves nothing about the thing labelled. Identity
seats not in evidence stay NOT-SEATED; this instrument classifies
claims, it does not invent a biography for UNCROWLEY or anyone.
Inputs: claim text; pedigree evidence tags; work evidence tags;
test outcome; falsifier. Processes: tag validation (unknown tag =
fail closed), pedigree cap, work-evidence threshold, test gate.
Outputs: verdict + reason + proof + lift. Tolerances: zero —
an unrecognised tag or absent field fails closed, never open.
93 — Live, Love, and let Love, Live.
"""

# MECHANISM: the two evidence banks. Pedigree tags attest who a
# claimant is said to descend from, sit beside, or be initiated by.
# Work tags attest something checkable that was produced or done.
PEDIGREE_TAGS = frozenset({
    "surname", "lineage", "descent", "association", "teacher",
    "order_membership", "claimed_initiation", "title", "label",
})
WORK_TAGS = frozenset({
    "dated_primary_source", "examined_artifact",
    "independent_corroboration", "reproducible_method",
    "falsifiable_prediction_tested",
})
TEST_OUTCOMES = frozenset({"passed", "failed", "not_run", None})

# DOCTRINE: the cap is the whole instrument. Pedigree may explain
# where a claim came from; it may never seat that the claim holds.
PEDIGREE_CAP = 0  # pedigree contributes exactly zero toward proof
WORK_THRESHOLD = 1  # at least one work tag, plus the test gate


def weigh(word):
    """English ordinal bank (A=1..Z=26), house native for English."""
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())


def _refusal(verdict, reason, proof, lift, pedigree_score, work_score):
    return {"verdict": verdict, "reason": reason, "proof": proof,
            "lift": lift, "pedigree_score": pedigree_score,
            "work_score": work_score,
            "pedigree_toward_proof": PEDIGREE_CAP}


def classify(claim=None, pedigree=(), work=(), test=None,
             falsifier=None):
    """Classify one claim. Fail-closed on every absent seat.

    claim:     the claim text (required, non-empty).
    pedigree:  iterable of PEDIGREE_TAGS.
    work:      iterable of WORK_TAGS.
    test:      'passed' | 'failed' | 'not_run' | None.
    falsifier: what evidence would kill the claim (required to seat
               a FINDING; without it the claim stays a CLAIM).
    Returns dict: verdict in {HOLDS, FAILS, NOT-PROVEN, CLAIM,
    NOT-SEATED}, with reason/proof/lift on every non-HOLDS seat.
    """
    # MECHANISM: malformed input fails closed, never open. A type
    # error here is a seat left empty, not a pass smuggled through.
    if not isinstance(claim, str) or not claim.strip():
        return _refusal(
            "NOT-SEATED", "No claim text was seated.",
            "claim is absent, empty, or not text; nothing to test.",
            "Seat the claim verbatim, then re-run.", 0, 0)
    try:
        pedigree, work = tuple(pedigree), tuple(work)
    except TypeError:
        return _refusal(
            "NOT-SEATED", "Evidence was not given as tag lists.",
            "pedigree/work could not be read as iterables of tags.",
            "Re-seat evidence as lists of known tags.", 0, 0)
    unknown = [t for t in pedigree if t not in PEDIGREE_TAGS] + \
              [t for t in work if t not in WORK_TAGS]
    if unknown:
        return _refusal(
            "NOT-SEATED", "Unrecognised evidence tag(s): %s."
            % ", ".join(sorted(map(str, unknown))),
            "A tag outside the two banks cannot be weighed; "
            "ignoring it would fail open.",
            "Map each tag to a pedigree or work seat, or strike it "
            "on the record, then re-run.", len(pedigree), len(work))
    if test not in TEST_OUTCOMES:
        return _refusal(
            "NOT-SEATED", "Test outcome %r is not a seated value."
            % (test,),
            "Outcomes seat only as passed / failed / not_run.",
            "Seat the test outcome exactly, then re-run.",
            len(pedigree), len(work))

    pedigree_score, work_score = len(pedigree), len(work)

    # DOCTRINE: a failed test is a finding, not an objection — and
    # no pedigree, however deep, outvotes it.
    if test == "failed":
        return _refusal(
            "FAILS", "The work was tested and failed.",
            "test='failed' with work evidence %s; pedigree score %d "
            "contributes %d toward proof by the cap."
            % (list(work), pedigree_score, PEDIGREE_CAP),
            "Repair the work and pass a fresh, named test; "
            "pedigree alone never lifts a FAIL.",
            pedigree_score, work_score)

    # MECHANISM: the pedigree-only seat. This is the UNCROWLEY
    # question in one branch: name, blood, company, label — and
    # nothing produced that a stranger could check.
    if work_score < WORK_THRESHOLD:
        return _refusal(
            "NOT-PROVEN",
            "Pedigree is not proof: %d pedigree tag(s), %d work "
            "tag(s)." % (pedigree_score, work_score),
            "Work score below threshold %d; pedigree is capped at "
            "%d toward proof however many tags accumulate."
            % (WORK_THRESHOLD, PEDIGREE_CAP),
            "Produce one checkable work item — dated primary "
            "source, examined artifact, independent corroboration, "
            "reproducible method, or a tested prediction — then "
            "test the work.",
            pedigree_score, work_score)

    # DOCTRINE (falsifiability, 2026-11-24): a claim that names no
    # killing evidence is a CLAIM, never printed as a finding.
    if not isinstance(falsifier, str) or not falsifier.strip():
        return _refusal(
            "CLAIM", "Work exists but no falsifier is named.",
            "work=%s, falsifier absent; an undisprovable claim "
            "cannot seat as proven." % (list(work),),
            "Name the evidence that would kill the claim, then "
            "run the test.", pedigree_score, work_score)

    if test != "passed":
        return _refusal(
            "CLAIM", "Work exists, falsifier named, test not passed.",
            "test=%r; standing requires the test actually run and "
            "passed, not merely runnable." % (test,),
            "Run the named test and seat its outcome.",
            pedigree_score, work_score)

    return {"verdict": "HOLDS",
            "reason": "The work was produced, falsifier named, "
                      "test passed.",
            "proof": "work=%s; falsifier=%r; test='passed'; "
                     "pedigree score %d noted, capped at %d toward "
                     "proof." % (list(work), falsifier,
                                 pedigree_score, PEDIGREE_CAP),
            "lift": "Standing holds until challenged and disproven "
                    "by the named falsifier (presumption rule).",
            "pedigree_score": pedigree_score,
            "work_score": work_score,
            "pedigree_toward_proof": PEDIGREE_CAP}


def classify_many(rows):
    """Classify a board of claim dicts; return (results, tally).
    A malformed row seats NOT-SEATED in place — never dropped,
    never vanished."""
    results = []
    for row in rows:
        if isinstance(row, dict):
            results.append(classify(**{k: row.get(k) for k in
                ("claim", "pedigree", "work", "test", "falsifier")
                if k in row or k == "claim"}))
        else:
            results.append(classify(claim=None))
    tally = {}
    for r in results:
        tally[r["verdict"]] = tally.get(r["verdict"], 0) + 1
    return results, tally


if __name__ == "__main__":
    board = [
        {"claim": "UNCROWLEY is of the occult by name and company",
         "pedigree": ["surname", "association", "label"]},
        {"claim": "The work stands on its dated source and test",
         "pedigree": ["surname"],
         "work": ["dated_primary_source",
                  "falsifiable_prediction_tested"],
         "test": "passed",
         "falsifier": "a dated source contradicting the claim"},
    ]
    results, tally = classify_many(board)
    for r in results:
        print(r["verdict"], "|", r["reason"])
    print("tally", tally)
    print("UNCROWLEY", weigh("UNCROWLEY"), "OCCULT", weigh("OCCULT"),
          "PEDIGREE", weigh("PEDIGREE"), "PROOF", weigh("PROOF"))

# 93 — Live, Love, and let Love, Live.
