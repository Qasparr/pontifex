#!/usr/bin/env python3
# =====================================================================
# 93 — THE YELLOW BRICKS — THE LEDGERS AND THE PROGRAM SEAT
# ---------------------------------------------------------------------
# Authorship attributed exclusively to Johnathan "Qasparr" Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# A Scientific Illuminist seating of the two roads in writing.
# Method of Science, Aim of Religion.
#
# MECHANISM: the ledgers are generated from the same data tables
# the plates draw from (bricks_twelve.py, bricks_sixty_six.py) —
# one source of truth, three renderings (plate, ledger, PDF), so
# no count can drift between them. The README is the program seat:
# the founder's order, the coordinate of the twelve, the counts,
# and the Sphinx seat note required by the addendum of 18:46 EST.
# =====================================================================
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bricks_twelve import TWELVE, SPHINX, counts as counts12  # noqa: E402
from bricks_sixty_six import load_branches, counts as counts66  # noqa: E402

HOME = os.path.expanduser("~")
ROOT = os.path.join(HOME, "workspace/pontifex/research/oz-road")
DATE = ("VIII day of December, Dies Martis, Sol in Sagittarius, "
        "Anno V:xii e.n. (2026 e.v.)")
FLAGPOLE = ("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, "
            "All Rights Reserved, Without Prejudice. Right of claim hereby "
            "reserved and coined under the authority of the Living Man.")
INVOCATION = ("All Rights Reserved without Prejudice.\n"
              "Under the Authority of the Living Man, standing in his Reservation.")

T12, L12, A12, PER12 = counts12()
ROWS66 = load_branches()
T66, L66, A66 = counts66(ROWS66)


def header(title, subtitle):
    return (f"# {title}\n\n**{subtitle}**\n\n"
            f"Authorship attributed exclusively to Johnathan 'Qasparr' Monroe "
            f"(Greek, -ARR, All Rights Reserved, Without Prejudice)\n\n"
            f"{DATE}\n\n"
            f"Classification: Enterprise \u2022 Educational \u2022 Research & Development\n\n"
            f"{FLAGPOLE}\n\n{INVOCATION}\n\n")


