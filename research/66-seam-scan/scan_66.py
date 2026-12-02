#!/usr/bin/env python3
# =============================================================================
# scan_66.py — THE 66-SEAM SCAN: the other direction. The annex carried a
# fixed concept set across the tongues hunting bridges; this scan starts
# from the 66 themselves — the Family-66 branch pairings — and works seam
# by seam, every term weighed in its own tongue by script, rinse and
# repeat until a full pass adds nothing. Synergy not argument: no branch
# is ranked against another; a seam that does not match is an isolate
# finding under the founder's foreign-bank ruling (2026-12-01 18:22 EST),
# never a failure.
#
# Epigraph: "Now go in the other direction and scan with all 66 in their
# own tongues check the symmetrical seams for a match and rinse and
# repeat. Synergy not argument" — the founder, 2026-12-01 19:06 EST.
#
# 93.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# Written I day of December, Anno V:xii e.n. (2026 e.v.), under the
# Method of Science, Aim of Religion: Scientific Illuminism.
#
# SCIENTIFIC ILLUMINISM — hypothesis → method → observation → result:
#   Hypothesis: the record's seated terms, scanned branch by branch in
#     their own tongues, will re-find the annex's bridges at their seams
#     (the controls), seat a small number of further matches at the
#     order chance predicts, and leave most branches spine-only — the
#     777 seating the one seam the architecture itself built.
#   Method:    the corpus is built ONLY from the record (annex rows,
#     the Family-66 files, the Japanese bridge register, the founding
#     head, the Unity/War ledger, the Greek register) and every price
#     is RECOMPUTED here by the pontifex instruments — a number this
#     script does not strike is not in the scan. Parted spellings are
#     excluded from the hunt and counted. The iteration runs to
#     closure (velocity zero AND no synapse weight change; the later
#     of the two closures governs).
#   Observation: printed by this script into scan_results.json.
#   Result:    THE-66-SEAM-SCAN's tables are this script's output.
#
# MECHANISM: strike() is imported from the annex's own weighing seat
#   (weigh_annex.py) so the scan and the annex price by one road.
#   Entry identity = (tongue, bank, concept, word). Latin carries two
#   seated banks (ordinal, Agrippa) and two dresses (classical,
#   modern); each weighing is its own entry; a match never pairs two
#   entries of the same tongue.
#
# DOCTRINE: the scan SEATS NOTHING. Matches are findings at their
#   tiers. Value-seam hits are hypothesis-tier by construction.
#   Momentum and synapses (the founder's additions, 2026-12-01
#   19:08 EST) are DESK CONSTRUCTIONS at CONSTRUCTED tier: they steer
#   the search and print its trace; they never mint a match.
#
# 93 — Live, Love, and let Love, Live.
# =============================================================================

"""Run the 66-seam scan: corpus, Checks 1–3, rinse-and-repeat closure."""

import importlib.util
import json
import sys
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

HOME = Path.home()
sys.path.insert(0, str(HOME / "workspace" / "pontifex"))
import pontifex  # noqa: E402
from pontifex import numerals  # noqa: E402

HERE = Path(__file__).resolve().parent
ANNEX = HOME / "workspace/pontifex/research/euler-helix-annex/weigh_annex_output.json"
F66 = HOME / "workspace/your_files/lex-stellarrvm-family-66-CORRECTED.json"
BRANCH_DIR = HOME / "workspace/pontifex/fonts/lex-stellarrvm-family-66/branches"

# MECHANISM: the annex's strike() is the one weighing road.
_spec = importlib.util.spec_from_file_location(
    "weigh_annex", str(ANNEX.parent / "weigh_annex.py"))
_wa = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_wa)
strike = _wa.strike

TONGUES = ["Greek", "Hebrew", "Arabic", "Latin", "Japanese", "Ge'ez",
           "Armenian", "Coptic", "Georgian", "Cyrillic", "Glagolitic",
           "Korean"]
# The one bank/door of first resort per tongue (the annex's frame);
# Latin's second bank enters as its own entries, flagged.
PRIMARY = {
    "Greek": ("greek", None), "Hebrew": ("hebrew", None),
    "Arabic": ("arabic_abjad", None), "Latin": ("latin_ordinal", None),
    "Armenian": ("armenian", None), "Coptic": ("coptic", None),
    "Georgian": ("georgian", None), "Cyrillic": ("cyrillic", None),
    "Glagolitic": ("glagolitic", None), "Ge'ez": ("geez", "geez"),
    "Japanese": ("kana", "kana"), "Korean": ("hangul", "hangul"),
}


