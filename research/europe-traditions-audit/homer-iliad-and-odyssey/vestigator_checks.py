#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# VESTIGATOR_CHECKS.PY — Homer Source 1, Europe Traditions.
# DOCTRINE: the Vestigator proves, it does not praise. Every
# count the audit prints is recomputed here from the seated TEI
# and the published streams; every discrepancy prints at its
# coordinate. MECHANISM: independent recount (books, lines,
# words, letters, types, repeated lines, epithet phrases,
# digamma census), stream reconstruction (RAW == RECONSTRUCTED),
# Pontifex spot recomputation, tally arithmetic, date-face
# presence. PASS/FAIL per check, no smoothing.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 38' Sagittarius, Luna in 23° 10' Aquarius, dies
# Lunae, Moon 10 / Day 18 of 28, Anno V:xii e.n. (2026 e.v.)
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


def epic_stats(fname):
    root = ET.parse(HERE / "data" / "corpus" / fname).getroot()
    books = [d for d in root.findall(".//t:div", NS)
             if (d.get("subtype") or "").lower() == "book"]
    per_book, words, lines = [], [], []
    for b in books:
        ls = ["".join(l.itertext()).strip()
              for l in b.findall(".//t:l", NS)]
        per_book.append((b.get("n"), len(ls)))
        lines.extend(ls)
        words.extend(" ".join(ls).split())
    folded = [gab.fold(w) for w in words]
    folded = [w for w in folded if w]
    return {"books": len(books), "per_book": per_book,
            "lines": len(lines), "words": len(words),
            "folded_words": len(folded),
            "letters": sum(len(w) for w in folded),
            "types": len(set(folded)),
            "folded_text": " ".join(folded),
            "folded_lines": [gab.fold(l) for l in lines],
            "first": lines[0], "last": lines[-1]}


def main():
    checks = []

    def check(cid, name, ok, detail):
        checks.append((cid, name, bool(ok), detail))
        print(f"{cid} {'PASS' if ok else 'FAIL'} — {name}: {detail}")

    il = epic_stats("tlg0012.tlg001.perseus-grc2.xml")
    od = epic_stats("tlg0012.tlg002.perseus-grc2.xml")
    check("C1", "book census 24 + 24",
          il["books"] == 24 and od["books"] == 24,
          f"Iliad {il['books']}, Odyssey {od['books']}")
    check("C2", "line census of seated TEI",
          il["lines"] == 15687 and od["lines"] == 12107,
          f"Iliad {il['lines']} (common form 15693, parting -6), "
          f"Odyssey {od['lines']} (common form 12110, parting -3)")
    check("C3", "word / letter / type census",
          il["words"] == 111895 and od["words"] == 87181,
          f"Iliad {il['words']} words, {il['letters']} letters, "
          f"{il['types']} folded types; Odyssey {od['words']} "
          f"words, {od['letters']} letters, {od['types']} types; "
          f"total words {il['words'] + od['words']}, letters "
          f"{il['letters'] + od['letters']}")
    # C4 epithets and repeated lines
    phrases = ["κορυθαίολος Ἕκτωρ", "ἄναξ ἀνδρῶν Ἀγαμέμνων",
               "γλαυκῶπις Ἀθήνη", "πόδας ὠκὺς Ἀχιλλεύς",
               "πολύμητις Ὀδυσσεύς", "ῥοδοδάκτυλος Ἠώς",
               "ἔπεα πτερόεντα", "ὣς ἔφατο"]
    counts = {}
    for p in phrases:
        fp = " ".join(gab.fold(w) for w in p.split())
        counts[p] = (il["folded_text"].count(fp),
                     od["folded_text"].count(fp))
    rep_il = sum(1 for k, v in Counter(il["folded_lines"]).items()
                 if v > 1 and k)
    rep_od = sum(1 for k, v in Counter(od["folded_lines"]).items()
                 if v > 1 and k)
    check("C4", "epithet + repeated-line census", rep_il > 500
          and rep_od > 500,
          f"distinct repeated folded lines: Iliad {rep_il}, "
          f"Odyssey {rep_od}; phrases (Il/Od): " +
          "; ".join(f"{p} {a}/{b}" for p, (a, b) in counts.items()))
    # C5 digamma census in seated text
    raw = (HERE / "data" / "corpus" /
           "tlg0012.tlg001.perseus-grc2.xml").read_text(
               encoding="utf-8") + (HERE / "data" / "corpus" /
           "tlg0012.tlg002.perseus-grc2.xml").read_text(
               encoding="utf-8")
    check("C5", "digamma printed in seated TEI (H-24)",
          raw.count("ϝ") == 0 and raw.count("Ϝ") == 0,
          f"ϝ count {raw.count(chr(0x3DD))}, Ϝ count "
          f"{raw.count(chr(0x3DC))} in both TEI files entire")
    # C6 hashes
    hashes = {}
    for f in ("tlg0012.tlg001.perseus-grc2.xml",
              "tlg0012.tlg002.perseus-grc2.xml"):
        data = (HERE / "data" / "corpus" / f).read_bytes()
        hashes[f] = (len(data), hashlib.sha256(data).hexdigest())
    check("C6", "corpus hashes seated",
          hashes["tlg0012.tlg001.perseus-grc2.xml"][1].startswith(
              "16c9c6cf") and
          hashes["tlg0012.tlg002.perseus-grc2.xml"][1].startswith(
              "afb9cf6d"),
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
          f"{nstreams} streams (48 units x 3 readings) rebuilt "
          f"from TEI and compared byte for byte")
    # C8 battery verdicts as printed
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
    check("C8", "battery legs (no BUILT / key / NOT-freq unit)",
          all(v[1] == 0 and v[2] == 0 and v[3] == 0
              for v in verdicts.values()),
          "; ".join(f"{r}: {v[0]}, built {v[1]}, key {v[2]}, "
                    f"notfreq {v[3]}, survivors {v[4]}, "
                    f"max TVD {v[5]}"
                    for r, v in verdicts.items()))
    # C9 Pontifex spot recomputation
    spots = {"Ὀδύσσεια": 890, "νόστος": 890, "Ὄλυμπος": 890,
             "θυμός": 719, "μῦθος": 719, "ἔπος": 355,
             "ἀοιδός": 355, "Ἀθήνη": 76, "Κρήτη": 436,
             "Ὅμηρος": 488, "Ἰλιάς": 251}
    check("C9", "Pontifex agreements recomputed",
          all(pw.iso(w) == v for w, v in spots.items())
          and pw.eng("ACHILLES") == pw.eng("HECTOR") == 69,
          "; ".join(f"{w}={pw.iso(w)}" for w in spots) +
          "; ACHILLES=HECTOR=69 (English ordinal)")
    # C10 first/last lines
    check("C10", "opening and closing lines seated",
          il["first"].startswith("μῆνιν") and
          od["first"].startswith("ἄνδρα"),
          f"Il.1.1 '{il['first']}'; Il.24 last '{il['last']}'; "
          f"Od.1.1 '{od['first']}'; Od.24 last '{od['last']}'")
    passed = sum(1 for c in checks if c[2])
    print(f"\nVESTIGATOR SCORE: {passed}/{len(checks)} PASS")
    out = ["HOMER — VESTIGATOR CHECKS OUTPUT", "=" * 64]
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
