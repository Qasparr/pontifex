#!/usr/bin/env python3
# =============================================================================
# PONTIFEX PASS — THE FINAL 13 LAYER DIAL (LIGHT PASS, COORDINATES ONLY)
#
# Epigraph: "Each word weighed in its own tongue; the purpose is the
# bridge." — the gematria bridge doctrine of this house (settled
# 2026-10-07).
#
# Date: 2026-12-08 (the founder's exhibits uploaded 22:29 EST)
#
# 93.
#
# Authorship: Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights
# Reserved, Without Prejudice)
#
# SCIENTIFIC ILLUMINISM — hypothesis -> method -> observation -> result:
#   Hypothesis: the Final 13 Layer Dial's hybrid seats (AW EN IZ OU NZ)
#     and its consonant seats (W N Z), weighed in English's native bank
#     (Latin ordinal, A=1..Z=26) and in Latin's second table (Agrippa,
#     De occulta philosophia II.xix), will print as coordinates. A light
#     pass builds NO doctrine: agreements print DESCRIBED, partings
#     print at their coordinates, and nothing is promoted.
#   Method: the house engine of record (~/workspace/pontifex/pontifex/
#     tables.py) is the one source of truth — its banks are imported,
#     never re-keyed here. Latin ordinal is ATTESTED as the working
#     Latin table and is English's native bank by the house ruling of
#     record; Agrippa is ATTESTED, J read as I and U as V per the
#     classical alphabet he worked in. W stands in NO classical Latin
#     table: in Agrippa it weighs silence (0), and that absence is
#     printed, not repaired. The founder's plate seats W AS VV, so VV
#     is weighed beside W in both banks as the plate's own reading.
#   Observation: pontifex_output.txt beside this script.
#   Result: coordinates for the spec's §VII, never doctrine.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# "Live, Love, and let Love, Live."
# =============================================================================
"""Light Pontifex pass for the Final 13 Layer Dial spec.

DOCTRINE — THE HOUSE GEMATRIA LAW, AS APPLIED HERE:
  * Every word is weighed in its own tongue's bank; English ordinal
    (A=1..Z=26) is native for English.
  * Every value carries its tier: ATTESTED / DERIVED / CONSTRUCTED.
  * Latin ordinal and Agrippa are Latin's two tables — one tongue, two
    tables — so an agreement between them is a within-family echo,
    never a bridge (the Concordance's section XIX discipline).
  * A light pass prints coordinates only. No seat in this pass is
    promoted, bridged, or built on.
"""

import sys
from pathlib import Path

# MECHANISM: reach the house engine's tables by path — the banks are
# imported from the one source of truth, never copied into this file.
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from pontifex.tables import LATIN_ORDINAL, AGRIPPA  # noqa: E402


def weigh_ordinal(word):
    """Latin ordinal (A=1..Z=26) — ATTESTED working Latin table,
    English's native bank. Every letter carries a price."""
    return sum(LATIN_ORDINAL[c] for c in word)


def weigh_agrippa(word):
    """Agrippa's table (ATTESTED). MECHANISM: letters absent from the
    classical table — W above all — contribute 0 and are reported in
    the silent list, so the absence prints beside the number.
    DOCTRINE: the scribe records the table as published, not revised;
    a silence in the bank is a coordinate, not an error."""
    total = 0
    silent = []
    for c in word:
        if c in AGRIPPA:
            total += AGRIPPA[c]
        else:
            silent.append(c)
    return total, silent


def main():
    lines = []
    lines.append("PONTIFEX — FINAL 13 LAYER DIAL — LIGHT PASS (coordinates only)")
    lines.append("Banks: Latin ordinal A=1..Z=26 (ATTESTED, English's native")
    lines.append("bank) · Agrippa II.xix (ATTESTED, Latin's second table).")
    lines.append("Agreements between the two are within-family echoes,")
    lines.append("never bridges. Nothing here is doctrine.")
    lines.append("")

    # The three consonant seats of Layers 6-8, and W read as VV per
    # the founder's plate (Exhibit 3 seats W AS VV, double V).
    lines.append("CONSONANT SEATS (Layers 6-8) + VV (the plate's own reading of W):")
    for seat in ["W", "N", "Z", "VV"]:
        o = weigh_ordinal(seat)
        a, silent = weigh_agrippa(seat)
        note = f"  [silent in Agrippa: {''.join(silent)}]" if silent else ""
        lines.append(f"  {seat:3s} ordinal {o:4d} · Agrippa {a:4d}{note}")
    o = weigh_ordinal("WNZ")
    a, silent = weigh_agrippa("WNZ")
    lines.append(f"  WNZ ordinal {o:4d} · Agrippa {a:4d}  [silent: {''.join(silent)}]")
    lines.append("")

    # The five hybrid seats of Layers 9-13 as Final Dial A prints them.
    lines.append("HYBRID SEATS (Layers 9-13, Final Dial A's list):")
    tot_o = tot_a = 0
    for seat in ["AW", "EN", "IZ", "OU", "NZ"]:
        o = weigh_ordinal(seat)
        a, silent = weigh_agrippa(seat)
        tot_o += o
        tot_a += a
        note = f"  [silent in Agrippa: {''.join(silent)}]" if silent else ""
        lines.append(f"  {seat:3s} ordinal {o:4d} · Agrippa {a:4d}{note}")
    lines.append(f"  SUM ordinal {tot_o:4d} · Agrippa {tot_a:4d}")
    lines.append("")

    # ZI, the buzzing vowel's own name (Exhibit 4), beside its mirror.
    lines.append("ZI (the buzzing vowel's name, Exhibit 4) and its mirror IZ:")
    for seat in ["ZI"]:
        o = weigh_ordinal(seat)
        a, _ = weigh_agrippa(seat)
        lines.append(f"  {seat:3s} ordinal {o:4d} · Agrippa {a:4d}")
    lines.append("  (IZ and ZI are letter-mirrors: identical in both banks,")
    lines.append("   as any mirror pair must be in an additive bank — printed")
    lines.append("   as arithmetic, not as a find.)")
    lines.append("")

    # The count seats the plates themselves print.
    lines.append("THE PLATES' OWN COUNTS, printed as coordinates (not weighed):")
    lines.append("  13 layers · 70 petal seats · 66 branches · 4 spare seats")
    lines.append("  · 140 total seats (Final Dial B's own sum: 70+66+4).")
    lines.append("  EN ordinal = 19: the same count as the Tristan Tongue's")
    lines.append("  19 phonemes — a coincidence of counts, printed DESCRIBED;")
    lines.append("  no doctrine is built on it in this pass.")

    out = "\n".join(lines) + "\n"
    Path(__file__).with_name("pontifex_output.txt").write_text(out)
    print(out)


if __name__ == "__main__":
    main()
