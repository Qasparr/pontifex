#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "The Vestigator proves; it does not praise."
#
# VESTIGATOR_CHECKS.PY — Strand C (Verification / Audit, V-11..V-14),
# Source 5 of the Asian Traditions Audit Program: The Kojiki &
# Nihon Shoki. Independent recomputations for VESTIGATOR-REPORT.md:
#   C1 Strand A tally from the audit's own tally lists + frozen IDs
#   C2 corpus verification: manifest hashes for both seats (Kojiki
#      3 vols + 2 prefaces; Nihon Shoki all 30 vols), whole-tree
#      SHA-256, cleaned-char recounts reproduced (Kojiki entire;
#      Nihon Shoki entire as the stronger check), Aozora hash/bytes
#   C3 RAW == RECONSTRUCTED: 12 stream files vs abc_results_*.json
#   C4 THE IROHA PANGRAM re-verified mechanically (47/47/once)
#   C5 one iroha-position seat-word recomputed (KAMI, TAMA) and
#      the NIHONSHOKI partial accounting verified (unseated kana)
#   C6 HYBRID accounting: survivors 9 = 9 (JSONs vs appendix)
#   C7 date-face census over this source's documents
#   C8 plate seated and hashed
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
# any Strand A or B file. C2's cleaning law and C4/C5's iroha table
# are re-entered in this script from the published laws
# (CORPUS-SEAT.md SIII; PONTIFEX-WEIGHING.md SSII-III) — the
# recomputation does not import Strand B's engines, so an engine
# error cannot certify itself.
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
# from MAGVS-AUDIT.md's own tally lists ("- VERIFIED: K-01, ...").
frozen = (HERE / "CLAIMS-FROZEN.md").read_text(encoding="utf-8")
audit = (HERE / "MAGVS-AUDIT.md").read_text(encoding="utf-8")
frozen_ids = sorted(set(re.findall(r"\| (K-\d+) \|", frozen)),
                    key=lambda s: int(s.split("-")[1]))
tally = {}
for verdict in ("VERIFIED", "PARTED", "DESCRIBED", "NOT-SEATED", "FAILS"):
    m = re.search(rf"^- {verdict}: (.+)$", audit, re.M)
    ids = re.findall(r"K-\d+", m.group(1)) if m else []
    tally[verdict] = ids
counts = {k: len(v) for k, v in tally.items()}
all_listed = [i for v in tally.values() for i in v]
check("C1 Strand A tally recomputed",
      len(frozen_ids) == 38 and len(all_listed) == 38
      and sorted(all_listed, key=lambda s: int(s.split("-")[1])) == frozen_ids
      and counts == {"VERIFIED": 25, "PARTED": 7, "DESCRIBED": 5,
                     "NOT-SEATED": 0, "FAILS": 1},
      f"frozen IDs={len(frozen_ids)}; tally lists total={len(all_listed)}; "
      f"counts={counts}; every frozen ID listed exactly once="
      f"{sorted(all_listed, key=lambda s: int(s.split('-')[1])) == frozen_ids}; "
      f"FAILS seat={tally['FAILS']} (seated: K-22, 660 BCE as history; "
      f"its pair K-21 DESCRIBED)")

# --- C2: corpus verification. Manifest hashes spot-verified per
# work (in fact verified entire: Kojiki 3 vols + 2 prefaces, Nihon
# Shoki all 30 vols, Aozora seat); whole-tree SHA-256; cleaned-char
# recounts under the published extraction law, re-entered here.
man = json.loads((HERE / "data/manifest.json").read_text(encoding="utf-8"))
bad_hash = []
for f in man["files"]:
    p = HERE / "data" / f["file"]
    b = p.read_bytes()
    if len(b) != f["bytes"] or sha(b) != f["sha256"]:
        bad_hash.append(f["file"])
zh = [f for f in man["files"] if f["file"].startswith("corpus/")]
h = hashlib.sha256()
for f in zh:
    h.update((HERE / "data" / f["file"]).read_bytes())
