#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
STRIKE_BATTERY.PY -- frozen courts struck on the Ojibwe/Mohawk corpus
=====================================================================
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

MECHANISM: battery_native.court() imported from the North America
leg of record, never copied, criteria byte-unchanged (BATTERY-SPEC
I: NOT-frequency TVD>=0.10 vs pooled-other same tongue; KEY modal
>=20%, segment agreement >=2/3 over 4 quarters, tonal >=50%,
TVD>=0.05; phrase overlapping 8-note gram >=3x; BUILT iff the
conjunction fires in ONE unit). Roundtrip asserted exact per unit
before courts run; foreign counted per unit, never sounded.
Controls seed 777 reported beside, never gating (SPEC II.6).

DOCTRINE -- CORPUS SEAT FROZEN BEFORE THE RUN (SPEC V.1, NA-09):
Ojibwe: OPD example sentences via ELF-Lab OjibweLexicon, 4,645
sentences, CC BY-NC-SA (noncommercial; licence printed wherever
the battery prints). UNIT SEAT: grouped by Speaker field in source
order -- 9 speaker units (es/nj/rg/gh/lw/gj/ls/lsa/blank), phrases
concatenated within unit. Phrase-as-unit is refused: it parts from
the running-text pattern toward small-register manufacture (the
Yatiqana lesson, SPEC IV.2/V.1). No sentence excluded.
Mohawk: Tatoeba moh 75 sentences (CC BY 2.0 FR) as ONE source unit
+ Onasakenrat 1880 Holy Gospels (public domain) as CHAPTER units
(Matthew 28, Mark 16, Luke 24, John 21 = 89), one Mohawk battery,
90 units, reference pooled-other Mohawk only. Chapter boundaries:
printed chapter-heading lines (Mohawk ordinal + the
teioteriSasonterakSen formula, OCR-fuzzy pattern declared in code)
with verse-restart-to-1 fallback where heading OCR failed; book
starts at the printed title lines. Apparatus excluded, declared:
title page, book/chapter heading lines, running heads, standalone
page numbers, verse numbers. NORMALIZATION MARKED: figure 8 -> w
(the 1880 Kanesatake w-sound, mohawk/README) applied to Gospels
body text only, replacements counted per unit; no length/tone
invented, no other respelling. Acute/grave tone in Tatoeba counts
foreign under the seated arm (stress not seated, SPEC III.2).
A scoped BUILT fires Deep Dive, never self-promotion (catch law).

Inputs: ojibwe/raw/opd-elf-example_sentences.csv;
mohawk/raw/moh_sentences.tsv; mohawk/raw/holygospelstrans00onas_
djvu.txt; arms + court() from native-arms-north-america.
Processes: group units per frozen seat -> tokenize longest-match
-> roundtrip assert -> pitch-class stream -> frozen courts ->
margins/nearest -> catch dissection data for any built unit.
Outputs: battery-results.json (rows, foreign, roundtrip, margins,
segmentation audit, controls) beside this file; summary printed.
Tolerances: thresholds byte-same as SPEC I; roundtrip exact 100%;
foreign counted never sounded; no post-hoc unit/exclusion moves.
93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

import collections
import csv
import json
import pathlib
import random
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
LEG = HERE.parent / "native-arms-north-america"
sys.path.insert(0, str(LEG))
import battery_native          # court() = the frozen courts
import mohawk_native_arm
import ojibwe_native_arm

ARMS = {"ojibwe": ojibwe_native_arm.ARM,
        "mohawk": mohawk_native_arm.ARM}

# MECHANISM: chapter-heading formula in the 1880 print is
# "<ordinal> teioteriSasonterakSen ..." -- OCR mangles it to
# Sasonferak / Sa^onterak / Saso7iteraJiSen and kin. The pattern
# below seats the surviving core a[sz]o...era; the marker
# requirement (aton/haton/hafon/iaSenre/TeSasen kin) refuses body
# lines that merely contain the core (one such line, 5163).
# DOCTRINE: segmentation tuned against the known chapter count
# (28/16/24/21) BEFORE any court ran -- corpus discipline, never
# outcome tuning; the audit table prints every boundary found.
_HEADING_CORE = re.compile(r"a[sz]o\w{0,5}era", re.I)
_HEADING_MARK = re.compile(
    r"aton|haton|hafon|iaSenre|ia8enre|iaSejire|TeSasen|teSasen",
    re.I)
