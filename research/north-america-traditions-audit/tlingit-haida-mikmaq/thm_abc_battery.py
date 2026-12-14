#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# THM_ABC_BATTERY.PY — North America Source 8. MECHANISM: house ABC
# instrument (TVD floor 0.10 vs pooled-other, key test, 8-note phrase
# >=3x, controls seed 777; BUILT iff NOT-frequency+KEY+phrase in one
# unit) run on (a) Mi'kmaq UDHR prose, 21 article units, ORDER-18 /
# VALUE-Agrippa DERIVED / Latin-filter; (b) Tlingit and Haida lemma
# wordlists chunked in 10 units each, ORDER = inventory chairs dealt
# mod 7, VALUE = Agrippa on base letters — wordlist boundary printed,
# never dressed as prose. Catch fires Deep Dive unasked.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
import json, random, re
from collections import Counter
from pathlib import Path
from thm_corpus import MK_ORDER, AGRIPPA, fold, mikmaq_letters, udhr_units, load
HERE = Path(__file__).resolve().parent
NOTES = "ABCDEFG"; FIFTH = dict(zip(NOTES, "EFGABCD"))

def tvd(s, ref):
    c = Counter(s); n = len(s) or 1
    return sum(abs(c.get(L, 0) / n - ref[L]) for L in NOTES) / 2

def key_test(s, ref):
    c = Counter(s); mode, mn = c.most_common(1)[0]; share = mn / len(s)
    segs = [s[i*len(s)//4:(i+1)*len(s)//4] for i in range(4)]
    agree = sum(1 for seg in segs if seg
                and Counter(seg).most_common(1)[0][0] == mode) / 4
    devs = {L: c.get(L, 0)/len(s) - ref[L] for L in NOTES}
    pos = sum(max(0, d) for d in devs.values())
    tonal = (max(0, devs[mode]) + max(0, devs[FIFTH[mode]])) / pos if pos else 0
    return (bool(share >= 0.20 and agree >= 2/3 and tonal >= 0.50
                 and tvd(s, ref) >= 0.05),
            mode, round(100*share, 1), round(100*agree, 1),
            round(100*tonal, 1))

def phrase_test(s):
    grams = Counter(s[i:i+8] for i in range(len(s) - 7))
    top = grams.most_common(1)[0] if grams else ("", 0)
    return top[1] >= 3, top

def run(units):
    """units: list of (label, note-stream). Returns court dict."""
    streams = [s for _, s in units]
    pooled = Counter("".join(streams)); total = sum(pooled.values())
    pct = {L: round(100 * pooled.get(L, 0) / total, 1) for L in NOTES}
    rows, built = [], []
    for idx, (label, s) in enumerate(units):
        other = Counter()
        for j, s2 in enumerate(streams):
            if j != idx: other.update(s2)
        ot = sum(other.values()); ref = {L: other.get(L, 0)/ot for L in NOTES}
        d = tvd(s, ref); kh, mn, share, agree, tonal = key_test(s, ref)
        ph, top = phrase_test(s); notfreq = d >= 0.10
        if notfreq and kh and ph: built.append(label)
        rows.append({"unit": label, "notes": len(s), "tvd": round(d, 4),
                     "not_frequency": notfreq, "key": kh, "modal": mn,
                     "modal_pct": share, "seg_agree_pct": agree,
                     "tonal_pct": tonal, "phrase": ph, "top8": top[0],
                     "top8_n": top[1]})
    rng = random.Random(777); base = list("".join(streams))
    ref = {L: pooled.get(L, 0)/total for L in NOTES}; ctrl = []
    for _ in range(10):
        rng.shuffle(base)
        ctrl.append(round(tvd("".join(base[:20000]), ref), 4))
    return {"notes": total, "pct": pct,
            "max_tvd": max(r["tvd"] for r in rows),
            "not_frequency_units": sum(r["not_frequency"] for r in rows),
            "key_units": sum(r["key"] for r in rows),
            "phrase_units": sum(r["phrase"] for r in rows),
            "built_units": built,
            "verdict": "BUILT" if built else "UNBUILT",
            "controls_tvd": ctrl, "rows": rows}

def mikmaq_streams():
    units = udhr_units()
    order = {c: NOTES[i % 7] for i, c in enumerate(MK_ORDER)}
    value = {c: NOTES[(AGRIPPA[c] - 1) % 7] for c in MK_ORDER
             if AGRIPPA.get(c)}
    out = {}
    out["mikmaq_order"] = [(h, "".join(order[c]
                            for c in mikmaq_letters(t)[0]))
                           for h, t in units]
    out["mikmaq_value"] = [(h, "".join(value[c]
                            for c in mikmaq_letters(t)[0] if c in value))
                           for h, t in units]
    out["mikmaq_latin"] = [(h, "".join(c.upper() for c in fold(t)
                            if c in "abcdefg")) for h, t in units]
    return out

def wordlist_streams(name):
    """Lemma titles chunked in 10; ORDER dealt over the tongue's own
    attested letter chairs as they appear sorted (DERIVED seat,
    printed); VALUE Agrippa on base letters, unseated dropped+counted
    in the note difference."""
    words = load(f"{name}-lemmas.txt").splitlines()
    letters = sorted({c for w in words for c in fold(w)
                      if c.isalpha() or c == "'"})
    order = {c: NOTES[i % 7] for i, c in enumerate(letters)}
    chunks = [words[i::10] for i in range(10)]  # interleaved, printed
    def stream(chunk, mode):
        s = []
        for w in chunk:
            for c in fold(w):
                if mode == "order" and c in order: s.append(order[c])
                elif mode == "value" and AGRIPPA.get(c):
                    s.append(NOTES[(AGRIPPA[c] - 1) % 7])
                elif mode == "latin" and c in "abcdefg":
                    s.append(c.upper())
        return "".join(s)
    return {f"{name}_{m}": [(f"{name}-chunk{i+1}", stream(ch, m))
                            for i, ch in enumerate(chunks)]
            for m in ["order", "value", "latin"]}

if __name__ == "__main__":
    results = {}
    all_streams = {}
    all_streams.update(mikmaq_streams())
    all_streams.update(wordlist_streams("tlingit"))
    all_streams.update(wordlist_streams("haida"))
    sd = HERE / "data/streams"; sd.mkdir(parents=True, exist_ok=True)
    for mode, units in all_streams.items():
        r = run(units); results[mode] = r
        print(mode, r["notes"], r["pct"], "maxTVD", r["max_tvd"],
              "NOTfreq", r["not_frequency_units"], "keys", r["key_units"],
              "phrase", r["phrase_units"], r["verdict"], r["built_units"])
        for label, s in units:
            fn = re.sub(r"[^A-Za-z0-9]+", "-", label) + f"__{mode}.txt"
            (sd / fn).write_text(s)
    (HERE / "abc_results.json").write_text(
        json.dumps(results, indent=2, ensure_ascii=False))
    print("streams + abc_results.json seated")
# 93 — Live, Love, and let Love, Live.
