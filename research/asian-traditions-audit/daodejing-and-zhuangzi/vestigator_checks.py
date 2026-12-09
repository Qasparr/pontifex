#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "The Vestigator proves; it does not praise."
#
# VESTIGATOR_CHECKS.PY — Strand C (Verification / Audit, V-11..V-14),
# Source 3 of the Asian Traditions Audit Program: The Daodejing &
# Zhuangzi. Independent recomputations for VESTIGATOR-REPORT.md:
#   C1 Strand A tally from the audit's own tally lists + frozen IDs
#   C2 corpus verification: Daodejing recounted from the seated
#      wikitext under the published extraction law (colophon
#      stop-rule included); Zhuangzi pian counts spot-verified;
#      manifest / extraction hashes checked
#   C3 RAW == RECONSTRUCTED: 68 stream files vs abc_results_*.json
#   C4 stroke-bank seats DAODEJING and WU WEI recomputed
#      independently from the seated Unihan data
#   C5 HYBRID survivor accounting 3 + 1 = 4 + appendix census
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
# any Strand A or B file. C2's extraction law and C4's Unihan parse
# are re-entered in this script from the published laws
# (CORPUS-SEAT.md SII; PONTIFEX-WEIGHING.md Table (a)) — the
# recomputation does not import Strand B's engines, so an engine
# error cannot certify itself.
# =====================================================================
import hashlib, json, re, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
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
# from MAGVS-AUDIT.md's own tally lists ("- VERIFIED: D-02, ...").
frozen = (HERE / "CLAIMS-FROZEN.md").read_text(encoding="utf-8")
audit = (HERE / "MAGVS-AUDIT.md").read_text(encoding="utf-8")
frozen_ids = sorted(set(re.findall(r"\| (D-\d+) \|", frozen)),
                    key=lambda s: int(s.split("-")[1]))
tally = {}
for verdict in ("VERIFIED", "PARTED", "DESCRIBED", "NOT-SEATED", "FAILS"):
    m = re.search(rf"^- {verdict}: (.+)$", audit, re.M)
    ids = re.findall(r"D-\d+", m.group(1)) if m else []
    tally[verdict] = ids
counts = {k: len(v) for k, v in tally.items()}
all_listed = [i for v in tally.values() for i in v]
check("C1 Strand A tally recomputed",
      len(frozen_ids) == 37 and len(all_listed) == 37
      and sorted(all_listed, key=lambda s: int(s.split("-")[1])) == frozen_ids
      and counts == {"VERIFIED": 18, "PARTED": 15, "DESCRIBED": 3,
                     "NOT-SEATED": 0, "FAILS": 1},
      f"frozen IDs={len(frozen_ids)}; tally lists total={len(all_listed)}; "
      f"counts={counts}; every frozen ID listed exactly once="
      f"{sorted(all_listed, key=lambda s: int(s.split('-')[1])) == frozen_ids}; "
      f"FAILS seat={tally['FAILS']} (seated: D-01, the single historical "
      f"6th-century Laozi)")

# --- C2: corpus verification. Daodejing recounted from the seated
# wikitext under the published extraction law, re-entered here:
# a line is base text iff it does not begin with ':' (commentary),
# is not a heading/template/file line; chapters are the ==N章==
# headings; a level-1 heading after the chapters ENDS the base
# text (the colophon stop-rule — without it the first draft
# absorbed 1,563 colophon Han characters for a false 6,803).
CN_NUM = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6,
          "七": 7, "八": 8, "九": 9, "十": 10}
def cn_to_int(s):
    if s in CN_NUM: return CN_NUM[s]
    if "十" in s:
        a, _, b = s.partition("十")
        return (CN_NUM[a] if a else 1) * 10 + (CN_NUM[b] if b else 0)
    raise ValueError(s)
def extract(wikitext):
    chapters, cur, buf = [], None, []
    for line in wikitext.splitlines():
        m = re.match(r"^==\s*([一二三四五六七八九十]+)章\s*==$", line.strip())
        if m:
            if cur is not None: chapters.append((cur, "".join(buf)))
            cur, buf = cn_to_int(m.group(1)), []
            continue
        if re.match(r"^=[^=]", line.strip()):
            if cur is not None and "篇" not in line: break
            continue
        if cur is None: continue
        s = line.strip()
        if not s or s.startswith(":") or s.startswith("=") \
                or s.startswith("{{") or s.startswith("[[File") \
                or s.startswith("|"):
            continue
        buf.append(s)
    if cur is not None: chapters.append((cur, "".join(buf)))
    return chapters

wt_bytes = (HERE / "data/corpus/daodejing_wangbi_wikitext.txt").read_bytes()
wt = wt_bytes.decode("utf-8")
wt_sha = sha(wt_bytes)
chs = extract(wt)
recount = [(n, han_count(t)) for n, t in chs]
total = sum(h for _, h in recount)
dao = sum(h for n, h in recount if n <= 37)
de = sum(h for n, h in recount if n >= 38)
seat_chs = json.loads((HERE / "data/corpus/daodejing_chapters.json").read_text(encoding="utf-8"))
seat_match = ([d["chapter"] for d in seat_chs] == [n for n, _ in recount]
              and [d["han"] for d in seat_chs] == [h for _, h in recount])
