#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
#
# PONTIFEX_WEIGHING.PY — Europe Source 6. MECHANISM: French
# seat-words in ordinal-26 + Agrippa-on-French, both DERIVED as
# a French bank (no attested French value bank seated, RV-36;
# Agrippa ATTESTED for Latin, Source 4 precedent; Source 5
# Italian DERIVED form). Edition spellings weighed as printed
# (ROLLANT, GVENE S in inscriptional display where the seat is
# a title; quotations keep edition orthography). Every
# agreement printed with reasoning in PONTIFEX-WEIGHING.md;
# this script is the recomputation, Vestigator re-derives
# independently.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 40' Sagittarius, Luna in 23° 34' Aquarius,
# dies Lunae, Moon 10 / Day 18, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
from collections import defaultdict

from roland_villon_corpus import AGRIPPA, ORDINAL, fold

ROLAND = ("ROLLANT OLIVER GVENE S MARSILIE BALIGANT CARLES "
          "DURENDAL OLIFANT RENCESVALS SARRAGVCE TVROLDVS "
          "FRANCE AOI TVRPIN AVDE BLANCANDRIN ESPAIGNE").split()
# DOCTRINE: GVENE S above is two seats (GVENE, S) by split;
# the name seat is weighed whole below as GVENE S joined.
ROLAND = [w for w in ROLAND if w != "S"]
ROLAND[2] = "GVENES"
VILLON = ("VILLON TESTAMENT LAIS NEIGES ANTAN PENDVS "
          "THIBAVLT AVSSIGNY PARIS MAROT LONGNON JANNET "
          "HEAVLMIERE MARGOT DAMES SEIGNEVRS BALLADE "
          "RONDEAV HVITAIN").split()
ENGLISH = "ROLAND OLIVER VILLON TESTAMENT SNOWS YESTERYEAR".split()


def weigh(w):
    # MECHANISM: ordinal sum / Agrippa sum over folded letters;
    # W (no Agrippa value) counts 0 and is named where it occurs.
    f = fold(w)
    return (sum(ORDINAL[c] for c in f),
            sum(AGRIPPA[c] or 0 for c in f))


def main():
    lines = []
    for name, words in (("ROLAND (French ordinal/Agrippa DERIVED)",
                         ROLAND),
                        ("VILLON (French ordinal/Agrippa DERIVED)",
                         VILLON),
                        ("ENGLISH bridge (ordinal DERIVED)", ENGLISH)):
        lines.append(name)
        for w in words:
            o, a = weigh(w)
            lines.append(f"{w} {o} {a}")
    for name, words in (("ROLAND", ROLAND), ("VILLON", VILLON),
                        ("ALL", ROLAND + VILLON)):
        for idx, bank in ((0, "ordinal"), (1, "Agrippa")):
            d = defaultdict(list)
            for w in words:
                d[weigh(w)[idx]].append(w)
            for v, ws in sorted(d.items()):
                if len(ws) > 1:
                    lines.append(f"AGREE {name} {bank} {v} = "
                                 f"{' = '.join(ws)}")
    for target in (93, 77, 436):
        for name, words in (("ROLAND", ROLAND), ("VILLON", VILLON),
                            ("ENGLISH", ENGLISH)):
            for w in words:
                o, a = weigh(w)
                if o == target or a == target:
                    lines.append(f"HOUSE {target} {name} {w} {o}/{a}")
    out = "\n".join(lines) + "\n"
    open("pontifex_weighing_output.txt", "w").write(out)
    print(out)


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
