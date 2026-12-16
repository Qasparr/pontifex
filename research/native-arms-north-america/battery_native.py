#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
BATTERY_NATIVE.PY -- frozen courts re-struck on the native arms
===============================================================
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XVI day of December, Dies Mercurii, Sol in Sagittarius,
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

MECHANISM: identical courts to the Aymara native battery and the
leg audits -- NOT-frequency TVD>=0.10 vs pooled-other; KEY modal
>=20%, segment agreement >=2/3 (4 segments), tonal concentration
>=50%, TVD>=0.05; phrase 8-note gram >=3x; BUILT iff conjunction
in one unit -- applied to each native arm's pitch-class stream.
Criteria frozen before the run; no threshold moves for any tongue.
DOCTRINE: instrument BUILT is not composition BUILT. A BUILT here
fires Deep Dive, never self-promotion; UNBUILT parts instrument
from composition, neither vanishes. Ojibwe/Mohawk composition
court NOT-SEATED (word seats only): reasoning/proof/lift printed
in the JSON seat, gate with proof or it prints CLAIM.
Inputs: corpora_native units + 12 arms. Processes: tokenize,
pitch-class stream, three courts, stats, samples.
Outputs: battery-native.json, stats-witness.json, sample-*.abc.
Tolerances: roundtrip exact asserted per unit before courts run.
93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

import collections
import json
import pathlib

import cherokee_native_arm
import corpora_native
import dine_native_arm
import haida_native_arm
import inuit_native_arm
import kiche_native_arm
import lakota_native_arm
import mikmaq_native_arm
import mohawk_native_arm
import nahuatl_native_arm
import ojibwe_native_arm
import tlingit_native_arm

HERE = pathlib.Path(__file__).resolve().parent
NOTES = "ABCDEFG"
FIFTH = dict(zip(NOTES, "EFGABCD"))

ARMS = {
    "cherokee": cherokee_native_arm.ARM,
    "dine": dine_native_arm.ARM,
    "ojibwe": ojibwe_native_arm.ARM,
    "mohawk": mohawk_native_arm.ARM,
    "inuit-ike": inuit_native_arm.ARM_IKE,
    "inuit-kal": inuit_native_arm.ARM_KAL,
    "lakota": lakota_native_arm.ARM,
    "kiche": kiche_native_arm.ARM,
    "nahuatl": nahuatl_native_arm.ARM,
    "tlingit": tlingit_native_arm.ARM,
    "haida": haida_native_arm.ARM,
    "mikmaq": mikmaq_native_arm.ARM,
}


def _tvd(stream, ref):
    counts = collections.Counter(stream)
    n = len(stream) or 1
    return sum(abs(counts.get(L, 0) / n - ref[L]) for L in NOTES) / 2