# Ordinal-stem seat: headings open with the Mohawk ordinal
# (tekeni/asen/kaieri/wisk/iaiak/tsia:ta/sha:te/tiohton/oieri/
# enskat/tewahsen kin, OCR variants seated). First segmentation
# seated John 20/21 -- John 8's heading broke the mark pattern
# and a spurious verse-restart split John 6; both marked here,
# never vanished, and the battery re-struck on 89 chapters.
_HEADING_ORDINAL = re.compile(
    r"^(tekeni|asen|kaieri|sisk|wisk|iaiak|laiak|tsiat|satekon|"
    r"tioton|tloton|oieri|enskat|te.?asen|\^aien)", re.I)
_VERSE_START = re.compile(r"\s*(\d{1,3})\s+([A-Z8'\"\(].*)")
_PAGE_NUM = re.compile(r"^\s*[\dS]{1,4}\s*$")
_RUNNING_HEAD = re.compile(
    r"(?i)^\s*\S{0,4}at[ok]ent[il]\s+"
    r"(satio|8ati0|8atio|mark|luc|luo|san|john)\W*\s*$")
_HEADING_WRAP = re.compile(
    r"(?i)tsini\s*hoiaton|hoiaton\s+ne|roiatatokenti|"
    r"orisatokenti|eoiatatokenti")
# Book seats of record: (name, title line, first body line,
# expected chapters). Line indices into the djvu.txt as landed;
# content asserted below so a changed file fails loud.
_BOOKS = [
    ("matthew", 33, 35, 28, "Satio"),
    ("mark", 5126, 5131, 16, "MAIIK"),
    ("luke", 8365, 8371, 24, "LUC"),
    ("john", 13868, 13873, 21, "JOHN"),
]


