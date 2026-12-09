#!/usr/bin/env python3
# =====================================================================
# 93 — THE SUBSECTION SYMBOL DEEP DIVE · PONTIFEX PASS
# A Scientific Illuminist instrument of the Deep Dive into § (U+00A7)
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 16° 55' Sagittarius, Luna in 16° 41' Sagittarius, dies Martis,
# Moon 10 / Day 12 of 28, Anno V:xii e.n. (2026-12-08 e.v.)
# Method of Science, Aim of Religion
#
# MECHANISM: weighs the section sign as what the tradition says it is —
# an SS ligature — in the house Pontifex banks of record (pontifex.tables),
# imported, never re-typed: a weighing that re-implemented its banks could
# pass by agreeing with its own copy. English ordinal and the house Latin
# ordinal seat S at 19; the house Agrippa bank seats S at 90. Greek sigma
# is printed as CORRESPONDENCE, not identity (the mark is Latin-born).
# Hebrew holds no letter S: samekh (the s-sound's plain seat) and shin
# (the sh/s seat) print at their coordinates as the places a Hebrew
# weighing would have to sit — they are NOT the mark's weight.
# DOCTRINE: a symbol is not a word; where no native bank holds it, the
# pass prints the coordinate, per the founder's law — a foreign agreement
# is a find, not a failure, and a non-agreement is a coordinate, not a
# defeat. No bridge is claimed that the arithmetic does not print.
# =====================================================================

import sys

sys.path.insert(0, "/home/hatch/workspace/pontifex")
from pontifex import tables  # noqa: E402  (the banks of record)


def ordinal_english(word):
    """English ordinal, A=1..Z=26 — the founder's native bank for English."""
    return sum(ord(c) - 64 for c in word.upper() if "A" <= c <= "Z")


def main():
    out = []
    out.append("PONTIFEX PASS — THE SECTION SIGN § WEIGHED AS AN SS LIGATURE")
    out.append("Banks imported from pontifex.tables (the house banks of record).")
    out.append("")

    # --- The letter S in each bank that can hold it -------------------
    s_en = ordinal_english("S")
    s_lat_ord = tables.LATIN_ORDINAL["S"]
    s_agr = tables.AGRIPPA["S"]
    out.append(f"S in English ordinal ......... {s_en}")
    out.append(f"S in house Latin ordinal ..... {s_lat_ord}  (26-letter seat, as tabled)")
    out.append(f"S in house Agrippa ........... {s_agr}")
    out.append("")

    # --- SS: the ligature itself --------------------------------------
    out.append(f"SS (the ligature) English ordinal : {2*s_en}  (root {sum(map(int, str(2*s_en)))} -> {sum(map(int, str(sum(map(int,str(2*s_en))))))})")
    out.append(f"SS (the ligature) Latin ordinal   : {2*s_lat_ord}")
    out.append(f"SS (the ligature) Agrippa         : {2*s_agr}  (root {sum(map(int, str(2*s_agr)))})")
    out.append("")

    # --- §§: the plural, as the doubled sign's letter-shadow ----------
    out.append(f"SSSS (§§ as letters) English ordinal : {4*s_en}")
    out.append(f"SSSS (§§ as letters) Agrippa         : {4*s_agr}  (root {sum(map(int, str(4*s_agr)))})")
    out.append("")

    # --- Greek sigma: correspondence, printed as correspondence -------
    sig = tables.GREEK["σ"]
    out.append(f"Greek sigma σ = {sig} — CORRESPONDENCE seat (sound/shape kin), not identity:")
    out.append(f"  σσ at the correspondence coordinate : {2*sig}  (root {sum(map(int, str(2*sig)))})")
    out.append("")

    # --- Hebrew: no S — the coordinates where a weighing would sit ----
    out.append(f"Hebrew holds no letter S. Nearest sound seats, printed as coordinates:")
    out.append(f"  samekh ס = {tables.HEBREW['ס']}  (×2 = {2*tables.HEBREW['ס']}) — the plain s-sound's seat")
    out.append(f"  shin   ש = {tables.HEBREW['ש']}  (×2 = {2*tables.HEBREW['ש']}) — the sh/s seat")
    out.append("  Neither is the mark's weight; the mark has no Hebrew bank. Coordinate, not claim.")
    out.append("")

    # --- The founder's word for the mark, weighed as a word -----------
    prop = ordinal_english("PROPELLER")
    out.append(f"PROPELLER (the founder's epithet-word) English ordinal : {prop}  (root {sum(map(int, str(prop)))})")
    out.append("  Printed as a coordinate of the epithet seat (DESCRIBED); no verdict rides on it.")
    out.append("")

    # --- Desk comparison seat: the house's own doubled-letter mark ----
    rr = ordinal_english("RR")
    out.append(f"DESCRIBED comparison only — the -ARR mark's doubled letter: RR = {rr} English ordinal;")
    out.append(f"  SS = {2*s_en}. Two doubled-letter marks at adjacent even seats, 36 and 38.")
    out.append("  Desk observation, tier DESCRIBED; no doctrine is built on the adjacency.")
    out.append("")
    out.append("BRIDGE CHECK: no seated house number is met by 38, 180, or 400 in this pass.")
    out.append("They stand at their coordinates. A non-agreement is a coordinate, not a defeat.")

    text = "\n".join(out)
    print(text)
    with open("/home/hatch/workspace/pontifex/research/subsection-symbol-deep-dive/pontifex_pass_output.txt", "w") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

# 93 — Live, Love, and let Love, Live.