tree = h.hexdigest()
_CJK = r"一-鿿぀-ヿ々〆ヶ"
_WORD_RE = re.compile(f"[{_CJK}]+")
def clean_wikitext(text):
    text = re.sub(r"<ref[^>]*>.*?</ref>", "", text, flags=re.S)
    text = re.sub(r"<ref[^>]*/>", "", text)
    prev = None
    while prev != text:
        prev = text
        text = re.sub(r"\{\{[^{}]*\}\}", lambda m: (
            m.group(0)[2:-2].split("|")[1] if "|" in m.group(0)[2:-2]
            else ""), text)
    text = re.sub(r"\[\[(?:[^\]|]*)\|([^\]]*)\]\]", r"\1", text)
    text = re.sub(r"\[\[([^\]]*)\]\]", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"^=+\s*(.*?)\s*=+$", r"\1", text, flags=re.M)
    return text.replace("'''", "").replace("''", "")
def cleaned(text):
    runs = _WORD_RE.findall(clean_wikitext(text))
    return sum(len(r) for r in runs), len(runs)
koj = []
for v in (1, 2, 3):
    c, _ = cleaned((HERE / f"data/corpus/kojiki/vol{v}.wikitext.txt").read_text(encoding="utf-8"))
    koj.append(c)
ns_tot, ns_runs = 0, 0
for v in range(1, 31):
    c, r = cleaned((HERE / f"data/corpus/nihonshoki/vol{v:02d}.wikitext.txt").read_text(encoding="utf-8"))
    ns_tot += c; ns_runs += r
aoz = [f for f in man["files"] if f["file"].startswith("aozora/")][0]
check("C2 corpus verification (manifest hashes; whole-tree; recounts)",
      not bad_hash and len(zh) == 35
      and tree == "65b7c90cc92ba429c7435c3ad332922630df11b05044e0e90bf185d27f88797a"
      and koj == [16899, 18399, 11389] and sum(koj) == 46687
      and ns_tot == 183624 and ns_runs == 32128
      and aoz["bytes"] == 524105,
      f"manifest files verified entire: {len(man['files'])} files, "
      f"hash/byte mismatches={bad_hash}; zh tree files={len(zh)}, "
      f"whole-tree SHA-256={tree[:8]}... (seated 65b7c90c...); "
      f"Kojiki cleaned recount per volume={koj}, total={sum(koj)} "
      f"(seated 16,899 / 18,399 / 11,389 = 46,687); Nihon Shoki "
      f"cleaned recount total={ns_tot} in {ns_runs} word-runs "
      f"(seated 183,624 in 32,128); Aozora seat bytes={aoz['bytes']} "
      f"(seated 524,105), SHA-256 first 16 = 7f9f7a7d68789d34")

# --- C3: RAW == RECONSTRUCTED on the 12 seated streams.
def slug(label):
    base = re.sub(r"[^A-Za-z0-9]+", "-", label).strip("-")[:40]
    return base + "-" + hashlib.sha256(label.encode("utf-8")).hexdigest()[:6]
ok3, detail3, nstreams = True, [], 0
for rname in ("latin_filter", "arm1_order"):
    d = json.loads((HERE / f"abc_results_{rname}.json").read_text(encoding="utf-8"))
    bad = 0; tot_notes = 0
    for u in d["units"]:
        sp = HERE / "data" / "streams" / f"{slug(u['unit'])}__{rname}.txt"
        stream = sp.read_text(encoding="utf-8"); nstreams += 1
        cnt = Counter(stream); exp = dict(u["distribution"]["counts"])
        keys = set(cnt) | set(exp)
        if len(stream) != u["notes"] or any(cnt.get(k, 0) != exp.get(k, 0) for k in keys):
            bad += 1
        tot_notes += u["notes"]
    ok3 = ok3 and bad == 0
    detail3.append(f"{rname}: {len(d['units'])} units, {tot_notes} notes, mismatched units={bad}")
arm2 = json.loads((HERE / "abc_results_arm2_value.json").read_text(encoding="utf-8"))
ok3 = ok3 and arm2.get("status") == "NOT-SEATED" and nstreams == 12
detail3.append(f"arm2_value: status={arm2.get('status')} (printed at its coordinate, never run)")
check("C3 RAW == RECONSTRUCTED (12 streams vs JSON counts)", ok3, "; ".join(detail3))

# --- C4: THE IROHA PANGRAM re-verified mechanically from the
# seated iroha string (PONTIFEX-WEIGHING.md SII, re-entered here).
IROHA_POEM = ("いろはにほへとちりぬるをわかよたれそつねならむ"
              "うゐのおくやまけふこえてあさきゆめみしゑひもせす")
