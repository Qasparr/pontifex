#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
STRIKE_EXPANDED.PY -- frozen courts, Design I/II, original/expanded
===================================================================
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXI day of December, Dies Lunae, Sol in Capricorn,
Anno V:xii e.n. (2026 e.v.)
Classification: Enterprise - Educational - Research & Development
Method of Science, Aim of Religion
Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

MECHANISM: the eight strikes enumerated in DESIGN-FREEZE.md VI,
run once: per tongue, Design I and Design II arms, each on the
original unit seat of record and on the expanded seat (Ojibwe
+tatoeba-oji-112 CC BY; Mohawk +hale1883-canienega-oratory PD,
transliteration declared and counted). Courts imported from
battery_native.court -- never copied, criteria byte-unchanged
(NOT-frequency TVD>=0.10 vs pooled-other same tongue; KEY modal
>=20%, segment agreement >=2/3 over 4 quarters, tonal >=50%,
TVD>=0.05; phrase overlapping 8-note gram >=3x; BUILT iff the
conjunction fires in ONE unit). Roundtrip asserted exact per
unit before courts run; foreign counted per unit, never sounded.
Diagnostics beside, never gating: chair-level TVD ceiling (the
bound no pitch mapping of the same chairs can exceed), pooling
loss per design, phrase-boundary gram accounting, controls
seed 777.
DOCTRINE: NA-09 -- design, units, exclusions, and normalization
froze in DESIGN-FREEZE.md before this file ran. A scoped BUILT
fires catch-law dissection (top gram decoded to chairs, foreign
accounted, margins printed), never self-promotion. UNBUILT
prints plain. Nothing struck, nothing vanished: Design I
original re-strike must reproduce the record, and the audit
prints whether it did.
Inputs: ojibwe-mohawk-corpus units of record; Tatoeba oji
derived sentences; Hale 1883 Canienega span; fetched Claus
1786 / Prayer 1787 (NOT-SEATED seat, hashed and audited here).
Processes: segment/transliterate -> tokenize -> roundtrip assert
-> pitch stream -> frozen courts -> margins/nearest/diagnostics.
Outputs: audit.json beside this file; summary printed.
Tolerances: thresholds byte-same; roundtrip exact 100%.
93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

import collections
import hashlib
import json
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
RESEARCH = HERE.parents[1]
LEG = RESEARCH / "native-arms-north-america"
CORPUS = RESEARCH / "ojibwe-mohawk-corpus"
sys.path.insert(0, str(LEG))
sys.path.insert(0, str(CORPUS))
sys.path.insert(0, str(HERE))
import battery_native          # court() = the frozen courts
import mohawk_native_arm
import ojibwe_native_arm
import strike_battery          # unit loaders of record, reused
import phrase_segmenter
from second_design_arms import MOHAWK_II, OJIBWE_II

ARMS = {
    "ojibwe": {"design-i": ojibwe_native_arm.ARM,
               "design-ii": OJIBWE_II},
    "mohawk": {"design-i": mohawk_native_arm.ARM,
               "design-ii": MOHAWK_II},
}


def expanded_units():
    """Unit seats frozen in DESIGN-FREEZE.md III.

    MECHANISM: original units imported from strike_battery
    (loaders of record, source order preserved); one expansion
    unit appended per tongue. DOCTRINE: appending, never
    re-grouping -- the original seat stands untouched inside
    the expanded battery so the parting is measurable.
    """
    oj = [(label, text) for label, text, _ in
          strike_battery.ojibwe_units()]
    tatoeba = (CORPUS / "ojibwe" / "derived"
               / "tatoeba-oji-sentences.txt").read_text(
                   encoding="utf-8")
    assert len([l for l in tatoeba.splitlines() if l.strip()]) \
        == 112
    oj_exp = oj + [("tatoeba-oji-112", tatoeba)]

    moh_units, _audit = strike_battery.mohawk_units()
    moh = [(label, text) for label, text, _ in moh_units]
    hale_text, hale_audit = phrase_segmenter.hale_canienega(
        CORPUS / "mohawk" / "raw" / "cihm_06388_djvu.txt")
    hale_tr, hale_counts = phrase_segmenter.transliterate_hale(
        hale_text)
    moh_exp = moh + [("hale1883-canienega-oratory", hale_tr)]
    meta = {"hale_segmentation_audit": hale_audit,
            "hale_transliteration_counts": hale_counts}
    return {"ojibwe": (oj, oj_exp), "mohawk": (moh, moh_exp)}, meta


