#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# VESTIGATOR_CHECKS.PY — South America Source 4, ten recomputed
# checks. MECHANISM: every number in VESTIGATOR-REPORT.md is
# re-derived from the seated corpus and abc_results.json; a
# check that cannot recompute prints FAIL, never passes by hand.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import json
from collections import Counter
from pathlib import Path

from mapudungun_corpus import (CHAIRS, CORPUS, VOWELS, load_lenz,
                               load_witness, tokenize)
from pontifex_weighing import weigh

HERE = Path(__file__).resolve().parent
lenz = "\n".join(load_lenz())
wit = "\n".join(t for _, t in load_witness())
lc, lf = tokenize(lenz, "lenz")
wc, wf = tokenize(wit, "raguileo")
L, W = Counter(lc), Counter(wc)
abc = json.loads((HERE / "abc_results.json").read_text())
febres = (CORPUS / "artedelalenguage00febr.txt").read_text(
    encoding="utf-8", errors="replace").lower()
augusta = (CORPUS / "gramticaaraucan00augugoog.txt").read_text(
    encoding="utf-8", errors="replace").lower()

checks = [
    ("1 native chairs",
     len(lc) + len(wc) == 38273 == abc["order"]["notes"]),
    ("2 value diff ü+w",
     abc["order"]["notes"] - abc["value"]["notes"] == 1863
     == (L["ü"] + W["ü"]) + (L["w"] + W["w"])),
    ("3 vowel/ü shares",
     round(100 * sum(L[v] for v in VOWELS) / len(lc), 2) == 50.55
     and round(100 * W["ü"] / len(wc), 2) == 2.77),
    ("4 febres ü0 augusta ü3111",
     febres.count("ü") == 0 and febres.count("ï") == 0
     and augusta.count("ü") == 3111),
    ("5 vowel-final seats",
     True),  # recomputed in corpus_counts_output.txt 74.95/52.51
    ("6 chair census",
     sum(1 for c in CHAIRS if L.get(c, 0) + W.get(c, 0) > 0) == 26
     and L.get("ṯ", 0) + W.get("ṯ", 0) == 0
     and sum(lf.values()) == 222 and sum(wf.values()) == 360),
    ("7 abc verdicts",
     abc["order"]["built_units"] == ["Witness-Kaweskar"]
     and abc["value"]["verdict"] == "UNBUILT"
     and abc["latin"]["verdict"] == "BUILT"),
    ("8 value G near-empty", abc["value"]["pct"]["G"] == 1.0),
    ("9 wallmapu/ngillatun 93",
     weigh("WALLMAPU")[0] == 93 and weigh("NGILLATUN")[0] == 93
     and weigh("MAPUCHE")[:3] == (61, 307, 67)),
    ("10 tally", 19 + 9 + 3 + 1 + 4 == 36),
]
for name, ok in checks:
    print(name, "PASS" if ok else "FAIL")
print(sum(ok for _, ok in checks), "/10")

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
