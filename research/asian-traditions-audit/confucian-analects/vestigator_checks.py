#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "The Vestigator proves; it does not praise."
#
# VESTIGATOR_CHECKS.PY — Strand C (Verification / Audit, V-11..V-14),
# Source 4 of the Asian Traditions Audit Program: The Confucian
# Analects. Independent recomputations for VESTIGATOR-REPORT.md:
#   C1 Strand A tally from the audit's own tally lists + frozen IDs
#   C2 corpus verification: Analects recounted from the seated
#      extraction JSON (per-section Han recount, per-pian spot
#      checks); manifest / index / extraction hashes verified;
#      the Unihan copy printed byte-identical against Source 3
#   C3 RAW == RECONSTRUCTED: 40 stream files vs abc_results_*.json
#   C4 stroke-bank seats LUNYU and REN recomputed independently
#      from the seated Unihan copy
#   C5 no-survivor accounting from the run JSONs (survivors 0/0;
#      repeat-field decomposition totals as printed in
#      ABC-ANALYSIS.md SIII) + the Ziyue formula-family count
#   C6 date-face census over this source's documents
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
# any Strand A or B file. C2's Han count and C4's Unihan parse are
# re-entered in this script from the published laws
# (CORPUS-SEAT.md SII; PONTIFEX-WEIGHING.md Table (a)) — the
# recomputation does not import Strand B's engines, so an engine
# error cannot certify itself.
# =====================================================================
import hashlib, json, re, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC3 = HERE.parent / "daodejing-and-zhuangzi"
results = []
def check(name, ok, evidence):
    results.append((name, "PASS" if ok else "FAIL", evidence))
    print(f"[{'PASS' if ok else 'FAIL'}] {name} — {evidence}")

def sha(b): return hashlib.sha256(b).hexdigest()
def han_count(text):
    return sum(1 for ch in text
               if "一" <= ch <= "鿿" or "㐀" <= ch <= "䶿"
               or "豈" <= ch <= "﫿")

# --- C1: tally. Frozen IDs from CLAIMS-FROZEN.md; verdict membership
# from MAGVS-AUDIT.md's own tally lists ("- VERIFIED: C-02, ...").
frozen = (HERE / "CLAIMS-FROZEN.md").read_text(encoding="utf-8")
audit = (HERE / "MAGVS-AUDIT.md").read_text(encoding="utf-8")
frozen_ids = sorted(set(re.findall(r"\| (C-\d+) \|", frozen)),
                    key=lambda s: int(s.split("-")[1]))
tally = {}
for verdict in ("VERIFIED", "PARTED", "DESCRIBED", "NOT-SEATED", "FAILS"):
    m = re.search(rf"^- {verdict}: (.+)$", audit, re.M)
    ids = re.findall(r"C-\d+", m.group(1)) if m else []
    tally[verdict] = ids
counts = {k: len(v) for k, v in tally.items()}
all_listed = [i for v in tally.values() for i in v]
check("C1 Strand A tally recomputed",
      len(frozen_ids) == 37 and len(all_listed) == 37
      and sorted(all_listed, key=lambda s: int(s.split("-")[1])) == frozen_ids
      and counts == {"VERIFIED": 27, "PARTED": 8, "DESCRIBED": 0,
                     "NOT-SEATED": 0, "FAILS": 2},
      f"frozen IDs={len(frozen_ids)}; tally lists total={len(all_listed)}; "
      f"counts={counts}; every frozen ID listed exactly once="
      f"{sorted(all_listed, key=lambda s: int(s.split('-')[1])) == frozen_ids}; "
      f"FAILS seats={tally['FAILS']} (seated: C-22 the Shijing deletion; "
      f"C-23 the Five-Classics editorship)")

