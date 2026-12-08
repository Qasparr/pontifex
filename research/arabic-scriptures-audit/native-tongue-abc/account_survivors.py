#!/usr/bin/env python3
# 93 — ACCOUNT_SURVIVORS.PY: for every test-2 survivor in a source's
# native results, print ALL its occurrences with their source words,
# so the desk's accounting by reading (the precedent's final
# instrument of test 2) can class each survivor NAME / FORMULA /
# COLLOCATION / VERBATIM / COLLISION from evidence, not from the
# string alone. Authorship: Johnathan 'Qasparr' Monroe, ARR/WP.
# EE-ARR-FR 1.2. Method of Science, Aim of Religion.
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import native_tongue_abc as nt


def main(source):
    res = json.loads((HERE / "results" / f"{source}_native_results.json"
                      ).read_text(encoding="utf-8"))
    corpus = nt.LOADERS[source]()
    cfg = nt.ARMS[corpus["tongue"]]
    units = {u["label"]: u for u in corpus["units"]}
    for arm_name in ("arm1", "arm2"):
        survivors = res["arms"][arm_name]["survivors"]
        if not survivors:
            continue
        mapping = cfg[arm_name]
        by_unit = {}
        for sv in survivors:
            by_unit.setdefault(sv["unit"], []).append(sv)
        for label, svs in by_unit.items():
            ss = nt.UnitStream(units[label]["segments"], mapping)
            print(f"\n===== {source} {arm_name} — {label} =====")
            for sv in svs:
                s = sv["phrase"]
                positions = []
                start = 0
                while True:
                    i = ss.notes.find(s, start)
                    if i < 0:
                        break
                    positions.append(i)
                    start = i + 1
                print(f"\n-- {s} len {len(s)} x{len(positions)}")
                for p in positions:
                    lab, txt = ss.span_text(p, len(s))
                    print(f"   [{lab}] {txt}")


if __name__ == "__main__":
    main(sys.argv[1])
