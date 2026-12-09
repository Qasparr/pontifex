#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "The Vestigator proves; it does not praise."
#
# VESTIGATOR_CHECKS.PY — Strand C (Verification / Audit, V-11..V-14),
# Source 8 of the Asian Traditions Audit Program: The Avesta.
# Independent recomputations for VESTIGATOR-REPORT.md:
#   C1 Strand A tally from the audit's own tally lists + frozen IDs
#   C2 corpus verification: 248 TITUS parts, bytes, whole-tree and
#      per-book SHA-256, seated word counts reproduced per book by
#      the extraction law re-implemented here; 194 seated / 54
#      Pahlavi-Zand + Frahang parts fetched, NOT seated as Avestan
#   C3 RAW == RECONSTRUCTED: 20 stream files vs abc_results_*.json
#   C4 two DERIVED-bank seat-words recomputed from the printed
#      45-seat table re-entered here (HAOMA, GATHA) + the internal
#      agreement AHURA MAZDA = ANGRA MAINYU = 202 recomputed
#   C5 the three scoped BUILT seats verified as printed — the legs
#      re-read from the run JSONs (distribution / key / phrases /
#      built flag per unit-reading); whole books AVESTAN FREQUENCY
#      in both readings; largest whole-book TVD 0.0993 (Videvdad,
#      ARM 1). This check verifies the battery's prints; it does
#      NOT re-judge the finding — the Deep Dive judges.
#   C6 HYBRID accounting: 52 + 28 = 80 (JSONs vs appendix)
#   C7 date-face census over this source's documents
#   C8 the battery's alphabet table is the printed table; ARM 2's
#      NOT-SEATED seat in its JSON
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
# any Strand A or B file. The alphabet table and the extraction law
# are re-entered / re-implemented in this script from the published
# tables — the recomputation does not import Strand B's engines, so
# an engine error cannot certify itself. (C8 is the one comparison
# that reads Strand B's scripts' tables against the re-entered
# table, by design.)
# =====================================================================
import hashlib, html as _html, json, re, sys, unicodedata
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
results = []
def check(name, ok, evidence):
    results.append((name, "PASS" if ok else "FAIL", evidence))
    print(f"[{'PASS' if ok else 'FAIL'}] {name} — {evidence}")

def sha(b): return hashlib.sha256(b).hexdigest()

# --- C1: tally. Frozen IDs from CLAIMS-FROZEN.md's claim table;
# verdict membership from MAGVS-AUDIT.md's own tally lists.
frozen = (HERE / "CLAIMS-FROZEN.md").read_text(encoding="utf-8")
audit = (HERE / "MAGVS-AUDIT.md").read_text(encoding="utf-8")
frozen_ids = sorted(set(re.findall(r"\| (A-\d+) \|", frozen)),
                    key=lambda s: int(s.split("-")[1]))
tally = {}
for verdict in ("VERIFIED", "PARTED", "DESCRIBED", "NOT-SEATED", "FAILS"):
    m = re.search(rf"^- {verdict}: (.+)$", audit, re.M)
    ids = re.findall(r"A-\d+", m.group(1)) if m else []
    tally[verdict] = ids
counts = {k: len(v) for k, v in tally.items()}
all_listed = [i for v in tally.values() for i in v]
check("C1 Strand A tally recomputed",
      len(frozen_ids) == 36 and len(all_listed) == 36
      and sorted(all_listed, key=lambda s: int(s.split("-")[1])) == frozen_ids
      and counts == {"VERIFIED": 21, "PARTED": 11, "DESCRIBED": 3,
                     "NOT-SEATED": 0, "FAILS": 1},
      f"frozen IDs={len(frozen_ids)}; tally lists total={len(all_listed)}; "
      f"counts={counts}; every frozen ID listed exactly once="
      f"{sorted(all_listed, key=lambda s: int(s.split('-')[1])) == frozen_ids}; "
      f"FAILS seat={tally['FAILS']} (seated: A-25, the absolute form; "
      f"its pair A-26 bounded form stands PARTED, never merged)")

# --- C2: corpus verification. The extraction law re-implemented
# here from CORPUS-SEAT.md SIII / avestan_abc_battery.py's printed
# law: markup stripped; header cut at the first Chapter marker;
# tail at the TITUS colophon line; C-labelled verse segments
# (Zand commentary) dropped; parenthetical notes dropped;
# structural labels / digits / editorial marks removed.
_VERSE = re.compile(r"Verse:\s*(\S+)")
_STRUCT = re.compile(
    r"(Chapter|Paragraph|Strophe):\s*\S+|Part No\.\s*\d+|"
    r"Book:\s*\S+(\s+\S+)?")
