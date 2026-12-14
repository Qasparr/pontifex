#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# VESTIGATOR_CHECKS.PY — Source 2, Europe Traditions: Hesiod's
# Theogony (Works and Days witness) and the Orphic Hymns.
# DOCTRINE: the Vestigator proves, it does not praise. Every
# count the audit prints is recomputed here from the seated
# corpora and the published streams; every discrepancy prints at
# its coordinate. MECHANISM: independent recount (hymns, lines,
# words, letters, types, Muses, Pandora seats, invocation
# counts, fumigation rubrics, digamma census), stream
# reconstruction (RAW == RECONSTRUCTED), Pontifex spot
# recomputation, battery legs, opening/closing lines.
# PASS/FAIL per check, no smoothing.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 38' Sagittarius (262° 38' ecliptical), Luna in
# 23° 14' Aquarius (323° 14' ecliptical), dies Lunae,
# Moon 10 / Day 18 of 28, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import hashlib
import json
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

import greek_abc_battery as gab
import pontifex_weighing as pw

HERE = Path(__file__).resolve().parent
NS = {"t": "http://www.tei-c.org/ns/1.0"}


def tei_lines(fname):
    root = ET.parse(HERE / "data" / "corpus" / fname).getroot()
    return [(l.get("n"), "".join(l.itertext()).strip())
            for l in root.findall(".//t:l", NS)]


def orphic_seats():
    seats, cur = [], None
    for raw in (HERE / "data" / "corpus" /
                "orphic-hymns-abel1885.txt").read_text(
                    encoding="utf-8").splitlines():
        if raw.startswith("@@ "):
            cur = {"head": raw[3:], "fumigation": "", "lines": []}
            seats.append(cur)
        elif raw.startswith("@fumigation "):
            cur["fumigation"] = raw[len("@fumigation "):]
        elif raw.startswith("#") or not raw.strip():
            continue
        else:
            cur["lines"].append(raw)
    return seats


def stats(lines):
    words = " ".join(lines).split()
    folded = [gab.fold(w) for w in words]
    folded = [w for w in folded if w]
    fl = [" ".join(gab.fold(w) for w in l.split()) for l in lines]
    return {"lines": len(lines), "words": len(words),
            "letters": sum(len(w) for w in folded),
            "types": len(set(folded)),
            "repeated": sum(1 for k, v in Counter(fl).items()
                            if v > 1 and k),
            "folded_text": " ".join(folded)}