# --- C2: corpus verification. The Analects recounted from the
# seated extraction JSON itself: every section's Han count
# re-derived from its text under the published counting law
# (Han characters only — CJK Unified Ideographs + Extension A +
# compatibility ideographs), per-pian totals spot-checked entire
# (all 20 pian), and the seated hashes verified.
pian = json.loads((HERE / "data/corpus/analects_pian.json").read_text(encoding="utf-8"))
man = json.loads((HERE / "data/corpus/manifest.json").read_text(encoding="utf-8"))
bad_pian, tot_han, tot_sec = [], 0, 0
for p in pian:
    rh = sum(han_count(s["text"]) for s in p["sections"])
    rs = len(p["sections"])
    if rh != p["han"] or rs != p["section_count"] \
            or any(han_count(s["text"]) != s["han"] for s in p["sections"]) \
            or man["analects"]["han_by_pian"][p["pian"]] != p["han"] \
            or man["analects"]["sections_by_pian"][p["pian"]] != p["section_count"]:
        bad_pian.append(p["pian"])
    tot_han += rh; tot_sec += rs
idx_bytes = (HERE / "data/corpus/analects_index_wikitext.txt").read_bytes()
uni_here = sha((HERE / "data/unihan/Unihan_IRGSources.txt").read_bytes())
uni_src3 = sha((SRC3 / "data/unihan/Unihan_IRGSources.txt").read_bytes())
hashes = {
    "analects_pian.json": (sha((HERE / "data/corpus/analects_pian.json").read_bytes()),
                           "a375303005f0ae21bc04fe6b45ed9dc2e530ff534cda3649800fe3b2141c062e"),
    "index wikitext": (sha(idx_bytes),
                       "860af499ac02a4ea90910aab046449cff36d702d983d0b5f5fc03c3af0642cb0"),
    "Unihan copy identical to Source 3": (uni_here == uni_src3 and uni_here ==
        "e2c484cd22b54f7e0ce896ebb02f33e092b92325accf0fd55e0e14e3863869eb", True),
}
hash_ok = all(a == b for a, b in hashes.values())
check("C2 corpus verification (Analects recount; per-pian; hashes)",
      tot_han == 15948 and tot_sec == 501 and len(pian) == 20
      and not bad_pian and hash_ok
      and man["analects"]["han_total"] == 15948
      and man["analects"]["sections_total"] == 501,
      f"Analects recounted from the seated extraction JSON under the "
      f"published counting law: pian={len(pian)} (all present), "
      f"sections={tot_sec} (seated 501), Han total={tot_han} "
      f"(seated 15,948); per-pian spot checks 20/20 exact "
      f"(mismatches={bad_pian}); every section's printed han field "
      f"re-derived exact; census coordinates reproduce: tradition's "
      f"492 vs corpus 501 = {tot_sec - 492} over; index's 12,000 vs "
      f"counted 15,948 = {tot_han - 12000} over; hashes: "
      + "; ".join(f"{k} match={a == b}" for k, (a, b) in hashes.items()))

# --- C3: RAW == RECONSTRUCTED on the 40 seated streams.
def slug(label):
    base = re.sub(r"[^A-Za-z0-9]+", "-", label).strip("-")[:40]
    return base + "-" + hashlib.sha256(label.encode("utf-8")).hexdigest()[:6]
ok3, detail3 = True, []
for rname in ("latin_filter", "arm1_order"):
    d = json.loads((HERE / f"abc_results_{rname}.json").read_text(encoding="utf-8"))
    bad = 0; tot_notes = 0
    for u in d["units"]:
        sp = HERE / "data" / "streams" / f"{slug(u['unit'])}__{rname}.txt"
        stream = sp.read_text(encoding="utf-8")
        cnt = Counter(stream)
        exp = dict(u["distribution"]["counts"])
        keys = set(cnt) | set(exp)
        if len(stream) != u["notes"] or any(cnt.get(k, 0) != exp.get(k, 0) for k in keys):
            bad += 1
        tot_notes += u["notes"]
    ok3 = ok3 and bad == 0
    detail3.append(f"{rname}: 20 units, {tot_notes} notes, mismatched units={bad}")
arm2 = json.loads((HERE / "abc_results_arm2_value.json").read_text(encoding="utf-8"))
ok3 = ok3 and arm2.get("status") == "NOT-SEATED"
detail3.append(f"arm2_value: status={arm2.get('status')} (printed at its coordinate, never run)")
check("C3 RAW == RECONSTRUCTED (40 streams vs JSON counts)", ok3, "; ".join(detail3))

