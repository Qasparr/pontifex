# 93. DAW drift/extensions + AVF design seat + NDK registry validator + watch case spec.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR,
# All Rights Reserved, Without Prejudice). $axoneme. Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism. EE-ARR-FR 1.2. SM-S166V excluded, Knox unspent.
"""MECHANISM: four chamber instruments for buildable coordinates —
(1) DAW android-mirror drift detector (hash census, timeline seat named);
(2) DAW timeline extensions model: piano-roll notes, clip warp map, insert
    chain — the spine cluster2 said they would hang from, now seated as model;
(3) AVF design-doc seat validator + fail-closed census replay (cluster3 law;
    SM-S166V refused by name before any path opens; unknown never READY);
(4) Resonantia NDK registry validator (BUILT requires artifact hash) and
    Cleopatra watch parametric case spec from seated dimensions.
DOCTRINE: chamber-built != handset-applicable; no device act anywhere here.
"""
from __future__ import annotations
import hashlib, pathlib
HOME = pathlib.Path.home()

def _hash(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def daw_drift():
    src = HOME / "workspace/resonance/resonance"
    dst = HOME / "workspace/resonance/android/app/src/main/python/resonance"
    missing, drifted, same = [], [], 0
    for p in sorted(src.rglob("*.py")):
        rel = p.relative_to(src); q = dst / rel
        if not q.exists(): missing.append(str(rel))
        elif _hash(p) != _hash(q): drifted.append(str(rel))
        else: same += 1
    return {"same": same, "missing_in_android": missing, "drifted": drifted,
            "timeline_mirrored": (dst / "studio/timeline.py").exists(),
            "lift": "copy missing/drifted into android tree + on-device smoke (test unit, his tap); detector is the proof seat"}

class PianoRoll:
    """Notes on a beat grid; overlap on one pitch refuses (no silent merge)."""
    def __init__(self): self.notes = []
    def add(self, pitch, start, dur, vel=100):
        assert 0 <= pitch <= 127 and dur > 0 and 1 <= vel <= 127
        for n in self.notes:
            if n[0] == pitch and start < n[1] + n[2] and n[1] < start + dur:
                raise ValueError(f"pitch {pitch} overlap at {start}: refuse, do not merge")
        self.notes.append((pitch, start, dur, vel)); return self
    def render_events(self): return sorted(self.notes, key=lambda n: (n[1], n[0]))

def warp_map(src_len, dst_len, anchors):
    """Piecewise-linear clip warp; anchors must be monotone or refuse."""
    pts = [(0.0, 0.0)] + sorted(anchors) + [(float(src_len), float(dst_len))]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        if not (x2 > x1 and y2 >= y1): raise ValueError("warp anchors non-monotone: refuse")
    def f(x):
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            if x1 <= x <= x2: return y1 + (y2 - y1) * (x - x1) / (x2 - x1)
        raise ValueError("warp input outside clip")
    return f

class InsertChain:
    def __init__(self, allowed=("eq", "comp", "delay", "reverb", "gain")):
        self.allowed, self.chain = set(allowed), []
    def insert(self, name, params=None):
        if name not in self.allowed: raise ValueError(f"insert {name!r} not seated; lift: seat it with params law")
        self.chain.append((name, params or {})); return self
    def order(self): return [n for n, _ in self.chain]

AVF_PROBES = ["arm64", "api>=34", "virt_feature", "vmm_present",
              "protected_vm", "nonprotected_vm", "manage_vm_perm", "apex_virt"]
def avf_census(probes: dict, model: str = "") -> str:
    if "SM-S166V" in model.upper():
        return "REFUSED: SM-S166V excluded by construction; Knox unspent; lift: none on this unit"
    unknown = [p for p in AVF_PROBES if probes.get(p) is None]
    if unknown: return f"AVF-NOT-SEATED: unknown probes {unknown} never sum to READY"
    if all(probes[p] for p in AVF_PROBES): return "AVF-PROTECTED-READY"
    if probes.get("nonprotected_vm") and probes.get("vmm_present"): return "AVF-NONPROTECTED-ONLY"
    return "AVF-NOT-SEATED"

def ndk_registry(modules: list[dict]) -> dict:
    """BUILT requires artifact hash; DESCRIBED otherwise. No hash, no claim."""
    out = {}
    for m in modules:
        h = m.get("artifact_sha256", "")
        out[m["name"]] = "BUILT" if len(h) == 64 and all(c in "0123456789abcdef" for c in h) else "DESCRIBED"
    return out

def watch_case_spec():
    """Parametric case from seated dims (tritonal-vocalism watch doc): board
    44.77x44.77x12.30mm, M2, 23.54mm hole spacing, 22mm lugs, USB-C cut-out."""
    d = {"board_mm": (44.77, 44.77, 12.30), "hole_spacing_mm": 23.54, "lug_mm": 22,
         "wall_mm": 1.6, "clearance_mm": 0.4}
    outer = tuple(round(x + 2 * (d["wall_mm"] + d["clearance_mm"]), 2) for x in d["board_mm"][:2])
    scad = (f"// Cleopatra case, parametric; outer {outer[0]}x{outer[1]}mm\n"
            f"difference(){{ cube([{outer[0]},{outer[1]},{d['board_mm'][2]+2*d['wall_mm']}]);"
            f" translate([{d['wall_mm']},{d['wall_mm']},{d['wall_mm']}])"
            f" cube([{d['board_mm'][0]+2*d['clearance_mm']},{d['board_mm'][1]+2*d['clearance_mm']},{d['board_mm'][2]+1}]); }}")
    return {**d, "outer_mm": outer, "openscad": scad,
            "lift": "print + fit on the sourced board; purchasable case remains NOT-SOURCED"}
# 93 — Live, Love, and let Love, Live.
