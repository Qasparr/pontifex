#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""93 — Vocare six verbs tests. Authorship Johnathan 'Qasparr' Monroe
-ARR. MECHANISM: each founder definition exercised at its literal
seat, each gate refused once with proof+lift, Cluster C order wired.
DOCTRINE: a verb that cannot refuse cannot seat. 93."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from vocare import Vocare, TABVLA, FOUNDER_VERBATIM, VERBS

B = "kerberos-binding"
def fresh(): return Vocare(B, "the exact matter")

def test_verbatim_and_weighings():
    assert FOUNDER_VERBATIM.splitlines()[0].startswith("ADVOKE(witness)")
    assert "EVOKE(stimulus) -> response" in FOUNDER_VERBATIM
    assert [TABVLA[v] for v in VERBS] == [58, 76, 76, 62, 58, 85]
    assert TABVLA["ADVOKE"] == TABVLA["EVOKE"] == 58
    assert TABVLA["INVOKE"] == TABVLA["REVOKE"] == TABVLA["MASTER"] == 76
    assert TABVLA["CONVOKE"] == 85 and TABVLA["VOCARE"] == 64

def test_advoke_seats_beside_once():
    v = fresh()
    assert v.advoke("Witness One", B) and v.voices == ["Witness One"]
    assert not v.advoke("Witness One", B)          # already seated
    assert not v.advoke("", B)                     # no witness named
    assert not v.advoke("Witness Two", "false")    # Kerberos guard

def test_invoke_requires_authority_and_proof():
    v = fresh()
    assert not v.invoke("Authority", "", B)         # proof mandatory
    assert not v.invoke("", "proof", B)
    assert v.invoke("Authority", "proof-of-standing", B)
    assert v.grant == "grant:Authority"
    assert v.calling.stage == 1                    # Cluster C wired

def test_cluster_c_order_inside_vocare():
    v = fresh()
    assert v.invoke("Authority", "proof", B)
    assert not v.envoke("the exact matter", B)      # Provoke seat first
    assert not v.provoke(B, shadow="the unrecorded", harm=True)
    assert v.provoke(B, shadow="the unrecorded")
    assert not v.envoke("not the matter", B)        # embodied != exact
    assert v.envoke("the exact matter", B)
    assert v.calling.stage == 3

def test_evoke_measurable_deterministic():
    v = fresh()
    assert v.evoke("call", B) is None               # no authority yet
    v.invoke("Authority", "proof", B)
    r1 = v.evoke("call and response", B)
    r2 = v.evoke("call and response", B)
    assert r1 == r2 and len(r1["measure"]) == 64    # measured, repeatable
    assert r1["weight"] == 28 + 19 + 111            # CALL AND RESPONSE

def test_devoke_removes_voice_not_authority():
    v = fresh(); v.advoke("Witness One", B); v.invoke("Authority", "p", B)
    assert not v.devoke("Authority", B)             # road is REVOKE
    assert not v.devoke("Stranger", B)              # holds no seat
    assert v.devoke("Witness One", B)
    assert v.voices == [] and v.devoked == ["Witness One"]  # marked, kept

def test_revoke_calls_back_seated_grant_only():
    v = fresh(); v.advoke("Witness One", B); v.invoke("Authority", "p", B)
    assert not v.revoke("grant:Other", B)
    assert v.revoke("grant:Authority", B)
    assert v.voices == ["Witness One"]              # record stands
    assert not v.advoke("Witness Two", B)           # released, terminal

def test_convoke_seals_whole_assembly_terminal():
    v = fresh(); v.advoke("Witness One", B); v.advoke("Witness Two", B)
    v.invoke("Authority", "p", B)
    assert v.convoke(["Witness One"], B) is None    # witness left outside
    seal = v.convoke(["Witness One", "Witness Two", "Authority"], B)
    assert seal and len(seal) == 64
    assert not v.advoke("Witness Three", B)         # sealed record closed
    assert v.convoke(["Witness One"], B) is None

def test_every_refusal_carries_lift():
    v = fresh()
    v.advoke("", B); v.invoke("A", "", B); v.devoke("X", B)
    v.revoke("grant:X", B); v.convoke([], B)
    assert len(v.refusals) == 5
    assert all("| lift:" in r for r in v.refusals)

if __name__ == "__main__":
    import traceback
    tests = [x for x in list(globals().values())
             if callable(x) and x.__name__.startswith("test_")]
    failed = 0
    for t in tests:
        try: t(); print("PASS", t.__name__)
        except Exception: failed += 1; traceback.print_exc()
    print(f"{len(tests)-failed}/{len(tests)}")
    sys.exit(1 if failed else 0)
# 93 — Live, Love, and let Love, Live.
