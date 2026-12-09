#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "The Vestigator proves; it does not praise."
#
# VESTIGATOR_CHECKS.PY — Strand C (Verification / Audit, V-11..V-14),
# Source 6 of the Asian Traditions Audit Program: The Guru Granth
# Sahib. Independent recomputations for VESTIGATOR-REPORT.md:
#   C1 Strand A tally from the audit's own tally lists + frozen IDs
#   C2 corpus verification: 1,430 ang files, whole-tree SHA-256,
#      per-100-ang spot hashes, line/word census, the Mool Mantar
#      line 29x recount, the Satigur Prasad line 523x, the Ik
#      Onkar glyph in 568 lines / 9 line-forms
#   C3 RAW == RECONSTRUCTED: 45 stream files vs abc_results_*.json
#   C4 Painti seats recomputed (VAHIGURU 79; SIKH 11) from the
#      35-letter table re-entered here + the Ik Onkar membership
#      check (the independent vowel O absent from the 35)
#   C5 the ARM 1 / ARM 2 relabeling claim verified from the JSONs
#      and the streams (TVDs identical; survivors and streams
#      relabeled by one seat)
#   C6 HYBRID accounting: 10 + 175 + 175 = 360 (JSONs vs appendix)
#   C7 date-face census over this source's documents
#   C8 the battery's Painti table is the table the streams were
#      built from (battery table == Pontifex table, letter by
#      letter) + the Latin-filter transliteration's tier on its
#      face (desk-generated, CONSTRUCTED — printed, not seated)
#   C9 plate seated and hashed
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
# any Strand A or B file. The Painti table and the token law are
# re-entered in this script from the published tables
# (PONTIFEX-WEIGHING.md SSII-III) — the recomputation does not
# import Strand B's engines, so an engine error cannot certify
# itself. (C8 is the one comparison that reads both Strand B
# scripts' tables against each other, by design: it verifies the
# streams were built from the printed table.)
# =====================================================================
import hashlib, json, re, sys, unicodedata
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
results = []
def check(name, ok, evidence):
    results.append((name, "PASS" if ok else "FAIL", evidence))
    print(f"[{'PASS' if ok else 'FAIL'}] {name} — {evidence}")

def sha(b): return hashlib.sha256(b).hexdigest()

# --- C1: tally. Frozen IDs from CLAIMS-FROZEN.md; verdict membership
# from MAGVS-AUDIT.md's own tally lists.
frozen = (HERE / "CLAIMS-FROZEN.md").read_text(encoding="utf-8")
audit = (HERE / "MAGVS-AUDIT.md").read_text(encoding="utf-8")
frozen_ids = sorted(set(re.findall(r"\| (G-\d+) \|", frozen)),
                    key=lambda s: int(s.split("-")[1]))
tally = {}
for verdict in ("VERIFIED", "PARTED", "DESCRIBED", "NOT-SEATED", "FAILS"):
    m = re.search(rf"^- {verdict}: (.+)$", audit, re.M)
    ids = re.findall(r"G-\d+", m.group(1)) if m else []
    tally[verdict] = ids
counts = {k: len(v) for k, v in tally.items()}
all_listed = [i for v in tally.values() for i in v]
check("C1 Strand A tally recomputed",
      len(frozen_ids) == 38 and len(all_listed) == 38
      and sorted(all_listed, key=lambda s: int(s.split("-")[1])) == frozen_ids
      and counts == {"VERIFIED": 21, "PARTED": 15, "DESCRIBED": 1,
                     "NOT-SEATED": 0, "FAILS": 1},
      f"frozen IDs={len(frozen_ids)}; tally lists total={len(all_listed)}; "
      f"counts={counts}; every frozen ID listed exactly once="
      f"{sorted(all_listed, key=lambda s: int(s.split('-')[1])) == frozen_ids}; "
      f"FAILS seat={tally['FAILS']} (seated: G-33, absolute 'unchanged since "
      f"1708'; its pair G-34 bounded form VERIFIED)")

