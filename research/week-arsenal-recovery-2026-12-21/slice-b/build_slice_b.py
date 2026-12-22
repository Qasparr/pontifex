#!/usr/bin/env python3
# =============================================================================
# SLICE B — build_slice_b.py — Dec 18-19 arsenal recovery instruments
# Epigraph: "Method of Science, Aim of Religion."
# Thelemic date: XXI day of December, Dies Lunae, Sol in Sagittario,
# Anno V:xii e.n. (2026 e.v.)  93.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# SCIENTIFIC ILLUMINISM — hypothesis -> method -> observation -> result:
#   Hypothesis: three Slice-B gaps are small and feasible on this host:
#     (1) 48-bit PCM pack/unpack (Resonantia core WAV is 16-bit only,
#         mastering export is 24-bit; no 48-bit seat exists);
#     (2) the 96 Bank (queued in Slice A, never built);
#     (3) a dialpad-code registry (no registry file exists) — read-only
#         diagnostic codes only, destructive/unlock codes refused.
#   Method: pure-stdlib instruments below; every number recomputed;
#     assertions refuse to write output on any mismatch.
#   Observation/Result: printed by main(); JSON+CSV written beside this file.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# =============================================================================
"""Slice B instruments: 48-bit PCM, 96 Bank, dialpad registry (read-only)."""
import csv, hashlib, json, math, struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
INT48_MIN, INT48_MAX = -(1 << 47), (1 << 47) - 1

# --- 1. 48-bit PCM -----------------------------------------------------------
# MECHANISM: signed 48-bit little-endian packed 6 bytes/sample (WAV sampwidth
# 6 shape). float64 in [-1,1] scales by 2^47-1, mirroring core/io.py's
# symmetric-scale law at 16-bit. NOTE printed honestly: float64 has a 53-bit
# mantissa, so it can represent every int48 exactly; float32 (24-bit mantissa,
# Resonantia's internal contract) CANNOT — 48-bit only gains over 24-bit on a
# float64/double path (eqapp upscale.hpp already computes in double).
def pack_int48(values):
    out = bytearray()
    for v in values:
        if not INT48_MIN <= v <= INT48_MAX:
            raise ValueError(f"int48 out of range: {v}")
        out += (v & ((1 << 48) - 1)).to_bytes(6, "little")
    return bytes(out)

def unpack_int48(data):
    if len(data) % 6:
        raise ValueError("48-bit PCM length must be a multiple of 6 bytes")
    vals = []
    for i in range(0, len(data), 6):
        v = int.from_bytes(data[i:i+6], "little")
        vals.append(v - (1 << 48) if v >= (1 << 47) else v)
    return vals

def float64_to_int48(x):
    return max(INT48_MIN, min(INT48_MAX, round(max(-1.0, min(1.0, x)) * INT48_MAX)))

def int48_to_float64(v):
    return v / INT48_MAX

# --- 2. 96 Bank --------------------------------------------------------------
# MECHANISM: English ordinal (A=1..Z=26), the bank Slice A's queue used.
# Every seat carries reasoning (house 777 law); tier DERIVED, correspondence.
def ordinal(word):
    return sum(ord(c) - 64 for c in word if c.isalpha())

BANK96 = [
    ("KNOWLEDGE", "gnosis seat in plain English (Slice A queue); 96 = 32x3, triad of the 32-paths seat"),
    ("RHETORIC", "Trivium seat (Slice A queue); the spoken bar's art, paired with KNOWLEDGE at 96"),
    ("STALEMATE", "founder's Diplomatic-Key gloss ('Stalemate strategy by defense of G4', pontifex/diplomatic.py) weighs 96 — the Dec 18-19 Stalemate seat and the 96 Bank are the same seat"),
]
JOINTS = [  # measured joints to other Slice-B seats, correspondence tier
    ("SILICON", "VULKAN", 81, "silicon gate and Vulkan layer weigh equal — the hardware seat and its graphics/compute door"),
    ("DIALPAD", None, 47, "dialpad weighs 47, the 47 Trinity number"),
    ("GATEKEEPER", "FIRMWARE", 93, "both 93, the Will's number — gate keys and firmware under one weighing"),
]