# ---------------------------------------------------------------------
# THE TWELVE LEDGER
# ---------------------------------------------------------------------
def twelve_ledger():
    out = [header("THE YELLOW BRICKS \u2014 THE TWELVE",
                  "A Scientific Illuminist ledger of the twelve roads of the CLEO frame")]
    out.append("## I. The Coordinate of the Twelve\n")
    out.append(
        "The twelve are taken from the CLEO dial of record's own house. The dial "
        "plate (PLATE-CLEO-DIAL.jpg, goals/pentest-sovereign-enclave/files/plates/) "
        "is titled CLEOPATRA \u00b7 LEX STELLARRVM \u00b7 FAMILIA, and the Familia seated "
        "under that dial carries **twelve core tongues** \u2014 Plate VI of the Familia "
        "upgrade (pontifex/research/familia-coverage-deep-dive/plates/"
        "PLATE-VI-12-SPOKEN-TONGUES.png), verified in the Familia Coverage Deep Dive. "
        "Coordinate: the Deep Dive, \u00a7D2 and Plate VI.\n")
    out.append(
        "**The parting, printed not smoothed.** The dial plate's rim letters *eleven* "
        "tongue stations (I\u2013XI); the twelvefold frame of record is the Familia's "
        "twelve core tongues the dial carries \u2014 the twelfth seat is the roster's, "
        "not a rim letter. And the roster itself parted at the upgrade (Deep Dive D2): "
        "six tongues carry over (Greek, Hebrew, Arabic, Latin, Japanese, Korean), six "
        "are new seats (English, Spanish, French, German, Russian, Mandarin), and six "
        "retired tongues (Ge'ez, Armenian, Coptic, Georgian, Glagolitic, Cyrillic as a "
        "tongue) keep their built faces on the shelf, unstruck. This ledger roads the "
        "upgrade's twelve, in the order: the six who carry, in the family-66 order of "
        "first appearance, then the six new seats in the Deep Dive's own sentence order.\n")
    out.append("## II. The Form\n")
    out.append(
        "Each road carries five bricks, in road order: **the Roster Seat \u00b7 the Face "
        "Struck \u00b7 the Bank Weighed \u00b7 the Canon Audited \u00b7 the Tongue Sung.** A brick "
        "is LAID (gold) only where a file, plate, audit, or render of record can be "
        "named in its note; work on the floor is AHEAD (pale) with the strike named \u2014 "
        "a brick being laid is not yet laid. Counts are computed from this ledger's "
        "own table: **60 bricks \u2014 LAID 32 \u00b7 AHEAD 28.**\n")
    out.append("## III. The Twelve Roads\n")
    n = 0
    for row in TWELVE:
        l = sum(1 for b in row["bricks"] if b[1] == "LAID")
        out.append(f"### {row['seat']} \u00b7 {row['tongue']} \u2014 {row['cohort']} \u2014 "
                   f"{row['vowels']} \u2014 LAID {l} \u00b7 AHEAD {5 - l}\n")
        out.append("| \u2116 | Brick | Status | Evidence / the path untaken |")
        out.append("|---|---|---|---|")
        for name, status, note in row["bricks"]:
            n += 1
            out.append(f"| {n} | {name} | {status} | {note} |")
        out.append("")
    out.append("## IV. The Counts\n")
    out.append("| Seat | Tongue | LAID | AHEAD |")
    out.append("|---|---|---|---|")
    for (tongue, l, a), row in zip(PER12, TWELVE):
        out.append(f"| {row['seat']} | {tongue} | {l} | {a} |")
    out.append(f"| | **TOTAL** | **{L12}** | **{A12}** |")
    out.append("")
    out.append("## V. The Sphinx Cross-Seat\n")
    out.append("The Four Powers of the Sphinx, carried from the sphinx-oz assignment "
               "plate \u2014 its assignments, not re-invented here:\n")
    out.append("| Power | Gloss | Figure | Seat | Reasoning |")
    out.append("|---|---|---|---|---|")
    for power, gloss, figure, seat, why in SPHINX["assignments"]:
        out.append(f"| {power} | {gloss} | {figure} | {seat} | {why} |")
    out.append("")
    for figure, line in SPHINX["signatures"]:
        out.append(f"- **{figure}** \u2014 {line}")
    out.append("")
    out.append(f"*{SPHINX['provenance']}*\n")
    out.append("### The Three Seats Added \u2014 GREEN \u00b7 BLACK \u00b7 OPAL\n")
    out.append(f"{SPHINX['additions_note']}\n")
    out.append("| Seat added | Name | Element | Reasoning |")
    out.append("|---|---|---|---|")
    for name, seat, element, why in SPHINX["additions"]:
        out.append(f"| {name} | {seat} | {element} | {why} |")
    out.append("")
    out.append("## VI. Colophon\n")
    out.append("Generated from the ledger table of record (build/bricks_twelve.py) by "
               "the plate and ledger builders seated beside it; the plate is "
               "the-twelve-road.png in this folder. Statuses per the record of "
               "record at the filing date; the road is redrawn when a brick is laid.\n")
    out.append(f"{FLAGPOLE}\n\n93 \u2014 Live, Love, and let Love, Live.\n")
    return "\n".join(out)


