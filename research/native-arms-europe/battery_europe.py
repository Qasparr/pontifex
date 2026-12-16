#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge."
# BATTERY_EUROPE.PY — re-strike of ABC audit courts on phonology-
# native arms, Europe leg, 8 sources / 7 tongues.
# MECHANISM: criteria frozen before run, Aymara pattern
# (battery_native.py): NOT-frequency TVD>=0.10 vs pooled-other
# units; key modal>=20%, segment agreement>=2/3 (quarters),
# tonal (modal+fifth share of positive excess)>=50%, TVD>=0.05;
# phrase top 8-note gram>=3; BUILT (composition) iff all three
# conjunction in one unit. Instrument BUILT != composition BUILT.
# DOCTRINE: seated lawful corpora only, loaders of record reused
# read-only; Picatrix Latin corpus NOT-SEATED at copyright gate
# (CORPUS-SEAT LR-18) — instrument built, battery can't-seat,
# lift printed in ROSTER.md. Verdict honest either way.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XVI day of December, Dies Mercurii, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# Wells: Who founder order 2026-12-16; What native battery; Where
# Europe 8 sources; When XVI Dec 2026; Why composition courted
# separate from instrument; How same courts re-struck.
# Inputs seated corpora + native arms. Processes encode pitch-
# class streams, three courts. Outputs battery-*.json, samples.
# Tolerances criteria byte-same as Aymara battery; tiers printed.
# =====================================================================
import collections, importlib.util, json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
EUROPE = HERE.parent / "europe-traditions-audit"
sys.path.insert(0, str(HERE))
import latin_native_arm, greek_ancient_native_arm, greek_koine_native_arm
import italian_medieval_native_arm, danish_native_arm, german_native_arm
import french_old_middle_native_arm

NOTES = "ABCDEFG"
FIFTH = dict(zip(NOTES, "EFGABCD"))

def load_mod(src, name):
    # MECHANISM: import seated loader of record, read-only.
    p = EUROPE / src / (name + ".py")
    spec = importlib.util.spec_from_file_location(name + "_" + src, p)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m

def seg_words(unit):
    segs = unit["segments"] if isinstance(unit, dict) else unit[1]
    label = unit["label"] if isinstance(unit, dict) else unit[0]
    words = []
    for _lab, ws in segs:
        words += ws if isinstance(ws, list) else str(ws).split()
    return label, words

def units_latin():
    m = load_mod("aeneid-and-lucretius", "latin_corpus")
    out = []
    for work in ("Aeneid", "Lucretius"):
        for n, lines in m.load_books(work):
            words = []
            for _n, _p, text in lines:
                words += m.words_of(text)
            out.append((f"{work} {n}", words))
    return out

def units_septuagint():
    # MECHANISM: core scope of record — Pentateuch+Psalms+Isaiah,
    # 100-verse blocks, book boundaries respected (ABC-ANALYSIS).
    m = load_mod("septuagint", "lxx_corpus")
    verses = m.load_verses()
    out = []
    for code, vs in m.book_seats(verses):
        if code not in m.CORE_BOOKS:
            continue
        for i in range(0, len(vs), 100):
            chunk = vs[i:i + 100]
            words = [w for v in chunk for w in v[4]]
            out.append((f"{code} vv{i+1}-{i+len(chunk)}", words))
    return out

SOURCES = [
    ("aeneid-and-lucretius", latin_native_arm, units_latin),
    ("andersen-and-kierkegaard", danish_native_arm,
     lambda: [seg_words(u) for u in load_mod("andersen-and-kierkegaard", "danish_corpus").load_units()]),
    ("hesiod-and-orphic-hymns", greek_ancient_native_arm,
     lambda: [seg_words(u) for u in load_mod("hesiod-and-orphic-hymns", "greek_abc_battery").load_corpus()]),
    ("homer-iliad-and-odyssey", greek_ancient_native_arm,
     lambda: [seg_words(u) for u in load_mod("homer-iliad-and-odyssey", "greek_abc_battery").load_corpus()]),
    ("latin-relay-picatrix-barnabas", italian_medieval_native_arm,
     lambda: [seg_words(u) for u in load_mod("latin-relay-picatrix-barnabas", "relay_corpus").load_units()]),
    ("luther-bible-and-faust", german_native_arm,
     lambda: [seg_words(u) for u in load_mod("luther-bible-and-faust", "luther_faust_corpus").load_units()]),
    ("roland-and-villon", french_old_middle_native_arm,
     lambda: [seg_words(u) for u in load_mod("roland-and-villon", "roland_villon_corpus").load_units()]),
    ("septuagint", greek_koine_native_arm, units_septuagint),
]

