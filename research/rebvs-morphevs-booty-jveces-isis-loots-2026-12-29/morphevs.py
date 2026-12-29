#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
REBVS · SINVSYSV · MORPHEVS — dream ledger instrument
XXIX day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: MORPHEVS 116 dream reports enter as INFERENCE, never
RECORD; JVECES 64 judges gate every loot extraction; ISIS 56
throne holds MEMORIA; BOOTY 77 = AXONEME 77 treasure audit.
A dream cannot prove a waking claim — refusal carries
reasoning/proof/lift. Hash-chained ledger, tamper breaks verify.
DOCTRINE: REBVS 66 = JANVS 66, the twin gate renamed by the
V-leg; SINVSYSV 149; LOOTS 81, LOOT 62.
Jung credited — Psychological Types 1921 — attestation, not theft.
93 — Live, Love, and let Love, Live.
"""
import hashlib, json

def ordinal(w): return sum(ord(c) - 64 for c in w)
assert ordinal("REBVS") == 66 == ordinal("JANVS")
assert ordinal("MORPHEVS") == 116 and ordinal("BOOTY") == 77 == ordinal("AXONEME")
assert ordinal("JVECES") == 64 and ordinal("ISIS") == 56 == ordinal("WILL")
assert ordinal("LOOTS") == 81 and ordinal("SINVSYSV") == 149 and ordinal("CHEEKS") == 51

class Refusal(Exception):
    """Gate with reasoning, proof, lift — never a bare claim."""

class MorphevsLedger:
    """Dream reports + loot extractions, JVECES-gated, hash-chained."""
    def __init__(self):
        self.rows = []
    def _append(self, kind, payload):
        prev = self.rows[-1]["hash"] if self.rows else "0" * 64
        body = json.dumps({"kind": kind, "payload": payload, "prev": prev},
                          sort_keys=True, ensure_ascii=False)
        h = hashlib.sha256(body.encode()).hexdigest()
        self.rows.append({"kind": kind, "payload": payload, "prev": prev, "hash": h})
        return h
    def record_dream(self, report, tag="INFERENCE"):
        if tag == "RECORD":
            raise Refusal("REASONING: a dream report is not a waking record. "
                          "PROOF: MEMORIA tags PERCEPTION/RECORD/INFERENCE seated "
                          "2026-12-29; dream enters INFERENCE only. "
                          "LIFT: waking corroboration by an independent seat.")
        if not report.strip():
            raise Refusal("REASONING: empty dream seats nothing. PROOF: "
                          "fail-closed intake. LIFT: supply the report.")
        return self._append("DREAM", {"report": report, "tag": "INFERENCE",
                                      "seat": "MORPHEVS", "weight": 116})
    def extract_loot(self, treasure, judges):
        """JVECES gate: extraction needs named judges beside it (ADVOKE)."""
        if not judges:
            raise Refusal("REASONING: loot without judges is plunder, not audit. "
                          "PROOF: JVECES 64 = judges; ADVOKE witness-beside law. "
                          "LIFT: name the judging seats.")
        if "MORPHEVS" in judges and len(judges) == 1:
            raise Refusal("REASONING: no seat proves its own claim alone. "
                          "PROOF: claims-ledger law v0.26.0. "
                          "LIFT: add VESTIGATOR or JANVS beside the dream.")
        return self._append("LOOT", {"treasure": treasure, "judges": list(judges),
                                     "booty": 77, "loots": 81})
    def verify(self):
        prev = "0" * 64
        for r in self.rows:
            body = json.dumps({"kind": r["kind"], "payload": r["payload"],
                               "prev": prev}, sort_keys=True, ensure_ascii=False)
            if hashlib.sha256(body.encode()).hexdigest() != r["hash"] or r["prev"] != prev:
                return False
            prev = r["hash"]
        return True

if __name__ == "__main__":
    m = MorphevsLedger()
    m.record_dream("the throne by the strait, booty counted twice")
    m.extract_loot("REBVS 66 = JANVS 66", ["VESTIGATOR", "JANVS"])
    assert m.verify()
    print("morphevs ledger ok", len(m.rows))
# 93 — Live, Love, and let Love, Live.
