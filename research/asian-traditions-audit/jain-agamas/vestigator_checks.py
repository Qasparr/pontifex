#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "The Vestigator proves; it does not praise."
#
# VESTIGATOR_CHECKS.PY — Strand C (Verification / Audit, V-11..V-14),
# Source 7 of the Asian Traditions Audit Program: The Jain Agamas.
# Independent recomputations for VESTIGATOR-REPORT.md:
#   C1 Strand A tally from the audit's own tally lists + frozen IDs
#   C2 corpus verification: 5 GRETIL files, bytes, per-file and
#      whole-tree SHA-256, word/segment census by the extraction
#      law re-implemented here; the l = 0 count on the seated
#      stream; the outside-order token counts (s 39, s 14, r 4,
#      h 6); the EMPTY SEAT verified as empty (no Drstivada file)
#   C3 RAW == RECONSTRUCTED: 10 stream files vs abc_results_*.json
#   C4 the three 77 FINDs recomputed independently: USABHA = 77
#      through the DERIVED position bank from the 40-seat table
#      re-entered here; SYADVADA = 77 and PARSVA = 77 through
#      English ordinal; the RSABHA / PARSVA fail-closed verified
#      (unseated letters named); internal agreements 48 / 166
#   C5 census arithmetic: 11+12+6+4+10+2 = 45; the 32 composition
#   C6 HYBRID accounting: 31 + 70 = 101 (JSONs vs appendix)
#   C7 date-face census over this source's documents
#   C8 the battery's varnamala table is the printed table; ARM 2's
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
# any Strand A or B file. The varnamala table, the extraction law
# and the English-ordinal bank are re-entered / re-implemented in
# this script from the published tables — the recomputation does
# not import Strand B's engines, so an engine error cannot certify
# itself. (C8 is the one comparison that reads Strand B's scripts'
# tables against the re-entered table, by design.)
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

# --- C1: tally. Frozen IDs from CLAIMS-FROZEN.md; verdict membership
# from MAGVS-AUDIT.md's own tally lists.
frozen = (HERE / "CLAIMS-FROZEN.md").read_text(encoding="utf-8")
audit = (HERE / "MAGVS-AUDIT.md").read_text(encoding="utf-8")
frozen_ids = sorted(set(re.findall(r"\| (J-\d+) \|", frozen)),
                    key=lambda s: int(s.split("-")[1]))
tally = {}
for verdict in ("VERIFIED", "PARTED", "DESCRIBED", "NOT-SEATED", "FAILS"):
    m = re.search(rf"^- {verdict}: (.+)$", audit, re.M)
    ids = re.findall(r"J-\d+", m.group(1)) if m else []
    tally[verdict] = ids
counts = {k: len(v) for k, v in tally.items()}
all_listed = [i for v in tally.values() for i in v]
check("C1 Strand A tally recomputed",
      len(frozen_ids) == 36 and len(all_listed) == 36
      and sorted(all_listed, key=lambda s: int(s.split("-")[1])) == frozen_ids
      and counts == {"VERIFIED": 16, "PARTED": 16, "DESCRIBED": 3,
                     "NOT-SEATED": 0, "FAILS": 1},
      f"frozen IDs={len(frozen_ids)}; tally lists total={len(all_listed)}; "
      f"counts={counts}; every frozen ID listed exactly once="
      f"{sorted(all_listed, key=lambda s: int(s.split('-')[1])) == frozen_ids}; "
      f"FAILS seat={tally['FAILS']} (seated: J-31, absolute 'Mahavira's very "
      f"words, unchanged'; its pair J-32 bounded form VERIFIED)")

# --- C2: corpus verification. The extraction law re-implemented
# here from CORPUS-SEAT.md SIII / jain_abc_battery.py's printed law:
# cut at the file's final <hr>, strip markup, unescape, split.
SPEC = [("ayarangu", 107185, "0800daacf18d2f71", 9452, 1016),
        ("suyagadu", 96232, "df06bc575d6b308a", 11389, 675),
        ("uttaraju", 254324, "56a6513876805c0b", 29380, 2039),
        ("dasaveyu", 92388, "75127e0f7b8ca94e", 10187, 757),
        ("isibhasu", 112507, "72e4d931d25ebbc8", 11958, 941)]