def norm_concept(c):
    """Annex concept labels → the scan's concept: strip the second-bank
    asterisk and the variant parentheses (the variant rides as a note)."""
    c = c.rstrip("*")
    if " (" in c:
        c = c.split(" (")[0]
    return c


def build_corpus():
    """Every entry: tongue, concept, word, bank, door, tier, source,
    value (recomputed), entire, silent letters, breakdown values."""
    entries = []

    def add(tongue, concept, word, bank, door, tier, source,
            value=None, basis=None):
        if value is None:
            value, bd, silent = strike(word, bank, door)
            seq = [v for _c, v in bd]
        else:  # a seated reading (the 777 numeral seats) — no strike
            bd, silent, seq = [], [], []
        entries.append({
            "tongue": tongue, "concept": concept, "word": word,
            "bank": bank, "door": door, "tier": tier, "source": source,
            "value": value, "entire": not silent, "silent": silent,
            "seq": seq, "basis": basis,
        })

    # --- (a) the annex rows, recomputed --------------------------------
    annex = json.loads(ANNEX.read_text(encoding="utf-8"))
    for r in annex["rows"]:
        tongue = r["tongue"].rstrip("*")
        add(tongue, norm_concept(r["concept"]), r["word"], r["bank"],
            r["door"], r["tier"], "Euler–Helix Annex (2026-12-01)")
        e = entries[-1]
        assert e["value"] == r["value"], (e, r)  # recomputation audit
        assert e["entire"] == r["entire"], (e, r)

    # --- (b) the Family-66 777 spellings -------------------------------
    f66 = json.loads(F66.read_text(encoding="utf-8"))
    for t in f66["tongues_12"]:
        tongue, word = t["tongue"], t["777_fill"]
        bank, door = PRIMARY[tongue]
        if tongue == "Latin":
            v = numerals.parse(word)  # the native numeral reading
            add(tongue, "777", word, "roman_numerals (reader)", None,
                "SEATED — Family-66 architecture", "Family-66 files",
                value=v, basis="native numeral reading, as seated")
        elif tongue == "Japanese":
            v = pontifex.read_chinese_numerals(word)["value"]
            add(tongue, "777", word, "numeral reader", None,
                "SEATED — Family-66 architecture", "Family-66 files",
                value=v, basis="native numeral reading, as seated "
                               "(the reader seat reads the kanji form)")
        elif tongue == "Ge'ez":
            add(tongue, "777", word, "ethiopic numerals", None,
                "SEATED — Family-66 architecture", "Family-66 files",
                value=777, basis="Ethiopic numeral reading, as filed "
                                 "(no house door prices the numerals)")
        elif tongue == "Korean":
            door_v, _bd, _s = strike(word, bank, door)
            add(tongue, "777", word, "numeral reading", None,
                "SEATED — Family-66 architecture", "Family-66 files",
                value=777, basis="native numeral reading, as seated; "
                                 f"the hangul door prices the syllables "
                                 f"{door_v}, printed beside, not used")
        else:
            add(tongue, "777", word, bank, door,
                "SEATED — Family-66 architecture", "Family-66 files")
            assert entries[-1]["value"] == 777, entries[-1]

    # --- (c) the Japanese bridge register ------------------------------
    for concept, ja, la in [("KANA", "かな", "KANA"),
                            ("YUZU", "ゆず", "YUZU"),
                            ("SHION", "しおん", "SHION")]:
        add("Japanese", concept, ja, "kana", "kana", "DERIVED",
            "Japanese bridge register (2026-11-13)")
        add("Latin", concept, la, "latin_ordinal", None, "DERIVED",
            "Japanese bridge register (2026-11-13)")

    # --- (d) the founding head: the OZ cognate set ---------------------
    for tongue, word in [("Hebrew", "עז"), ("Arabic", "عز"),
                         ("Greek", "οζ"), ("Coptic", "ⲟⲍ")]:
        bank, door = PRIMARY[tongue]
        add(tongue, "OZ", word, bank, door, "ATTESTED",
            "COMMON-LINK / Branch-Offset Register (founding head)")

    # --- (e) the Unity/War ledger: Hebrew + Latin ----------------------
    uw_he = [("UNITY", "אחדות"), ("UNITY", "איחוד"),
             ("HARMONY", "הרמוניה"), ("HARMONY", "התאמה"),
             ("WAR", "מלחמה"), ("WAR", "קרב"),
             ("TRIBE", "שבט"), ("TRIBE", "מטה"),
             ("HUMANITY", "אנושות"), ("HUMANITY", "אנושיות"),
             ("BROTHERHOOD", "אחווה")]
    uw_la = [("UNITY", "VNITAS"), ("HARMONY", "HARMONIA"),
             ("HARMONY", "CONCORDIA"), ("WAR", "BELLVM"),
             ("TRIBE", "TRIBVS"), ("HUMANITY", "HVMANITAS"),
             ("BROTHERHOOD", "FRATERNITAS")]
    for concept, word in uw_he:
        add("Hebrew", concept, word, "hebrew", None, "ATTESTED",
            "Unity/War Terms ledger (2026-10-11, corr. 2026-10-27)")
    for concept, word in uw_la:
        add("Latin", concept, word, "latin_ordinal", None, "ATTESTED",
            "Unity/War Terms ledger (2026-10-11, corr. 2026-10-27)")

    # --- (f) tongue-single seats of record (value/mirror field only) ---
    add("Latin", "AXONEME", "AXONEME", "latin_ordinal", None,
        "ATTESTED", "the bridge doctrine's canonical word")
    add("Greek", "THELEMA", "θέλημα", "greek", None, "ATTESTED",
        "the Greek register ( θέλημα 93 )")
    add("Greek", "AGAPE", "ἀγάπη", "greek", None, "ATTESTED",
        "COMMON-LINK (THELEMA=AGAPE=93, one bank)")
    add("Latin", "VAPOUR", "VAPOUR", "latin_ordinal", None, "DERIVED",
        "Resonantia Greek Register (VAPOUR 93 = θέλημα 93)")

    # --- (g) extension entries (Check 5's priced seats join here) ------
    ext = HERE / "corpus_extension.json"
    if ext.exists():
        for r in json.loads(ext.read_text(encoding="utf-8")):
            add(r["tongue"], r["concept"], r["word"], r["bank"],
                r["door"], r["tier"], r["source"])

    for i, e in enumerate(entries):
        e["id"] = i
    return entries