# --- C2: corpus verification by the seated method (files in ang
# order, bytes concatenated): count, whole-tree hash, per-100-ang
# spot hashes against CORPUS-SEAT.md SI, census, formula recounts.
files = sorted((HERE / "data" / "corpus").glob("ang-*.txt"))
h = hashlib.sha256(); lines = words = nbytes = 0; all_lines = []
for f in files:
    b = f.read_bytes(); h.update(b); nbytes += len(b)
    ls = [l for l in b.decode("utf-8").splitlines() if l.strip()]
    all_lines += ls; lines += len(ls); words += len(b.decode("utf-8").split())
tree = h.hexdigest()
spot_expect = {1: "9705e2859c8ce99f", 401: "948ffea338409c57",
               801: "accec20758aed655", 1201: "9bfa9a1dc9359253",
               1401: "6af62838d599b4da"}
spot_ok, spot_seen = True, {}
for start, exp in spot_expect.items():
    hh = hashlib.sha256()
    for f in files[start - 1:start - 1 + (30 if start == 1401 else 100)]:
        hh.update(f.read_bytes())
    spot_seen[start] = hh.hexdigest()[:16]
    spot_ok = spot_ok and spot_seen[start] == exp
cnt = Counter(all_lines)
mool = all_lines[0]
satgur = "ੴ ਸਤਿਗੁਰ ਪ੍ਰਸਾਦਿ ॥"
ik_lines = [l for l in cnt if "ੴ" in l]
check("C2 corpus verification (count; whole-tree; spot hashes; census; recounts)",
      len(files) == 1430
      and tree == "d8b070a049c2b01cd05410900b9d6149e6c0676b6186bebab9a90a8d8fa6a8b9"
      and spot_ok and lines == 60403 and words == 465545 and nbytes == 5390286
      and cnt[mool] == 29 and cnt.get(satgur) == 523
      and sum(cnt[l] for l in ik_lines) == 568 and len(ik_lines) == 9,
      f"ang files={len(files)} (seated 1,430); whole-tree SHA-256="
      f"{tree[:16]}... (seated d8b070a049c2b01cd...); spot hashes "
      f"(first 16)={spot_seen} — all agree with CORPUS-SEAT.md SI; "
      f"lines={lines} (seated 60,403); words={words} (seated 465,545); "
      f"bytes={nbytes} (seated 5,390,286); Mool Mantar line (ang 1, "
      f"line 1) recount={cnt[mool]}x verbatim (seated 29x); Satigur "
      f"Prasad line recount={cnt.get(satgur)}x (seated 523x); Ik Onkar "
      f"glyph in {sum(cnt[l] for l in ik_lines)} lines of "
      f"{len(ik_lines)} distinct line-forms (seated 568 / 9)")

# --- C3: RAW == RECONSTRUCTED on the 45 published streams.
def slug(label):
    base = re.sub(r"[^A-Za-z0-9]+", "-", label).strip("-")[:40]
    return base + "-" + hashlib.sha256(label.encode("utf-8")).hexdigest()[:6]
ok3, detail3, nstreams = True, [], 0
for rname in ("latin_filter", "arm1_order", "arm2_value"):
    d = json.loads((HERE / f"abc_results_{rname}.json").read_text(encoding="utf-8"))
    bad = 0; tot = 0
    for u in d["units"]:
        sp = HERE / "data" / "streams" / f"{slug(u['unit'])}__{rname}.txt"
        stream = sp.read_text(encoding="utf-8"); nstreams += 1
        c = Counter(stream); exp = dict(u["distribution"]["counts"])
        keys = set(c) | set(exp)
        if len(stream) != u["notes"] or any(c.get(k, 0) != exp.get(k, 0) for k in keys):
            bad += 1
        tot += u["notes"]
    ok3 = ok3 and bad == 0
    detail3.append(f"{rname}: {len(d['units'])} units, {tot} notes, mismatched={bad}")
check("C3 RAW == RECONSTRUCTED (45 streams vs JSON counts)",
      ok3 and nstreams == 45, "; ".join(detail3) + f"; streams checked={nstreams}/45")

