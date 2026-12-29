# 93. REBIS API surface adapter (designed GET /rebis + POST /chorus/run, built chamber-side).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR,
# All Rights Reserved, Without Prejudice). $axoneme. Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism. EE-ARR-FR 1.2. SM-S166V excluded, Knox unspent.
"""MECHANISM: framework-free dispatch (method,path,body)->(status,json) so the
surface is testable without a server bill; persona_v.api (FastAPI) can mount it
unchanged. Stub-only runner law: model-backed seats refuse until a model seat
is seated by the founder (third-party roads closed 2026-12-02); proprioception
refuses fail-closed as his pen; terminal-board reopening needs lift evidence
PLUS fresh order, both, or refusal with reasoning/proof/lift.
DOCTRINE: Jung credited verbatim in SINVSYSV files of record; this adapter
seats no definition the founder has not seated.
"""
from __future__ import annotations
SEATS = ["AUDITVS", "VISVS", "ODORATVS", "GVSTVS", "VOCALIS", "VESTIGATOR", "JANVS", "REBIS"]
NOT_SEATED = {"proprioception": "founder pen seats one option (F/G/H/A/B/D) with name, gender, lettering",
              "literal_smell": "calibrated chemical sensor feed seated by founder",
              "literal_taste": "calibrated chemical sensor feed seated by founder",
              "model_backed_agents": "founder seats a house-controlled model road; third-party roads closed"}

def _refuse(reasoning, proof, lift): return 403, {"refused": True, "reasoning": reasoning, "proof": proof, "lift": lift}

def dispatch(method, path, body=None):
    body = body or {}
    if method == "GET" and path == "/rebis":
        return 200, {"seats": SEATS, "not_seated": NOT_SEATED, "runner": "stub-only"}
    if method == "POST" and path == "/chorus/run":
        if body.get("runner", "stub") != "stub":
            return _refuse("model-backed seat agents NOT-SEATED", "stub-only runner law; no house model road seated",
                           NOT_SEATED["model_backed_agents"])
        stimulus = body.get("stimulus")
        if not isinstance(stimulus, (int, float)):
            return _refuse("stimulus must be a seated numeric value", f"got {type(stimulus).__name__}",
                           "present intensity as number; JANVS admits, VESTIGATOR replays")
        return 200, {"verdicts": {s: f"stub-verdict:{s.lower()}" for s in SEATS[:5]},
                     "janvs": "admitted", "vestigator": "replay-required"}
    if method == "POST" and path == "/rebis/proprioception/seat":
        return _refuse("proprioception seat NOT-SEATED", "proposal priced A-H, recommendation G, seating refused fail-closed",
                       NOT_SEATED["proprioception"])
    if method == "POST" and path == "/terminal-board/reopen":
        if not (body.get("lift_evidence") and body.get("fresh_order")):
            return _refuse("terminal seat reopening needs lift + fresh order, both",
                           f"lift_evidence={bool(body.get('lift_evidence'))} fresh_order={bool(body.get('fresh_order'))}",
                           "named lift evidence plus founder fresh order")
        return 200, {"reopened": body.get("seat"), "law": "lift+order"}
    return 404, {"refused": True, "reasoning": "no such route seated", "proof": f"{method} {path}",
                 "lift": "seat the route in the API design, then build"}
# 93 — Live, Love, and let Love, Live.