def branches():
    out = []
    for p in sorted(BRANCH_DIR.glob("BR-*.json")):
        m = json.loads(p.read_text(encoding="utf-8"))
        out.append({"id": m["branch_id"], "a": m["tongue_a"],
                    "b": m["tongue_b"], "status": m["status"]})
    assert len(out) == 66
    return out


# ======================================================================
# THE CHECKS. A match is minted only here, by recomputation.
# ======================================================================

def reversal(entry):
    """The letter-reversal of an entry's spelling, struck by the same
    road. Returns (value, entire, silent). MECHANISM: the string is
    reversed in logical order; final forms, digraph seats and the
    kana long-mark are the order-sensitive seats where reversal can
    part — everywhere else the additive banks are order-invariant by
    construction, and the scan prints that fact rather than dressing
    it as a finding."""
    rev = entry["word"][::-1]
    value, _bd, silent = strike(rev, entry["bank"], entry["door"]) \
        if entry["door"] or entry["bank"] in (
            "greek", "hebrew", "arabic_abjad", "latin_ordinal",
            "agrippa", "armenian", "coptic", "georgian", "cyrillic",
            "glagolitic") else (None, None, ["no-strike"])
    return value, not silent, silent


def seq_symmetry(seq):
    """CONSTRUCTED descriptive statistic (not a match gate): the
    fraction of mirrored position-pairs in the value sequence that
    carry equal values — the sequence's self-symmetry, printed
    beside MIRROR-SEQUENCE hits in the mirrors family's spirit
    (its 0.60 line is a glyph-overlap rule; here it only describes)."""
    n = len(seq)
    if n < 2:
        return 1.0
    pairs = [(seq[i], seq[n - 1 - i]) for i in range(n // 2)]
    return sum(1 for x, y in pairs if x == y) / len(pairs)


def scan(entries, brs):
    hunt = [e for e in entries if e["entire"]]
    parted = [e for e in entries if not e["entire"]]
    by_tongue = defaultdict(list)
    for e in hunt:
        by_tongue[e["tongue"]].append(e)

    # Base rate, annex method extended: pooled value distribution.
    dist = Counter(e["value"] for e in hunt)
    n_pool = sum(dist.values())
    p2 = sum((c / n_pool) ** 2 for c in dist.values())

    results = {}
    synapse = {b["id"]: 0 for b in brs}
    # clusters[branch][value] = set of entry ids (the seam's members)
    clusters = {b["id"]: defaultdict(set) for b in brs}
    pair_register = []          # every verified matched pair, once
    seen_pairs = set()
    reversal_parted = []        # Check 2a findings: reversals that part
    reversal_parted_seen = set()
    cluster_birth = {}          # (branch, value) -> pass first non-empty

    def fire(br_id, ea, eb, check, detail):
        key = (br_id, check, min(ea["id"], eb["id"]),
               max(ea["id"], eb["id"]))
        if key in seen_pairs:
            return False
        seen_pairs.add(key)
        synapse[br_id] += 1
        pair_register.append({
            "branch": br_id, "check": check,
            "a": {k: ea[k] for k in ("tongue", "concept", "word",
                                     "bank", "value", "tier")},
            "b": {k: eb[k] for k in ("tongue", "concept", "word",
                                     "bank", "value", "tier")},
            "value": ea["value"], "detail": detail})
        clusters[br_id][ea["value"]] |= {ea["id"], eb["id"]}
        return True

    def pass_checks(br, targets_first, pass_no):
        """One pass over one branch. targets_first: values to scan
        first (momentum/synapse steering — order only, never a gate).
        Returns (new_pairs, new_members)."""
        A = by_tongue[br["a"]]
        B = by_tongue[br["b"]]
        before_pairs = len(seen_pairs)
        before_members = sum(len(s) for s in clusters[br["id"]].values())
        # CHECK 1 — DIRECT (and its seated spine class).
        for ea in A:
            for eb in B:
                if ea["concept"] == eb["concept"] and \
                        ea["value"] == eb["value"]:
                    cls = "DIRECT-SEATED (the 777 spine)" \
                        if ea["concept"] == "777" else "DIRECT"
                    fire(br["id"], ea, eb, cls,
                         "same concept, both tongues, equal price")
                # CHECK 2b — MIRROR-SEQUENCE across the pair.
                if ea["seq"] and eb["seq"] and \
                        ea["seq"][::-1] == eb["seq"] and \
                        ea["concept"] == eb["concept"]:
                    fire(br["id"], ea, eb, "MIRROR-SEQUENCE",
                         "A's value sequence reversed is B's, letter "
                         "for letter")
                # CHECK 3 — VALUE SEAM (different concepts, equal price).
                if ea["concept"] != eb["concept"] and \
                        ea["value"] == eb["value"]:
                    fire(br["id"], ea, eb, "VALUE",
                         "not translations; equal price (hypothesis "
                         "tier by construction)")
        # CHECK 2a — reversal closure, per entry at this branch: a
        # term whose reversal stays entire and price-equal is its own
        # mirror; it joins its value's cluster IF the seam has one.
        # A reversal that parts is a finding, recorded per branch.
        for e in A + B:
            if e["basis"]:  # seated readings carry no struck reversal
                continue
            rv, rentire, rsil = reversal(e)
            if rentire and rv == e["value"]:
                if clusters[br["id"]].get(e["value"]):
                    clusters[br["id"]][e["value"]] |= {e["id"]}
            elif not rentire:
                key = (br["id"], e["id"])
                if key not in reversal_parted_seen:
                    reversal_parted_seen.add(key)
                    reversal_parted.append({
                        "branch": br["id"], "tongue": e["tongue"],
                        "word": e["word"], "reversed_silent": rsil})
        # RINSE — cluster growth at target values (steering order:
        # fired seams' targets and heavy clusters first).
        targets = sorted(
            (v for v, s in clusters[br["id"]].items() if s),
            key=lambda v: (v not in targets_first,
                           -len(clusters[br["id"]][v])))
        for v in targets:
            for e in A + B:
                if e["value"] == v:
                    clusters[br["id"]][v] |= {e["id"]}
        new_members = sum(len(s) for s in clusters[br["id"]].values()) \
            - before_members
        return len(seen_pairs) - before_pairs, new_members

    passes = []
    prev_weights = dict(synapse)
    pass_no = 0
    while True:
        pass_no += 1
        # Steering: neighbours of fired seams contribute their targets.
        fired_targets = set()
        for b in brs:
            if synapse[b["id"]] > 0:
                fired_targets |= set(clusters[b["id"]].keys())
        total_new_pairs = total_new_members = 0
        order = sorted(brs, key=lambda b: -synapse[b["id"]])
        for br in order:
            np_, nm = pass_checks(br, fired_targets, pass_no)
            total_new_pairs += np_
            total_new_members += nm
        for br in brs:
            for v, s in clusters[br["id"]].items():
                if s and (br["id"], v) not in cluster_birth:
                    cluster_birth[(br["id"], v)] = pass_no
        velocity = total_new_members
        weights_changed = synapse != prev_weights
        passes.append({
            "pass": pass_no, "new_pairs": total_new_pairs,
            "new_members": velocity, "velocity": velocity,
            "weights_changed": weights_changed,
            "synapse_total": sum(synapse.values())})
        prev_weights = dict(synapse)
        if velocity == 0 and not weights_changed:
            closure = (f"closed at pass {pass_no}: velocity zero AND "
                       f"no synapse weight changed in the same pass")
            break
        if pass_no >= 12:  # stated cap; monotone growth ends it first
            closure = f"CAP REACHED at pass {pass_no} (12) — closure " \
                      f"NOT certified"
            break

    # Per-branch results.
    for br in brs:
        A, B = by_tongue[br["a"]], by_tongue[br["b"]]
        pairs = [p for p in pair_register if p["branch"] == br["id"]]
        concepts_a = {e["concept"] for e in A}
        concepts_b = {e["concept"] for e in B}
        results[br["id"]] = {
            "tongues": [br["a"], br["b"]], "status": br["status"],
            "terms_a": len(A), "terms_b": len(B),
            "shared_concepts": sorted(concepts_a & concepts_b),
            "one_side_only": sorted(concepts_a ^ concepts_b),
            "pairs": pairs,
            "counts": Counter(p["check"] for p in pairs),
            "clusters": {str(v): sorted(s)
                         for v, s in clusters[br["id"]].items() if s},
            "momentum": {str(v): len(s) * (len(passes) -
                                           cluster_birth[(br["id"], v)]
                                           + 1)
                         for v, s in clusters[br["id"]].items() if s},
            "synapse_weight": synapse[br["id"]],
            "base_rate_expected": round(len(A) * len(B) * p2, 3),
        }
    return results, passes, pair_register, parted, {
        "pool": n_pool, "sum_p2": p2,
        "distinct_values": len(dist)}, closure, reversal_parted


def main():
    entries = build_corpus()
    brs = branches()
    results, passes, pair_register, parted, base, closure, rev_parted \
        = scan(entries, brs)
    out = {
        "corpus_size": len(entries),
        "corpus_hunt_entire": sum(1 for e in entries if e["entire"]),
        "corpus_parted_excluded": [  # counted, named, never hunted
            {k: e[k] for k in ("tongue", "concept", "word", "bank",
                               "value", "tier", "silent")}
            for e in parted],
        "concepts": sorted({e["concept"] for e in entries}),
        "tongue_single_concepts": sorted(
            c for c in {e["concept"] for e in entries}
            if len({e["tongue"] for e in entries
                    if e["concept"] == c}) == 1),
        "passes": passes,
        "closure": closure,
        "reversal_parted": rev_parted,
        "pair_register": pair_register,
        "branches": results,
        "base_rate": base,
        "corpus": [{k: e[k] for k in
                    ("tongue", "concept", "word", "bank", "door",
                     "tier", "source", "value", "entire", "silent",
                     "seq", "basis")} for e in entries],
    }
    (HERE / "scan_results.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"corpus {len(entries)} entries · hunt-entire "
          f"{out['corpus_hunt_entire']} · parted excluded "
          f"{len(parted)}")
    print(f"passes: {[(p['pass'], p['velocity']) for p in passes]}")
    print(f"total verified pairs: {len(pair_register)}")
    print("controls (the annex's five bridges):")
    want = [(101, "Arabic", "Japanese"), (215, "Greek", "Coptic"),
            (58, "Latin", "Japanese"), (77, "Latin", "Korean"),
            (49, "Arabic", "Korean")]
    for v, ta, tb in want:
        hit = [p for p in pair_register if p["value"] == v and
               {p["a"]["tongue"], p["b"]["tongue"]} == {ta, tb}]
        print(f"  {v} {ta}—{tb}: {'RE-FOUND ' + str(len(hit)) if hit else 'NOT FOUND'}")


if __name__ == "__main__":
    main()