def extract(path):
    t = path.read_text(encoding="utf-8", errors="ignore")
    if "<hr" in t:
        t = t.split("<hr")[-1]
        t = t[t.index(">") + 1:] if ">" in t else t
    t = re.sub(r"<(style|script)[^>]*>.*?</\1>", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return _html.unescape(t).split()
_MARKER = re.compile(r"\|\|")
def segments(words):
    segs, cur = [], []
    for w in words:
        cur.append(w)
        if _MARKER.search(w) and len(cur) >= 5:
            segs.append(cur); cur = []
        elif len(cur) >= 400:
            segs.append(cur); cur = []
    if cur: segs.append(cur)
    return segs
h = hashlib.sha256(); tot_b = tot_w = 0; rows = []; all_words = []
per_ok = True
for code, exp_b, exp_h, exp_w, exp_s in SPEC:
    p = HERE / "data" / "corpus" / f"{code}.htm"
    b = p.read_bytes(); h.update(b)
    ws = extract(p); ss = segments(ws)
    ok = (len(b) == exp_b and sha(b)[:16] == exp_h
          and len(ws) == exp_w and len(ss) == exp_s)
    per_ok = per_ok and ok
    tot_b += len(b); tot_w += len(ws); all_words += ws
    rows.append(f"{code}: {len(b)}B sha16={sha(b)[:16]} words={len(ws)} segs={len(ss)}")
tree = h.hexdigest()
joined = " ".join(all_words)
lat_count = joined.count("ḷ")
# Outside-order letter tokens, counted as Strand B's tokenizer
# counts them: tokenize each normalized word over the extended
# (Sanskrit-seat) token set and count the four letters.
EXT = ["ś", "ṣ", "ṛ", "ḥ"]
ext_counts = {c: 0 for c in EXT}
for w in all_words:
    nw = unicodedata.normalize("NFC", w.lower()).replace("ṁ", "ṃ")
    for c in EXT:
        ext_counts[c] += nw.count(c)
corpus_files = sorted(p.name for p in (HERE / "data" / "corpus").glob("*"))
empty_ok = len(corpus_files) == 5 and not any(
    "drsti" in n.lower() or "ditthi" in n.lower() for n in corpus_files)
check("C2 corpus verification (files; hashes; census; l=0; empty seat)",
      per_ok and tot_b == 662636 and tot_w == 72366
      and tree == "67ffc18360aca75116e454c476fc03197e287952f5339774535a16bcf9f06bce"
      and lat_count == 0
      and ext_counts == {"ś": 39, "ṣ": 14, "ṛ": 4, "ḥ": 6} and empty_ok,
      "; ".join(rows) +
      f"; totals: bytes={tot_b} (seated 662,636), words={tot_w} (seated 72,366); "
      f"whole-tree SHA-256={tree[:16]}... (seated 67ffc18360aca751...); "
      f"l count on the seated stream={lat_count} (seated 0 — VERIFIED); "
      f"outside-order tokens={ext_counts} (seated s 39, s 14, r 4, h 6); "
      f"EMPTY SEAT: corpus files present={corpus_files} — no Drstivada file "
      f"present; the PASS is the absence, printed as such")

# --- C3: RAW == RECONSTRUCTED on the 10 published streams.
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
check("C3 RAW == RECONSTRUCTED (10 streams vs JSON counts)",
      ok3 and nstreams == 10, "; ".join(detail3) + f"; streams checked={nstreams}/10")

# --- C4: the Pontifex seats recomputed from the 40-seat table
# re-entered here; fail-closed verified; English ordinal recomputed.
VARNAMALA = ["a", "ā", "i", "ī", "u", "ū", "e", "o",
             "k", "kh", "g", "gh", "ṅ", "c", "ch", "j", "jh", "ñ",
             "ṭ", "ṭh", "ḍ", "ḍh", "ṇ", "t", "th", "d", "dh", "n",
             "p", "ph", "b", "bh", "m", "y", "r", "l", "v", "s", "h", "ṃ"]
POSITION = {t: i + 1 for i, t in enumerate(VARNAMALA)}
_TOK = re.compile("(" + "|".join(re.escape(t) for t in
                    sorted(VARNAMALA, key=len, reverse=True)) + ")")
def tokenize(word):
    w = unicodedata.normalize("NFC", word.lower()).replace("ṁ", "ṃ").replace("-", "")
    toks = _TOK.findall(w)
    return toks if "".join(toks) == w else None
def pos_sum(word):
    toks = tokenize(word)
    return None if toks is None else ([POSITION[t] for t in toks],
                                      sum(POSITION[t] for t in toks))
def eng_ord(word):
    base = "".join(ch for ch in unicodedata.normalize("NFD", word)
                   if unicodedata.category(ch) != "Mn").upper()
    letters = [c for c in base if "A" <= c <= "Z"]
    return letters, [ord(c) - 64 for c in letters], sum(ord(c) - 64 for c in letters)
u_add, u_sum = pos_sum("usabha")
r_toks = tokenize("ṛṣabha"); p_toks = tokenize("pārśva")
unseated_r = sorted({c for c in unicodedata.normalize("NFC", "ṛṣabha")
                     if c not in "".join(VARNAMALA) and c not in "abha"})
sy_l, sy_a, sy_s = eng_ord("syādvāda")
pa_l, pa_a, pa_s = eng_ord("pārśva")
jina = pos_sum("jina")[1]; agama = pos_sum("āgama")[1]
anek = pos_sum("anekāntavāda")[1]; syad = pos_sum("syādvāda")[1]
check("C4 the three 77 FINDs recomputed + fail-closed verified",
      len(VARNAMALA) == 40 and len(set(VARNAMALA)) == 40
      and u_sum == 77 and r_toks is None and p_toks is None
      and sy_s == 77 and pa_s == 77
      and jina == agama == 48 and anek == syad == 166,
      f"table re-entered: {len(VARNAMALA)} seats, {len(set(VARNAMALA))} distinct; "
      f"USABHA addends {u_add} = {u_sum} (DERIVED position bank — FIND 1, seated 77); "
      f"RSABHA tokenize={r_toks} — FAILS CLOSED (unseated letters: r U+1E5B, "
      f"s U+1E63 stand outside the Prakrit order); PARSVA tokenize={p_toks} — "
      f"FAILS CLOSED (unseated letter: s U+015B); SYADVADA English ordinal "
      f"letters {sy_l}, addends {sy_a} = {sy_s} (FIND 2, seated 77); PARSVA "
      f"English ordinal letters {pa_l}, addends {pa_a} = {pa_s} (FIND 3, "
      f"seated 77); internal agreements: JINA={jina} = AGAMA={agama} (seated 48); "
      f"ANEKANTAVADA={anek} = SYADVADA={syad} (seated 166)")

# --- C5: census arithmetic, printed as a check.
check("C5 census arithmetic (the counting laws)",
      11 + 12 + 6 + 4 + 10 + 2 == 45 and 11 + 12 + 4 + 4 + 1 == 32,
      "45-count: 11 Angas + 12 Upangas + 6 Chedasutras + 4 Mulasutras + "
      "10 Prakirnakas + 2 Culikasutras = 45 (J-01 VERIFIED); 32-count: "
      "11 + 12 + 4 Cheda + 4 Mula + 1 Avasyaka = 32 (J-03 VERIFIED); "
      "84 (J-02) PARTED — attested in the tradition's accounting, its "
      "enumeration NOT REACHED; the missing 39 are not manufactured "
      "and no arithmetic for the 84 is seated or implied here")

# --- C6: HYBRID accounting (31 + 70 = 101).
lat = json.loads((HERE / "abc_results_latin_filter.json").read_text(encoding="utf-8"))
a1 = json.loads((HERE / "abc_results_arm1_order.json").read_text(encoding="utf-8"))
appendix = (HERE / "survivor_appendix.md").read_text(encoding="utf-8")
n_app = appendix.count("SURVIVOR [")
tot6 = len(lat["survivors"]) + len(a1["survivors"])
check("C6 HYBRID accounting (31 + 70 = 101)",
      (len(lat["survivors"]), len(a1["survivors"])) == (31, 70)
      and tot6 == 101 and n_app == 101
      and all(d["verdict"].startswith("UNBUILT") for d in (lat, a1)),
      f"latin_filter={len(lat['survivors'])}, arm1_order={len(a1['survivors'])}; "
      f"total={tot6}; appendix SURVIVOR lines={n_app}; verdicts both UNBUILT; "
      f"Strand B accounting: all 101 HYBRID-decomposed, RESIDUE: none, "
      f"NO CATCH (carried, not re-judged)")

# --- C7: date-face census.
face = "Dies Martis, Sol in Sagittario, Anno V:xii e.n."
docs = ["CLAIMS-FROZEN.md", "MAGVS-AUDIT.md", "CORPUS-SEAT.md",
        "PONTIFEX-WEIGHING.md", "ABC-ANALYSIS.md"]
missing = [d for d in docs if face not in (HERE / d).read_text(encoding="utf-8")]
check("C7 date face on Strand A/B documents", not missing,
      f"face '{face}' present in {len(docs)-len(missing)}/{len(docs)} documents"
      + (f"; absent: {missing}" if missing else ""))

# --- C8: the battery's table is the printed table; ARM 2 NOT-SEATED.
bat = (HERE / "jain_abc_battery.py").read_text(encoding="utf-8")
pon = (HERE / "pontifex_weighing.py").read_text(encoding="utf-8")
def table_of(src, var):
    m = re.search(rf"{var} = \[(.*?)\]", src, re.S)
    if not m: return []
    # The battery writes its table with \uXXXX escapes; decode them
    # so the comparison is letter against letter, not spelling
    # against letter.
    return [t.encode("utf-8").decode("unicode_escape") if "\\u" in t else t
            for t in re.findall(r'"([^"]+)"', m.group(1))]
bat_t, pon_t = table_of(bat, "VARNAMALA_TOKENS"), table_of(pon, "VARNAMALA")
arm2 = json.loads((HERE / "abc_results_arm2_value.json").read_text(encoding="utf-8"))
check("C8 battery table == printed varnamala table; ARM 2 seat",
      bat_t == VARNAMALA and pon_t == VARNAMALA
      and arm2.get("status") == "NOT-SEATED",
      f"battery VARNAMALA_TOKENS (40) == re-entered table={bat_t == VARNAMALA}; "
      f"pontifex VARNAMALA (40) == re-entered table={pon_t == VARNAMALA} — "
      f"the streams were built from the printed table, verified; ARM 2 "
      f"JSON status={arm2.get('status')!r} (seated NOT-SEATED per Assignment "
      f"SV — never run, never forced)")

# --- C9: plate seated and hashed.
plate = HERE / "plates" / "PLATE-I-CENSUS-LOSS-ABC.png"
pb = plate.read_bytes() if plate.exists() else b""
check("C9 plate seated and hashed",
      plate.exists() and len(pb) > 0,
      f"plates/PLATE-I-CENSUS-LOSS-ABC.png — {len(pb)} bytes, "
      f"SHA-256 {sha(pb) if pb else 'ABSENT'}")

npass = sum(1 for _, r, _ in results if r == "PASS")
print(f"\nVESTIGATOR CHECKS: {npass}/{len(results)} PASS")
sys.exit(0 if npass == len(results) else 1)

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
