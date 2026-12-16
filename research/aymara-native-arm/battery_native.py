#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge."
# BATTERY_NATIVE.PY — re-strike of the Aymara ABC audit courts on
# the built phonology-native arm. MECHANISM: identical courts to
# aymara_abc_battery.py (TVD vs pooled-other floor 0.10; key modal
# >=20%, segment agreement >=2/3, tonal >=50%, TVD >=0.05; phrase
# 8-note gram >=3x; BUILT iff NOT-frequency+KEY+phrase in one
# unit), applied to the native arm's pitch-class stream A-G.
# DOCTRINE: criteria frozen before the run (COURT.md NA-10); a
# BUILT here fires Deep Dive, never self-promotion; UNBUILT here
# parts instrument from composition, never vanishes either.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XVI day of December, Dies Mercurii, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# Wells: Who founder order 2026-12-16; What native arm battery;
# Where ay-witness 12 units; When XVI Dec 2026; Why UNBUILT seat
# built, composition courted separate; How same courts re-struck.
# Inputs witness corpus + native arm. Processes tokenize, pitch-
# class stream, three courts. Outputs battery-native.json.
# Tolerances criteria byte-same as audit; tiers printed.
# =====================================================================
import collections
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import aymara_native_arm as na

NOTES = "ABCDEFG"
FIFTH = dict(zip(NOTES, "EFGABCD"))
HERE = pathlib.Path(__file__).resolve().parent
CORPUS = HERE.parent / "south-america-traditions-audit/aymara/data/corpus/ay-witness"


def pitch_class(chair):
    # MECHANISM: note token -> its letter, register/accidental aside.
    note = na.CHAIR_TO_NOTE.get(chair) or na.LONG_TO_NOTE.get(chair)
    return [c for c in note if c.isalpha()][0].upper()


def tvd(s, ref):
    c = collections.Counter(s)
    n = len(s) or 1
    return sum(abs(c.get(L, 0) / n - ref[L]) for L in NOTES) / 2


def main():
    units = []
    for f in sorted(CORPUS.glob("*.txt")):
        tok = na.tokenize(f.read_text(errors="ignore"))
        chairs = na.chairs_of(tok["phrases"])
        units.append((f.stem, "".join(pitch_class(c) for c in chairs)))
    rows, built = [], []
    for idx, (label, s) in enumerate(units):
        other = collections.Counter()
        for j, (_, s2) in enumerate(units):
            if j != idx:
                other.update(s2)
        ot = sum(other.values())
        ref = {L: other.get(L, 0) / ot for L in NOTES}
        d = tvd(s, ref)
        segs = [s[i * len(s) // 4:(i + 1) * len(s) // 4] for i in range(4)]
        c = collections.Counter(s)
        mode, mn = c.most_common(1)[0]
        share = mn / len(s)
        agree = sum(1 for seg in segs
                    if seg and collections.Counter(seg).most_common(1)[0][0] == mode) / 4
        devs = {L: c.get(L, 0) / len(s) - ref[L] for L in NOTES}
        pos = sum(max(0, x) for x in devs.values())
        tonal = (max(0, devs[mode]) + max(0, devs[FIFTH[mode]])) / pos if pos else 0
        key = share >= 0.20 and agree >= 2 / 3 and tonal >= 0.50 and d >= 0.05
        grams = collections.Counter(s[i:i + 8] for i in range(len(s) - 7))
        top = grams.most_common(1)[0]
        phrase, notfreq = top[1] >= 3, d >= 0.10
        if notfreq and key and phrase:
            built.append(label)
        rows.append({"unit": label, "notes": len(s), "tvd": round(d, 4),
                     "not_frequency": notfreq, "key": key, "modal": mode,
                     "modal_pct": round(100 * share, 1),
                     "seg_agree_pct": round(100 * agree, 1),
                     "tonal_pct": round(100 * tonal, 1), "phrase": phrase,
                     "top8": top[0], "top8_n": top[1]})
    pooled = collections.Counter("".join(s for _, s in units))
    total = sum(pooled.values())
    res = {"arm": "native-phonology", "notes": total,
           "pct": {L: round(100 * pooled.get(L, 0) / total, 1) for L in NOTES},
           "max_tvd": max(r["tvd"] for r in rows),
           "not_frequency_units": sum(r["not_frequency"] for r in rows),
           "key_units": sum(r["key"] for r in rows),
           "phrase_units": sum(r["phrase"] for r in rows),
           "built_units": built,
           "verdict": "BUILT" if built else "UNBUILT", "rows": rows}
    (HERE / "battery-native.json").write_text(json.dumps(res, indent=2))
    print(json.dumps({k: v for k, v in res.items() if k != "rows"}, indent=2))
    for r in rows:
        print(r)


if __name__ == "__main__":
    main()
# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
