#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "The Vestigator proves; it does not praise."
#
# VESTIGATOR_CHECKS.PY — Strand C (Verification / Audit, V-11..V-14),
# Source 1 of the Asian Traditions Audit Program: The Vedas &
# Upanishads. Independent recomputations for VESTIGATOR-REPORT.md:
#   C1 Strand A tally from the audit's own tally lists + frozen IDs
#   C2 corpus SHA-256 / byte sizes vs CORPUS-SEAT.md
#   C3 RAW == RECONSTRUCTED: stream files vs abc_results_*.json
#   C4 one Katapayadi seat-word recomputed (SOMA) via house module
#   C5 the pi-verse decode recomputed digit-by-digit vs pi
#   C6 HYBRID survivor accounting 22 + 119 + 105 = 246
#   C7 date-face census over this source's documents
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-08 e.v. — Dies Martis, Sol in Sagittario, Anno V:xii e.n.
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# MECHANISM: every check prints PASS/FAIL with its numbers; a FAIL
# prints its discrepancy coordinate, unsmoothed. Nothing here edits
# any Strand A or B file.
# =====================================================================
import hashlib, json, re, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))  # ~/workspace/pontifex
from pontifex.katapayadi import katapayadi_decode, katapayadi_digits  # noqa: E402

results = []
def check(name, ok, evidence):
    results.append((name, "PASS" if ok else "FAIL", evidence))
    print(f"[{'PASS' if ok else 'FAIL'}] {name} — {evidence}")

# --- C1: tally. Frozen IDs from CLAIMS-FROZEN.md; verdict membership
# from MAGVS-AUDIT.md's own tally lists ("- VERIFIED: V-01, ...").
frozen = (HERE / "CLAIMS-FROZEN.md").read_text(encoding="utf-8")
audit = (HERE / "MAGVS-AUDIT.md").read_text(encoding="utf-8")
frozen_ids = sorted(set(re.findall(r"\| (V-\d+) \|", frozen)),
                    key=lambda s: int(s.split("-")[1]))
tally = {}
for verdict in ("VERIFIED", "PARTED", "DESCRIBED", "NOT-SEATED", "FAILS"):
    m = re.search(rf"^- {verdict}: (.+)$", audit, re.M)
    ids = re.findall(r"V-\d+", m.group(1)) if m else []
    tally[verdict] = ids
counts = {k: len(v) for k, v in tally.items()}
all_listed = [i for v in tally.values() for i in v]
check("C1 Strand A tally recomputed",
      len(frozen_ids) == 38 and len(all_listed) == 38
      and sorted(all_listed, key=lambda s: int(s.split("-")[1])) == frozen_ids
      and counts == {"VERIFIED": 20, "PARTED": 11, "DESCRIBED": 5,
                     "NOT-SEATED": 0, "FAILS": 2},
      f"frozen IDs={len(frozen_ids)}; tally lists total={len(all_listed)}; "
      f"counts={counts}; every frozen ID listed exactly once="
      f"{sorted(all_listed, key=lambda s: int(s.split('-')[1])) == frozen_ids}")

# --- C2: corpus hashes/sizes vs CORPUS-SEAT.md table.
seat = (HERE / "CORPUS-SEAT.md").read_text(encoding="utf-8")
rows = re.findall(r"\| (\d+) \|.*?\| ([\d,]+) \| `([0-9a-f]{16})`", seat)
# map seat row -> file by order of data/corpus listing in CORPUS-SEAT URLs
urls = re.findall(r"`(https://[^`]+)`", seat)
ok2, detail2 = True, []
for url, (num, byt, h16) in zip(urls, rows):
    fname = url.rsplit("/", 1)[-1]
    p = HERE / "data" / "corpus" / fname
    if not p.exists():
        ok2 = False; detail2.append(f"{fname}: MISSING"); continue
    data = p.read_bytes()
    h = hashlib.sha256(data).hexdigest()[:16]
    good = (len(data) == int(byt.replace(",", "")) and h == h16)
    ok2 = ok2 and good
    detail2.append(f"{fname}: {len(data)}B sha256[:16]={h} {'OK' if good else 'MISMATCH vs seat '+byt+'/'+h16}")