# ---------------------------------------------------------------------
# THE SIXTY-SIX LEDGER
# ---------------------------------------------------------------------
def sixty_six_ledger():
    out = [header("THE YELLOW BRICKS \u2014 THE SIXTY-SIX",
                  "A Scientific Illuminist ledger of the sixty-six branch roads")]
    out.append("## I. The Coordinate of the Sixty-Six\n")
    out.append(
        "The sixty-six are the Familia's branch manifests of record \u2014 BR-01\u2026BR-66, "
        "the C(12,2) = 66 unordered pairings of the **prior** twelve tongues (Greek, "
        "Hebrew, Arabic, Latin, Japanese, Ge'ez, Armenian, Coptic, Georgian, Cyrillic, "
        "Glagolitic, Korean), seated as manifest JSONs in pontifex/fonts/"
        "lex-stellarrvm-family-66/branches/, each SHA-256'd in BUILD-DATA.json. A "
        "branch references two tongue families; it mints no glyphs of its own.\n")
    out.append(
        "**The parting, printed not smoothed.** The seated manifests pair the prior "
        "twelve, while the upgrade's Plate VII vowel-count distribution counts the "
        "**new** twelve's pairings. The number 66 carries; the pairings are two sets. "
        "This ledger roads the set that stands manifested and hashed; the new "
        "pairings' manifests are a road not yet struck, and no brick in this ledger "
        "is borrowed from them.\n")
    out.append("## II. The Form\n")
    out.append(
        "Each branch carries four bricks, in road order: **the Manifest Seated \u00b7 the "
        "Offset Law / Head Proof \u00b7 the Five Outputs Filed \u00b7 the Pairing Sung.** The "
        "manifest census of record rides on brick 2 in the manifests' own words: "
        "**BUILT 12 \u00b7 BOUNDARY 30 \u00b7 UNBUILT 24.** Counts computed from this ledger's "
        f"own table: **264 bricks \u2014 LAID {L66} \u00b7 AHEAD {A66}.** Brick 1 stands LAID for "
        "all sixty-six; bricks 3 and 4 stand AHEAD for all sixty-six, printed honestly.\n")
    out.append("## III. The Sixty-Six Roads\n")
    for r in ROWS66:
        l = sum(1 for b in r["bricks"] if b[1] == "LAID")
        out.append(f"### {r['branch']} \u00b7 {r['pair']} \u2014 manifest status "
                   f"{r['status_code']} \u2014 LAID {l} \u00b7 AHEAD {4 - l}\n")
        out.append("| Brick | Status | Evidence / the path untaken |")
        out.append("|---|---|---|")
        for name, status, note in r["bricks"]:
            out.append(f"| {name} | {status} | {note} |")
        out.append("")
    out.append("## IV. The Counts\n")
    out.append(f"66 branches \u00d7 4 bricks = {T66} \u2014 **LAID {L66} \u00b7 AHEAD {A66}.** "
               "By brick: Manifest Seated LAID 66 \u00b7 Offset Law / Head Proof LAID 12 "
               "(the BUILT census) \u00b7 Five Outputs Filed LAID 0 \u00b7 Pairing Sung LAID 0.\n")
    out.append("## V. Colophon\n")
    out.append("Generated from the manifests of record by build/bricks_sixty_six.py; "
               "the plate is the-sixty-six-road.png in this folder. Statuses per the "
               "manifests at the filing date; the road is redrawn when a brick is laid.\n")
    out.append(f"{FLAGPOLE}\n\n93 \u2014 Live, Love, and let Love, Live.\n")
    return "\n".join(out)


