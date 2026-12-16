#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge."
# BATTERY.PY -- frozen courts (Aymara pattern) over the phonology-
# native arms, seated lawful corpora only. MECHANISM: pitch-class
# stream A-G per unit; TVD vs pooled-other units >=0.10 (NOT-
# frequency); KEY modal >=20%, segment agreement >=2/3, tonal
# (modal+fifth excess share) >=50%, TVD >=0.05; PHRASE 8-note gram
# >=3x; BUILT iff all three in ONE unit. Criteria frozen before run.
# DOCTRINE: instrument BUILT != composition BUILT; a BUILT here
# fires Deep Dive, never self-promotion. Parting printed: these
# courts differ from the audit batteries (reference-frequency +
# prose sieves) -- verdicts stand beside, never merged.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XVI day of December, Dies Mercurii, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# Wells: Who founder order 2026-12-16 "Build them until its
# finished or you can't"; What every UNBUILT native arm, Arabic-
# scriptures seats; Where audit corpora of record, read-only;
# When XVI Dec 2026; Why ORDER/VALUE are number, not phonology;
# How place/manner/register/duration arms + frozen courts.
# Inputs seated corpora. Processes tokenize, stream, three courts.
# Outputs battery-*.json, samples/*.abc. Tolerances frozen above;
# restricted/copyright gates never crossed (Picatrix English
# layers and Barnabas Italian NOT-SEATED, printed in ROSTER.md).
# =====================================================================
import ast
import collections
import json
import pathlib
import re
import sys
import xml.etree.ElementTree as ET

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import arabic_arm, coptic_arm, engine, italian_arm, latin_arm

HERE = pathlib.Path(__file__).resolve().parent
AUDIT = HERE.parent / "arabic-scriptures-audit"
NOTES = "ABCDEFG"
FIFTH = dict(zip(NOTES, "EFGABCD"))


# --- Loaders: seated corpora of record, reused as seated -----------
def load_quran():
    root = ET.parse(AUDIT / "quran/data/quran-uthmani.xml").getroot()
    units = []
    for sura in root.iter("sura"):
        text = "\n".join(a.get("text", "") for a in sura.iter("aya"))
        units.append((f"Surah {sura.get('index')} {sura.get('name')}", text))
    return units


def load_hadith():
    data = json.loads((AUDIT / "hadith-collections/data/ara-bukhari.json")
                      .read_text(encoding="utf-8"))
    by_book = collections.defaultdict(list)
    for h in data["hadiths"]:
        ref = h["reference"]
        book = (ref if isinstance(ref, dict)
                else ast.literal_eval(ref))["book"]
        by_book[book].append(h["text"])
    return [(f"Kitab {b}", "\n".join(by_book[b])) for b in sorted(by_book)]


def load_bible():
    units = []
    for f in sorted((AUDIT / "arabic-bible/data/usfm").glob("*.usfm")):
        text = f.read_text(encoding="utf-8", errors="ignore")
        text = re.sub(r"\\f .*?\\f\*", " ", text, flags=re.S)  # footnotes out
        text = re.sub(r"\\[a-z]+\d*\s?", " ", text)            # markers out
        text = re.sub(r"\d+", " ", text)                       # verse nos out
        units.append((f.stem.split("arb")[0], text))
    return units


