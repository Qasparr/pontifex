#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the house gematria doctrine, seated 2026-10-07.
#
# SURVIVOR_ACCOUNTING.PY — Source 4, Europe Traditions:
# the Aeneid and De Rerum Natura (both poems entire).
# MECHANISM: reopens every battery survivor, finds all its
# occurrences in the unit stream, and reads the folded words each
# occurrence touches. DOCTRINE (HYBRID law): a survivor is not
# judged as a blob; the battery's verbatim share counts only
# identical full-word cores, so an inflected formula family
# (kai egeneto and its kin — the translation formulae) prints residue-facing
# until its occurrences are READ. This accounting is that
# reading: modal touched-word sequence share, distinct touched
# sequences, and examples, per survivor. Only what survives
# THIS decomposition is a catch.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 39' Sagittarius (262° 39' ecliptical), Luna in
# 23° 27' Aquarius (323° 27' ecliptical), dies Lunae,
# Moon 10 / Day 18 of 28, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import json
from collections import Counter
from pathlib import Path

import latin_abc_battery as gab

HERE = Path(__file__).resolve().parent


def occurrences(stream, phrase):
    out, i = [], stream.find(phrase)
    while i != -1:
        out.append(i)
        i = stream.find(phrase, i + 1)
    return out


def main():
    units = {u["label"]: u for u in gab.load_corpus()}
    report = {}
    lines = ["THE AENEID AND DE RERVM NATVRA — SURVIVOR ACCOUNTING "
             "(occurrences read)",
             "=" * 64]
    for rname, (rtitle, wfn) in gab.READINGS.items():
        data = json.loads((HERE / f"abc_results_{rname}.json")
                          .read_text(encoding="utf-8"))
        streams = {}
        rows = []
        for sv in data["survivors"]:
            label = sv["unit"]
            if label not in streams:
                streams[label] = gab.UnitStream(
                    units[label]["segments"], wfn)
            ss = streams[label]
            pos = occurrences(ss.notes, sv["phrase"])
            seqs = []
            for p in pos:
                ws = tuple(gab.fold_word(ss.raw_units[ui][1][wi])
                           for ui, wi in
                           ss.words_touched(p, len(sv["phrase"])))
                seqs.append(ws)
            modal, modal_n = Counter(seqs).most_common(1)[0]
            rows.append({
                "unit": label, "phrase": sv["phrase"],
                "length": sv["length"],
                "occurrences": len(pos),
                "distinct_touched_sequences": len(set(seqs)),
                "modal_sequence": " ".join(modal),
                "modal_share": f"{modal_n}/{len(pos)}",
                "modal_fraction": round(modal_n / len(pos), 3),
                "examples": [" ".join(s) for s in
                             list(dict.fromkeys(seqs))[:4]],
                "battery_residue_faces":
                    sv["hybrid"]["residue_faces"]})
        report[rname] = rows
        accounted = sum(1 for r in rows
                        if r["modal_fraction"] >= 0.5)
        lines.append(f"\n#### {rtitle} — {len(rows)} survivors; "
                     f"{accounted} with modal touched-sequence "
                     f"share >= 1/2 ####")
        for r in rows:
            lines.append(
                f"- [{r['unit']}] {r['phrase']} len {r['length']} "
                f"x{r['occurrences']} · distinct touched seqs "
                f"{r['distinct_touched_sequences']} · modal "
                f"{r['modal_share']} '{r['modal_sequence']}' · "
                f"examples: {' | '.join(r['examples'])}")
    (HERE / "survivor_accounting.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=1),
        encoding="utf-8")
    (HERE / "survivor_accounting_output.txt").write_text(
        "\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[:8]))
    for rname, rows in report.items():
        acc = sum(1 for r in rows if r["modal_fraction"] >= 0.5)
        low = [r for r in rows if r["modal_fraction"] < 0.5]
        print(rname, len(rows), "modal>=1/2:", acc,
              "below:", len(low))
        for r in low[:20]:
            print("  LOW", r["unit"], r["phrase"], r["modal_share"],
                  r["examples"])


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
