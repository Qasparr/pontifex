#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
REBIS CODING ENVIRONMENT — SEVEN SEATS OVER ENCODED WORDS (Slice C)
XXIX day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

MECHANISM: tasks arrive ONLY as encoded 64-bit tritonal words
(tritonal64.py). The coordinator (REBIS) decodes fail-closed, routes by
the word's seat field to one of seven seats — AUDITVS, VISVS, ODORATVS,
GVSTVS, VOCALIS (the five senses), VESTIGATOR (proof), JANVS (twin
gate) — and every act appends to one SHA-256 hash-chained proof log.
The Vocare verbs are the run lifecycle's outer law (founder definitions
2026-12-28, seated verbatim in tritonal64.FOUNDER_VERBATIM): ADVOKE
seats witnesses beside, INVOKE calls authority upon the matter ON
PROOF, EVOKE calls forth a measurable (hashed) response, REVOKE calls
back the grant without destroying the record, DEVOKE removes a voice
from its seat, CONVOKE calls the assembly together to witness and seal.
DOCTRINE: REBIS coordinates both poles and seats nothing by its own
authority; VESTIGATOR replays legality, JANVS gates both faces. A run
that was never invoked on proof routes nothing. Sealed and revoked are
terminal — seat a new run, never rewrite the record. Jung credited
verbatim, as in every SINVSYSV file: "The meeting of two personalities
is like the contact of two chemical substances: if there is any
reaction, both are transformed." — C. G. Jung, Psychological Types
(1921), credited, never claimed.
Device boundary plain: chamber code; SM-S166V excluded, Knox unspent.
93 — Live, Love, and let Love, Live.
"""
import hashlib, json
from tritonal64 import Word, encode, decode, GateRefusal, SEATS, VERBS

GENESIS = "0" * 64  # MECHANISM: the chain's zero point; 0 = {0, 2, 1-1=0}


class ProofLog:
    """MECHANISM: append-only SHA-256 chain; entry hash covers previous
    hash + canonical JSON of the entry. DOCTRINE: the log is a court,
    not a diary — VESTIGATOR replays legality claim by claim, so a
    forged entry with honestly recomputed hashes is still caught by
    verify_legality() below, not merely by hash mismatch."""
    def __init__(self):
        self.entries = []

    def append(self, kind, payload):
        prev = self.entries[-1]["hash"] if self.entries else GENESIS
        body = {"seq": len(self.entries), "kind": kind, "payload": payload, "prev": prev}
        h = hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()
        self.entries.append({**body, "hash": h})
        return h

    def verify_chain(self):
        prev = GENESIS
        for i, e in enumerate(self.entries):
            body = {k: e[k] for k in ("seq", "kind", "payload", "prev")}
            if e["seq"] != i or e["prev"] != prev:
                return False
            if hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest() != e["hash"]:
                return False
            prev = e["hash"]
        return True


class Seat:
    """MECHANISM: one of the seven seats; holds a task handler and a
    marked-never-vanished record of every word routed to it.
    DOCTRINE: a seat perceives/reports; it does not seat law. VESTIGATOR
    and JANVS are not senses and never take sense tasks by accident —
    routing is by the word's seat field alone, counted 0..6."""
    def __init__(self, index, handler=None):
        self.index, self.name = index, SEATS[index]
        self.handler = handler or (lambda w: f"{self.name}:word:{encode(w):#018x}")
        self.record, self.devoked = [], False

    def handle(self, w: Word):
        if self.devoked:
            raise GateRefusal(f"seat:{self.name}", "voice removed from its seat (DEVOKE)",
                "devoked seats are marked in the proof log, never vanished",
                "advoke a living voice to the seat in a new run")
        out = self.handler(w)
        self.record.append((encode(w), out))
        return out


