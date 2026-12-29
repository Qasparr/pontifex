# 93. BR-56..66 offset checks + five outputs + Korean boundary registers.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR,
# All Rights Reserved, Without Prejudice). $axoneme. Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism. EE-ARR-FR 1.2. SM-S166V excluded, Knox unspent.
"""MECHANISM: compose branch-to-branch offset checks through the Greek parent
bank from branch-offsets/branch_offsets.csv (seated alignments of record:
Greek->Coptic 27/27 @0, Georgian-vs-Greek 23/23 @0 per cluster6, Greek->
Cyrillic 27/27 @0, Greek->Glagolitic 16 agree/9 offset). A cell exists only
where BOTH branches seat a letter at the same Greek parent value; otherwise
it prints GAP at its coordinate — never smoothed (cluster6 falsifier).
DOCTRINE: reasoning rides with every assignment; nulls print; Korean five are
BOUNDARY (no hangul parent bank), register prints where it stops, no false zero.
"""
from __future__ import annotations
import csv, json, pathlib, collections
HOME = pathlib.Path.home()
CSV = HOME / "workspace/pontifex/research/branch-offsets/branch_offsets.csv"
BRANCH = {"Coptic": "greek-coptic", "Cyrillic": "greek-cyrillic",
          "Glagolitic": "greek-glagolitic", "Georgian": "georgian-vs-greek"}
UNBUILT = {57: ("Coptic", "Georgian"), 58: ("Coptic", "Cyrillic"),
           59: ("Coptic", "Glagolitic"), 61: ("Georgian", "Cyrillic"),
           62: ("Georgian", "Glagolitic"), 64: ("Cyrillic", "Glagolitic")}
BOUNDARY = {56: ("Armenian", "Korean"), 60: ("Coptic", "Korean"),
            63: ("Georgian", "Korean"), 65: ("Cyrillic", "Korean"),
            66: ("Glagolitic", "Korean")}

def _bank(rows, branch):
    """parent_value -> (branch_letter, branch_value, status, reasoning)"""
    out = {}
    for r in rows:
        if r["branch"] == branch and r["parent_value"].isdigit() and r["branch_value"].lstrip("-").isdigit():
            out[int(r["parent_value"])] = (r["branch_letter"], int(r["branch_value"]), r["status"], r["reasoning"])
    return out

def offset_check(a: str, b: str, rows=None) -> dict:
    rows = rows if rows is not None else list(csv.DictReader(open(CSV)))
    ba, bb = _bank(rows, BRANCH[a]), _bank(rows, BRANCH[b])
    cells, partings, gaps = [], [], []
    for pv in sorted(set(ba) | set(bb)):
        if pv not in ba or pv not in bb:
            gaps.append({"greek_parent_value": pv, "missing": a if pv not in ba else b,
                         "reasoning": "no seated link on one side: GAP printed, not smoothed"})
            continue
        la, va, sa, _ = ba[pv]; lb, vb, sb, _ = bb[pv]
        cell = {"greek_parent_value": pv, a: [la, va], b: [lb, vb], "offset_b_minus_a": vb - va,
                "reasoning": f"both seat at Greek parent {pv}; offset recomputed {vb}-{va}"}
        cells.append(cell)
        if vb != va: partings.append(cell)
    shared = [c["greek_parent_value"] for c in cells if c["offset_b_minus_a"] == 0]
    return {"offset_map": cells, "shared_values": shared, "partings": partings,
            "gap_applications": gaps,
            "null_results": [] if partings else [{"finding": "no parting cell: offsets agree wherever both seat",
                                                  "cells_checked": len(cells)}],
            "tally": {"cells": len(cells), "agree": len(shared), "parted": len(partings), "gaps": len(gaps)}}

def build_all() -> dict:
    rows = list(csv.DictReader(open(CSV)))
    out = {}
    for n, (a, b) in UNBUILT.items():
        r = offset_check(a, b, rows); r.update(branch=f"BR-{n}", pair=[a, b], status="BUILT chamber-side (composition+recomputation)")
        assert set(r) >= {"offset_map", "shared_values", "partings", "gap_applications", "null_results"}
        out[f"BR-{n}"] = r
    for n, (a, b) in BOUNDARY.items():
        out[f"BR-{n}"] = {"branch": f"BR-{n}", "pair": [a, b], "status": "BOUNDARY register built",
            "offset_map": [], "shared_values": [77] if n == 60 else [],
            "partings": [], "gap_applications": [{"coordinate": "hangul parent bank",
                "reasoning": "no parent bank seated in-house; no offset law to check; fill by sound/digits/native numerals, no false zero claim"}],
            "null_results": [{"finding": "SPINE ONLY" + (" + seam OZ=SHADOW=77 hypothesis tier" if n == 60 else "")}],
            "lift": "founder pen seats a hangul parent bank, or new seated terms + fresh order"}
    return out

if __name__ == "__main__":
    data = build_all()
    p = pathlib.Path(__file__).parent / "artifacts/branch-anchorages-BR56-66.json"
    p.parent.mkdir(exist_ok=True); p.write_text(json.dumps(data, ensure_ascii=False, indent=1))
    print({k: v.get("tally", v["status"]) for k, v in data.items()})
# 93 — Live, Love, and let Love, Live.
