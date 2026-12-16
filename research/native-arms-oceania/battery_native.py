#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
BATTERY_NATIVE.PY -- frozen courts re-struck on the eleven Oceania
native arms. MECHANISM: units exactly as each audit seated them
(strata/wa/blocks/exhibits named per tongue below; corpora read-only
in ../oceania-traditions-audit/), pitch-class stream A-G from the
native arm, courts byte-same in form to the Aymara battery:
NOT-frequency TVD>=0.10 vs pooled-other; KEY modal>=20%, segment
agreement>=2/3 (4 segments), tonal (modal+fifth positive excess)
>=50%, TVD>=0.05; PHRASE repeated 8-note gram >=3x in unit;
composition BUILT iff all three in ONE unit. DOCTRINE: criteria
frozen before the run; instrument BUILT != composition BUILT; a
single exhibit unit cannot court composition -- NOT-SEATED with
proof/lift, never split artificially to manufacture units.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XVI day of December, Dies Mercurii, Sol in Sagittarius,
Anno V:xii e.n. (2026 e.v.)
Scientific Illuminism -- Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
Inputs: seated lawful corpora/exhibits + native arms. Processes:
tokenize, pitch-class stream, three courts. Outputs:
battery-<tongue>.json x11, battery-all.json, sample-<tongue>.abc.
Tolerances: frozen floors above; verdicts honest, tiers printed.
"""
import collections
import importlib
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
AUDIT = HERE.parent / "oceania-traditions-audit"
sys.path.insert(0, str(HERE))

NOTES = "ABCDEFG"
FIFTH = dict(zip(NOTES, "EFGABCD"))
MODULES = ["nyungar_grey", "chamorro", "fijian", "hawaiian", "maori",
           "tok_pisin", "rotokas", "samoan", "tongan", "tahitian",
           "rapa_nui"]


def read(p):
    return pathlib.Path(p).read_text(encoding="utf-8", errors="ignore")


def units_nyungar():
    # MECHANISM: Grey headwords, 10 interleaved strata (audit law).
    corpus = AUDIT / "aboriginal-australian/data/corpus"
    man = json.loads(read(corpus / "manifest.json"))
    words = []
    for r in man["witness"]:
        words += re.findall(r"[^\W\d_]+", read(corpus / r["file"]),
                            flags=re.UNICODE)
    return [(f"Grey stratum {k+1}", " ".join(words[k::10]))
            for k in range(10)]


def units_chamorro():
    # Exhibit wordlists of record (courts_and_abc.py); Marshallese/
    # Carolinian/navigation exhibits excluded -- those tongues print
    # CAN'T in ROSTER, their letters never sounded as Chamorro.
    old = ("hacha hugua tulu fatfat lima gunum fiti gualu sigua manot "
           "maisa lalima guagunum fafiti guagualu sasigua maonot hachiyai "
           "hugiyai limiyai gonmiyai sigiyai manutai takhachun takhuguan "
           "taktulun takfatun takliman takgunum takfitun takgualun "
           "taksiguan takmaonton gatus chalan latte haligi tasa puntan "
           "taotaomona sakman inafamaolek hafa adai maolek guahu finu "
           "chamoru aniti makhana")
    new = ("unu dos tres kuatro singku sais sietti ochu nuebi dies onse "
           "dose trese katotse kinse bente trenta kuarenta singkuenta "
           "sisenta sitenta ochenta nubenta siento mit miyon tenda bola "
           "bumobola nana tata klasi primeru sigundo tetseru kinto sisto "
           "septemu oktabu nebenu desimu")
    return [("chamorro-old-numerals-terms", old),
            ("chamorro-spanish-loan-numerals", new)]


def units_fijian():
    # 40-word lexical exhibit of record (build_instruments.py).
    return [("lexical-exhibit-40",
             "dua rua tolu va lima ono vitu walu ciwa tini bula vinaka "
             "vanua tabu mana yaqona kalou tanoa sevusevu moce yadra "
             "tulou kerekere sega io vale levu vakalevu bulabula "
             "sagavulu drau udolu matanivanua yavusa kalouvu nakauvadra "
             "degei viti bislama pijin")]


def units_hawaiian():
    text = read(AUDIT / "hawaiian/data/corpus/kumulipo.txt")
    parts = re.split(r"(?m)^\[(\d+)\] KA WA [A-Z]+\s*$", text)
    out = []
    for i in range(1, len(parts) - 1, 2):
        haw = " ".join(m.group(2) for m in
                       re.finditer(r"(?m)^(\d{4})\.\s+(.+)$", parts[i + 1]))
        out.append((f"wa-{int(parts[i]):02d}", haw))
    return out


def units_maori():
    corpus = AUDIT / "maori/data/corpus"
    grey = read(corpus / "grey-1854-maori-clean.txt")
    ws = re.findall(r"[A-Za-zĀāĒēĪīŌōŪū]+", grey)
    out = [(f"Grey1854-{i+1}", " ".join(ws[i * len(ws) // 12:
                                           (i + 1) * len(ws) // 12]))
           for i in range(12)]
    man = json.loads(read(corpus / "mi-witness/manifest.json"))
    for m in man:
        out.append((f"Witness-{m['title']}",
                    read(corpus / "mi-witness" / m["file"])))
    return out


def units_tok_pisin():
    corpus = AUDIT / "papuan-new-guinea/data/corpus"
    return [(p.stem, read(p)) for p in sorted(corpus.glob("*.txt"))]


def units_samoan():
    # 1887 Tusi Paia native-token stream, 8 sequential blocks (audit law).
    text = read(AUDIT / "samoan-tongan/data/corpus/"
                        "samoa-bible-1887-tusi-paia.txt").lower()
    keep = [t for t in re.findall(r"[a-z']+", text)
            if len(t) >= 2 and set(t) <= set("aeioufglmnpstv'")]
    per = len(keep) // 8
    return [(f"samoan-{i+1}",
             " ".join(keep[i * per:(i + 1) * per if i < 7 else None]))
            for i in range(8)]


def units_tongan():
    # Gifford 1924 Tongan paragraphs (function density >=25%), 6 blocks.
    func = {"koe", "pea", "ae", "mo", "oe", "ki", "he", "nae", "oku",
            "ka", "ko", "ia", "ai", "mei", "kihe", "o", "e", "a",
            "foki", "leva", "hono", "ene", "nau", "ke", "ihe"}
    text = read(AUDIT / "samoan-tongan/data/corpus/"
                        "gifford-1924-tongan-myths.txt")
    sel = []
    for p in re.split(r"\n\s*\n", text):
        w = re.findall(r"[a-z']+", p.lower())
        if len(w) >= 20 and sum(x in func for x in w) / len(w) >= 0.25:
            sel.append(p)
    keep = [t for t in re.findall(r"[a-z']+", " ".join(sel).lower())
            if set(t) <= set("aefhiklmnopstuvg'")]
    per = len(keep) // 6
    return [(f"tongan-{i+1}",
             " ".join(keep[i * per:(i + 1) * per if i < 5 else None]))
            for i in range(6)]


def units_tahitian():
    # Lexeme exhibit of record (build_audit.py TAH_WORDS).
    return [("lexeme-exhibit",
             "ta'aroa oro tane tu ro'o hina rumia po ao marae ahu mana "
             "tapu reo fenua vai ra'i motu va'a hoe mata tiare manu i'a "
             "honu poe maro ura arioi tahu'a ari'i ra'atira manahune "
             "tahi rua toru maha pae ono hitu va'u iva 'ahuru hanere "
             "tauatini upoo mata ihu vaha niho rima 'avae opu mafatu "
             "toto ivi rouru mahana marama fetia ua mata'i miti one "
             "ra'au tiare 'ura mea tea ereere re'are'a haere mai haere "
             "atu parau 'ite here 'oa'oa riri tai oto 'ata moe ara "
             "tahiti ra'iatea porapora moorea huahine pape'ete "
             "taputapuatea havai'i")]


def units_rapa_nui():
    return [("lexeme-exhibit",
             "makemake haua tangata manu orongo motu nui moai ahu "
             "pukao rano raraku puna pau rongorongo kohau rei miro ivi "
             "atua hopu mata toa ariki henua vai raa marama hetu'u "
             "tahi rua toru ha rima ono hitu va'u iva angahuru upoko "
             "mata ihu haha niho rima va'e kopu toto ivi huruhuru "
             "mahana ua matangi tai one rakau tiare kura tea ereere "
             "mea haere mai oho ki ite here koa riri tangi kata moe "
             "ara rapa nui anakena tongariki tahai akivi te pito kura "
             "hanga roa")]


UNITS = {"nyungar_grey": units_nyungar, "chamorro": units_chamorro,
         "fijian": units_fijian, "hawaiian": units_hawaiian,
         "maori": units_maori, "tok_pisin": units_tok_pisin,
         "rotokas": lambda: [], "samoan": units_samoan,
         "tongan": units_tongan, "tahitian": units_tahitian,
         "rapa_nui": units_rapa_nui}
NOT_SEATED = {
    "fijian": "single 40-word lexical exhibit; no running PD text "
              "seated whole (CORPUS-SEAT Gate 1). Lift: seat named PD "
              "Fijian Bible/Hazlewood edition entire, re-run.",
    "rotokas": "inventory seated, no Rotokas corpus seated or claimed. "
               "Lift: lawful Rotokas running text in units.",
    "tahitian": "single lexeme exhibit; no running PD text seated. "
                "Lift: lawful PD Tahitian running text in units.",
    "rapa_nui": "single lexeme exhibit; no running PD text seated. "
                "Lift: lawful PD Rapa Nui running text in units.",
}


def tvd(s, ref):
    c = collections.Counter(s)
    n = len(s) or 1
    return sum(abs(c.get(L, 0) / n - ref[L]) for L in NOTES) / 2


def court(name, arm, units):
    """Frozen battery. MECHANISM identical in form to Aymara battery."""
    streams, pooled_text = [], []
    for label, text in units:
        tok = arm.tokenize(text)
        chairs = arm.chairs_of(tok["phrases"])
        streams.append((label, "".join(arm.pitch_class(c) for c in chairs),
                        tok))
        pooled_text.append(text)
    total = sum(len(s) for _, s, _ in streams)
    pooled = collections.Counter("".join(s for _, s, _ in streams))
    base = {"tongue": arm.tongue, "module": name, "arm": "native-phonology",
            "chairs": len(arm.spec), "units": len(units), "notes": total,
            "pct": {L: round(100 * pooled.get(L, 0) / total, 1)
                    if total else 0.0 for L in NOTES},
            "foreign_total": sum(sum(t["foreign"].values())
                                 for _, _, t in streams),
            "instrument": "BUILT"}
    if name in NOT_SEATED or len(units) < 2:
        base.update({"composition": "NOT-SEATED",
                     "verdict": "INSTRUMENT BUILT / COMPOSITION NOT-SEATED",
                     "proof_lift": NOT_SEATED.get(name, "fewer than 2 units"),
                     "rows": []})
        return base
    rows, built = [], []
    for idx, (label, s, tok) in enumerate(streams):
        other = collections.Counter()
        for j, (_, s2, _) in enumerate(streams):
            if j != idx:
                other.update(s2)
        ot = sum(other.values()) or 1
        ref = {L: other.get(L, 0) / ot for L in NOTES}
        d = tvd(s, ref)
        segs = [s[i * len(s) // 4:(i + 1) * len(s) // 4] for i in range(4)]
        c = collections.Counter(s)
        mode, mn = c.most_common(1)[0]
        share = mn / len(s)
        agree = sum(1 for seg in segs if seg and
                    collections.Counter(seg).most_common(1)[0][0] == mode) / 4
        devs = {L: c.get(L, 0) / len(s) - ref[L] for L in NOTES}
        pos = sum(max(0, x) for x in devs.values())
        tonal = (max(0, devs[mode]) + max(0, devs[FIFTH[mode]])) / pos \
            if pos else 0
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
                     "foreign": sum(tok["foreign"].values())})
    base.update({"composition": "BUILT" if built else "UNBUILT",
                 "verdict": "BUILT" if built else "UNBUILT",
                 "max_tvd": max(r["tvd"] for r in rows),
                 "not_frequency_units": sum(r["not_frequency"] for r in rows),
                 "key_units": sum(r["key"] for r in rows),
                 "phrase_units": sum(r["phrase"] for r in rows),
                 "built_units": built, "rows": rows})
    return base


def main():
    results = {}
    for name in MODULES:
        mod = importlib.import_module(f"{name}_native_arm")
        res = court(name, mod.ARM, UNITS[name]())
        results[name] = res
        (HERE / f"battery-{name}.json").write_text(
            json.dumps(res, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8")
        abc, _ = mod.ARM.encode(mod.SAMPLE)
        (HERE / f"sample-{name}.abc").write_text(abc, encoding="utf-8")
        print(name, "chairs", res["chairs"], "units", res["units"],
              "notes", res["notes"], "foreign", res["foreign_total"],
              res["verdict"],
              ("maxTVD " + str(res.get("max_tvd"))) if "max_tvd" in res else "")
    (HERE / "battery-all.json").write_text(
        json.dumps(results, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8")


if __name__ == "__main__":
    main()
# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
