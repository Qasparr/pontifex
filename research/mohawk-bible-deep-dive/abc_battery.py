#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
THE MOHAWK BIBLE ABC BATTERY -- frozen courts on the PD Gospels
================================================================
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXI day of December, Dies Lunae, Sol in Capricorn,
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

MECHANISM: the house Mohawk native arm (21 chairs,
native-arms-north-america/mohawk_native_arm.py) tokenizes the
public-domain Onasakenrat 1880 four Gospels, split at the landed
OCR's own book boundaries, under ONE attested normalization
(figure 8 = w-sound, the edition's stated orthography) and no
other. Pitch-class streams enter battery_native.court UNCHANGED:
NOT-frequency TVD>=0.10 vs pooled-other; KEY modal>=20%, segment
agreement>=2/3, tonal>=50%, TVD>=0.05; phrase 8-note gram>=3x;
BUILT iff the conjunction holds in one unit. Criteria frozen
2026-12-16 before this run; no threshold moves for this tongue.
DOCTRINE: instrument BUILT is not composition BUILT. Foreign
glyphs (OCR noise, verse numerals, proper-name letters) are
counted, never sounded, never silently repaired in the primary
court. Two declared sensitivity courts ride beside it, marked:
(a) mid-word capital S/B read as w (a measured OCR confusion --
akSa for akwa, OnBari for Onwari), (b) Tatoeba modern-orthography
sentences (CC BY 2.0 FR) as-is, accents foreign per the arm's own
boundary, plus an accent-stripped fold marked as a fold.
The complete modern MHK Bible is rights-gated (Mohawk Bible
Translation Team / Harvey Satewas Gabriel 2023): no modern text
is read, copied, or courted here. Gate with proof, in the MAGVS.
Inputs: landed PD OCR + Tatoeba TSV + house arm + frozen court.
Processes: split, normalize (8->w), tokenize, roundtrip assert,
court, weigh seat-words on the English ordinal bank.
Outputs: audit.json, sample-mohawk-gospels.abc, printed verdict.
Tolerances: roundtrip exact asserted per unit before courts run;
OCR noise counted in foreign, printed, never hidden.
93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

import collections
import hashlib
import json
import pathlib
import re
import sys
import unicodedata

HERE = pathlib.Path(__file__).resolve().parent
ARMS = HERE.parent / "native-arms-north-america"
RAW = HERE.parent / "ojibwe-mohawk-corpus" / "mohawk" / "raw"
sys.path.insert(0, str(ARMS))

import battery_native  # noqa: E402  frozen court, imported whole
import mohawk_native_arm  # noqa: E402

ARM = mohawk_native_arm.ARM

# MECHANISM: book boundaries are line coordinates in the landed
# OCR, verified against its own headings (Satio/Mark/Luc/San).
# DOCTRINE: front matter (lines 0-32) is excluded -- title-page
# English is not Mohawk running text and must not sound.
BOUNDS = [("Matthew-1880", 33, 5126), ("Mark-1880", 5126, 8365),
          ("Luke-1880", 8365, 13868), ("John-1880", 13868, None)]


def stream_of(text):
    """MECHANISM: tokenize, assert ABC roundtrip exact, stream.
    DOCTRINE: a unit that cannot roundtrip does not enter court."""
    tok = ARM.tokenize(text)
    chairs = ARM.chairs_of(tok["phrases"])
    abc, _ = ARM.encode(text)
    assert ARM.chairs_of(ARM.decode(abc)) == chairs, "roundtrip"
    return "".join(ARM.pitch_class(c) for c in chairs), tok, chairs


def court_units(units):
    """MECHANISM: frozen court on [(label, text)].
    DOCTRINE: thresholds live in battery_native, never here."""
    streams, detail = [], {}
    for label, text in units:
        stream, tok, chairs = stream_of(text)
        streams.append((label, stream))
        detail[label] = {
            "notes": len(chairs),
            "foreign_total": sum(tok["foreign"].values()),
            "foreign_top": tok["foreign"].most_common(12),
            "chair_distribution": dict(sorted(
                collections.Counter(chairs).items())),
        }
    return {**battery_native.court(streams), "units": detail}


def main():
    lines = (RAW / "holygospelstrans00onas_djvu.txt").read_text(
        errors="ignore").splitlines()
    # MECHANISM: primary court -- 8->w only, the edition's own law.
    primary = [(name, "\n".join(lines[a:b]).replace("8", "w"))
               for name, a, b in BOUNDS]
    # MECHANISM: sensitivity (a) -- declared OCR repair, marked.
    def repair(text):
        text = re.sub(r"(?<=[a-z])S(?=[a-z])", "w", text)
        return re.sub(r"(?<=[a-z])B(?=[a-z])", "w", text)
    repaired = [(name, repair(text)) for name, text in primary]
    # MECHANISM: sensitivity (b) -- Tatoeba modern control, 4 folds
    # by stride so no fold is one contributor's sitting entire.
    rows = [ln.split("\t")[2] for ln in
            (RAW / "moh_sentences.tsv").read_text().splitlines()
            if len(ln.split("\t")) >= 3]
    tatoeba = [(f"tatoeba-q{i + 1}", "\n".join(rows[i::4]))
               for i in range(4)]
    strip = lambda s: "".join(  # noqa: E731 declared fold, marked
        c for c in unicodedata.normalize("NFD", s)
        if unicodedata.category(c) != "Mn")
    tatoeba_strip = [(name + "-strip", strip(text))
                     for name, text in tatoeba]

    # MECHANISM: seat-word weighing, English ordinal bank (native
    # for English; Mohawk words weighed in Latin-letter dress,
    # tier DERIVED, reasoning in the MAGVS Tabvla).
    seat_words = ["KANIENKEHA", "OHIATONHSERATOKENTI",
                  "ONASAKENRAT", "MOHAWK", "BIBLE", "GOSPEL",
                  "SKENNEN", "KARIWIIO", "KASASTENSERA",
                  "GABRIEL", "BRANT", "NORTON", "JOHN", "MARK",
                  "MATTHEW", "LUKE", "ACTS", "ROMANS", "PSALMS",
                  "HYMNS", "TEYONINHOKARAWEN", "THAYENDANEGEA",
                  "KANESATAKE", "KAHNAWAKE", "HAUDENOSAUNEE"]
    seats = {w: sum(ord(c) - 64 for c in w) for w in seat_words}
    # DOCTRINE: flanks never rounded -- equalities asserted exact,
    # bank seats checked and printed whether struck or empty.
    assert seats["MARK"] == seats["ACTS"] == 43
    assert seats["ROMANS"] == seats["PSALMS"] == 80
    assert seats["HYMNS"] == seats["KANIENKEHA"] == 79
    assert seats["KASASTENSERA"] == seats["HAUDENOSAUNEE"] == 133
    banks = {b: [w for w, v in seats.items() if v == b]
             for b in (51, 56, 65, 76, 91, 93)}

    audit = {
        "instrument": "BUILT", "chairs_seated": len(ARM.chairs),
        "chairs": ARM.chairs,
        "primary_gospels_1880_8_to_w": court_units(primary),
        "sensitivity_ocr_repair_SB_to_w": court_units(repaired),
        "control_tatoeba_modern_as_is": court_units(tatoeba),
        "control_tatoeba_accent_stripped_fold":
            court_units(tatoeba_strip),
        "seat_words_ordinal": seats, "bank_hits": banks,
        "corpus_sha256_16": {
            p.name: hashlib.sha256(p.read_bytes()).hexdigest()[:16]
            for p in sorted(RAW.glob("*")) if p.suffix == ".txt"
            or p.name == "moh_sentences.tsv"},
    }
    (HERE / "audit.json").write_text(
        json.dumps(audit, indent=1, ensure_ascii=False))
    # MECHANISM: ABC sample -- John 1 opening, PD text, 8->w.
    john1 = "\n".join(lines[13868:13940]).replace("8", "w")
    abc, _ = ARM.encode(john1, title="John 1 opening -- "
                        "Onasakenrat 1880 (PD), 8 read as w")
    (HERE / "sample-mohawk-gospels.abc").write_text(abc)
    for key in ("primary_gospels_1880_8_to_w",
                "sensitivity_ocr_repair_SB_to_w",
                "control_tatoeba_modern_as_is",
                "control_tatoeba_accent_stripped_fold"):
        c = audit[key]
        print(f"{key}: notes={c['notes']} max_tvd={c['max_tvd']} "
              f"key={c['key_units']} phrase={c['phrase_units']} "
              f"verdict={c['verdict']}")
    print("banks", banks)
    print("wrote audit.json sample-mohawk-gospels.abc")


if __name__ == "__main__":
    main()
# 93 -- Live, Love, and let Love, Live.