man = json.loads((HERE / "data/corpus/manifest.json").read_text(encoding="utf-8"))
# Zhuangzi: per-pian Han recounted from the seated extraction;
# spot-verify every pian (full recount, printed as spot table).
zp = json.loads((HERE / "data/corpus/zhuangzi_pian.json").read_text(encoding="utf-8"))
z_bad = [(p["pian"], p["han"], han_count(p["text"])) for p in zp
         if han_count(p["text"]) != p["han"]]
z_total = sum(han_count(p["text"]) for p in zp)
z_blocks = {}
for p in zp: z_blocks[p["block"]] = z_blocks.get(p["block"], 0) + han_count(p["text"])
hashes = {
    "wikitext": (wt_sha, "ca8e149577bd5c81cb95d2a145696754eb5cb90ecc428786e6a9b59318a89a3b"),
    "daodejing_chapters.json": (sha((HERE / "data/corpus/daodejing_chapters.json").read_bytes()),
                                "6d7164c5017f3486e87e8c6a9cacab8fd2b2b050f26283948bdf0ed6c2193110"),
    "zhuangzi_pian.json": (sha((HERE / "data/corpus/zhuangzi_pian.json").read_bytes()),
                           "95b129494d22879c7088767e72b9878630a084cc1d84a174921ef468a07d7e88"),
    "Unihan.zip": (sha((HERE / "data/unihan/Unihan.zip").read_bytes()),
                   "4c93ea9c1f636451729a840978f1667a53886af37ba854fdcce109721c63d43e"),
}
hash_ok = all(a == b for a, b in hashes.values())
check("C2 corpus verification (Daodejing recount; Zhuangzi pian; hashes)",
      total == 5297 and dao == 2376 and de == 2921 and len(chs) == 81
      and seat_match and not z_bad and z_total == 65153
      and z_blocks == {"內篇": 13770, "外篇": 28032, "雜篇": 23351}
      and hash_ok and man["daodejing"]["han_total"] == 5297
      and man["zhuangzi"]["han_total"] == 65153,
      f"Daodejing recounted from seated wikitext under the published "
      f"extraction law (colophon stop-rule applied): chapters={len(chs)} "
      f"(1-81 in order={[n for n, _ in recount] == list(range(1, 82))}), "
      f"Han total={total} (seated 5,297), Daojing 1-37={dao} (seated 2,376), "
      f"Dejing 38-81={de} (seated 2,921); per-chapter counts vs seated "
      f"extraction exact={seat_match}; D-18 coordinate: 5,297 - 5,000 = "
      f"{total - 5000} over the traditional name; Zhuangzi pian recounted "
      f"33/33 (mismatches={z_bad}), total={z_total} (seated 65,153), blocks="
      f"{z_blocks}; hashes: " + "; ".join(f"{k} match={a == b}" for k, (a, b) in hashes.items()))

# --- C3: RAW == RECONSTRUCTED on the 68 seated streams.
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
    detail3.append(f"{rname}: 34 units, {tot_notes} notes, mismatched units={bad}")
arm2 = json.loads((HERE / "abc_results_arm2_value.json").read_text(encoding="utf-8"))
ok3 = ok3 and arm2.get("status") == "NOT-SEATED"
detail3.append(f"arm2_value: status={arm2.get('status')} (printed at its coordinate, never run)")
check("C3 RAW == RECONSTRUCTED (68 streams vs JSON counts)", ok3, "; ".join(detail3))

# --- C4: stroke-bank seats recomputed independently from the
# seated Unihan data (Unihan_IRGSources.txt parsed here afresh).
ts = {}
for line in (HERE / "data/unihan/Unihan_IRGSources.txt").open(encoding="utf-8"):
    parts = line.rstrip("\n").split("\t")
    if len(parts) != 3: continue
    cp, field, val = parts
    if field == "kTotalStrokes":
        ts[chr(int(cp[2:], 16))] = int(val.split()[0])
def stroke_sum(word):
    return [ts[ch] for ch in word], sum(ts[ch] for ch in word)
a1, s1 = stroke_sum("道德經")
a2, s2 = stroke_sum("無為")
a3, s3 = stroke_sum("萬物")
check("C4 stroke-bank seats recomputed (DAODEJING, WU WEI)",
      s1 == 41 and s2 == 21 and s3 == 21,
      f"DAODEJING 道德經 addends {a1} = {s1} (seated 41, DERIVED); "
      f"WU WEI 無為 addends {a2} = {s2} (seated 21, DERIVED); "
      f"cross-check WANWU 萬物 addends {a3} = {s3} (seated 21 — the "
      f"internal agreement WU WEI = WANWU = 21 reproduces)")

# --- C5: HYBRID survivor accounting from the run JSONs + appendix.
per = {}
for rname in ("latin_filter", "arm1_order"):
    d = json.loads((HERE / f"abc_results_{rname}.json").read_text(encoding="utf-8"))
    per[rname] = len(d["survivors"])
appendix = (HERE / "survivor_appendix.md").read_text(encoding="utf-8")
n_app = appendix.count("SURVIVOR [")
n_hyb = appendix.count("HYBRID —")
check("C5 HYBRID survivor accounting",
      per == {"latin_filter": 3, "arm1_order": 1} and sum(per.values()) == 4
      and n_app == 4 and n_hyb == 4,
      f"latin_filter={per.get('latin_filter')} + arm1_order={per.get('arm1_order')} "
      f"= {sum(per.values())} (seated: 3 + 1 = 4); survivor_appendix.md "
      f"SURVIVOR lines={n_app}, HYBRID lines={n_hyb}; "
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
