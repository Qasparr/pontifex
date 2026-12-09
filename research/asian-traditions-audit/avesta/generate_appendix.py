#!/usr/bin/env python3
# 93 — Appendix generator (house form, as Source 2's): every survivor
# with its HYBRID decomposition, generated entire from the run JSONs.
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
out = []
for rname in ("latin_filter", "arm1_order"):
    d = json.loads((HERE / f"abc_results_{rname}.json").read_text(encoding="utf-8"))
    out.append(f"\n## Appendix — {rname}\n")
    for sv in d["survivors"]:
        h = sv["hybrid"]
        out.append(f"SURVIVOR [{sv['unit']}] {sv['phrase']} len {sv['length']} x{sv['occurrences']} — {sv['first_source']}")
        out.append(f"HYBRID — verbatim share: {h['verbatim_share']} · chance share: expected colliding pairs at L={sv['length']}: {h['chance_share']['expected_colliding_pairs_at_L']} (baseline: letter-shuffle max {h['chance_share']['letter_shuffle_max']}, word-shuffle max {h['chance_share']['word_shuffle_max']}, controls seed 777, 10+10) · RESIDUE: {h['residue_occurrences']} occurrence(s) — the residue {'faces' if h['residue_faces'] else 'fails'} the composition test on its own.\n")
(HERE / "survivor_appendix.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print("appendix written")
# accounting stats
import statistics
for rname in ("latin_filter", "arm1_order"):
    d = json.loads((HERE / f"abc_results_{rname}.json").read_text(encoding="utf-8"))
    svs = d["survivors"]
    ashare = [s["phrase"].count("A")/len(s["phrase"]) for s in svs]
    print(rname, "survivors", len(svs), "median A-share", round(statistics.median(ashare),3) if ashare else None,
          "pure-A", sum(1 for a in ashare if a==1.0), ">=60%A", sum(1 for a in ashare if a>=0.6),
          "residue_faces", sum(1 for s in svs if s["hybrid"]["residue_faces"]),
          "maxlen", max((s["length"] for s in svs), default=0), "maxocc", max((s["occurrences"] for s in svs), default=0))
    top = sorted(svs, key=lambda s: -s["length"])[:3]
    for s in top: print("  longest:", s["unit"], s["length"], "x"+str(s["occurrences"]), s["first_source"][:110])
    top2 = sorted(svs, key=lambda s: -s["occurrences"])[:3]
    for s in top2: print("  maxocc:", s["unit"], s["length"], "x"+str(s["occurrences"]), s["hybrid"]["verbatim_share"], s["first_source"][:90])