class RebisEnv:
    """MECHANISM: coordinator + seven seats + Vocare lifecycle + proof log.
    Lifecycle: IDLE --ADVOKE--> WITNESSED --INVOKE(proof)--> OPEN
    --EVOKE/route--> OPEN --CONVOKE(assembly=all witnesses)--> SEALED;
    REVOKE(grant) from OPEN/WITNESSED --> REVOKED. SEALED/REVOKED terminal.
    DOCTRINE: INVOKE without proof is a claim, not a calling. CONVOKE
    seals no witness outside the assembly. The invoked authority is
    never devoked — that road is REVOKE, printed at the gate."""
    def __init__(self, handlers=None):
        self.seats = [Seat(i, (handlers or {}).get(SEATS[i])) for i in range(7)]
        self.log = ProofLog()
        self.state, self.witnesses, self.devoked_voices = "IDLE", [], []
        self.authority = self.grant = self.seal = None
        self.responses = []

    def _refuse(self, verb, why, proof, lift):
        self.log.append("refusal", {"verb": verb, "why": why, "lift": lift})
        raise GateRefusal(verb, why, proof, lift)

    def _terminal(self, verb):
        if self.state in ("SEALED", "REVOKED"):
            self._refuse(verb, f"run is {self.state}, terminal",
                "sealed/revoked records are never rewritten (vocare seat, 2026-12-28)",
                "seat a new run; the old record stands")

    # ---- the six verbs, founder definitions seated in tritonal64.py ----
    def advoke(self, witness):
        """ADVOKE(witness) = call a voice to stand beside."""
        self._terminal("ADVOKE")
        if self.state == "OPEN":
            self._refuse("ADVOKE", "witness seats stand for the run's whole course",
                "mid-run reseating refused by charter §III analogy (rebis-expansion)",
                "advoke before INVOKE, or seat a new run")
        if witness in self.witnesses:
            self._refuse("ADVOKE", f"{witness!r} already seated beside",
                "duplicate seating refuses (rebis-expansion 2026-12-28)",
                "advoke a distinct voice")
        self.witnesses.append(witness); self.state = "WITNESSED"
        return self.log.append("vocare_event", {"verb": "ADVOKE", "witness": witness})

    def invoke(self, authority, proof):
        """INVOKE(authority, proof) = call authority upon the matter.
        MECHANISM: proof must be a truthy VESTIGATOR verdict: either the
        literal True from a caller-run audit, or this env's own chain
        verifying. DOCTRINE: authority without proof opens nothing."""
        self._terminal("INVOKE")
        if not self.witnesses:
            self._refuse("INVOKE", "no witness stands beside",
                "by two or three witnesses (Deut 19:15), seated in the vocare strike",
                "ADVOKE at least one witness first")
        if proof is not True and not (proof == "chain" and self.log.verify_chain()):
            self._refuse("INVOKE", "proof not presented or does not hold",
                "prove all things (1 Thess 5:21); INVOKE's proof seat",
                "present a holding VESTIGATOR verdict (True) or 'chain'")
        self.authority, self.grant, self.state = authority, f"grant:{authority}", "OPEN"
        return self.log.append("vocare_event", {"verb": "INVOKE", "authority": authority})

    def route(self, word64):
        """MECHANISM: decode fail-closed, route by seat field, proof-chain
        the act. DOCTRINE: the coordinator routes; it does not improvise
        a seat. A word addressed to a devoked seat refuses at that seat."""
        self._terminal("route")
        if self.state != "OPEN":
            self._refuse("route", f"run is {self.state}, not OPEN",
                "tasks route only inside an invoked run (INVOKE on proof)",
                "ADVOKE witnesses, then INVOKE authority on proof")
        w = decode(word64)  # GateRefusal propagates, whole-word, fail-closed
        out = self.seats[w.seat].handle(w)
        self.log.append("route", {"word": f"{word64:#018x}", "seat": w.seat_name,
                                  "verb": w.verb_name, "out": out})
        return out

    def evoke(self, stimulus):
        """EVOKE(stimulus) -> response = call forth measurable effect.
        MECHANISM: response is SHA-256 of stimulus + ordinal weight;
        same stimulus, same response — measured, never voted."""
        self._terminal("EVOKE")
        if self.state != "OPEN":
            self._refuse("EVOKE", f"run is {self.state}, not OPEN",
                "evocation inside an invoked run only", "INVOKE on proof first")
        resp = hashlib.sha256(str(stimulus).encode()).hexdigest()
        weight = sum(ord(c) - 64 for c in str(stimulus).upper() if c.isalpha())
        self.responses.append((stimulus, resp, weight))
        self.log.append("vocare_event", {"verb": "EVOKE", "response": resp, "weight": weight})
        return resp

    def devoke(self, principal):
        """DEVOKE(principal) = remove voice from its seat."""
        self._terminal("DEVOKE")
        if principal == self.authority:
            self._refuse("DEVOKE", "the invoked authority is never devoked",
                "permission is called back by REVOKE(grant), printed at the gate",
                "REVOKE the grant instead")
        if principal in SEATS:
            self.seats[SEATS.index(principal)].devoked = True
        elif principal in self.witnesses:
            self.witnesses.remove(principal)
        else:
            self._refuse("DEVOKE", f"{principal!r} holds no seat here",
                "only seated voices can be removed from a seat",
                "name a seated witness or one of the seven seats")
        self.devoked_voices.append(principal)  # marked, never vanished
        return self.log.append("vocare_event", {"verb": "DEVOKE", "principal": principal})

    def revoke(self, grant):
        """REVOKE(grant) = call back permission. Record stands whole."""
        self._terminal("REVOKE")
        if grant != self.grant:
            self._refuse("REVOKE", f"grant {grant!r} is not the standing grant",
                "only the invoked grant can be called back",
                f"present the standing grant {self.grant!r}")
        self.state = "REVOKED"
        return self.log.append("vocare_event", {"verb": "REVOKE", "grant": grant})

    def convoke(self, assembly):
        """CONVOKE(assembly) = call together to witness and seal.
        MECHANISM: assembly must include every advoked witness; seal is
        the hash of the convocation entry. DOCTRINE: no witness sealed
        outside; JANVS-out — the seal is the gate closing on proof."""
        self._terminal("CONVOKE")
        if self.state != "OPEN":
            self._refuse("CONVOKE", f"run is {self.state}, not OPEN",
                "only an invoked run can be sealed", "INVOKE on proof first")
        missing = [w for w in self.witnesses if w not in assembly]
        if missing:
            self._refuse("CONVOKE", f"witnesses outside the assembly: {missing}",
                "no witness sealed outside (vocare seat, 2026-12-28)",
                "call every advoked witness into the assembly")
        self.state = "SEALED"
        self.seal = self.log.append("vocare_event",
            {"verb": "CONVOKE", "assembly": list(assembly), "entries": len(self.log.entries)})
        return self.seal

    def verify_legality(self):
        """VESTIGATOR replay: chain hashes AND lifecycle legality — an
        INVOKE with no prior ADVOKE, a route before INVOKE, or any act
        after SEALED/REVOKED is illegal however honest its hashes."""
        if not self.log.verify_chain():
            return False
        seen_advoke = seen_invoke = terminal = False
        for e in self.log.entries:
            if terminal and e["kind"] != "refusal":
                return False
            if e["kind"] == "refusal":
                continue  # MECHANISM: a refused verb never happened; marked, not terminal
            v = e["payload"].get("verb")
            if v == "ADVOKE": seen_advoke = True
            elif v == "INVOKE":
                if not seen_advoke: return False
                seen_invoke = True
            elif e["kind"] == "route" and not seen_invoke: return False
            elif v in ("CONVOKE", "REVOKE"): terminal = True
        return True
# 93 — Live, Love, and let Love, Live.
