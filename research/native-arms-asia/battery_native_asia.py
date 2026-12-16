#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
    -- the house motto, seated above every instrument this desk builds

BATTERY NATIVE ASIA -- frozen courts re-struck on the Asia native arms
======================================================================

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

Scientific Illuminism: every assignment carries its reasoning inline
(the 777 law: a value without its reasoning is not shippable), tiers
printed ATTESTED / DERIVED / CONSTRUCTED, dispositions marked never
vanished. Founder order 2026-12-16: "Build them until its finished
or you can't" -- the UNBUILT native arms of the Asia leg, Aymara
pattern (../aymara-native-arm/): ORDER (chairs dealt mod 7) and
VALUE (foreign bank) are not native; this arm is dug from the
tongue's own phonology.

MECHANISM: identical courts to the Aymara native battery
(criteria frozen before the run): NOT-frequency TVD >= 0.10 vs
pooled-other units; KEY modal >= 20%, segment agreement >= 2/3,
tonal concentration >= 50%, TVD >= 0.05; PHRASE an 8-note gram
>= 3x; BUILT (composition) iff all three in one unit. DOCTRINE:
instrument BUILT is not composition BUILT; verdict printed honest
either way, per source, arms never merged. Units and corpora are
the seated ones of each ABC-ANALYSIS.md, reused read-only; no
restricted gate crossed, nothing fetched.

INPUTS / PROCESSES / OUTPUTS / TOLERANCES (the four-element spec)
Inputs:     seated units of the 8 Asia sources
Processes:  longest-match chair tokenization; chair -> ABC note by
            place/manner/register/duration axes; barline per word.
Outputs:    ABC 2.1 (X: T: M:none L:1/8 K:C), decoded chair text,
            pitch-class stream for the frozen battery courts.
Tolerances: roundtrip EXACT on chair sequences (100.0%); unknown
            ABC note on decode is a hard error, named; foreign
            material counted and reported, never sounded, never
            silently dropped.