def ojibwe_units():
    """OPD sentences grouped by Speaker, source order preserved.

    MECHANISM: DictReader over the landed CSV; units in order of
    first speaker appearance; sentences joined by newline (phrase
    boundaries do not enter the pitch stream, SPEC II).
    DOCTRINE: speaker is the source seat the corpus itself gives;
    grouping by it is the anti-manufacture seat (SPEC V.1).
    """
    path = HERE / "ojibwe/raw/opd-elf-example_sentences.csv"
    groups, order = {}, []
    with open(path, encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            sp = row["Speaker"].strip() or "blank"
            if sp not in groups:
                groups[sp], order = [], order + [sp]
            groups[sp].append(row["Ojibwe"])
    units = [(f"opd-speaker-{sp}", "\n".join(groups[sp]),
              {"sentences": len(groups[sp]), "speaker": sp})
             for sp in order]
    assert sum(u[2]["sentences"] for u in units) == 4645
    return units


def _gospel_chapters(lines):
    """Segment the 1880 Gospels OCR into chapter units.

    Returns (units, audit). Boundaries: heading-pattern lines,
    plus verse-restart-to-1 (previous verse >= 10) with no heading
    in the prior 20 lines -- the fallback seats Matthew 8/23 and
    Mark 9, whose headings OCR broke past the pattern. Apparatus
    stripped per the frozen seat; 8 -> w counted per unit.
    """
    bounds = []          # (line_index, how)
    for i, line in enumerate(lines):
        s = line.strip()
        if (len(s) < 130 and not re.match(r"\d", s)
                and _HEADING_CORE.search(s)
                and (_HEADING_MARK.search(s)
                     or _HEADING_ORDINAL.match(s))):
            bounds.append((i, "heading"))
    # verse-restart fallback
    verses = [(i, int(m.group(1))) for i, line in enumerate(lines)
              if (m := _VERSE_START.match(line))
              and 1 <= int(m.group(1)) <= 80]
    head_lines = [i for i, _ in bounds]
    for k, ((pi, pn), (i, n)) in enumerate(
            zip(verses, verses[1:])):
        # Guard: a true chapter restart follows a long chapter
        # (prev verse >= 20) and verse 2 follows soon; the guard
        # refuses the spurious John 6 restart (prev verse 17).
        nxt = verses[k + 2] if k + 2 < len(verses) else (i, 0)
        if (n == 1 and pn >= 20 and nxt[1] in (2, 3)
                and nxt[0] - i <= 20 and not any(
                    i - 20 <= h <= i for h in head_lines)):
            bounds.append((i, "verse-restart"))
    bounds.sort()

    units, audit = [], []
    for bi, (name, title_i, body_i, n_ch, title_mark) in \
            enumerate(_BOOKS):
        assert title_mark in lines[title_i], (name, lines[title_i])
        book_end = (_BOOKS[bi + 1][1] if bi + 1 < len(_BOOKS)
                    else len(lines))
        starts = [(body_i, "book-start")] + [
            (i, how) for i, how in bounds
            if body_i < i < book_end]
        audit.append({"book": name, "chapters_found": len(starts),
                      "chapters_expected": n_ch,
                      "boundaries": starts})
        for ci, (start, how) in enumerate(starts):
            end = (starts[ci + 1][0] if ci + 1 < len(starts)
                   else book_end)
            body = []
            for j in range(start, end):
                line = lines[j]
                s = line.strip()
                if not s or _PAGE_NUM.match(line):
                    continue
                if _RUNNING_HEAD.match(line):
                    continue
                if j == start and how == "heading":
                    continue          # heading line: apparatus
                if (how == "heading" and j == start + 1
                        and len(s) < 80
                        and _HEADING_WRAP.search(s)
                        and not _VERSE_START.match(line)):
                    continue          # wrapped heading line
                body.append(re.sub(r"^\s*\d{1,3}\s+", "", line))
            text = "\n".join(body)
            n8 = text.count("8")
            text = text.replace("8", "w")   # marked normalization
            units.append((
                f"onasakenrat1880-{name}-{ci + 1:02d}", text,
                {"book": name, "chapter": ci + 1,
                 "boundary": how, "lines": [start, end],
                 "figure8_to_w": n8}))
    return units, audit


def mohawk_units():
    """Tatoeba one source unit + 89 Gospels chapter units."""
    tsv = HERE / "mohawk/raw/moh_sentences.tsv"
    sents = [ln.split("\t")[2] for ln in
             tsv.read_text(encoding="utf-8").splitlines() if ln]
    assert len(sents) == 75, len(sents)
    lines = (HERE / "mohawk/raw/holygospelstrans00onas_djvu.txt"
             ).read_text(encoding="utf-8",
                         errors="replace").splitlines()
    chapters, audit = _gospel_chapters(lines)
    units = [("tatoeba-moh-75", "\n".join(sents),
              {"sentences": 75, "source": "tatoeba"})] + chapters
    return units, audit


def strike(tongue, units):
    """Frozen courts on one tongue; roundtrip asserted per unit."""
    arm = ARMS[tongue]
    assert len(units) >= 2, "pooled-other reference needs >=2 units"
    streams, meta = [], {}
    for label, text, seat in units:
        tok = arm.tokenize(text)
        chairs = arm.chairs_of(tok["phrases"])
        abc, _ = arm.encode(text)
        exact = arm.chairs_of(arm.decode(abc)) == chairs
        assert exact, f"{tongue}/{label} roundtrip not exact"
        assert chairs, f"{tongue}/{label} empty unit"
        streams.append((label, "".join(
            arm.pitch_class(c) for c in chairs)))
        meta[label] = {
            **seat, "notes": len(chairs),
            "chairs_present": sorted(set(chairs)),
            "foreign": dict(tok["foreign"].most_common()),
            "foreign_total": sum(tok["foreign"].values()),
            "normalizations": tok["normalizations"],
            "roundtrip_exact": exact,
            "_chairs": chairs}
    result = {"arm": "native-phonology", "instrument": "BUILT",
              "chairs_seated": len(arm.chairs),
              "units": len(units),
              **battery_native.court(streams)}
    # margins over every frozen floor, per row (SPEC II.5/V.4)
    for row in result["rows"]:
        row["margins"] = {
            "tvd_over_0.10": round(row["tvd"] - 0.10, 4),
            "tvd_over_0.05": round(row["tvd"] - 0.05, 4),
            "modal_pct_over_20": round(row["modal_pct"] - 20, 1),
            "seg_agree_pct_over_66.7":
                round(row["seg_agree_pct"] - 200 / 3, 1),
            "tonal_pct_over_50": round(row["tonal_pct"] - 50, 1),
            "top8_n_over_3": row["top8_n"] - 3}
        row["legs"] = {"not_frequency": row["not_frequency"],
                       "key": row["key"], "phrase": row["phrase"]}
    # nearest seats: most legs, then closest failed-leg ratio
    def closeness(row):
        ratios = [row["tvd"] / 0.10,
                  min(row["modal_pct"] / 20,
                      row["seg_agree_pct"] / (200 / 3),
                      row["tonal_pct"] / 50, row["tvd"] / 0.05),
                  row["top8_n"] / 3]
        legs = sum(row["legs"].values())
        return (legs, min(ratios))
    ranked = sorted(result["rows"], key=closeness, reverse=True)
    result["nearest"] = [{
        "unit": r["unit"], "notes": r["notes"], "legs": r["legs"],
        "tvd": r["tvd"], "modal": r["modal"],
        "modal_pct": r["modal_pct"],
        "seg_agree_pct": r["seg_agree_pct"],
        "tonal_pct": r["tonal_pct"], "top8": r["top8"],
        "top8_n": r["top8_n"], "margins": r["margins"]}
        for r in ranked[:6]]
    # catch-law dissection data for any built unit (SPEC II.5)
    dissection = {}
    stream_of = dict(streams)
    for label in result["built_units"]:
        row = next(r for r in result["rows"]
                   if r["unit"] == label)
        stream, chairs = stream_of[label], meta[label]["_chairs"]
        pos = [i for i in range(len(stream) - 7)
               if stream[i:i + 8] == row["top8"]]
        dissection[label] = {
            "top8": row["top8"], "top8_n": row["top8_n"],
            "positions": pos,
            "chair_contexts": [
                "".join(chairs[max(0, i - 8):i + 16])
                for i in pos[:12]],
            "foreign_total": meta[label]["foreign_total"],
            "notes": row["notes"]}
    result["catch_dissection"] = dissection
    # controls seed 777, beside the courts, never gating (II.6)
    pooled = "".join(s for _, s in streams)
    ref = {L: pooled.count(L) / len(pooled) for L in "ABCDEFG"}
    rng, ctrl = random.Random(777), []
    for _ in range(10):
        sh = list(pooled)
        rng.shuffle(sh)
        ctrl.append(round(battery_native._tvd(
            "".join(sh[:20000]), ref), 4))
    result["controls_tvd_seed777"] = ctrl
    for m in meta.values():
        m.pop("_chairs")
    result["unit_meta"] = meta
    result["foreign_total"] = sum(
        m["foreign_total"] for m in meta.values())
    result["roundtrip_exact_units"] = sum(
        m["roundtrip_exact"] for m in meta.values())
    return result


def main():
    oj = strike("ojibwe", ojibwe_units())
    moh_units, audit = mohawk_units()
    moh = strike("mohawk", moh_units)
    out = {
        "spec": "BATTERY-SPEC.md frozen criteria unchanged; "
                "court() imported from native-arms-north-america",
        "ojibwe": oj, "mohawk": moh,
        "mohawk_segmentation_audit": audit}
    path = HERE / "battery-results.json"
    path.write_text(json.dumps(out, indent=2, ensure_ascii=False),
                    encoding="utf-8")
    for name, r in (("ojibwe", oj), ("mohawk", moh)):
        print(f"{name}: verdict={r['verdict']} units={r['units']} "
              f"notes={r['notes']} pct={r['pct']} "
              f"max_tvd={r['max_tvd']} "
              f"notfreq={r['not_frequency_units']} "
              f"key={r['key_units']} phrase={r['phrase_units']} "
              f"built={r['built_units']} "
              f"foreign={r['foreign_total']} "
              f"roundtrip={r['roundtrip_exact_units']}/{r['units']}")
        for n in r["nearest"][:3]:
            print("  nearest", n)
    print("segmentation",
          [(a["book"], a["chapters_found"], a["chapters_expected"])
           for a in audit])
    print("wrote", path)


if __name__ == "__main__":
    main()
# 93 -- Live, Love, and let Love, Live.
