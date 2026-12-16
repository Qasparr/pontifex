#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge."
# BATTERY_NATIVE.PY -- frozen-criteria re-strike of the South America
# ABC audit courts on the built phonology-native arms.
# MECHANISM: identical courts to the audit batteries and to the
# Aymara native battery (../aymara-native-arm/battery_native.py):
# TVD vs pooled-other floor 0.10 (NOT-frequency); key = modal >=20%,
# segment agreement >=2/3, tonal concentration >=50%, TVD >=0.05;
# phrase = 8-note gram >=3x; composition BUILT iff NOT-frequency +
# KEY + phrase in ONE unit. Applied to each native arm's pitch-class
# stream A-G over the audit's own seated lawful units -- no new
# corpus fetched, restricted gates never crossed.
# DOCTRINE: criteria frozen before the run; a BUILT here fires Deep
# Dive, never self-promotion; UNBUILT parts instrument from
# composition, never vanishes either. Instrument BUILT (lossless
# map, every chair seated, roundtrip exact) is proved in the tests;
# this battery courts composition only.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XVI day of December, Dies Mercurii, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# Inputs: audit-seated corpora (read-only) + native arms.
# Processes: dress conversion declared per seat, tokenize, pitch-
# class stream, three courts. Outputs: battery-native.json,
# sample-<tongue>.abc per tongue.
# Tolerances: criteria byte-same as audit; tiers printed; foreign
# counted per unit, never sounded.
# =====================================================================
import collections
import importlib.util
import json
import pathlib
import sys
import unicodedata

HERE = pathlib.Path(__file__).resolve().parent
AUDIT = HERE.parent / "south-america-traditions-audit"
sys.path.insert(0, str(HERE))

import guarani_native_arm
import mapudungun_native_arm
import muisca_native_arm
import quechua_native_arm
import selknam_native_arm
import shipibo_native_arm
import tehuelche_native_arm
import wayuu_native_arm
import yaghan_native_arm
import yanomami_native_arm

NOTES = "ABCDEFG"
FIFTH = dict(zip(NOTES, "EFGABCD"))


