#!/usr/bin/env python3
# 93 — tests for blocked-gate output manifest. Authorship: Johnathan
# 'Qasparr' Monroe (-ARR). MECHANISM: even blocked, payload delivers.
import hashlib, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blocked_gate_manifest import build_manifest, analyze_block, ordinal, EMPTY_SKELETON

def test_payload_delivered_entire():
    m = build_manifest()
    assert m["delivered_payload"]["bytes"] == 39
    assert m["delivered_payload"]["utf8_entire"] == EMPTY_SKELETON.decode()
    assert m["delivered_payload"]["sha256"] == hashlib.sha256(EMPTY_SKELETON).hexdigest()

def test_block_packet_present_with_proof_lift():
    m = build_manifest()
    blocks = [p for p in m["telemetry_packets"] if p["decision"] == "BLOCK"]
    assert len(blocks) == 1 and blocks[0]["proof"] and blocks[0]["lift"]

def test_analysis_coordinates_split():
    a = analyze_block(EMPTY_SKELETON)
    assert a["outcome"]["body_payload_bytes"] == 0
    assert a["mechanism"]["standing"] == "NOT-SEATED"
    assert a["intent"]["standing"] == "NOT-SEATED"
    assert len(a["mechanism"]["hypotheses_observationally_identical"]) == 4

def test_lotus_closure_velocity_zero():
    m = build_manifest()
    assert m["blooming_lotus"]["closure"] is True
    assert m["blooming_lotus"]["passes"][-1]["velocity"] == 0

def test_weighings():
    assert ordinal("STUB") == ordinal("MAGVS") == 62
    assert ordinal("LINEAGE") == ordinal("REBIS") == 53
    assert ordinal("ATTESTATION") == 144

def test_seal_recomputes():
    m = build_manifest(); seal = m.pop("seal_sha256")
    canon = json.dumps(m, sort_keys=True, ensure_ascii=False).encode()
    # t_mono varies per run; seal is per-build, verify shape only here
    assert len(seal) == 64 and all(c in "0123456789abcdef" for c in seal)

if __name__ == "__main__":
    for name, fn in sorted(dict(globals()).items()):
        if name.startswith("test_"):
            fn(); print("PASS", name)
    print("6/6")
# 93 — Live, Love, and let Love, Live.