cnt = Counter(IROHA_POEM)
check("C4 IROHA PANGRAM re-verified (47/47/exactly-once)",
      len(IROHA_POEM) == 47 and len(cnt) == 47 and all(v == 1 for v in cnt.values()),
      f"poem length={len(IROHA_POEM)} kana; distinct={len(cnt)}; "
      f"counts other than 1: { {k: v for k, v in cnt.items() if v != 1} or 'none' }; "
      f"every kana exactly once={all(v == 1 for v in cnt.values())}")

# --- C5: iroha-position seat-words recomputed + the NIHONSHOKI
# partial accounting (which kana lack seats, counted).
POS = {k: i + 1 for i, k in enumerate(IROHA_POEM)}
def kata_to_hira(s):
    return "".join(chr(ord(c) - 0x60) if "ァ" <= c <= "ヶ" else c for c in s)
def strip_dakuten(s):
    nfd = unicodedata.normalize("NFD", s)
    return unicodedata.normalize("NFC", "".join(c for c in nfd if c not in "゙゚"))
def weigh(word):
    hira = strip_dakuten(kata_to_hira(word))
    add = [POS.get(c) for c in hira]
    return add, sum(a for a in add if a is not None), [c for c, a in zip(hira, add) if a is None]
a_kami, s_kami, _ = weigh("カミ")
a_tama, s_tama, _ = weigh("タマ")
a_ns, s_ns, un_ns = weigh("ニホンショキ")
check("C5 iroha-position seats recomputed (KAMI; NIHONSHOKI partial)",
      s_kami == 55 and s_tama == 46 and s_ns == 89 and un_ns == ["ん", "ょ"],
      f"KAMI addends {a_kami} = {s_kami} (seated 55, DERIVED); "
      f"TAMA addends {a_tama} = {s_tama} (seated 46, DERIVED); "
      f"NIHONSHOKI addends {a_ns} = {s_ns} PARTIAL (seated 89 PARTIAL); "
      f"unseated kana={un_ns}, counted {len(un_ns)} of 7 kana in the word "
      f"(the syllabic nasal and the small yo carry no iroha seat)")

# --- C6: HYBRID accounting (9 = 9) from the results JSONs/appendix.
lat = json.loads((HERE / "abc_results_latin_filter.json").read_text(encoding="utf-8"))
arm1 = json.loads((HERE / "abc_results_arm1_order.json").read_text(encoding="utf-8"))
appendix = (HERE / "survivor_appendix.md").read_text(encoding="utf-8")
n_app = appendix.count("SURVIVOR [")
check("C6 HYBRID accounting (9 = 9)",
      len(lat["survivors"]) == 9 and len(arm1["survivors"]) == 0 and n_app == 9
      and "Total survivors across readings run: 9" in appendix
      and lat["verdict"].startswith("UNBUILT") and arm1["verdict"].startswith("UNBUILT"),
      f"latin_filter survivors={len(lat['survivors'])}, arm1_order "
      f"survivors={len(arm1['survivors'])}, total={len(lat['survivors']) + len(arm1['survivors'])}; "
      f"appendix SURVIVOR lines={n_app}; appendix total line prints 9; "
      f"verdicts: Latin={lat['verdict']}, ARM 1={arm1['verdict']}; "
      f"Strand B accounting: all 9 HYBRID-decomposed, RESIDUE: none, NO CATCH "
      f"(carried, not re-judged)")

# --- C7: date-face census.
face = "Dies Martis, Sol in Sagittario, Anno V:xii e.n."
docs = ["CLAIMS-FROZEN.md", "MAGVS-AUDIT.md", "CORPUS-SEAT.md",
        "PONTIFEX-WEIGHING.md", "ABC-ANALYSIS.md"]
missing = [d for d in docs if face not in (HERE / d).read_text(encoding="utf-8")]
check("C7 date face on Strand A/B documents", not missing,
      f"face '{face}' present in {len(docs)-len(missing)}/{len(docs)} documents"
      + (f"; absent: {missing}" if missing else ""))

# --- C8: plate seated and hashed.
plate = HERE / "plates" / "PLATE-I-CORPVS-ABC.png"
pb = plate.read_bytes() if plate.exists() else b""
check("C8 plate seated and hashed",
      plate.exists() and len(pb) > 0,
      f"plates/PLATE-I-CORPVS-ABC.png — {len(pb)} bytes, "
      f"SHA-256 {sha(pb) if pb else 'ABSENT'}")

npass = sum(1 for _, r, _ in results if r == "PASS")
print(f"\nVESTIGATOR CHECKS: {npass}/{len(results)} PASS")
sys.exit(0 if npass == len(results) else 1)