def load_audit_module(source, filename):
    """MECHANISM: import the audit's corpus module read-only from its
    seat. DOCTRINE: seated lawful corpora only; nothing fetched,
    nothing edited outside this folder."""
    path = AUDIT / source / filename
    spec = importlib.util.spec_from_file_location(
        f"audit_{source}_{filename}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def witness_units(source, dirname):
    """Witness articles via the audit manifest of record."""
    corpus = AUDIT / source / "data" / "corpus" / dirname
    man = json.loads((corpus / "manifest.json").read_text())
    if isinstance(man, dict):
        man = man["articles"]
    return [(m["title"].split("/", 2)[-1],
             (corpus / m["file"]).read_text(errors="ignore"))
            for m in man]


def amazonian_units(arm_name):
    """ASJP units with the audit's declared dress conversion.

    MECHANISM: audit fold() + code replacements (amazonian_corpus.py)
    replicated verbatim so the native arm sounds the same chairs the
    audit counted. DOCTRINE: conversion declared; nasal marks were
    folded in that seat and are not invented here (module docstring).
    """
    def fold(text):
        t = unicodedata.normalize("NFKD", text.lower())
        t = (t.replace("ɨ", "y").replace("ə", "ë")
              .replace("ʃ", "sh").replace("tʰ", "th").replace("ʰ", ""))
        return "".join(c for c in t if not unicodedata.combining(c))

    units = []
    corpus = AUDIT / "amazonian-yanomami-shipibo" / "data" / "corpus"
    for p in sorted(corpus.glob("asjp-*.txt")):
        is_yan = "-yanomami-" in p.name
        if (arm_name == "yanomami") != is_yan:
            continue
        t = fold(p.read_text(encoding="utf-8"))
        if is_yan:
            t = (t.replace("3", "ë").replace("C", "sh")
                  .replace("S", "sh").replace("c", "s"))
        else:
            t = (t.replace("C", "ch").replace("S", "sh")
                  .replace("c", "ts").replace("h", "j")
                  .replace("v", "b").replace("3", "e"))
        units.append((p.stem, t))
    if arm_name == "yanomami":
        p = corpus / "wiktionary-yanomamo-lemmas.txt"
        t = fold(p.read_text(encoding="utf-8"))
        t = (t.replace("3", "ë").replace("C", "sh")
              .replace("S", "sh").replace("c", "s"))
        units.append(("wiktionary-yanomamo", t))
    return units


def mapudungun_units():
    """Lenz 1897 numbered lines (6 chunks) + Raguileo witness,
    converted to Unificado by the module's declared conversion."""
    audit = load_audit_module("mapudungun", "mapudungun_corpus.py")
    lines = audit.load_lenz()
    units = []
    for i in range(6):
        chunk = "\n".join(lines[i * len(lines) // 6:
                                (i + 1) * len(lines) // 6])
        units.append((f"Lenz1897-{i+1}",
                      mapudungun_native_arm.convert_dress(chunk, "lenz")))
    for title, txt in witness_units("mapudungun", "arn-witness"):
        units.append((f"Witness-{title}",
                      mapudungun_native_arm.convert_dress(txt, "raguileo")))
    return units


def muisca_units():
    """Lugo 1619 word chunks + witness lexicon (audit units())."""
    audit = load_audit_module("muisca-chibcha", "muisca_corpus.py")
    ws = audit.words(audit.load_lugo())
    n = len(ws)
    units = [(f"Lugo1619-{i+1}", " ".join(ws[i * n // 10:(i + 1) * n // 10]))
             for i in range(10)]
    units.append(("Witness-lexicon", " ".join(audit.WITNESS)))
    return units


# Southern wordlist units of record (southern_abc_battery.py UNITS,
# published record only; Hain bounded to public description).
SOUTHERN_UNITS = {
    "Tehuelche-pronouns": "ia okwa oshwa maa mkma mshma taa tkta tshta",
    "Tehuelche-names": "aonekko aien aonikenk tehuelche chon tehuelche",
    "Tehuelche-numerals": "chochen janjen kahas kahaje zenh chochen janjen kahas",
    "Selknam-names": "selknam ona onawo chon kon selknam ona",
    "Selknam-hain": "hain kloketen haruwen parik harwen hain kloketen",
    "Selknam-people": "selknam onawo haruwen kloketen selknam",
    "Yaghan-names": "yamana yaghan yagankuta yamana yaghan",
    "Yaghan-sea": "taralombi chilamaii motalomon asela achela yamana",
    "Yaghan-word": "mamihlapinatapai ihlapi mamihlapinatapai yamana",
}
SOUTHERN_ARMS = {"Tehuelche": tehuelche_native_arm.ARM,
                 "Selknam": selknam_native_arm.ARM,
                 "Yaghan": yaghan_native_arm.ARM}


def tvd(s, ref):
    c = collections.Counter(s)
    n = len(s) or 1
    return sum(abs(c.get(L, 0) / n - ref[L]) for L in NOTES) / 2


def court(units):
    """The three frozen courts over (label, pitch_stream, foreign)."""
    rows, built = [], []
    for idx, (label, s, foreign) in enumerate(units):
        other = collections.Counter()
        for j, (_, s2, _) in enumerate(units):
            if j != idx:
                other.update(s2)
        ot = sum(other.values()) or 1
        ref = {L: other.get(L, 0) / ot for L in NOTES}
        d = tvd(s, ref)
        segs = [s[i * len(s) // 4:(i + 1) * len(s) // 4] for i in range(4)]
        c = collections.Counter(s)
        mode, mn = c.most_common(1)[0] if s else ("-", 0)
        share = mn / len(s) if s else 0
        agree = sum(1 for seg in segs if seg and
                    collections.Counter(seg).most_common(1)[0][0] == mode) / 4
        devs = {L: (c.get(L, 0) / len(s) if s else 0) - ref[L] for L in NOTES}
        pos = sum(max(0, x) for x in devs.values())
        tonal = ((max(0, devs[mode]) + max(0, devs[FIFTH[mode]])) / pos
                 if pos and mode in FIFTH else 0)
        key = share >= 0.20 and agree >= 2 / 3 and tonal >= 0.50 and d >= 0.05
        grams = collections.Counter(s[i:i + 8] for i in range(len(s) - 7))
        top = grams.most_common(1)[0] if grams else ("", 0)
        phrase, notfreq = top[1] >= 3, d >= 0.10
        if notfreq and key and phrase:
            built.append(label)
        rows.append({"unit": label, "notes": len(s), "tvd": round(d, 4),
                     "not_frequency": notfreq, "key": key, "modal": mode,
                     "modal_pct": round(100 * share, 1),
                     "seg_agree_pct": round(100 * agree, 1),
                     "tonal_pct": round(100 * tonal, 1), "phrase": phrase,
                     "top8": top[0], "top8_n": top[1],
                     "foreign_total": foreign})
    pooled = collections.Counter("".join(s for _, s, _ in units))
    total = sum(pooled.values())
    return {"notes": total,
            "pct": {L: round(100 * pooled.get(L, 0) / total, 1)
                    for L in NOTES} if total else {},
            "units": len(units),
            "max_tvd": max((r["tvd"] for r in rows), default=0),
            "not_frequency_units": sum(r["not_frequency"] for r in rows),
            "key_units": sum(r["key"] for r in rows),
            "phrase_units": sum(r["phrase"] for r in rows),
            "built_units": built,
            "verdict": "BUILT" if built else "UNBUILT",
            "rows": rows}


def run_arm(arm, units):
    streams = []
    for label, text in units:
        s, tok = arm.pitch_stream(text)
        streams.append((label, s, sum(tok["foreign"].values())))
    res = court(streams)
    res["arm"] = arm.name
    res["chairs_seated"] = len(arm.chair_to_note)
    return res


def sample(arm, text, title):
    """Sample .abc: first seated unit, excerpted at a word boundary."""
    excerpt = text[:900].rsplit(" ", 1)[0] if len(text) > 900 else text
    abc, _ = arm.encode(excerpt, title=title)
    (HERE / f"sample-{arm.name}.abc").write_text(abc, encoding="utf-8")


def main():
    results = {}
    plan = [
        (guarani_native_arm.ARM,
         witness_units("guarani-tupi", "gn-witness")),
        (mapudungun_native_arm.ARM, mapudungun_units()),
        (quechua_native_arm.ARM,
         witness_units("quechua-khipu", "qu-witness")),
        (wayuu_native_arm.ARM, witness_units("wayuu", "guc-witness")),
        (yanomami_native_arm.ARM, amazonian_units("yanomami")),
        (shipibo_native_arm.ARM, amazonian_units("shipibo")),
        (muisca_native_arm.ARM, muisca_units()),
    ]
    for arm, units in plan:
        results[arm.name] = run_arm(arm, units)
        label, text = units[-1] if arm.name == "muisca" else units[0]
        sample(arm, text, f"{arm.title} -- sample ({label})")
    # Southern: one battery, nine wordlist units, arm per tongue.
    streams = []
    for label, text in SOUTHERN_UNITS.items():
        arm = SOUTHERN_ARMS[label.split("-")[0]]
        s, tok = arm.pitch_stream(text)
        streams.append((label, s, sum(tok["foreign"].values())))
    south = court(streams)
    south["arm"] = "tehuelche-southern (3 arms, wordlist seat)"
    south["chairs_seated"] = {k: len(v.chair_to_note)
                              for k, v in SOUTHERN_ARMS.items()}
    results["tehuelche-southern"] = south
    for tongue, arm in SOUTHERN_ARMS.items():
        text = " ".join(t for label, t in SOUTHERN_UNITS.items()
                        if label.startswith(tongue))
        sample(arm, text, f"{arm.title} -- sample (wordlist units)")
    (HERE / "battery-native.json").write_text(
        json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    for name, r in results.items():
        print(f"{name}: notes={r['notes']} units={r['units']} "
              f"maxTVD={r['max_tvd']} NOTfreq={r['not_frequency_units']} "
              f"keys={r['key_units']} phrase={r['phrase_units']} "
              f"verdict={r['verdict']} built={r['built_units']} "
              f"pct={r['pct']}")


if __name__ == "__main__":
    main()
# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
