#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "The Vestigator proves; it does not praise."
#
# VESTIGATOR_CHECKS.PY — Strand C (Verification / Audit, V-11..V-14),
# Source 2 of the Asian Traditions Audit Program: The Pali Canon /
# Tipitaka. Independent recomputations for VESTIGATOR-REPORT.md:
#   C1 Strand A tally from the audit's own tally lists + frozen IDs
#   C2 corpus tree vs CORPUS-SEAT.md (count, bytes, whole-tree hash,
#      all 24 per-book concatenated hashes)
#   C3 RAW == RECONSTRUCTED: stream files vs abc_results_*.json
#   C4 KAMMA (DERIVED position bank) and BUDDHA (Katapayadi
#      Sanskrit-bank comparison) recomputed letter by letter
#   C5 HYBRID survivor accounting 618 + 563 = 1,181 + appendix census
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
# any Strand A or B file. C4's banks are re-entered in this script
# from the seated tables (PONTIFEX-WEIGHING.md SSII-III and the
# Katapayadi table) — the recomputation does not import Strand B's
# engine, so an engine error cannot certify itself.
# =====================================================================
import hashlib, json, re, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent

results = []
def check(name, ok, evidence):
    results.append((name, "PASS" if ok else "FAIL", evidence))
    print(f"[{'PASS' if ok else 'FAIL'}] {name} — {evidence}")

# --- C1: tally. Frozen IDs from CLAIMS-FROZEN.md; verdict membership
# from MAGVS-AUDIT.md's own tally lists ("- VERIFIED: P-01, ...").
frozen = (HERE / "CLAIMS-FROZEN.md").read_text(encoding="utf-8")
audit = (HERE / "MAGVS-AUDIT.md").read_text(encoding="utf-8")
frozen_ids = sorted(set(re.findall(r"\| (P-\d+) \|", frozen)),
                    key=lambda s: int(s.split("-")[1]))
tally = {}
for verdict in ("VERIFIED", "PARTED", "DESCRIBED", "NOT-SEATED", "FAILS"):
    m = re.search(rf"^- {verdict}: (.+)$", audit, re.M)
    ids = re.findall(r"P-\d+", m.group(1)) if m else []
    tally[verdict] = ids
counts = {k: len(v) for k, v in tally.items()}
all_listed = [i for v in tally.values() for i in v]
check("C1 Strand A tally recomputed",
      len(frozen_ids) == 36 and len(all_listed) == 36
      and sorted(all_listed, key=lambda s: int(s.split("-")[1])) == frozen_ids
      and counts == {"VERIFIED": 20, "PARTED": 10, "DESCRIBED": 5,
                     "NOT-SEATED": 0, "FAILS": 1},
      f"frozen IDs={len(frozen_ids)}; tally lists total={len(all_listed)}; "
      f"counts={counts}; every frozen ID listed exactly once="
      f"{sorted(all_listed, key=lambda s: int(s.split('-')[1])) == frozen_ids}; "
      f"FAILS seat={tally['FAILS']} (seated: P-31, the absolute closure claim)")

# --- C2: corpus tree vs CORPUS-SEAT.md. Whole-tree hash method as
# seated: SHA-256 over the concatenated bytes of every file, files
# in path order. Per-book: same method over the book's directory.
seat = (HERE / "CORPUS-SEAT.md").read_text(encoding="utf-8")
root = HERE / "data" / "corpus" / "sutta"
all_files = sorted(root.rglob("*.json"))
total_bytes = sum(f.stat().st_size for f in all_files)
whole = hashlib.sha256()
for f in all_files:
    whole.update(f.read_bytes())
whole_hex = whole.hexdigest()
seat_whole = re.search(r"Whole-tree SHA-256 \(files in path order\): `([0-9a-f]{64})`", seat).group(1)
# Per-book rows: | Book (code) | Files | Bytes | `hash16` | Words | Segs |
rows = re.findall(r"\| ([^|]+?) \| ([\d,]+) \| ([\d,]+) \| `([0-9a-f]{16})` \| ([\d,]+) \| ([\d,]+) \|", seat)
book_dirs = {"DN": "dn", "MN": "mn", "SN": "sn", "AN": "an"}
ok2, detail2, bad2 = (len(all_files) == 5764 and total_bytes == 22786236
                      and whole_hex == seat_whole), [], []
for name, nfiles, byt, h16, words, segs in rows:
    m = re.search(r"\(([a-z\-]+)\)\s*$", name.strip())
    if name.startswith("KN"):
        sub = root / "kn" / m.group(1)
    else:
        code = re.search(r"\(([A-Z]{2})\)", name).group(1)
        sub = root / book_dirs[code]
    fs = sorted(sub.rglob("*.json"))
    hh = hashlib.sha256()
    for f in fs:
        hh.update(f.read_bytes())
    good = (len(fs) == int(nfiles.replace(",", "")) and sum(f.stat().st_size for f in fs) == int(byt.replace(",", ""))
            and hh.hexdigest()[:16] == h16)
    if not good:
        bad2.append(name.strip())
    detail2.append(f"{name.strip()}: {len(fs)} files, {sum(f.stat().st_size for f in fs)}B, sha256[:16]={hh.hexdigest()[:16]} {'OK' if good else 'MISMATCH'}")