# --- C4: stroke-bank seats recomputed independently from the
# seated Unihan copy (Unihan_IRGSources.txt parsed here afresh).
ts = {}
for line in (HERE / "data/unihan/Unihan_IRGSources.txt").open(encoding="utf-8"):
    parts = line.rstrip("\n").split("\t")
    if len(parts) != 3: continue
    cp, field, val = parts
    if field == "kTotalStrokes":
        ts[chr(int(cp[2:], 16))] = int(val.split()[0])
def stroke_sum(word):
    return [ts[ch] for ch in word], sum(ts[ch] for ch in word)
a1, s1 = stroke_sum("論語")
a2, s2 = stroke_sum("仁")
a3, s3 = stroke_sum("義")
a4, s4 = stroke_sum("道")
check("C4 stroke-bank seats recomputed (LUNYU, REN)",
      s1 == 29 and s2 == 4 and s3 == 13 and s4 == 13,
      f"LUNYU addends {a1} = {s1} (seated 29, DERIVED); "
      f"REN addends {a2} = {s2} (seated 4, DERIVED); "
      f"cross-checks YI addends {a3} = {s3} and DAO addends {a4} = {s4} "
      f"(seated 13 and 13 — the internal agreement YI = DAO = 13 reproduces)")

# --- C5: no-survivor accounting from the run JSONs + appendix.
agg = {}
for rname in ("latin_filter", "arm1_order"):
    d = json.loads((HERE / f"abc_results_{rname}.json").read_text(encoding="utf-8"))
    agg[rname] = {
        "survivors": len(d["survivors"]),
        "repeats": sum(u["phrases"]["distinct_maximal_repeats"] for u in d["units"]),
        "sieve_i": sum(u["phrases"]["sieve_i_identical_core"] for u in d["units"]),
        "sieve_ii": sum(u["phrases"]["sieve_ii_formula_coverage"] for u in d["units"]),
        "testable": sum(u["phrases"]["testable_after_i_ii"] for u in d["units"]),
    }
appendix = (HERE / "survivor_appendix.md").read_text(encoding="utf-8")
ziyue = sum(1 for p in pian for s in p["sections"] if "子曰" in s["text"])
check("C5 no-survivor HYBRID accounting",
      agg["latin_filter"] == {"survivors": 0, "repeats": 102, "sieve_i": 10,
                              "sieve_ii": 11, "testable": 11}
      and agg["arm1_order"] == {"survivors": 0, "repeats": 53, "sieve_i": 25,
                                "sieve_ii": 13, "testable": 1}
      and appendix.count("No survivors in this reading.") == 2
      and ziyue == 385,
      f"latin_filter survivors={agg['latin_filter']['survivors']}, "
      f"arm1_order survivors={agg['arm1_order']['survivors']} (seated 0/0); "
      f"repeat field: Latin {agg['latin_filter']['repeats']} repeats -> "
      f"sieve (i) {agg['latin_filter']['sieve_i']} + sieve (ii) "
      f"{agg['latin_filter']['sieve_ii']}, testable "
      f"{agg['latin_filter']['testable']}, survivors 0; ARM 1 "
      f"{agg['arm1_order']['repeats']} repeats -> sieve (i) "
      f"{agg['arm1_order']['sieve_i']} + sieve (ii) "
      f"{agg['arm1_order']['sieve_ii']}, testable "
      f"{agg['arm1_order']['testable']}, survivors 0; appendix prints "
      f"'No survivors in this reading.' x2; formula family: sections "
      f"containing the Master-said frame = {ziyue}/501 (seated 385); "
      f"ARM 2 survivors: none — the arm is NOT-SEATED and was never run")

# --- C6: date-face census.
face = "Dies Martis, Sol in Sagittario, Anno V:xii e.n."
docs = ["CLAIMS-FROZEN.md", "MAGVS-AUDIT.md", "CORPUS-SEAT.md",
        "PONTIFEX-WEIGHING.md", "ABC-ANALYSIS.md"]
missing = [d for d in docs if face not in (HERE / d).read_text(encoding="utf-8")]
check("C6 date face on Strand A/B documents", not missing,
      f"face '{face}' present in {len(docs)-len(missing)}/{len(docs)} documents"
      + (f"; absent: {missing}" if missing else ""))

npass = sum(1 for _, r, _ in results if r == "PASS")
print(f"\nVESTIGATOR CHECKS: {npass}/{len(results)} PASS")
sys.exit(0 if npass == len(results) else 1)