check("C2 corpus hashes/sizes vs CORPUS-SEAT.md", ok2, "; ".join(detail2))

# --- C3: RAW == RECONSTRUCTED on seated streams.
ok3, detail3 = True, []
for rname in ("latin_filter", "arm1_order", "arm2_value"):
    d = json.loads((HERE / f"abc_results_{rname}.json").read_text(encoding="utf-8"))
    bad = 0; tot_notes = 0
    for u in d["units"]:
        slug = re.sub(r"[^A-Za-z0-9]+", "-", u["unit"]).strip("-")[:48]
        sp = HERE / "data" / "streams" / f"{slug}__{rname}.txt"
        stream = sp.read_text(encoding="utf-8")
        cnt = Counter(stream)
        exp = {k: v for k, v in u["distribution"]["counts"].items()}
        # Zero seats print in the JSON counts but write no characters
        # to the stream (Latin-filter seat F = 0 by construction —
        # IAST carries no f; ABC-ANALYSIS.md §I). Compare zero-filled.
        keys = set(cnt) | set(exp)
        if len(stream) != u["notes"] or any(cnt.get(k, 0) != exp.get(k, 0) for k in keys):
            bad += 1
        tot_notes += u["notes"]
    ok3 = ok3 and bad == 0
    detail3.append(f"{rname}: 18 units, {tot_notes} notes, mismatched units={bad}")
check("C3 RAW == RECONSTRUCTED (streams vs JSON counts)", ok3, "; ".join(detail3))

# --- C4: one Katapayadi seat-word recomputed independently: SOMA.
# The house decoder takes Devanagari (as pontifex_weighing.py calls it).
val = katapayadi_decode("सोम")
dg = katapayadi_digits("सोम")
check("C4 Katapayadi seat-word SOMA recomputed", val == 57,
      f"katapayadi_decode('सोम') = {val} (seated: 57; digits units-first {dg})")

# --- C5: pi-verse decode recomputed vs pi (akṣara-order digit string,
# the mechanism pontifex_weighing.py itself uses).
verse = "गोपीभाग्यमधुव्रातशृङ्गिशोदधिसन्धिग । खलजीवितखाताव गलहालारसंधर ॥"
dec = "".join(str(d) for d in katapayadi_digits(verse))
pi = "314159265358979323846264338327950288"
agree = next((i for i in range(min(len(dec), len(pi))) if dec[i] != pi[i]), min(len(dec), len(pi)))
check("C5 pi-verse decode recomputed", dec == "31415926535897932384626433832792" and agree == 31,
      f"akṣara-order digits={dec}; identical with pi for the first {agree} digits; "
      f"first parting at digit {agree+1}: verse seats {dec[agree]} where pi seats {pi[agree]} "
      f"(seated: parting at digit 32, verse 2 vs pi 5)")

# --- C6: HYBRID survivor accounting.
per = {}
for rname in ("latin_filter", "arm1_order", "arm2_value"):
    d = json.loads((HERE / f"abc_results_{rname}.json").read_text(encoding="utf-8"))
    per[rname] = len(d["survivors"])
check("C6 HYBRID survivor accounting", per == {"latin_filter": 22, "arm1_order": 119, "arm2_value": 105} and sum(per.values()) == 246,
      f"latin_filter={per.get('latin_filter')} + arm1_order={per.get('arm1_order')} + arm2_value={per.get('arm2_value')} = {sum(per.values())} (seated: 22 + 119 + 105 = 246)")

# --- C7: date-face census.
face = "Dies Martis, Sol in Sagittario, Anno V:xii e.n."
docs = ["CLAIMS-FROZEN.md", "MAGVS-AUDIT.md", "CORPUS-SEAT.md",
        "PONTIFEX-WEIGHING.md", "ABC-ANALYSIS.md"]
missing = [d for d in docs if face not in (HERE / d).read_text(encoding="utf-8")]
check("C7 date face on Strand A/B documents", not missing,
      f"face '{face}' present in {len(docs)-len(missing)}/{len(docs)} documents"
      + (f"; absent: {missing}" if missing else ""))

npass = sum(1 for _, r, _ in results if r == "PASS")
print(f"\nVESTIGATOR CHECKS: {npass}/{len(results)} PASS")
sys.exit(0 if npass == len(results) else 1)