def extract_paragraphs(path):
    t = path.read_text(encoding="utf-8", errors="ignore")
    t = re.sub(r"<(style|script)[^>]*>.*?</\1>", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    t = _html.unescape(t)
    t = t.split("This text is part of the TITUS edition")[0]
    i = t.find("Chapter:")
    if i > 0:
        t = t[i:]
    parts = _VERSE.split(t)
    kept = [parts[0]]
    for j in range(1, len(parts), 2):
        label, seg = parts[j], parts[j + 1] if j + 1 < len(parts) else ""
        if not label.startswith("C"):
            kept.append(seg)
    t = " ".join(kept)
    t = re.sub(r"\([^)]*\)", " ", t)
    paras = []
    for chunk in re.split(r"Paragraph:\s*\S+", t):
        chunk = _STRUCT.sub(" ", chunk)
        chunk = re.sub(r"[^\w\s.\u0300-\u036f\u1d65\u02b7-]",
                       " ", chunk, flags=re.UNICODE)
        words = [w for w in re.split(r"[\s.]+", chunk)
                 if any(ch.isalpha() for ch in w)]
        if words:
            paras.append(words)
    return paras

CORP = HERE / "data" / "corpus"
def part_bytes(n): return (CORP / f"avest{n:03d}.htm").read_bytes()
def part_words(n):
    return sum(len(p) for p in extract_paragraphs(CORP / f"avest{n:03d}.htm"))
BOOKS = [("Yasna", list(range(1, 74)), 4214548, "2f453f2b972fe59f", 37187),
         ("Yasts", list(range(74, 95)), 6299332, "120e68a492ea2785", 51199),
         ("Videvdad", list(range(95, 117)), 3449257, "b86bcf2fb79bf8d6", 30639),
         ("Visperad", list(range(117, 142)), 1144298, "2001d3afedf4e929", 10086),
         ("Khordeh", list(range(142, 161)), 2011738, "c5a467a0be638b0d", 17320),
         ("Hadoxt", list(range(161, 163)), 183107, "a63048036d8c1222", 1535),
         ("Minor (Aog/AZ/Vyt)", [167, 168] + list(range(169, 177)),
          358698, "ef2ee4d52211998f", 3122),
         ("Fragments", [165, 177] + list(range(179, 199)),
          325687, "cc929fd634512c4b", 3423)]
UNSEATED = [163, 164, 166, 178] + list(range(199, 249))
tree_h = hashlib.sha256(); tot_bytes = 0; rows = []; book_ok = True
for n in range(1, 249):
    b = part_bytes(n); tree_h.update(b); tot_bytes += len(b)
for name, parts, exp_b, exp_h, exp_w in BOOKS:
    h = hashlib.sha256(); nb = 0
    for n in parts:
        b = part_bytes(n); h.update(b); nb += len(b)
    nw = sum(part_words(n) for n in parts)
    ok = nb == exp_b and h.hexdigest()[:16] == exp_h and nw == exp_w
    book_ok = book_ok and ok
    rows.append(f"{name}: {nb}B sha16={h.hexdigest()[:16]} words={nw}")
seated_n = 248 - len(UNSEATED)
seated_bytes = tot_bytes - sum(len(part_bytes(n)) for n in UNSEATED)
seated_words = sum(r[4] for r in BOOKS)
check("C2 corpus verification (248 parts; tree + book hashes; words)",
      book_ok and tot_bytes == 19021589
      and tree_h.hexdigest() == "524d1170028d1a45dc71cb0f0d8168fb0d5b8ff06575b300045ec335ec3da07d"
      and len(UNSEATED) == 54 and seated_n == 194
      and seated_bytes == 17986665 and seated_words == 154511,
      "; ".join(rows) +
      f"; totals: parts=248, bytes={tot_bytes} (seated 19,021,589), "
      f"whole-tree SHA-256={tree_h.hexdigest()[:16]}... (seated "
      f"524d1170028d1a45...); seated as Avestan units: {seated_n} parts, "
      f"{seated_bytes} bytes, {seated_words} words (seated 194 / "
      f"17,986,665 / 154,511); NOT seated: {len(UNSEATED)} Pahlavi/Zand "
      f"+ Frahang parts (163, 164, 166, 178, 199-248), fetched and "
      f"hashed with the rest, named as a class at CORPUS-SEAT.md SIV")

# --- C3: RAW == RECONSTRUCTED on the 20 published streams.
def slug(label):
    base = re.sub(r"[^A-Za-z0-9]+", "-", label).strip("-")[:40]
    return base + "-" + hashlib.sha256(label.encode("utf-8")).hexdigest()[:6]
ok3, detail3, nstreams = True, [], 0
for rname in ("latin_filter", "arm1_order"):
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
check("C3 RAW == RECONSTRUCTED (20 streams vs JSON counts)",
      ok3 and nstreams == 20, "; ".join(detail3) + f"; streams checked={nstreams}/20")

# --- C4: the Pontifex seats recomputed from the 45-seat table
# re-entered here (PONTIFEX-WEIGHING.md Table (a)); the position
# bank is DERIVED at every appearance.
ALPHABET = ["a", "ā", "ə", "ə̄", "e", "ē", "o", "ō", "å", "ą",
            "i", "ī", "u", "ū",
            "k", "g", "γ", "x", "xʷ",
            "č", "ǰ",
            "ṯ", "θ", "d", "δ", "t",
            "p", "f", "b", "β",
            "ŋ", "ŋ́", "ŋʷ", "n", "m",
            "y", "w", "v",
            "r",
            "s", "z", "š", "ž", "ṣ̌",
            "h"]
POSITION = {t: i + 1 for i, t in enumerate(ALPHABET)}
_TOK = re.compile("(" + "|".join(re.escape(t) for t in
                    sorted(ALPHABET, key=len, reverse=True)) + ")")
def pos_sum(word):
    w = unicodedata.normalize("NFC", word.lower())
    w = "".join(ch for ch in w if unicodedata.category(ch) != "Mn"
                or ch in "̄́̌")
    w = w.replace("ii", "y").replace("uu", "w")
    toks = _TOK.findall(w)
    if "".join(toks) != w:
        return None
    return [POSITION[t] for t in toks], sum(POSITION[t] for t in toks)
haoma = pos_sum("haoma"); gatha = pos_sum("gāθā")
ahura = pos_sum("ahura"); mazda = pos_sum("mazdā")
angra = pos_sum("aŋra"); mainyu = pos_sum("mainiiu"); vohu = pos_sum("vohu")
phrase_am = ahura[1] + mazda[1]; phrase_agm = angra[1] + mainyu[1]
check("C4 DERIVED-bank seats recomputed (HAOMA; GATHA; the 202 agreement)",
      len(ALPHABET) == 45 and len(set(ALPHABET)) == 45
      and haoma[1] == 89 and gatha[1] == 43
      and phrase_am == 202 and phrase_agm == 202
      and mazda[1] == vohu[1] == 103,
      f"table re-entered: {len(ALPHABET)} seats, {len(set(ALPHABET))} distinct; "
      f"HAOMA addends {haoma[0]} = {haoma[1]} (seated 89, DERIVED); "
      f"GATHA addends {gatha[0]} = {gatha[1]} (seated 43, DERIVED); "
      f"AHURA MAZDA = AHURA {ahura[1]} + MAZDA {mazda[1]} = {phrase_am}; "
      f"ANGRA MAINYU = ANGRA {angra[1]} + MAINYU {mainyu[1]} = {phrase_agm} "
      f"— the internal agreement 202 = 202 recomputed exact; "
      f"MAZDA = VOHU = {mazda[1]} (seated 103)")

# --- C5: the BUILT seats verified as printed (legs re-read from
# the run JSONs; the battery's prints verified, not re-judged).
lat = json.loads((HERE / "abc_results_latin_filter.json").read_text(encoding="utf-8"))
a1 = json.loads((HERE / "abc_results_arm1_order.json").read_text(encoding="utf-8"))
def legs(d, unit):
    u = next(x for x in d["units"] if x["unit"] == unit)
    return (u["distribution"]["test3"], u["distribution"]["tvd"],
            u["key_verdict"], u["phrases_verdict"], u["built"])
FRAG = "Fragments (Fr seats + scraps)"; MINOR = "Minor texts (H, Aog, AZ, Vyt)"
built_legs = [("Latin-filter / Fragments", legs(lat, FRAG)),
              ("ARM 1 / Minor texts", legs(a1, MINOR)),
              ("ARM 1 / Fragments", legs(a1, FRAG))]
whole = [u for d in (lat, a1) for u in d["units"]
         if u["unit"] not in (FRAG, MINOR)]
whole_ok = all(u["distribution"]["test3"] == "AVESTAN FREQUENCY" for u in whole)
max_tvd = max(u["distribution"]["tvd"] for u in whole)
max_unit = max(whole, key=lambda u: u["distribution"]["tvd"])
check("C5 the three scoped BUILT seats verified as printed",
      all(l[0] == "NOT AVESTAN FREQUENCY" and l[2] == "KEY HOLDS"
          and l[3] == "MUSICAL PHRASE" and l[4] is True for _, l in built_legs)
      and lat["built_units"] == [FRAG] and a1["built_units"] == [MINOR, FRAG]
      and whole_ok and abs(max_tvd - 0.0993) < 1e-9,
      "; ".join(f"{n}: NOTFREQ tvd={l[1]} / {l[2]} / {l[3]} / built={l[4]}"
                for n, l in built_legs) +
      f"; whole books (8 units x 2 readings = {len(whole)} unit-readings) "
      f"all AVESTAN FREQUENCY={whole_ok}; largest whole-book TVD="
      f"{max_tvd} ({max_unit['unit']}, ARM 1 — 0.0007 under the 0.10 "
      f"floor, as printed). The prints verify; the finding is not "
      f"re-judged here — the Deep Dive judges")

# --- C6: HYBRID accounting (52 + 28 = 80).
appendix = (HERE / "survivor_appendix.md").read_text(encoding="utf-8")
n_app = appendix.count("SURVIVOR [")
tot6 = len(lat["survivors"]) + len(a1["survivors"])
check("C6 HYBRID accounting (52 + 28 = 80)",
      (len(lat["survivors"]), len(a1["survivors"])) == (52, 28)
      and tot6 == 80 and n_app == 80,
      f"latin_filter={len(lat['survivors'])}, arm1_order={len(a1['survivors'])}; "
      f"total={tot6}; appendix SURVIVOR lines={n_app}; Strand B accounting: "
      f"all 80 HYBRID-decomposed, RESIDUE: none (carried, not re-judged)")

# --- C7: date-face census.
face = "Dies Martis, Sol in Sagittario, Anno V:xii e.n."
docs = ["CLAIMS-FROZEN.md", "MAGVS-AUDIT.md", "CORPUS-SEAT.md",
        "PONTIFEX-WEIGHING.md", "ABC-ANALYSIS.md"]
missing = [d for d in docs if face not in (HERE / d).read_text(encoding="utf-8")]
check("C7 date face on Strand A/B documents", not missing,
      f"face '{face}' present in {len(docs)-len(missing)}/{len(docs)} documents"
      + (f"; absent: {missing}" if missing else ""))

# --- C8: the battery's table is the printed table; ARM 2 NOT-SEATED.
bat = (HERE / "avestan_abc_battery.py").read_text(encoding="utf-8")
pon = (HERE / "pontifex_weighing.py").read_text(encoding="utf-8")
def table_of(src, var):
    m = re.search(rf"{var} = \[(.*?)\]", src, re.S)
    if not m: return []
    return [t.encode("utf-8").decode("unicode_escape") if "\\u" in t else t
            for t in re.findall(r'"([^"]+)"', m.group(1))]
bat_t, pon_t = table_of(bat, "ALPHABET"), table_of(pon, "ALPHABET")
arm2 = json.loads((HERE / "abc_results_arm2_value.json").read_text(encoding="utf-8"))
check("C8 battery table == printed alphabet table; ARM 2 seat",
      bat_t == ALPHABET and pon_t == ALPHABET
      and arm2.get("status") == "NOT-SEATED",
      f"battery ALPHABET (45) == re-entered table={bat_t == ALPHABET}; "
      f"pontifex ALPHABET (45) == re-entered table={pon_t == ALPHABET} — "
      f"the streams were built from the printed table, verified; ARM 2 "
      f"JSON status={arm2.get('status')!r} (seated NOT-SEATED per Assignment "
      f"SV — never run, never forced)")

# --- C9: plate seated and hashed.
plate = HERE / "plates" / "PLATE-I-LOSS-CENSUS-ABC.png"
pb = plate.read_bytes() if plate.exists() else b""
check("C9 plate seated and hashed",
      plate.exists() and len(pb) > 0,
      f"plates/PLATE-I-LOSS-CENSUS-ABC.png — {len(pb)} bytes, "
      f"SHA-256 {sha(pb) if pb else 'ABSENT'}")

npass = sum(1 for _, r, _ in results if r == "PASS")
print(f"\nVESTIGATOR CHECKS: {npass}/{len(results)} PASS")
sys.exit(0 if npass == len(results) else 1)

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
