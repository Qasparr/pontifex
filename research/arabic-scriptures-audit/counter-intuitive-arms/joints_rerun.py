#!/usr/bin/env python3
# =====================================================================
# 93
#
# JOINTS_RERUN.PY — re-runs ONLY the JOINTS paths (stations VII
# and VIII) of the Counter-Intuitive Arms under the three-family
# court (the WORD COURT correction printed in the battery's
# head), and splices the corrected arms into each corpus's
# results JSON. The superseded two-family arms are preserved in
# the same record under "superseded_joints_arms" — marked,
# never vanished. The seat paths are not touched: their sieve is
# the precedent's own and was never under the flawed court.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-08 e.v., Moon 10 / Day 12 of 28, Anno V:xii e.n.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================

import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
sys.path.insert(0, str(BASE / "native-tongue-abc"))
sys.path.insert(0, str(BASE.parent / "whole-book-abc-audit"))
sys.path.insert(0, str(BASE / "quran"))
_spec = importlib.util.spec_from_file_location(
    "cia", HERE / "counter_intuitive_arms.py")
cia = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cia)
nt = cia.nt
sys.setrecursionlimit(300000)

D_JNT = ("JOINTS (three-family court): seat-to-seat bigram "
         "phrases sieved against the symbol-shuffle, joint-"
         "shuffle and WORD-shuffle courts, seed 777; testable at "
         "length >= 10 joints, or 8-9 at >= 5 occurrences")
D_JNTR = ("JOINTS-RETRO (three-family court): the JOINTS census "
          "over the RETRO stream")


def rerun(source):
    path = HERE / "results" / f"{source}_cia_results.json"
    results = json.loads(path.read_text(encoding="utf-8"))
    corpus = nt.LOADERS[source]()
    tongue = corpus["tongue"]
    units = corpus["units"]
    order = cia.ORDERS[tongue]
    values = cia.VALUES[tongue]
    mO7 = cia.order_map_k(order, cia.SEATS7)
    mV7 = cia.value_map_k(values, cia.SEATS7)
    latin = tongue == "latin"
    bases = ([("L", mO7)] if latin else [("O", mO7), ("V", mV7)])
    superseded = {}
    for tag, m in bases:
        base = [nt.UnitStream(u["segments"], m) for u in units]
        retro = [cia.retro_stream(ss) for ss in base]
        for pid, streams, definition in (
                (f"ST7-JNT-{tag}", base, D_JNT),
                (f"ST8-JNTR-{tag}", retro, D_JNTR)):
            if pid in results["paths"]:
                superseded[pid] = results["paths"][pid]
            arm = cia.run_joint_path(pid, "VII" if pid.startswith(
                "ST7") else "VIII", definition, streams, units)
            results["paths"][pid] = arm
            print(f"{source} {pid}: {arm['verdict']} "
                  f"(survivors {len(arm['survivors'])}, prose-carried "
                  f"{len(arm['prose_carried'])})", flush=True)
    results["superseded_joints_arms"] = superseded
    results["joints_court"] = (
        "three-family (symbol / joint / WORD shuffle), testable "
        ">= 10 joints or 8-9 at >= 5 — re-run under the WORD COURT "
        "correction; the two-family arms stand superseded in this "
        "same record, marked")
    path.write_text(json.dumps(results, ensure_ascii=False, indent=1),
                    encoding="utf-8")
    print(f"{source}: spliced corrected JOINTS arms", flush=True)


if __name__ == "__main__":
    import threading
    threading.stack_size(1024 * 1024 * 1024)
    for src in sys.argv[1:]:
        t = threading.Thread(target=rerun, args=(src,))
        t.start()
        t.join()