def main():
    checks = []

    def check(cid, name, ok, detail):
        checks.append((cid, name, bool(ok), detail))
        print(f"{cid} {'PASS' if ok else 'FAIL'} — {name}: {detail}")

    th = tei_lines("tlg0020.tlg001.perseus-grc2.xml")
    wd = tei_lines("tlg0020.tlg002.perseus-grc2.xml")
    oh = orphic_seats()
    th_s = stats([t for _, t in th])
    wd_s = stats([t for _, t in wd])
    oh_all = stats([l for s in oh for l in s["lines"]])
    oh_87 = stats([l for s in oh[1:] for l in s["lines"]])

    # C1 hymn census + fumigation rubrics (HO-18, HO-23)
    fum = sum(1 for s in oh[1:] if s["fumigation"])
    check("C1", "Orphic census 87 hymns + proem, fumigations",
          len(oh) == 88 and fum == 78,
          f"seats {len(oh)} (proem + {len(oh) - 1} hymns); "
          f"fumigation rubrics {fum} of 87; hymn lengths "
          f"{min(len(s['lines']) for s in oh[1:])}-"
          f"{max(len(s['lines']) for s in oh[1:])} lines")
    # C2 line census + counting partings (HO-04, HO-05)
    th_lettered = [n for n, _ in th if not n.isdigit()]
    wd_lettered = [n for n, _ in wd if not n.isdigit()]
    wd_nums = {int(n) for n, _ in wd if n.isdigit()}
    check("C2", "line census of seated corpora",
          len(th) == 1042 and len(wd) == 831
          and oh_all["lines"] == 1066,
          f"Theogony {len(th)} elements (common 1022, parting "
          f"+20; lettered {th_lettered[0]}-{th_lettered[-1]}); "
          f"Works {len(wd)} (common 828, parting +3; lettered "
          f"{wd_lettered}, numbering gap "
          f"{sorted(set(range(1, 829)) - wd_nums)}); Orphic "
          f"entire {oh_all['lines']} (proem "
          f"{len(oh[0]['lines'])} + 87 hymns {oh_87['lines']})")
    # C3 word/letter/type census
    check("C3", "word / letter / type census",
          th_s["words"] == 7039 and oh_all["words"] == 6442,
          f"Theogony {th_s['words']} words, {th_s['letters']} "
          f"letters, {th_s['types']} types; Works "
          f"{wd_s['words']}/{wd_s['letters']}/{wd_s['types']}; "
          f"Orphic entire {oh_all['words']}/{oh_all['letters']}"
          f"/{oh_all['types']} (87 hymns {oh_87['words']}/"
          f"{oh_87['letters']}/{oh_87['types']})")
    # C4 named-seat census: Muses, Pandora, invocations, Dionysos
    muses = ["κλειω", "ευτερπη", "θαλεια", "μελπομενη",
             "τερψιχορη", "ερατω", "πολυμνια", "ουρανιη",
             "καλλιοπη"]
    muse_hits = {m: th_s["folded_text"].count(m) for m in muses}
    pandora_th = th_s["folded_text"].count("πανδωρ")
    pandora_wd = wd_s["folded_text"].count("πανδωρ")
    klythi = oh_87["folded_text"].count("κλυθι")
    elthe = oh_87["folded_text"].count("ελθε")
    dion_titles = [s["head"] for s in oh
                   if any(k in s["head"] for k in
                          ("Διονύσ", "Λικνίτ", "Περικιόν",
                           "Λυσίου", "Τριετηρ", "Ἀμφιετ", "Περικιον",
                           "Σαβαζ"))]
    check("C4", "named-seat census (Muses/Pandora/invocation)",
          all(v >= 1 for v in muse_hits.values())
          and pandora_th == 0 and pandora_wd >= 1,
          f"Muses in Theogony {muse_hits}; Πανδωρ- Theogony "
          f"{pandora_th} / Works {pandora_wd}; Orphic 87 "
          f"κλῦθι {klythi}, ἐλθέ {elthe}; Dionysiac title "
          f"seats {len(dion_titles)} {dion_titles}; repeated "
          f"folded lines Th {th_s['repeated']}, WD "
          f"{wd_s['repeated']}, OH {oh_all['repeated']}")
    # C5 digamma census (HO-35)
    raw = ""
    for f in ("tlg0020.tlg001.perseus-grc2.xml",
              "tlg0020.tlg002.perseus-grc2.xml",
              "orphic-hymns-abel1885.txt"):
        raw += (HERE / "data" / "corpus" / f).read_text(
            encoding="utf-8")
    check("C5", "digamma printed in seated corpora (HO-35)",
          raw.count("ϝ") == 0 and raw.count("Ϝ") == 0,
          f"ϝ count {raw.count(chr(0x3DD))}, Ϝ count "
          f"{raw.count(chr(0x3DC))} in all three seated files")
    # C6 hashes
    hashes = {}
    for f in ("tlg0020.tlg001.perseus-grc2.xml",
              "tlg0020.tlg002.perseus-grc2.xml",
              "orphic-hymns-abel1885.txt",
              "orphic-hymns-manifest.json"):
        data = (HERE / "data" / "corpus" / f).read_bytes()
        hashes[f] = (len(data), hashlib.sha256(data).hexdigest())
    check("C6", "corpus hashes seated",
          hashes["tlg0020.tlg001.perseus-grc2.xml"][1].startswith(
              "84628921")
          and hashes["orphic-hymns-abel1885.txt"][1].startswith(
              "f4d54424"),
          "; ".join(f"{f} {n} bytes sha256 {h}"
                    for f, (n, h) in hashes.items()))
    # C7 streams RAW == RECONSTRUCTED
    units = gab.load_corpus()
    ok, nstreams = True, 0
    for rname, (rt, wfn) in gab.READINGS.items():
        for u in units:
            ss = gab.UnitStream(u["segments"], wfn)
            p = (HERE / "data" / "streams" /
                 f"{gab.slug(u['label'])}__{rname}.txt")
            nstreams += 1
            if not p.exists() or p.read_text(
                    encoding="utf-8") != ss.notes:
                ok = False
                print("  stream mismatch:", p.name)
    check("C7", "RAW == RECONSTRUCTED streams", ok,
          f"{nstreams} streams ({len(units)} units x 3 readings) "
          f"rebuilt from seated corpora, byte for byte")
    # C8 battery legs
    verdicts = {}
    for rname in gab.READINGS:
        d = json.loads((HERE / f"abc_results_{rname}.json")
                       .read_text(encoding="utf-8"))
        verdicts[rname] = (d["verdict"], len(d["built_units"]),
                           len(d["key_units"]),
                           len(d["notfreq_units"]),
                           len(d["survivors"]),
                           max(u["distribution"]["tvd"]
                               for u in d["units"]))
    check("C8", "battery legs (no BUILT / NOT-freq unit)",
          all(v[1] == 0 and v[3] == 0 for v in verdicts.values()),
          "; ".join(f"{r}: {v[0]}, built {v[1]}, key {v[2]}, "
                    f"notfreq {v[3]}, survivors {v[4]}, "
                    f"max TVD {v[5]}"
                    for r, v in verdicts.items()))
    # C9 Pontifex spot recomputation
    spots = {"ἀοιδή": 93, "Νύξ": 510, "Κρόνος": 510,
             "Νέμεσις": 510, "Ἐλπίς": 325, "κλέος": 325,
             "Γαῖα": 15, "θεά": 15, "Μοῦσαι": 721,
             "ἄστρον": 721, "Ἡσίοδος": 562, "Ὀρφεύς": 1275}
    check("C9", "Pontifex agreements recomputed",
          all(pw.iso(w) == v for w, v in spots.items())
          and pw.eng("MUSES") == 77,
          "; ".join(f"{w}={pw.iso(w)}" for w in spots) +
          "; MUSES=77 (English ordinal)")
    # C10 first/last lines
    check("C10", "opening and closing lines seated",
          th[0][1].startswith("Μουσάων")
          and oh[0]["lines"][0].startswith("Μάνθανε"),
          f"Th.1 '{th[0][1]}'; Th.1022 '{th[-1][1]}'; "
          f"WD.1 '{wd[0][1]}'; proem 1 '{oh[0]['lines'][0]}'; "
          f"hymn 87 last '{oh[-1]['lines'][-1]}'")
    passed = sum(1 for c in checks if c[2])
    print(f"\nVESTIGATOR SCORE: {passed}/{len(checks)} PASS")
    out = ["HESIOD AND THE ORPHIC HYMNS — VESTIGATOR CHECKS "
           "OUTPUT", "=" * 64]
    for cid, name, ok, detail in checks:
        out.append(f"{cid} {'PASS' if ok else 'FAIL'} — {name}: "
                   f"{detail}")
    out.append(f"VESTIGATOR SCORE: {passed}/{len(checks)} PASS")
    (HERE / "vestigator_checks_output.txt").write_text(
        "\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
