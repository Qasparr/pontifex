#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
RUN BATTERY -- Africa native arms over seated lawful corpora only.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice).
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
MECHANISM: frozen Aymara-pattern courts (engine.battery) per tongue
over the audit's seated units; NOT-SEATED where the audit seated no
running corpus or the text layer is not redistributed locally --
reasoning/proof/lift printed in each JSON, gates never crossed.
DOCTRINE: instrument BUILT != composition BUILT; verdict honest.
Inputs: audit corpora of record. Outputs: battery/*.json,
samples/*.abc. Tolerances: criteria frozen before the run.
93 -- Live, Love, and let Love, Live.
"""
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from native_arm_engine import battery
import coptic_native_arm, egyptian_uniliteral_native_arm, geez_native_arm
import hausa_native_arm, igbo_native_arm, manding_native_arm, dan_native_arm
import swahili_native_arm, tamazight_native_arm, yoruba_native_arm
import taa_native_arm, ju_native_arm, dinka_native_arm

HERE = pathlib.Path(__file__).parent
AUDIT = HERE.parent / "africa-traditions-audit"
THOMAS = (HERE.parent / "arabic-scriptures-audit/nag-hammadi/corpus/"
          "thomas_coptic_raw.txt")

MANDING_EXHIBIT = ("Sunjata Keita Sogolon Sumanguru Kante Kirina Kurukan "
    "Fuga Balla Fasseke Kouyate Niani Manden jeli kora balafon Sosso "
    "Mari Jata Naré Maghan Konate Dankaran Touman Nana Triban Fakoli "
    "Kamara Sundiata Sonjara")
DAN_EXHIBIT = ("Bhouou waa diông wo bhe wo ke bhaze ka Yi do ka eu wo "
    "dho nie dhia Dhè wo dho dhè wo a ga wo dhieu bhe wo wu kwi do "
    "yeu ma Wu kwi bhe dhè wo a yeu eu wo a ga")


def not_seated(arm, reasoning, proof, lift):
    return {"arm": arm.name, "instrument": "BUILT",
            "composition_verdict": "NOT-SEATED",
            "reasoning": reasoning, "proof": proof, "lift": lift}


def descriptive(arm, text, reasoning, proof, lift):
    r = not_seated(arm, reasoning, proof, lift)
    s = arm.pitch_stream(text)
    import collections
    grams = collections.Counter(s[i:i+8] for i in range(len(s)-7))
    r.update({"exhibit_notes": len(s),
              "exhibit_modal": collections.Counter(s).most_common(1),
              "exhibit_top8": grams.most_common(1),
              "stats": arm.stats(text)})
    return r


def units_from_files(pattern):
    return [(p.stem, p.read_text(encoding="utf-8", errors="ignore"))
            for p in sorted(AUDIT.glob(pattern))]


def main():
    out = {}
    # Source 1: Egyptian + Coptic. Thomas split in 6 saying-blocks.
    thomas = THOMAS.read_text(encoding="utf-8")
    lines = [l for l in thomas.splitlines() if l.strip()]
    blocks = [(f"thomas-block-{i+1}",
               "\n".join(lines[i*len(lines)//6:(i+1)*len(lines)//6]))
              for i in range(6)]
    out["egyptian-and-coptic"] = {
        "coptic": battery(coptic_native_arm.ARM, blocks),
        "egyptian-uniliteral": not_seated(
            egyptian_uniliteral_native_arm.ARM,
            "Instrument built (24 uniliteral chairs); running sign "
            "corpus not seated locally -- TLA dump was analysed and "
            "hashed, not republished in the audit folder.",
            "CORPUS-SEAT: CC BY-SA TLA v18, 12,773 sentences, "
            "182,121 signs; only derived streams seated locally, "
            "which are ORDER notes, not signs.",
            "Re-fetch TLA under its licence, hash on arrival, run "
            "battery on uniliteral sign stream; full-sign arm also "
            "needs a seated biliteral/logogram sound inventory.")}
    # Source 2: Ge'ez
    out["geez-henok-and-kebra-nagast"] = {"geez": not_seated(
        geez_native_arm.ARM,
        "Instrument built (202 fidal signs); Henok/Kebra text layer "
        "not redistributed locally under its noncommercial "
        "permission seat.",
        "CORPUS-SEAT: Beta masahift TEI CC BY-SA file licence, "
        "edition text layer noncommercial permission; hashes/"
        "streams seated, full text not in folder.",
        "Re-fetch TEI via audit fetch_corpus.py under that "
        "permission for analysis, run battery per work/chapter.")}
    # Source 6: Hausa + Igbo
    out["hausa-and-igbo"] = {
        "hausa": battery(hausa_native_arm.ARM, units_from_files(
            "hausa-and-igbo/data/corpus/hawiki-*.txt")),
        "igbo": battery(igbo_native_arm.ARM, units_from_files(
            "hausa-and-igbo/data/corpus/igwiki-*.txt"))}
    # Source 5: Mande + Dan exhibits
    gate = ("Exhibit micro-corpus only; full native corpora "
            "NOT-SEATED in audit (MD-23/MD-24).",
            "175/100 exhibit tokens against no seated frequency "
            "baseline; conjunction leg 1 cannot seat.",
            "Licensed machine-readable Sunjata/Dan corpus seated "
            "and hashed; battery re-runs without new commission.")
    out["mande-sunjata-and-dan"] = {
        "manding": descriptive(manding_native_arm.ARM,
                               MANDING_EXHIBIT, *gate),
        "dan": descriptive(dan_native_arm.ARM, DAN_EXHIBIT, *gate)}
    # Source 7: Swahili, stanza blocks of 10 per recension (audit units)
    units = []
    for fname, tag in (("inkishafi-south-mombasa.txt", "south"),
                       ("inkishafi-north-lamu.txt", "north")):
        text = (AUDIT / "swahili-tambuka-and-inkishafi/data/corpus"
                / fname).read_text(encoding="utf-8", errors="ignore")
        parts = [p for p in re.split(
            r"(?m)^(?=\[?\d+\]\.?\s|^\d+\.\s)", text) if p.strip()]
        for i in range(0, len(parts), 10):
            units.append((f"{tag}-{i//10}", "\n".join(parts[i:i+10])))
    sw = battery(swahili_native_arm.ARM, units)
    sw["tambuka"] = "exhibit only, NOT-SEATED entire (audit SW-11)"
    out["swahili-tambuka-and-inkishafi"] = {"swahili": sw}
    # Source 3: Tifinagh, 500 articles in 10 blocks of 50
    zgh = json.loads((AUDIT / "tifinagh-and-amazigh/data/zgh_corpus.json")
                     .read_text(encoding="utf-8"))
    arts = zgh["articles"]
    blocks = [(f"zgh-block-{i//50+1}",
               "\n".join(a["text"] for a in arts[i:i+50]))
              for i in range(0, len(arts), 50)]
    out["tifinagh-and-amazigh"] = {
        "tamazight": battery(tamazight_native_arm.ARM, blocks)}
    # Source 4: Yoruba witness (not ese)
    out["yoruba-ifa"] = {"yoruba": battery(
        yoruba_native_arm.ARM,
        units_from_files("yoruba-ifa/data/corpus/*.txt"))}
    # Source 8: click and phonation courses
    gate8 = ("No running native text seated; phoneme/series lists "
             "are not a stream.",
             "CORPUS-SEAT gate: Traill dictionary modern copyright "
             "apparatus; no licensed Taa/Ju/Dinka corpus reached.",
             "Licensed machine-readable corpus (dictionary data "
             "release, DoBeS access, community corpus) seats the "
             "stream and the battery runs.")
    out["click-and-phonation-courses"] = {
        "taa-vowel-phonation": not_seated(taa_native_arm.ARM, *gate8),
        "ju-vowel-phonation": not_seated(ju_native_arm.ARM, *gate8),
        "dinka": not_seated(dinka_native_arm.ARM, *gate8),
        "click-influx": {
            "instrument": "NOT-SEATED",
            "reasoning": "Click influx/accompaniment inventory is "
                         "not seated in the audit record; only "
                         "vowel phonation courses are.",
            "proof": "TABVLA/CORPUS-SEAT seat vowel series entire; "
                     "no click consonant grid, accompaniment "
                     "series, or orthography of record seated.",
            "lift": "Seat Traill/Ju consonant grids (influx x "
                    "accompaniment) from a lawful source; clicks "
                    "then take their own axis, never folded."}}
    for source, data in out.items():
        (HERE / "battery" / f"{source}.json").write_text(
            json.dumps(data, ensure_ascii=False, indent=2),
            encoding="utf-8")
        for tongue, r in data.items():
            print(source, tongue, r.get("composition_verdict"),
                  r.get("notes", r.get("exhibit_notes", "-")),
                  "maxTVD", r.get("max_tvd", "-"),
                  "built", r.get("built_units", "-"))
    # Samples: corpus excerpt or labelled inventory traversal
    samples = {
        "coptic": (coptic_native_arm.ARM, "\n".join(lines[:4])),
        "egyptian-uniliteral": (egyptian_uniliteral_native_arm.ARM,
            " ".join(egyptian_uniliteral_native_arm.CHAIRS)),
        "geez": (geez_native_arm.ARM,
                 "ጽዮን ቅድስት ሰማያዊት ታቦተ ሕጉ ለእግዚኣብሔር"),
        "hausa": (hausa_native_arm.ARM, units_from_files(
            "hausa-and-igbo/data/corpus/hawiki-Afirka.txt")[0][1][:700]),
        "igbo": (igbo_native_arm.ARM, units_from_files(
            "hausa-and-igbo/data/corpus/igwiki-Uche.txt")[0][1][:700]),
        "manding": (manding_native_arm.ARM, MANDING_EXHIBIT),
        "dan": (dan_native_arm.ARM, DAN_EXHIBIT),
        "swahili": (swahili_native_arm.ARM, units[0][1][:700]),
        "tamazight": (tamazight_native_arm.ARM, arts[0]["text"][:700]),
        "yoruba": (yoruba_native_arm.ARM, units_from_files(
            "yoruba-ifa/data/corpus/ifa-c5d4c3.txt")[0][1][:700]),
        "taa-vowel-phonation": (taa_native_arm.ARM,
            " ".join(taa_native_arm.CHAIRS)),
        "ju-vowel-phonation": (ju_native_arm.ARM,
            " ".join(ju_native_arm.CHAIRS)),
        "dinka": (dinka_native_arm.ARM,
                  " ".join(dinka_native_arm.CHAIRS)),
    }
    for name, (arm, text) in samples.items():
        abc, _ = arm.encode(text, title=f"{arm.title} -- sample")
        (HERE / "samples" / f"sample-{name}.abc").write_text(
            abc, encoding="utf-8")
    print("samples", len(samples))
    return out


if __name__ == "__main__":
    main()
# 93 -- Live, Love, and let Love, Live.