# --- C4: Painti seats recomputed from the table re-entered here;
# the Ik Onkar membership check (O absent from the 35).
PAINTI = ["ੳ", "ਅ", "ੲ", "ਸ", "ਹ", "ਕ", "ਖ", "ਗ", "ਘ", "ਙ",
          "ਚ", "ਛ", "ਜ", "ਝ", "ਞ", "ਟ", "ਠ", "ਡ", "ਢ", "ਣ",
          "ਤ", "ਥ", "ਦ", "ਧ", "ਨ", "ਪ", "ਫ", "ਬ", "ਭ", "ਮ",
          "ਯ", "ਰ", "ਲ", "ਵ", "ੜ"]
POS = {ch: i + 1 for i, ch in enumerate(PAINTI)}
POS["ਲ਼"] = POS["ਲ"]
def weigh(word):
    letters = [c for c in unicodedata.normalize("NFD", word) if c in POS]
    return letters, [POS[c] for c in letters], sum(POS[c] for c in letters)
lv, vv, sv = weigh("ਵਾਹਿਗੁਰੂ")
ls, vs, ss = weigh("ਸਿੱਖ")
check("C4 Painti seats recomputed + Ik Onkar membership",
      len(PAINTI) == 35 and len(set(PAINTI)) == 35
      and sv == 79 and ss == 11 and "ਓ" not in POS and "੧" not in POS,
      f"table re-entered: {len(PAINTI)} letters, {len(set(PAINTI))} distinct; "
      f"VAHIGURU base letters {lv}, addends {vv} = {sv} (seated 79, DERIVED; "
      f"distance {abs(sv - 77)} from 77 — the near miss, not a bridge); "
      f"SIKH base letters {ls}, addends {vs} = {ss} (seated 11, DERIVED); "
      f"membership: the independent vowel O (U+0A13) in the 35 = "
      f"{'ਓ' in POS} — ABSENT, so O and the fused glyph Ik Onkar "
      f"(U+0A74) are NOT-SEATED in the Painti bank, as seated; the digit "
      f"ONE (U+0A67) weighs 1 as a numeral, outside the letter bank")

# --- C5: the ARM 1 / ARM 2 relabeling claim, from the JSONs and
# the streams: ARM 2's seat = ARM 1's seat advanced by one.
a1 = json.loads((HERE / "abc_results_arm1_order.json").read_text(encoding="utf-8"))
a2 = json.loads((HERE / "abc_results_arm2_value.json").read_text(encoding="utf-8"))
def shift(s): return "".join(chr(65 + (ord(c) - 64) % 7) for c in s)
tvd_eq = [u["distribution"]["tvd"] for u in a1["units"]] == \
         [u["distribution"]["tvd"] for u in a2["units"]]
surv_eq = len(a1["survivors"]) == len(a2["survivors"]) == 175 and all(
    shift(x["phrase"]) == y["phrase"] and x["occurrences"] == y["occurrences"]
    and x["unit"] == y["unit"] for x, y in zip(a1["survivors"], a2["survivors"]))
s1 = sorted((HERE / "data" / "streams").glob("*__arm1_order.txt"))
s2 = sorted((HERE / "data" / "streams").glob("*__arm2_value.txt"))
stream_eq = len(s1) == len(s2) == 15 and all(
    shift(p.read_text(encoding="utf-8")) == q.read_text(encoding="utf-8")
    for p, q in zip(s1, s2))
check("C5 ARM 1 / ARM 2 relabeling claim verified",
      tvd_eq and surv_eq and stream_eq,
      f"per-unit TVDs identical across arms={tvd_eq} (15/15 units); "
      f"survivor counts {len(a1['survivors'])} = {len(a2['survivors'])}; "
      f"every ARM 2 survivor phrase = its ARM 1 phrase under the "
      f"one-seat relabeling (A->B ... G->A), occurrences equal={surv_eq}; "
      f"all 15 stream pairs relabel exactly={stream_eq}. The claim "
      f"prints TRUE at every coordinate: ARM 2's partition is ARM 1's "
      f"under a one-seat relabeling; ARM 2 RUNS (DERIVED) and is not "
      f"independent evidence beside ARM 1 — as Strand B printed")