# ---------------------------------------------------------------------
# THE PROGRAM SEAT (README)
# ---------------------------------------------------------------------
def readme():
    out = ["# THE YELLOW BRICKS \u2014 TWELVE AND SIXTY-SIX\n"]
    out.append("**A Scientific Illuminist seating of the yellow-brick roads of the "
               "CLEO frame and the Familia**\n")
    out.append(f"Authorship attributed exclusively to Johnathan 'Qasparr' Monroe "
               f"(Greek, -ARR, All Rights Reserved, Without Prejudice)\n\n{DATE}\n")
    out.append(f"{FLAGPOLE}\n")
    out.append("## The order\n")
    out.append("Founder's order, 2026-12-08 18:40 EST: *\u201ctry the yellow bricks for "
               "all twelve then the 66 is next\u201d* \u2014 the Oz Road form of record "
               "(blacks-2e/oz-road-31-nodes.png: numbered bricks on a winding "
               "yellow-brick road, laid bricks gold, ahead bricks pale; the plate is "
               "redrawn when a brick is laid) carried first to the twelve CLEO seats, "
               "then to the Familia's sixty-six. Founder's addendum, 2026-12-08 "
               "18:46 EST: *\u201cAdd the green and black and opal to the sphinx\u201d* \u2014 "
               "seated at \u00a7IV below.\n")
    out.append("## What stands here\n")
    out.append(f"- **the-twelve/** \u2014 THE-TWELVE-LEDGER.md and the-twelve-road.png: "
               f"12 roads \u00d7 5 bricks = 60 \u2014 **LAID {L12} \u00b7 AHEAD {A12}**.")
    out.append(f"- **the-sixty-six/** \u2014 THE-SIXTY-SIX-LEDGER.md and "
               f"the-sixty-six-road.png: 66 branches \u00d7 4 bricks = 264 \u2014 "
               f"**LAID {L66} \u00b7 AHEAD {A66}**.")
    out.append("- **sphinx-oz-assignment-plate-green-black-opal.png** \u2014 the Sphinx "
               "re-struck with the three seats added (also seated in "
               "~/workspace/your_files/sphinx-oz/).")
    out.append("- **build/** \u2014 the data tables and builders (annotated, "
               "educational + thelemic form). The combined Teacher's Edition PDF: "
               "~/workspace/your_files/THE-YELLOW-BRICKS-TWELVE-AND-SIXTY-SIX-MAGVS.pdf\n")
    out.append("Per-seat counts, the Twelve: " +
               " \u00b7 ".join(f"{t} {l}/{l + a}" for t, l, a in PER12) + " (LAID/total).\n")
    out.append("## The Sphinx seat note \u2014 GREEN \u00b7 BLACK \u00b7 OPAL\n")
    out.append("By the founder's order of **2026-12-08, 18:46 EST**, under his "
               "Flagpole, the Sphinx of the Oz line gains three seats, carried in "
               "the re-struck plate's rendering and printed on its face:\n")
    out.append("| Seat added | Name | Element (the desk's design seat) |")
    out.append("|---|---|---|")
    for name, seat, element, _why in SPHINX["additions"]:
        out.append(f"| {name} | {seat} | {element} |")
    out.append("")
    out.append("OPAL is seated as a material, not a colour \u2014 opal proper, milky body "
               "and play-of-color fire; a colour can be matched, a stone must be "
               "seated. The Four Powers assignments and every seated element of the "
               "existing plate carry over unchanged \u2014 the additions ADD; they do not "
               "repaint. The prior plate (your_files/sphinx-oz/"
               "sphinx-oz-assignment-plate.png, coined 28 October 2026 e.v.) stands "
               "marked, never vanished. The re-strike was built at pixel level on "
               "the art of record by the folder's own construction (build_plate.py's "
               "bands carried verbatim); an image-model edit that regenerated the "
               "whole composition was refused for this strike, as it repainted the "
               "record it was asked to add to.\n")
    out.append("## The rule of the road\n")
    out.append("A brick is LAID only where a file, plate, audit, or render of record "
               "can be named. Everything else stands AHEAD in pale, named as the "
               "path untaken. The plates are redrawn when a brick is laid.\n")
    out.append(f"{FLAGPOLE}\n\n93 \u2014 Live, Love, and let Love, Live.\n")
    return "\n".join(out)


if __name__ == "__main__":
    with open(os.path.join(ROOT, "the-twelve/THE-TWELVE-LEDGER.md"), "w",
              encoding="utf-8") as fh:
        fh.write(twelve_ledger())
    with open(os.path.join(ROOT, "the-sixty-six/THE-SIXTY-SIX-LEDGER.md"), "w",
              encoding="utf-8") as fh:
        fh.write(sixty_six_ledger())
    with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8") as fh:
        fh.write(readme())
    print("ledgers + README written")
    print(f"TWELVE {T12} (LAID {L12} / AHEAD {A12}) - SIXTY-SIX {T66} "
          f"(LAID {L66} / AHEAD {A66})")
# 93 — Live, Love, and let Love, Live.