93 -- Live, Love, and let Love, Live.
"""

import collections, importlib.util, json, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
LEG = HERE.parent / "asian-traditions-audit"
sys.path.insert(0, str(HERE))
import avestan_native_arm, chinese_native_arm, japanese_native_arm
import pali_native_arm, prakrit_native_arm, punjabi_native_arm, sanskrit_native_arm
NOTES = "ABCDEFG"; FIFTH = dict(zip(NOTES, "EFGABCD"))

def load_prior(source, module):
    # MECHANISM: import the audit battery read-only for its seated
    # unit loader. DOCTRINE: reuse seated lawful corpora only.
    path = LEG / source / (module + ".py")
    sys.path.insert(0, str(path.parent))
    spec = importlib.util.spec_from_file_location(module + "_" + source.replace("-", "_"), path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m

def words_of(units):
    return [(u["label"], [w for seg in u["segments"] for w in seg[1]]) for u in units]

def chinese_units(source):
    # MECHANISM: seated JSON units + seated Unihan kMandarin readings
    # (daodejing seat, same leg). DOCTRINE: tone seated, not folded;
    # characters without a reading counted foreign, never invented.
    readings = {}
    for line in (LEG / "daodejing-and-zhuangzi/data/unihan/Unihan_Readings.txt").read_text(encoding="utf-8").splitlines():
        parts = line.split("\t")
        if len(parts) == 3 and parts[1] == "kMandarin":
            readings[chr(int(parts[0][2:], 16))] = parts[2].split()[0]
    han = lambda t: [c for c in t if "\u4e00" <= c <= "\u9fff" or "\u3400" <= c <= "\u4dbf"]
    units = []
    if source == "confucian-analects":
        pian = json.loads((LEG / source / "data/corpus/analects_pian.json").read_text(encoding="utf-8"))
        for z in pian:
            units.append((f"Analects · {z['pian']}",
                          [readings.get(c, c) for sec in z["sections"] for c in han(sec["text"])]))
    else:
        ddj = json.loads((LEG / source / "data/corpus/daodejing_chapters.json").read_text(encoding="utf-8"))
        units.append(("Daodejing (Wang Bi, 81 chapters)",
                      [readings.get(c, c) for ch in ddj for c in han(ch["text"])]))
        zz = json.loads((LEG / source / "data/corpus/zhuangzi_pian.json").read_text(encoding="utf-8"))
        for z in zz:
            units.append((f"Zhuangzi · {z['block']} · {z['pian']}",
                          [readings.get(c, c) for c in han(z["text"])]))
    return units

def japanese_units():
    # MECHANISM: Aozora kana seat extraction carried from the audit
    # battery (rubi readings sound at their place). DOCTRINE: kana
    # phonology only; kanbun seat printed as limit in ROSTER.
    raw = (LEG / "kojiki-and-nihon-shoki/data/aozora/02kochu_kojiki.txt").read_text(encoding="utf-8")
    lines = raw.splitlines(); heads = []
    for i, ln in enumerate(lines):
        if "［＃１字下げ］古事記" in ln and "つ卷" in ln and "大見出し" in ln:
            heads.append((i, "vol. 1 (upper)" if "上" in ln else "vol. 2 (middle)" if "中" in ln else "vol. 3 (lower)"))
    rubi = re.compile(r"《([^》]*)》"); kana_run = re.compile(r"[ぁ-ヿ]+")
    units = []
    for j, (start, vol) in enumerate(heads):
        end = heads[j + 1][0] if j + 1 < len(heads) else len(lines)
        words = []
        for ln in lines[start:end]:
            ln = re.sub(r"［＃[^］]*］", "", ln).replace("｜", "")
            out, pos = [], 0
            for m in rubi.finditer(ln):
                out.extend(c for c in ln[pos:m.start()] if "ぁ" <= c <= "ヿ")
                out.extend(c for c in m.group(1) if "ぁ" <= c <= "ヿ"); pos = m.end()
            out.extend(c for c in ln[pos:] if "ぁ" <= c <= "ヿ")
            words.extend(kana_run.findall("".join(out)))
        units.append((f"Kojiki (Aozora kana seat) {vol}", words))
    return units

SOURCES = [
 ("avesta", avestan_native_arm.ARM, lambda: words_of(load_prior("avesta", "avestan_abc_battery").load_corpus())),
 ("confucian-analects", chinese_native_arm.ARM, lambda: chinese_units("confucian-analects")),
 ("daodejing-and-zhuangzi", chinese_native_arm.ARM, lambda: chinese_units("daodejing-and-zhuangzi")),
 ("guru-granth-sahib", punjabi_native_arm.ARM, lambda: words_of(load_prior("guru-granth-sahib", "gurmukhi_abc_battery").load_corpus())),
 ("jain-agamas", prakrit_native_arm.ARM, lambda: words_of(load_prior("jain-agamas", "jain_abc_battery").load_corpus())),
 ("kojiki-and-nihon-shoki", japanese_native_arm.ARM, japanese_units),
 ("pali-canon", pali_native_arm.ARM, lambda: words_of(load_prior("pali-canon", "pali_abc_battery").load_corpus())),
 ("vedas-and-upanishads", sanskrit_native_arm.ARM, lambda: words_of(load_prior("vedas-and-upanishads", "vedas_abc_battery").load_corpus())),
]

def court(units):
    # MECHANISM: frozen Aymara courts, byte-same thresholds.
    rows, built = [], []
    for idx, (label, s) in enumerate(units):
        other = collections.Counter()
        for j, (_, s2) in enumerate(units):
            if j != idx: other.update(s2)
        ot = sum(other.values()) or 1
        ref = {L: other.get(L, 0) / ot for L in NOTES}
        c = collections.Counter(s); n = len(s) or 1
        d = sum(abs(c.get(L, 0) / n - ref[L]) for L in NOTES) / 2
        segs = [s[i * len(s) // 4:(i + 1) * len(s) // 4] for i in range(4)]
        mode, mn = c.most_common(1)[0]; share = mn / n
        agree = sum(1 for seg in segs if seg and collections.Counter(seg).most_common(1)[0][0] == mode) / 4
        devs = {L: c.get(L, 0) / n - ref[L] for L in NOTES}
        pos = sum(max(0, x) for x in devs.values())
        tonal = (max(0, devs[mode]) + max(0, devs[FIFTH[mode]])) / pos if pos else 0
        key = share >= 0.20 and agree >= 2 / 3 and tonal >= 0.50 and d >= 0.05
        grams = collections.Counter(s[i:i + 8] for i in range(len(s) - 7))
        top = grams.most_common(1)[0] if grams else ("", 0)
        phrase, notfreq = top[1] >= 3, d >= 0.10
        if notfreq and key and phrase: built.append(label)
        rows.append({"unit": label, "notes": len(s), "tvd": round(d, 4),
                     "not_frequency": notfreq, "key": key, "modal": mode,
                     "modal_pct": round(100 * share, 1),
                     "seg_agree_pct": round(100 * agree, 1),
                     "tonal_pct": round(100 * tonal, 1), "phrase": phrase,
                     "top8": top[0], "top8_n": top[1]})
    pooled = collections.Counter("".join(s for _, s in units)); total = sum(pooled.values())
    return {"notes": total, "pct": {L: round(100 * pooled.get(L, 0) / total, 1) for L in NOTES},
            "max_tvd": max(r["tvd"] for r in rows),
            "not_frequency_units": sum(r["not_frequency"] for r in rows),
            "key_units": sum(r["key"] for r in rows),
            "phrase_units": sum(r["phrase"] for r in rows),
            "built_units": built, "verdict": "BUILT" if built else "UNBUILT", "rows": rows}

def main():
    summary = {}
    for source, arm, loader in SOURCES:
        units_words = loader()
        units, foreign_total, chairs_total = [], collections.Counter(), 0
        for label, words in units_words:
            stream, chairs, foreign = arm.pitch_stream(words)
            units.append((label, stream)); foreign_total.update(foreign)
            chairs_total += len(chairs)
        res = {"source": source, "tongue": arm.tongue, "arm": "native-phonology",
               "chairs_in_inventory": len(arm.chairs), "chairs_sounded": chairs_total,
               "foreign_counted": dict(sorted(foreign_total.items())),
               "criteria": "frozen Aymara courts: TVD>=0.10, key, 8-gram>=3 conjunction per unit"}
        res.update(court(units))
        (HERE / f"battery-{source}.json").write_text(json.dumps(res, ensure_ascii=False, indent=2))
        sample_words = units_words[0][1][:40]
        abc, _ = arm.encode_abc(sample_words, f"{source} -- native arm sample ({units_words[0][0]})")
        (HERE / f"sample-{source}.abc").write_text(abc)
        summary[source] = {k: res[k] for k in ("tongue","notes","max_tvd","not_frequency_units","key_units","phrase_units","built_units","verdict")}
        print(source, json.dumps(summary[source], ensure_ascii=False))
    (HERE / "battery-summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