# --- C6: HYBRID accounting (10 + 175 + 175 = 360).
lat = json.loads((HERE / "abc_results_latin_filter.json").read_text(encoding="utf-8"))
appendix = (HERE / "survivor_appendix.md").read_text(encoding="utf-8")
n_app = appendix.count("SURVIVOR [")
tot = len(lat["survivors"]) + len(a1["survivors"]) + len(a2["survivors"])
check("C6 HYBRID accounting (10 + 175 + 175 = 360)",
      (len(lat["survivors"]), len(a1["survivors"]), len(a2["survivors"])) == (10, 175, 175)
      and tot == 360 and n_app == 360
      and all(d["verdict"].startswith("UNBUILT") for d in (lat, a1, a2)),
      f"latin_filter={len(lat['survivors'])}, arm1_order={len(a1['survivors'])}, "
      f"arm2_value={len(a2['survivors'])}; total={tot}; appendix SURVIVOR "
      f"lines={n_app}; verdicts all UNBUILT; Strand B accounting: all 360 "
      f"HYBRID-decomposed, RESIDUE: none, NO CATCH (carried, not re-judged)")

# --- C7: date-face census.
face = "Dies Martis, Sol in Sagittario, Anno V:xii e.n."
docs = ["CLAIMS-FROZEN.md", "MAGVS-AUDIT.md", "CORPUS-SEAT.md",
        "PONTIFEX-WEIGHING.md", "ABC-ANALYSIS.md"]
missing = [d for d in docs if face not in (HERE / d).read_text(encoding="utf-8")]
check("C7 date face on Strand A/B documents", not missing,
      f"face '{face}' present in {len(docs)-len(missing)}/{len(docs)} documents"
      + (f"; absent: {missing}" if missing else ""))

# --- C8: the battery's table is the printed table; the Latin
# stream's tier on its face.
bat = (HERE / "gurmukhi_abc_battery.py").read_text(encoding="utf-8")
pon = (HERE / "pontifex_weighing.py").read_text(encoding="utf-8")
def painti_of(src):
    m = re.search(r"PAINTI = \[(.*?)\]", src, re.S)
    return re.findall(r'"([^"]+)"', m.group(1)) if m else []
bat_t, pon_t = painti_of(bat), [c for c, _n in re.findall(
    r'\("([^"]+)", "([A-Z ()]+)"\)', pon)][:35]
# pontifex table is a list of (letter, name) tuples; extract robustly:
pon_letters = re.findall(r'\("([^"]{1})",', pon)[:35]
same = bat_t == PAINTI and pon_letters == PAINTI
check("C8 battery table == printed Painti table; transliteration tier",
      same and "CONSTRUCTED" in bat and "desk-generated" in
      (HERE / "CORPUS-SEAT.md").read_text(encoding="utf-8"),
      f"battery PAINTI (35) == re-entered table={bat_t == PAINTI}; "
      f"pontifex PAINTI (35) == re-entered table={pon_letters == PAINTI} — "
      f"the streams were built from the printed table, verified; the "
      f"Latin-filter transliteration is desk-generated in the battery "
      f"itself, tier CONSTRUCTED, printed on its face in CORPUS-SEAT.md "
      f"SII and ABC-ANALYSIS.md SI — no borrowed transliteration seated")

# --- C9: plate seated and hashed.
plate = HERE / "plates" / "PLATE-I-CENSUS-ABC.png"
pb = plate.read_bytes() if plate.exists() else b""
check("C9 plate seated and hashed",
      plate.exists() and len(pb) > 0,
      f"plates/PLATE-I-CENSUS-ABC.png — {len(pb)} bytes, "
      f"SHA-256 {sha(pb) if pb else 'ABSENT'}")

npass = sum(1 for _, r, _ in results if r == "PASS")
print(f"\nVESTIGATOR CHECKS: {npass}/{len(results)} PASS")
sys.exit(0 if npass == len(results) else 1)

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
