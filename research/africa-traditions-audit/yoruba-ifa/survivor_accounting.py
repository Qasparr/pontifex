#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
#
# SURVIVOR_ACCOUNTING.PY — Africa Source 4, Yoruba: the Ifa
# corpus. MECHANISM: reads every ABC survivor back into words —
# modal identical word-core share per survivor, per reading —
# and dissects the Latin-filter scoped BUILT at Ede Yoruba
# (the catch law's Deep Dive seat): every occurrence of the
# survivor phrase printed with its word context, the unit's
# letter economy against the pooled witness, and the chance
# court's numbers beside them. DOCTRINE: a survivor is not a
# tune until its occurrences are read (native-tongue
# instrument SIII); accounting, not counting, promotes or
# refuses.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================

import json
from collections import Counter
from pathlib import Path

from yoruba_corpus import fold, load_units, words_of

HERE = Path(__file__).resolve().parent


def modal_share(survivor):
    """MECHANISM: verbatim share parsed from the battery's
    HYBRID line — occurrences on one identical word-core."""
    txt = survivor["hybrid"]["verbatim_share"]
    n, d = txt.split()[0].split("/")
    return int(n), int(d)


def main():
    lines = []

    def emit(s=""):
        lines.append(s)
        print(s)

    total = modal_half = 0
    for rname in ("latin_filter", "arm1_order", "arm2_value",
                  "ordinal_value"):
        data = json.loads((HERE / f"abc_results_{rname}.json")
                          .read_text(encoding="utf-8"))
        svs = data["survivors"]
        half = sum(1 for sv in svs
                   if modal_share(sv)[0] * 2 >= modal_share(sv)[1])
        total += len(svs)
        modal_half += half
        emit(f"{rname}: survivors {len(svs)}, modal-core "
             f">=1/2 in {half}, verdict {data['verdict']}")
    emit(f"TOTAL survivors {total}, modal identical word-core "
         f">=1/2 in {modal_half}")

    # ---- Deep Dive seat: Ede Yoruba under the Latin filter.
    emit("")
    emit("DEEP DIVE SEAT — Ede Yoruba, Latin-filter BUILT")
    units = dict(load_units())
    label = "Yoruba witness: Èdè Yorùbá"
    words = [w for _, ws in units[label] for w in ws]
    # Latin-filter stream with word spans, rebuilt from words.
    stream, spans = [], []
    for w in words:
        notes = "".join(c for c in fold(w) if c in "ABCDEFG")
        spans.append((len(stream), len(stream) + len(notes), w))
        stream.extend(notes)
    stream = "".join(stream)
    phrase = "AAAAAEDE"
    pos, start = [], 0
    while True:
        i = stream.find(phrase, start)
        if i < 0:
            break
        pos.append(i)
        start = i + 1
    emit(f"phrase {phrase} occurrences {len(pos)} in "
         f"{len(stream)} filter notes")
    for p in pos:
        touched = [w for a, b, w in spans
                   if b > p and a < p + len(phrase)]
        emit(f"  @{p}: {' '.join(touched)}  "
             f"(folded {' '.join(fold(w) for w in touched)})")
    # Letter economy: unit vs pooled witness, folded letters.
    unit_letters = Counter()
    for w in words:
        unit_letters.update(fold(w))
    pooled = Counter()
    for lab, segs in units.items():
        for _, ws in segs:
            for w in ws:
                pooled.update(fold(w))
    emit("letter economy (unit % vs pooled %):")
    for ch in sorted(pooled, key=lambda c: -pooled[c])[:10]:
        emit(f"  {ch}: {100*unit_letters[ch]/sum(unit_letters.values()):.1f}"
             f" vs {100*pooled[ch]/sum(pooled.values()):.1f}")
    # The filter's own degeneracy, measured.
    emit(f"filter keeps {len(stream)} of "
         f"{sum(unit_letters.values())} unit letters; "
         f"A-share {100*stream.count('A')/len(stream):.1f}%, "
         f"C-share {100*stream.count('C')/len(stream):.1f}%")
    (HERE / "survivor_accounting_output.txt").write_text(
        "\n".join(lines) + "\n", encoding="utf-8")
    emit("WROTE survivor_accounting_output.txt")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