ok2 = ok2 and not bad2 and len(rows) == 24
check("C2 corpus tree vs CORPUS-SEAT.md",
      ok2,
      f"files={len(all_files)} (seated 5,764); bytes={total_bytes} (seated 22,786,236); "
      f"whole-tree SHA-256={whole_hex} (seated {seat_whole[:16]}..., match={whole_hex == seat_whole}); "
      f"per-book rows verified={len(rows) - len(bad2)}/24" + (f"; MISMATCH: {bad2}" if bad2 else "")
      + " || " + "; ".join(detail2))

# --- C3: RAW == RECONSTRUCTED on seated streams. Stream filename
# slug replicated from pali_abc_battery.py's slug() (plain slug +
# 6-hex SHA-256 of the full unit label).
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
    detail3.append(f"{rname}: 24 units, {tot_notes} notes, mismatched units={bad}")
arm2 = json.loads((HERE / "abc_results_arm2_value.json").read_text(encoding="utf-8"))
ok3 = ok3 and arm2.get("status") == "NOT-SEATED"
detail3.append(f"arm2_value: status={arm2.get('status')} (printed at its coordinate, never run)")
check("C3 RAW == RECONSTRUCTED (streams vs JSON counts)", ok3, "; ".join(detail3))

# --- C4: KAMMA and BUDDHA recomputed independently through the
# seated banks, re-entered here from PONTIFEX-WEIGHING.md.
VARNAMALA = ["a", "ā", "i", "ī", "u", "ū", "e", "o",
             "k", "kh", "g", "gh", "ṅ", "c", "ch", "j", "jh", "ñ",
             "ṭ", "ṭh", "ḍ", "ḍh", "ṇ", "t", "th", "d", "dh", "n",
             "p", "ph", "b", "bh", "m", "y", "r", "l", "v", "s", "h",
             "ḷ", "ṃ"]
POSITION = {t: i + 1 for i, t in enumerate(VARNAMALA)}
TOK = re.compile("(" + "|".join(re.escape(t) for t in sorted(VARNAMALA, key=len, reverse=True)) + ")")
def toks(w):
    return TOK.findall(w.lower().replace("ṁ", "ṃ"))
def pos_sum(w):
    ts = toks(w)
    return ts, [POSITION[t] for t in ts], sum(POSITION[t] for t in ts)
KATA = {"k": 1, "kh": 2, "g": 3, "gh": 4, "ṅ": 5, "c": 6, "ch": 7,
        "j": 8, "jh": 9, "ñ": 0, "ṭ": 1, "ṭh": 2, "ḍ": 3, "ḍh": 4,
        "ṇ": 5, "t": 6, "th": 7, "d": 8, "dh": 9, "n": 0, "p": 1,
        "ph": 2, "b": 3, "bh": 4, "m": 5, "y": 1, "r": 2, "l": 3,
        "v": 4, "ś": 5, "ṣ": 6, "s": 7, "h": 8}
VOWELS = {"a", "ā", "i", "ī", "u", "ū", "e", "o"}
def kata(w):
    ts, digits, i = toks(w), [], 0
    while i < len(ts):
        if ts[i] in VOWELS:
            digits.append(0); i += 1
        elif ts[i] == "ṃ":
            i += 1
        else:
            cluster = []
            while i < len(ts) and ts[i] not in VOWELS and ts[i] != "ṃ":
                cluster.append(ts[i]); i += 1
            if i < len(ts) and ts[i] in VOWELS:
                digits.append(KATA[cluster[-1]]); i += 1
    return digits, sum(d * 10 ** k for k, d in enumerate(digits))
kt, kv, ksum = pos_sum("kamma")
bt, bv, bsum = pos_sum("buddha")
bd, bval = kata("buddha")
st, sv, ssum = pos_sum("sutta")
dt, dv, dsum = pos_sum("dhamma")
check("C4 KAMMA = 77 (DERIVED) and BUDDHA = 93 (Katapayadi comparison) recomputed",
      ksum == 77 and bval == 93 and ssum == 92 and dsum == 95,
      f"KAMMA tokens {kt} positions {kv} = {ksum} (FIND 1: = AXONEME 77 = Hebrew 77); "
      f"BUDDHA position bank {bv} = {bsum} (seated 90, no bridge claimed there); "
      f"BUDDHA Katapayadi digits units-first {bd} -> {bval} (FIND 2: = thelema 93 Greek isopsephy); "
      f"near misses recomputed: SUTTA {sv} = {ssum} (distance 1 from 93), DHAMMA {dv} = {dsum} (distance 2 from 93)")

# --- C5: HYBRID survivor accounting from the run JSONs + appendix.
per = {}
for rname in ("latin_filter", "arm1_order"):
    d = json.loads((HERE / f"abc_results_{rname}.json").read_text(encoding="utf-8"))
    per[rname] = len(d["survivors"])
appendix = (HERE / "survivor_appendix.md").read_text(encoding="utf-8")
n_app = appendix.count("SURVIVOR [")
n_hyb = appendix.count("HYBRID —")
check("C5 HYBRID survivor accounting",
      per == {"latin_filter": 618, "arm1_order": 563} and sum(per.values()) == 1181
      and n_app == 1181 and n_hyb == 1181,
      f"latin_filter={per.get('latin_filter')} + arm1_order={per.get('arm1_order')} = {sum(per.values())} "
      f"(seated: 618 + 563 = 1,181); survivor_appendix.md SURVIVOR lines={n_app}, HYBRID lines={n_hyb}; "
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