def chair_ceiling(chair_seqs):
    """Chair-distribution TVD vs pooled-other, per unit.

    MECHANISM: same TVD form as the frozen court, computed on
    chairs instead of pitch classes. DOCTRINE: pitch pooling is
    a coarsening of the chair distribution, and coarsening can
    only shrink TVD -- so this is a ceiling every design of
    these chairs answers to, present and future. Printed so
    the next builder knows if the road is mapping or corpus.
    """
    counters = [(label, collections.Counter(chairs), len(chairs))
                for label, chairs in chair_seqs]
    rows = {}
    for i, (label, counts, n) in enumerate(counters):
        other = collections.Counter()
        for j, (_, c2, _) in enumerate(counters):
            if j != i:
                other.update(c2)
        total = sum(other.values())
        keys = set(counts) | set(other)
        rows[label] = round(sum(
            abs(counts.get(k, 0) / n - other.get(k, 0) / total)
            for k in keys) / 2, 4)
    return rows


def strike(arm, units):
    """One frozen battery: roundtrip first, courts imported."""
    assert len(units) >= 2, "pooled-other reference needs >=2"
    streams, chair_seqs, meta = [], [], {}
    for label, text in units:
        tok = arm.tokenize(text)
        chairs = arm.chairs_of(tok["phrases"])
        abc, _ = arm.encode(text)
        exact = arm.chairs_of(arm.decode(abc)) == chairs
        assert exact, f"{arm.name}/{label} roundtrip not exact"
        assert chairs, f"{arm.name}/{label} empty unit"
        streams.append((label, "".join(
            arm.pitch_class(c) for c in chairs)))
        chair_seqs.append((label, chairs))
        meta[label] = {
            "notes": len(chairs),
            "chairs_present": sorted(set(chairs)),
            "foreign": dict(tok["foreign"].most_common()),
            "foreign_total": sum(tok["foreign"].values()),
            "roundtrip_exact": exact}
    result = {"arm": arm.name, "instrument": "BUILT",
              "chairs_seated": len(arm.chairs),
              "units": len(units),
              **battery_native.court(streams)}
    ceiling = chair_ceiling(chair_seqs)
    for row in result["rows"]:
        row["margins"] = {
            "tvd_over_0.10": round(row["tvd"] - 0.10, 4),
            "tvd_over_0.05": round(row["tvd"] - 0.05, 4),
            "modal_pct_over_20": round(row["modal_pct"] - 20, 1),
            "seg_agree_pct_over_66.7": round(
                row["seg_agree_pct"] - 200 / 3, 1),
            "tonal_pct_over_50": round(row["tonal_pct"] - 50, 1),
            "top8_n_over_3": row["top8_n"] - 3}
        row["legs"] = {"not_frequency": row["not_frequency"],
                       "key": row["key"], "phrase": row["phrase"]}
        row["chair_tvd_ceiling"] = ceiling[row["unit"]]
        row["pooling_loss"] = round(
            ceiling[row["unit"]] - row["tvd"], 4)

    def closeness(row):
        # MECHANISM: most legs, then closest failed-leg ratio --
        # the nearest-seat law of the strike of record.
        ratios = [row["tvd"] / 0.10,
                  min(row["modal_pct"] / 20,
                      row["seg_agree_pct"] / (200 / 3),
                      row["tonal_pct"] / 50, row["tvd"] / 0.05),
                  row["top8_n"] / 3]
        return (sum(row["legs"].values()), min(ratios))

    ranked = sorted(result["rows"], key=closeness, reverse=True)
    result["nearest"] = [{
        "unit": r["unit"], "notes": r["notes"], "legs": r["legs"],
        "tvd": r["tvd"], "chair_tvd_ceiling":
        r["chair_tvd_ceiling"], "modal": r["modal"],
        "modal_pct": r["modal_pct"],
        "seg_agree_pct": r["seg_agree_pct"],
        "tonal_pct": r["tonal_pct"], "top8": r["top8"],
        "top8_n": r["top8_n"], "margins": r["margins"]}
        for r in ranked[:6]]
    # Catch-law dissection data for any built unit (SPEC II.5).
    dissection, stream_of = {}, dict(streams)
    chairs_of = dict(chair_seqs)
    for label in result["built_units"]:
        row = next(r for r in result["rows"]
                   if r["unit"] == label)
        stream, chairs = stream_of[label], chairs_of[label]
        pos = [i for i in range(len(stream) - 7)
               if stream[i:i + 8] == row["top8"]]
        dissection[label] = {
            "top8": row["top8"], "top8_n": row["top8_n"],
            "positions": pos,
            "chair_contexts": [
                "".join(chairs[max(0, i - 8):i + 16])
                for i in pos[:12]],
            "foreign_total": meta[label]["foreign_total"],
            "notes": row["notes"]}
    result["catch_dissection"] = dissection
    # Controls seed 777, beside the courts, never gating.
    pooled = "".join(s for _, s in streams)
    ref = {L: pooled.count(L) / len(pooled) for L in "ABCDEFG"}
    rng, ctrl = random.Random(777), []
    for _ in range(10):
        sh = list(pooled)
        rng.shuffle(sh)
        ctrl.append(round(battery_native._tvd(
            "".join(sh[:20000]), ref), 4))
    result["controls_tvd_seed777"] = ctrl
    result["unit_meta"] = meta
    result["foreign_total"] = sum(
        m["foreign_total"] for m in meta.values())
    result["roundtrip_exact_units"] = sum(
        m["roundtrip_exact"] for m in meta.values())
    result["phrase_diagnostics"] = \
        phrase_segmenter.phrase_diagnostics(arm, units)
    return result


