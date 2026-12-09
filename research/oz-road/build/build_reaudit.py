#!/usr/bin/env python3
# =====================================================================
# 93 — THE YELLOW-BRICK REAUDIT — THE DOCUMENT
# ---------------------------------------------------------------------
# Authorship attributed exclusively to Johnathan "Qasparr" Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# A Scientific Illuminist reaudit of the yellow-brick record.
# Method of Science, Aim of Religion.
#
# MECHANISM: the reaudit document is generated from bricks_reaudit.py
# (the check as data) \u2014 the same table drives \u00a7VI of the combined
# MAGVS PDF, so the verdicts cannot drift between the two seats.
# Sections, per the founder's check order: BRICKS CHANGED \u00b7 BRICKS
# EMERGED \u00b7 BRICKS CHECKED AND STANDING.
# =====================================================================
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bricks_reaudit import (EMERGED, OZ31, TWELVE66_CHECKS,  # noqa: E402
                            TWELVE_COORDINATE_CHANGE, tally)

HOME = os.path.expanduser("~")
OUT = os.path.join(HOME, "workspace/pontifex/research/oz-road/reaudit/"
                         "THE-YELLOW-BRICK-REAUDIT.md")
CHANGED, STANDING = tally()
DATE = ("VIII day of December, Dies Martis, Sol in Sagittarius, "
        "Anno V:xii e.n. (2026 e.v.)")
FLAGPOLE = ("Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, "
            "All Rights Reserved, Without Prejudice. Right of claim hereby "
            "reserved and coined under the authority of the Living Man.")


def build():
    out = ["# THE YELLOW-BRICK REAUDIT\n",
           "**A Scientific Illuminist check of the yellow-brick record against "
           "the landings of 2026-12-08**\n",
           "Authorship attributed exclusively to Johnathan 'Qasparr' Monroe "
           "(Greek, -ARR, All Rights Reserved, Without Prejudice)\n",
           f"{DATE}\n",
           "Classification: Enterprise \u2022 Educational \u2022 Research & Development\n",
           f"{FLAGPOLE}\n",
           "All Rights Reserved without Prejudice.\n"
           "Under the Authority of the Living Man, standing in his Reservation.\n"]
    out.append("## The check order and the landings examined\n")
    out.append(
        "Founder's check order, 2026-12-08 18:56 EST: *\u201cShould we see if any "
        "Yellow-bricked ones changed or emerged?\u201d* The check ran against the "
        "day's landings: the HYBRID ruling and its reaudit certificate "
        "(pontifex `63cdb7b` \u2014 14 items decomposed, changes 0) \u00b7 the Vowel "
        "Circles and their Forward Blob Ledger (`7b683b4`) \u00b7 the CLEO-12 "
        "possibility expansion (the Counter-Intuitive Arms; POSSIBILITY-MAP.md) "
        "\u00b7 the Cleopatra Dial upgrade (Dial v2, `5cec106`) \u00b7 the Sphinx "
        "green/black/opal additions (`9ae1e75`) \u00b7 the Black's finale "
        "commission (founder's order, 2026-12-08 18:30 EST). Every brick of "
        "the Oz Road 31 is printed below with its verdict; no brick was "
        "assumed standing \u2014 each carries the check that was actually run.\n")
    out.append(f"**Tally: BRICKS CHANGED {len(CHANGED)} \u00b7 BRICKS EMERGED "
               f"{len(EMERGED)} \u00b7 BRICKS CHECKED AND STANDING {len(STANDING)} "
               "of the Oz Road's 31, with the Twelve and the Sixty-Six checked "
               "at \u00a7IV.**\n")

    out.append("## I. Bricks Changed\n")
    for num, name, state, _v, note in CHANGED:
        out.append(f"### Brick {num} \u00b7 {name} \u2014 of record {state}\n{note}\n")
    out.append(f"### The Twelve ledger's coordinate\n{TWELVE_COORDINATE_CHANGE}\n")

    out.append("## II. Bricks Emerged\n")
    out.append("| \u2116 | Emerged brick / seat | Ledger | Status | Provenance |")
    out.append("|---|---|---|---|---|")
    for eid, name, ledger, status, note in EMERGED:
        out.append(f"| {eid} | {name} | {ledger} | {status} | {note} |")
    out.append("")

    out.append("## III. Bricks Checked and Standing \u2014 the Oz Road\n")
    out.append("| \u2116 | Brick | Of record | The check |")
    out.append("|---|---|---|---|")
    for num, name, state, _v, note in STANDING:
        out.append(f"| {num} | {name} | {state} | {note} |")
    out.append("")

    out.append("## IV. The Twelve and the Sixty-Six, Checked\n")
    for line in TWELVE66_CHECKS:
        out.append(f"- {line}")
    out.append("")

    out.append("## V. The Redraw\n")
    out.append(
        "Brick E1's laying fires the plate rule of record (*the road is "
        "redrawn when a brick is laid*). The Oz Road stands redrawn at 32 "
        "nodes \u2014 `oz-road-32-nodes.png` in this folder, in "
        "~/workspace/blacks-2e/, and in pontifex/research/"
        "blacks-teachers-editions/final/ \u2014 bricks 1\u201331 at their numbers "
        "and names of record, E1 in gold with the purple seal between 20 "
        "and 21, and the change marks \u2020 (15) \u00b7 \u2021 (22) \u00b7 \u00a7 (31) riding "
        "the legend. The 31-node plate of 2026-10-28 is untouched and "
        "stands marked, never vanished.\n")
    out.append("## VI. Colophon\n")
    out.append("Generated from the check table of record (build/bricks_reaudit.py); "
               "the same table sets \u00a7VI of THE-YELLOW-BRICKS-TWELVE-AND-SIXTY-SIX-MAGVS.pdf. "
               "Counts asserted in code: 31 bricks checked \u2014 3 changed, 28 standing; "
               "8 emergences seated.\n")
    out.append(f"{FLAGPOLE}\n\n93 \u2014 Live, Love, and let Love, Live.\n")
    return "\n".join(out)


if __name__ == "__main__":
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(build())
    print("reaudit document:", OUT)
# 93 \u2014 Live, Love, and let Love, Live.