# --- 3. Dialpad registry (read-only only) ------------------------------------
# MECHANISM: registry of widely published, non-destructive Android/Samsung
# dialpad diagnostic codes. BOUNDARY (reasoning+proof): codes that wipe,
# unlock, bypass FRP/Knox, or alter carrier locks are REFUSED by construction
# — the validator rejects any entry not classed read-only, and no such code
# is listed. Device/firmware variance is printed per entry: a code doing
# nothing on the A16 is a parting coordinate, not a failure of the registry.
DIALPAD = [
    ("*#06#", "IMEI display", "read-only", "standard GSM; shows IMEI(s)"),
    ("*#*#4636#*#*", "Testing menu (phone/battery/usage info)", "read-only", "AOSP; Samsung may block on some builds"),
    ("*#0*#", "Samsung hardware diagnostic menu", "read-only", "Samsung service menu; sub-tests vary, some emit sound/vibration"),
    ("*#0228#", "Battery status", "read-only", "Samsung; may be absent on newer One UI"),
    ("*#1234#", "Firmware/AP/CP/CSC versions", "read-only", "Samsung; version readout only"),
    ("*#*#225#*#*", "Calendar storage info", "read-only", "AOSP legacy; often inert on modern builds"),
    ("*#*#426#*#*", "FCM diagnostics", "read-only", "Google services; may be inert"),
    ("*#*#8351#*#*", "Voice dialer logging toggle", "state-changing", "REFUSED seat: toggles logging — listed as refused example, not usable"),
]
REFUSED_CLASSES = {"wipe", "unlock", "bypass", "carrier-lock", "state-changing"}

def validate_dialpad(entries):
    usable, refused = [], []
    for code, name, cls, note in entries:
        (refused if cls in REFUSED_CLASSES else usable).append(
            {"code": code, "name": name, "class": cls, "note": note})
    return usable, refused

def main():
    # 48-bit proofs
    edge = [INT48_MIN, -1, 0, 1, INT48_MAX, 12345678901234]
    assert unpack_int48(pack_int48(edge)) == edge, "int48 round-trip failed"
    sine = [math.sin(2 * math.pi * 432 * i / 96000) * 0.5 for i in range(9600)]
    q = [float64_to_int48(x) for x in sine]
    err = max(abs(int48_to_float64(v) - x) for v, x in zip(q, sine))
    assert err <= 1.0 / INT48_MAX, err
    # float32 ceiling proof: int48 values above 2^24 lose integer exactness
    assert float(1 << 40) + 1 != float(1 << 40)  # float64 exact at 2^40+1
    import struct as _s
    f32 = lambda v: _s.unpack("f", _s.pack("f", v))[0]
    assert f32(float((1 << 40) + 1)) == f32(float(1 << 40)), "float32 must collapse"
    dyn_db = 20 * math.log10(2 ** 48)  # theoretical dynamic range
    # Bank proofs
    for word, _ in BANK96:
        assert ordinal(word) == 96, (word, ordinal(word))
    for a, b, v, _ in JOINTS:
        assert ordinal(a) == v and (b is None or ordinal(b) == v), (a, b)
    usable, refused = validate_dialpad(DIALPAD)
    assert all(e["class"] == "read-only" for e in usable)
    assert len(refused) == 1
    data = {
        "instrument": "SLICE B — Dec 18-19 arsenal recovery",
        "date": "2026-12-21",
        "pcm48": {"bytes_per_sample": 6, "int48_range": [INT48_MIN, INT48_MAX],
                  "round_trip_exact": True, "max_quant_error_432hz_sine": err,
                  "theoretical_dynamic_range_db": round(dyn_db, 2),
                  "float32_ceiling": "float32 mantissa 24 bit cannot hold int48; gain requires float64 path",
                  "sample_rate_joint": "96 kHz is the natural rate seat for the 96 Bank / 48-bit pair (2x48)"},
        "bank96": [{"word": w, "bank": "English ordinal", "value": 96,
                    "tier": "DERIVED", "reasoning": r} for w, r in BANK96],
        "joints": [{"a": a, "b": b, "value": v, "reasoning": r} for a, b, v, r in JOINTS],
        "dialpad_usable": usable, "dialpad_refused": refused,
    }
    (HERE / "slice-b-data.json").write_text(json.dumps(data, indent=1) + "\n")
    with open(HERE / "bank96.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["word", "bank", "value", "tier", "reasoning"])
        for s in data["bank96"]:
            w.writerow([s["word"], s["bank"], s["value"], s["tier"], s["reasoning"]])
    digest = hashlib.sha256((HERE / "slice-b-data.json").read_bytes()).hexdigest()
    print(f"48-bit: round-trip exact, max err {err:.3e}, dyn range {dyn_db:.2f} dB")
    print(f"96 Bank: {len(BANK96)} seats exact; joints {[(a,b,v) for a,b,v,_ in JOINTS]}")
    print(f"dialpad: {len(usable)} read-only usable, {len(refused)} refused")
    print(f"slice-b-data.json sha256 {digest}")

if __name__ == "__main__":
    main()
# 93 — Live, Love, and let Love, Live.