def court(units):
    """Frozen three courts on pitch-class streams [(label, stream)]."""
    rows, built = [], []
    for idx, (label, stream) in enumerate(units):
        other = collections.Counter()
        for j, (_, s2) in enumerate(units):
            if j != idx:
                other.update(s2)
        total_other = sum(other.values()) or 1
        ref = {L: other.get(L, 0) / total_other for L in NOTES}
        dist = _tvd(stream, ref)
        segs = [stream[i * len(stream) // 4:(i + 1) * len(stream) // 4]
                for i in range(4)]
        counts = collections.Counter(stream)
        mode, mode_n = counts.most_common(1)[0]
        share = mode_n / len(stream)
        agree = sum(1 for seg in segs if seg and
                    collections.Counter(seg).most_common(1)[0][0]
                    == mode) / 4
        devs = {L: counts.get(L, 0) / len(stream) - ref[L]
                for L in NOTES}
        pos = sum(max(0, x) for x in devs.values())
        tonal = ((max(0, devs[mode]) + max(0, devs[FIFTH[mode]]))
                 / pos if pos else 0)
        key = (share >= 0.20 and agree >= 2 / 3 and tonal >= 0.50
               and dist >= 0.05)
        grams = collections.Counter(
            stream[i:i + 8] for i in range(len(stream) - 7))
        top = grams.most_common(1)[0] if grams else ("", 0)
        phrase, not_freq = top[1] >= 3, dist >= 0.10
        if not_freq and key and phrase:
            built.append(label)
        rows.append({"unit": label, "notes": len(stream),
                     "tvd": round(dist, 4),
                     "not_frequency": not_freq, "key": key,
                     "modal": mode, "modal_pct": round(100 * share, 1),
                     "seg_agree_pct": round(100 * agree, 1),
                     "tonal_pct": round(100 * tonal, 1),
                     "phrase": phrase, "top8": top[0],
                     "top8_n": top[1]})
    pooled = collections.Counter("".join(s for _, s in units))
    total = sum(pooled.values())
    return {"notes": total,
            "pct": {L: round(100 * pooled.get(L, 0) / total, 1)
                    for L in NOTES},
            "max_tvd": max(r["tvd"] for r in rows),
            "not_frequency_units":
                sum(r["not_frequency"] for r in rows),
            "key_units": sum(r["key"] for r in rows),
            "phrase_units": sum(r["phrase"] for r in rows),
            "built_units": built,
            "verdict": "BUILT" if built else "UNBUILT",
            "rows": rows}


def main():
    units_by_tongue = corpora_native.all_units()
    battery, stats = {}, {}
    for name, arm in ARMS.items():
        if name in ("ojibwe", "mohawk"):
            words = (corpora_native.OJIBWE_WORDS if name == "ojibwe"
                     else corpora_native.MOHAWK_WORDS)
            text = "\n".join(words)
            battery[name] = {
                "verdict": "NOT-SEATED",
                "reasoning": "leg seats word lists only, no native "
                             "running-text corpus to court",
                "proof": "haudenosaunee-anishinaabe CORPUS-SEAT: "
                         "Parker 1916 English + dictionary alphabet "
                         "seat; ABC-ANALYSIS word seats only",
                "lift": "holder-published / openly licensed native "
                        "text corpus seated whole",
                "instrument": "BUILT",
                "chairs_seated": len(arm.chairs)}
            stats[name] = arm.stats(text, title=f"{name} word seats")
            sample_text, sample_title = text, f"{name} word seats"
        else:
            units = units_by_tongue[name]
            streams, pooled_text = [], []
            for label, text in units:
                tok = arm.tokenize(text)
                chairs = arm.chairs_of(tok["phrases"])
                abc, _ = arm.encode(text)
                assert arm.chairs_of(arm.decode(abc)) == chairs, \
                    f"{name}/{label} roundtrip not exact"
                streams.append((label, "".join(
                    arm.pitch_class(c) for c in chairs)))
                pooled_text.append(text)
            battery[name] = {"arm": "native-phonology",
                             "instrument": "BUILT",
                             "chairs_seated": len(arm.chairs),
                             **court(streams)}
            stats[name] = arm.stats("\n".join(pooled_text),
                                    title=f"{name} witness pooled")
            first = units[0][1]
            sample_text = " ".join(first.split()[:60])[:600]
            sample_title = f"{units[0][0]} -- {name} native arm"
        abc, _ = arm.encode(sample_text, title=sample_title)
        (HERE / f"sample-{name}.abc").write_text(abc,
                                                 encoding="utf-8")
        verdict = battery[name]["verdict"]
        notes = battery[name].get("notes", stats[name]["notes"])
        print(f"{name:12s} instrument BUILT chairs="
              f"{len(arm.chairs):3d} notes={notes:7d} "
              f"composition {verdict} "
              f"roundtrip {stats[name]['roundtrip_exact_percent']}% "
              f"foreign {stats[name]['foreign_total']}")
    (HERE / "battery-native.json").write_text(
        json.dumps(battery, indent=2, ensure_ascii=False))
    (HERE / "stats-witness.json").write_text(
        json.dumps(stats, indent=2, ensure_ascii=False))
    print("wrote battery-native.json stats-witness.json samples")


if __name__ == "__main__":
    main()
# 93 -- Live, Love, and let Love, Live.