def run(source, arm, units):
    streams, foreign_total, chair_census = [], collections.Counter(), collections.Counter()
    for label, words in units:
        notes, foreign = arm.encode_words(words)
        foreign_total.update(foreign)
        streams.append((label, "".join(arm.pitch_class(n) for n in notes)))
    # chair census on pooled words (which chairs actually sound)
    for _label, words in units:
        for w in words:
            toks, _f = arm.tokenize_word(w)
            chair_census.update(c for c, _m, _a in toks)
    rows, built = [], []
    for idx, (label, s) in enumerate(streams):
        other = collections.Counter()
        for j, (_l, s2) in enumerate(streams):
            if j != idx:
                other.update(s2)
        ot = sum(other.values()) or 1
        ref = {L: other.get(L, 0) / ot for L in NOTES}
        c = collections.Counter(s); n = len(s) or 1
        tvd = sum(abs(c.get(L, 0) / n - ref[L]) for L in NOTES) / 2
        segs = [s[i * len(s) // 4:(i + 1) * len(s) // 4] for i in range(4)]
        mode, mn = c.most_common(1)[0]
        share = mn / n
        agree = sum(1 for seg in segs if seg and
                    collections.Counter(seg).most_common(1)[0][0] == mode) / 4
        devs = {L: c.get(L, 0) / n - ref[L] for L in NOTES}
        pos = sum(max(0, x) for x in devs.values())
        tonal = (max(0, devs[mode]) + max(0, devs[FIFTH[mode]])) / pos if pos else 0
        key = share >= 0.20 and agree >= 2 / 3 and tonal >= 0.50 and tvd >= 0.05
        grams = collections.Counter(s[i:i + 8] for i in range(len(s) - 7))
        top = grams.most_common(1)[0] if grams else ("", 0)
        phrase, notfreq = top[1] >= 3, tvd >= 0.10
        if notfreq and key and phrase:
            built.append(label)
        rows.append({"unit": label, "notes": len(s), "tvd": round(tvd, 4),
                     "not_frequency": notfreq, "key": key, "modal": mode,
                     "modal_pct": round(100 * share, 1),
                     "seg_agree_pct": round(100 * agree, 1),
                     "tonal_pct": round(100 * tonal, 1), "phrase": phrase,
                     "top8": top[0], "top8_n": top[1]})
    pooled = collections.Counter("".join(s for _l, s in streams))
    total = sum(pooled.values())
    res = {"source": source, "tongue": arm.TONGUE, "arm": "native-phonology",
           "instrument": "BUILT", "units": len(streams), "notes": total,
           "pct": {L: round(100 * pooled.get(L, 0) / total, 1) for L in NOTES},
           "max_tvd": max(r["tvd"] for r in rows),
           "not_frequency_units": sum(r["not_frequency"] for r in rows),
           "key_units": sum(r["key"] for r in rows),
           "phrase_units": sum(r["phrase"] for r in rows),
           "built_units": built,
           "composition_verdict": "BUILT" if built else "UNBUILT",
           "foreign_counted_not_sounded": dict(foreign_total.most_common()),
           "chairs_sounded": {g: chair_census.get(g, 0) for g, *_ in arm.CHAIRS},
           "rows": rows}
    (HERE / f"battery-{source}.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    print(source, arm.TONGUE, "units", len(streams), "notes", total,
          "max_tvd", res["max_tvd"], "notfreq", res["not_frequency_units"],
          "key", res["key_units"], "phrase", res["phrase_units"],
          "composition", res["composition_verdict"], built,
          "foreign", dict(foreign_total.most_common(8)))
    return res

def main():
    summary = {}
    samples = {}
    for source, arm, loader in SOURCES:
        units = loader()
        summary[source] = {k: v for k, v in run(source, arm, units).items()
                           if k not in ("rows", "chairs_sounded")}
        if arm.TONGUE not in samples:
            label, words = units[0]
            fname = "sample-" + arm.__name__.replace("_native_arm", "").replace("_", "-") + ".abc"
            (HERE / fname).write_text(arm.render_abc(label, words))
            samples[arm.TONGUE] = fname
    # Picatrix seat: instrument built (Latin arm), corpus can't-seat.
    summary["picatrix-latin"] = {
        "source": "latin-relay-picatrix-barnabas (Picatrix seat)",
        "tongue": latin_native_arm.TONGUE, "instrument": "BUILT",
        "composition_verdict": "CAN'T-SEAT",
        "reasoning": "Only complete Latin Picatrix text is Pingree 1986 (c) Warburg; no PD transcription seated (CORPUS-SEAT LR-18). Restricted gate never crossed.",
        "lift": "PD manuscript transcription or licence seats the battery without moving the gate."}
    (HERE / "battery-summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    print("samples", samples)

if __name__ == "__main__":
    main()
# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