def load_shams():
    text = (AUDIT / "shams-al-maarif/data/kubra_djvu.txt").read_text(
        encoding="utf-8", errors="ignore")
    n = len(text)
    return [(f"Kubra OCR block {i+1}/24", text[i*n//24:(i+1)*n//24])
            for i in range(24)]


def load_suhuf():
    data = json.loads((AUDIT / "suhuf/data/attestation_passages.json")
                      .read_text(encoding="utf-8"))
    text = "\n".join(a["text"] for p in data["passages"] for a in p["ayahs"])
    return [("Attestation micro-corpus (descriptive)", text)]


def load_thomas():
    units = []
    for line in (AUDIT / "nag-hammadi/corpus/thomas_coptic_raw.txt") \
            .read_text(encoding="utf-8").splitlines():
        m = re.match(r"(\d+)\s+(.*)", line)
        if m:
            units.append((f"Logion {m.group(1)}", m.group(2)))
    return units


# --- Frozen courts --------------------------------------------------
def court(arm, units, reference_stream=None):
    streams, foreign_total, chairs_present = [], 0, set()
    for label, text in units:
        s, tok, chairs = engine.pitch_stream(arm, text)
        streams.append((label, s))
        foreign_total += sum(tok["foreign"].values())
        chairs_present.update(chairs)
    rows, built = [], []
    for idx, (label, s) in enumerate(streams):
        if reference_stream is not None:
            other = collections.Counter(reference_stream)
        else:
            other = collections.Counter()
            for j, (_, s2) in enumerate(streams):
                if j != idx:
                    other.update(s2)
        ot = sum(other.values()) or 1
        ref = {L: other.get(L, 0) / ot for L in NOTES}
        c = collections.Counter(s)
        n = len(s) or 1
        tvd = sum(abs(c.get(L, 0) / n - ref[L]) for L in NOTES) / 2
        segs = [s[i*len(s)//4:(i+1)*len(s)//4] for i in range(4)]
        mode, mn = c.most_common(1)[0] if s else ("A", 0)
        share = mn / n
        agree = sum(1 for seg in segs if seg and
                    collections.Counter(seg).most_common(1)[0][0] == mode) / 4
        devs = {L: c.get(L, 0)/n - ref[L] for L in NOTES}
        pos = sum(max(0, x) for x in devs.values())
        tonal = (max(0, devs[mode]) + max(0, devs[FIFTH[mode]])) / pos if pos else 0
        key = share >= 0.20 and agree >= 2/3 and tonal >= 0.50 and tvd >= 0.05
        grams = collections.Counter(s[i:i+8] for i in range(len(s)-7))
        top = grams.most_common(1)[0] if grams else ("", 0)
        phrase, notfreq = top[1] >= 3, tvd >= 0.10
        if notfreq and key and phrase:
            built.append(label)
        rows.append({"unit": label, "notes": len(s), "tvd": round(tvd, 4),
                     "not_frequency": notfreq, "key": key, "modal": mode,
                     "modal_pct": round(100*share, 1),
                     "seg_agree_pct": round(100*agree, 1),
                     "tonal_pct": round(100*tonal, 1), "phrase": phrase,
                     "top8": top[0], "top8_n": top[1]})
    pooled = collections.Counter("".join(s for _, s in streams))
    total = sum(pooled.values())
    return {"arm": "native-phonology", "units": len(streams),
            "notes": total,
            "pct": {L: round(100*pooled.get(L, 0)/total, 1) for L in NOTES},
            "max_tvd": max((r["tvd"] for r in rows), default=0),
            "not_frequency_units": sum(r["not_frequency"] for r in rows),
            "key_units": sum(r["key"] for r in rows),
            "phrase_units": sum(r["phrase"] for r in rows),
            "built_units": built,
            "verdict": "BUILT" if built else "UNBUILT",
            "foreign_counted_total": foreign_total,
            "chairs_present": sorted(chairs_present),
            "rows": rows}


SEATS = [
    ("quran", arabic_arm, load_quran,
     "Tanzil Uthmani v1.1 entire, 114 surahs (CC BY 3.0, seated)"),
    ("hadith", arabic_arm, load_hadith,
     "Sahih al-Bukhari Arabic layer entire, kitabs as units (seated)"),
    ("arabic-bible", arabic_arm, load_bible,
     "Van Dyck 1865 Arabic Bible entire, 66 books, USFM (seated)"),
    ("shams-al-maarif", arabic_arm, load_shams,
     "Kubra printed-edition OCR layer entire, 24 blocks; verdict "
     "binds OCR layer, not al-Buni's page (scope as audit)"),
    ("nag-hammadi", coptic_arm, load_thomas,
     "Coptic Gospel of Thomas entire, logia as units (PD transcription)"),
]


def main():
    summary = {}
    quran_stream = None
    for name, arm, loader, scope in SEATS:
        units = loader()
        res = court(arm, units)
        res.update({"seat": name, "tongue": arm.__name__, "scope": scope})
        # Roundtrip measured on first unit entire + chairs present.
        st = engine.stats(arm, units[0][1], units[0][0])
        res["roundtrip_first_unit"] = {
            "unit": units[0][0], "notes": st["notes"],
            "exact_percent": st["roundtrip_exact_percent"],
            "identical": st["roundtrip_sequence_identical"]}
        (HERE / f"battery-{name}.json").write_text(
            json.dumps(res, ensure_ascii=False, indent=2))
        summary[name] = {k: res[k] for k in
                         ("verdict", "notes", "units", "max_tvd",
                          "not_frequency_units", "key_units",
                          "phrase_units", "built_units", "pct",
                          "foreign_counted_total")}
        summary[name]["roundtrip_first_unit"] = res["roundtrip_first_unit"]
        print(name, summary[name])
        if name == "quran":
            quran_stream = "".join(
                engine.pitch_stream(arm, t)[0] for _, t in units)
    # Suhuf: NO CORPUS for the scrolls; micro-corpus descriptive vs
    # Quran pooled reference. Verdict descriptive, never probative.
    units = load_suhuf()
    res = court(arabic_arm, units, reference_stream=quran_stream)
    res.update({"seat": "suhuf", "tongue": "arabic_arm",
                "scope": "Suhuf themselves NO CORPUS (no extant text); "
                         "attestation micro-corpus descriptive only, "
                         "TVD vs Quran pooled stream",
                "verdict": "NO CORPUS (micro-corpus descriptive: "
                           + res["verdict"] + ")"})
    st = engine.stats(arabic_arm, units[0][1], units[0][0])
    res["roundtrip_first_unit"] = {"unit": units[0][0], "notes": st["notes"],
                                   "exact_percent": st["roundtrip_exact_percent"],
                                   "identical": st["roundtrip_sequence_identical"]}
    (HERE / "battery-suhuf.json").write_text(
        json.dumps(res, ensure_ascii=False, indent=2))
    summary["suhuf"] = {k: res[k] for k in
                        ("verdict", "notes", "units", "max_tvd", "pct",
                         "not_frequency_units", "key_units",
                         "phrase_units",
                         "foreign_counted_total", "built_units")}
    print("suhuf", summary["suhuf"])
    # NOT-SEATED seats: instrument built, battery can't, proof/lift.
    summary["gospel-of-barnabas"] = {
        "verdict": "NOT-SEATED (instrument BUILT: italian_arm)",
        "proof": "own tongue Italian; seated corpus is Ragg 1907 "
                 "English; reachable Italian is interleaved OCR, "
                 "parted road in audit",
        "lift": "seated Italian manuscript-tradition text in corpus seat"}
    summary["picatrix"] = {
        "verdict": "NOT-SEATED (instruments BUILT: arabic_arm + latin_arm)",
        "proof": "Ghaya Arabic (Ritter) and Pingree Latin NOT REACHED; "
                 "seated layers are copyright English translations "
                 "(2002/2019), gate never crossed",
        "lift": "lawful seated Ritter Arabic or Pingree Latin text"}
    (HERE / "battery-summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2))
    # Samples: real first units where corpus seated; synthetic
    # inventory ladders where NOT-SEATED, labeled synthetic.
    (HERE / "samples").mkdir(exist_ok=True)
    q = load_quran()[0]
    (HERE / "samples/sample-quran-surah1-arabic.abc").write_text(
        engine.encode(arabic_arm, q[1], "Surah 1 al-Fatiha -- Arabic native arm")[0])
    t = load_thomas()
    (HERE / "samples/sample-thomas-prologue-coptic.abc").write_text(
        engine.encode(coptic_arm, t[0][1] + "\n" + t[1][1],
                      "Thomas prologue+logion1 -- Coptic native arm")[0])
    it_text = " ".join(italian_arm.CHAIR_TEXT[c] +
                       ("e" if c in ("cʃ", "gʤ", "scʃ", "ccʃ", "ggʤ",
                                     "sscʃ", "ch", "gh")
                        else "a" if c == "gli" else "")
                       for c in italian_arm.CHAIR_INFO)
    (HERE / "samples/sample-italian-SYNTHETIC-inventory.abc").write_text(
        engine.encode(italian_arm, it_text,
                      "SYNTHETIC inventory ladder -- Italian arm, NO corpus")[0])
    la_text = " ".join(latin_arm.CHAIR_INFO.keys())
    (HERE / "samples/sample-latin-SYNTHETIC-inventory.abc").write_text(
        engine.encode(latin_arm, la_text,
                      "SYNTHETIC inventory ladder -- Latin arm, NO corpus")[0])
    print("samples written")


if __name__ == "__main__":
    main()
# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