def fetched_not_seated():
    """Hash-audit the fetched PD expansions held NOT-SEATED.

    DOCTRINE: a road implemented to the fetch seat prints its
    evidence -- identifier, licence seat, size, hash -- and its
    lift, instead of vanishing (DESIGN-FREEZE III).
    """
    out = {}
    for name, ident in (
            ("claus1786-primer_djvu.txt",
             "archive.org primerforuseofmo00clau (1786, PD)"),
            ("prayer1787-mohawk_djvu.txt",
             "archive.org neyakaweayondere01chur (1787, PD)"),
            ("tatoeba-oji_sentences.tsv.bz2",
             "Tatoeba oji export (CC BY 2.0 FR), 112 sentences"),
            ("tatoeba-moh_sentences.tsv.bz2",
             "Tatoeba moh export (CC BY 2.0 FR), 75 sentences")):
        data = (HERE / "raw" / name).read_bytes()
        out[name] = {"source": ident, "bytes": len(data),
                     "sha256": hashlib.sha256(data).hexdigest()}
    return out


def main():
    seats, meta = expanded_units()
    audit = {
        "spec": "DESIGN-FREEZE.md frozen before the run; "
                "battery_native.court() imported, criteria "
                "byte-unchanged",
        "expansion_meta": meta,
        "fetched": fetched_not_seated(),
        "batteries": {}}
    for tongue in ("ojibwe", "mohawk"):
        original, expanded = seats[tongue]
        for design in ("design-i", "design-ii"):
            for seat_name, units in (("original", original),
                                     ("expanded", expanded)):
                key = f"{tongue}/{design}/{seat_name}"
                r = strike(ARMS[tongue][design], units)
                audit["batteries"][key] = r
                print(f"{key}: verdict={r['verdict']} "
                      f"units={r['units']} notes={r['notes']} "
                      f"pct={r['pct']} max_tvd={r['max_tvd']} "
                      f"notfreq={r['not_frequency_units']} "
                      f"key={r['key_units']} "
                      f"phrase={r['phrase_units']} "
                      f"built={r['built_units']} "
                      f"foreign={r['foreign_total']} "
                      f"roundtrip="
                      f"{r['roundtrip_exact_units']}/{r['units']}")
                for n in r["nearest"][:3]:
                    print("  nearest", n)
    # Record-reproduction check: Design I original must match
    # the battery of record, or the parting prints loud.
    record = json.loads((CORPUS / "battery-results.json")
                        .read_text(encoding="utf-8"))
    checks = {}
    for tongue in ("ojibwe", "mohawk"):
        mine = audit["batteries"][f"{tongue}/design-i/original"]
        rec = record[tongue]
        checks[tongue] = {
            field: (mine[field], rec[field],
                    mine[field] == rec[field])
            for field in ("notes", "max_tvd",
                          "not_frequency_units", "key_units",
                          "phrase_units", "built_units",
                          "verdict", "foreign_total")}
    audit["record_reproduction"] = checks
    print("record reproduction",
          {t: all(v[2] for v in c.values())
           for t, c in checks.items()})
    path = HERE / "audit.json"
    path.write_text(json.dumps(audit, indent=2,
                               ensure_ascii=False),
                    encoding="utf-8")
    print("wrote", path)


if __name__ == "__main__":
    main()
# 93 -- Live, Love, and let Love, Live.
