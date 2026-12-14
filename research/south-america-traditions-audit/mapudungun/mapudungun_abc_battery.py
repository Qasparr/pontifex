#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# MAPUDUNGUN_ABC_BATTERY.PY — South America Source 4. Four
# readings: Latin-filter of record; ARM1 ORDER-27 (Unificado
# chairs dealt mod 7, DERIVED order); ARM2 VALUE Agrippa-on-
# Mapudungun DERIVED (digraphs sum; ü and w unseated, dropped
# and counted — the sixth vowel's empty chair is measured);
# ordinal-27 convergence witness. Units: Lenz numbered lines in
# 6 sequential chunks + 14 Wp/arn witness articles = 20 units.
# Courts: TVD vs pooled-other (floor 0.10), key (modal>=20%,
# segment agreement>=2/3, tonal>=50%, TVD>=0.05), phrase
# (8-note gram >=3x), controls seed 777 shuffled. BUILT iff one
# unit holds NOT-frequency + KEY + phrase together; catch fires
# Deep Dive unasked.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import json
import random
import re
from collections import Counter
from pathlib import Path

from mapudungun_corpus import (AGRIPPA, CHAIRS, ORDINAL,
                               fold_accents, load_lenz,
                               load_witness, tokenize)

HERE = Path(__file__).resolve().parent
NOTES = "ABCDEFG"
FIFTH = dict(zip(NOTES, "EFGABCD"))
ORDER = {c: NOTES[i % 7] for i, c in enumerate(CHAIRS)}
VALUE = {c: NOTES[(AGRIPPA[c] - 1) % 7] for c in CHAIRS
         if c in AGRIPPA}


def stream(text, dress, mode):
    chairs, _ = tokenize(text, dress)
    if mode == "order":
        return "".join(ORDER[c] for c in chairs)
    if mode == "ordinal":
        return "".join(NOTES[(ORDINAL[c] - 1) % 7] for c in chairs)
    if mode == "value":
        return "".join(VALUE[c] for c in chairs if c in VALUE)
    if mode == "latin":
        # filter of record: raw dress, a-g letters only
        return "".join(c.upper() for c in fold_accents(text)
                       if c in "abcdefg")
    raise ValueError(mode)


def units():
    lines = load_lenz()
    out = []
    for i in range(6):
        chunk = "\n".join(lines[i * len(lines) // 6:
                                (i + 1) * len(lines) // 6])
        out.append((f"Lenz1897-{i+1}", chunk, "lenz"))
    for title, txt in load_witness():
        out.append((f"Witness-{title}", txt, "raguileo"))
    return out


def tvd(s, ref):
    c = Counter(s)
    n = len(s) or 1
    return sum(abs(c.get(L, 0) / n - ref[L]) for L in NOTES) / 2


def key_test(s, ref, segments):
    c = Counter(s)
    mode, mn = c.most_common(1)[0]
    share = mn / len(s)
    agree = (sum(1 for seg in segments if seg and
                 Counter(seg).most_common(1)[0][0] == mode)
             / max(1, len(segments)))
    devs = {L: c.get(L, 0) / len(s) - ref[L] for L in NOTES}
    pos = sum(max(0, d) for d in devs.values())
    tonal = ((max(0, devs[mode]) + max(0, devs[FIFTH[mode]])) / pos
             if pos else 0)
    return (bool(share >= 0.20 and agree >= 2 / 3 and tonal >= 0.50
                 and tvd(s, ref) >= 0.05),
            mode, round(100 * share, 1), round(100 * agree, 1),
            round(100 * tonal, 1))


def phrase_test(s):
    grams = Counter(s[i:i + 8] for i in range(len(s) - 7))
    top = grams.most_common(1)[0] if grams else ("", 0)
    return top[1] >= 3, top


def main():
    U = units()
    results = {}
    for mode in ["latin", "order", "value", "ordinal"]:
        streams = [stream(t, dress, mode) for _, t, dress in U]
        pooled = Counter("".join(streams))
        total = sum(pooled.values())
        pct = {L: round(100 * pooled.get(L, 0) / total, 1)
               for L in NOTES}
        rows, built = [], []
        for idx, ((label, _, _), s) in enumerate(zip(U, streams)):
            other = Counter()
            for j, s2 in enumerate(streams):
                if j != idx:
                    other.update(s2)
            ot = sum(other.values())
            ref = {L: other.get(L, 0) / ot for L in NOTES}
            d = tvd(s, ref)
            segs = [s[i * len(s) // 4:(i + 1) * len(s) // 4]
                    for i in range(4)]
            kh, mn, share, agree, tonal = (
                key_test(s, ref, segs) if s
                else (False, "-", 0, 0, 0))
            ph, top = phrase_test(s)
            notfreq = d >= 0.10
            if notfreq and kh and ph:
                built.append(label)
            rows.append({"unit": label, "notes": len(s),
                         "tvd": round(d, 4),
                         "not_frequency": notfreq, "key": kh,
                         "modal": mn, "modal_pct": share,
                         "seg_agree_pct": agree,
                         "tonal_pct": tonal, "phrase": ph,
                         "top8": top[0], "top8_n": top[1]})
        rng = random.Random(777)
        base = list("".join(streams))
        ref = {L: pooled.get(L, 0) / total for L in NOTES}
        ctrl = []
        for _ in range(10):
            rng.shuffle(base)
            ctrl.append(round(tvd("".join(base[:20000]), ref), 4))
        verdict = "BUILT" if built else "UNBUILT"
        results[mode] = {
            "notes": total, "pct": pct,
            "max_tvd": max(r["tvd"] for r in rows),
            "not_frequency_units": sum(r["not_frequency"]
                                       for r in rows),
            "key_units": sum(r["key"] for r in rows),
            "phrase_units": sum(r["phrase"] for r in rows),
            "built_units": built, "verdict": verdict,
            "controls_tvd": ctrl, "rows": rows}
        print(mode, total, pct, "maxTVD", results[mode]["max_tvd"],
              "NOTfreq", results[mode]["not_frequency_units"],
              "keys", results[mode]["key_units"],
              "phrase", results[mode]["phrase_units"],
              verdict, built)
        for r in rows:
            print(" ", r)
        sd = HERE / "data" / "streams"
        sd.mkdir(parents=True, exist_ok=True)
        for (label, _, _), s in zip(U, streams):
            fn = re.sub(r"[^A-Za-z0-9]+", "-", label) + \
                f"__{mode}.txt"
            (sd / fn).write_text(s, encoding="utf-8")
    (HERE / "abc_results.json").write_text(
        json.dumps(results, indent=2, ensure_ascii=False),
        encoding="utf-8")
    print("ORDER map", ORDER)
    print("VALUE map", VALUE)


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
