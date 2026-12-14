#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." -- house gematria doctrine, 2026-10-07.
#
# SURVIVOR_ACCOUNTING.PY -- Oceania Source 6.
# MECHANISM: reads every ABC survivor back out of the per-reading
# JSON and prints its HYBRID decomposition -- verbatim share,
# chance share, residue -- so survivors are read, not counted
# only. DOCTRINE: a survivor whose residue fails composition
# promotes nothing; the accounting is the proof.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# =====================================================================

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    total = 0
    for name in ("latin_filter", "arm1_order", "arm2_value",
                 "ordinal_value"):
        data = json.loads((HERE / f"abc_results_{name}.json")
                          .read_text(encoding="utf-8"))
        print(f"{name}: verdict {data['verdict']}; "
              f"survivors {len(data['survivors'])}")
        for sv in data["survivors"]:
            total += 1
            h = sv["hybrid"]
            print(f"  [{sv['unit']}] {sv['phrase']} len "
                  f"{sv['length']} x{sv['occurrences']} -- "
                  f"{sv['first_source']}")
            print(f"    verbatim {h['verbatim_share']}; chance "
                  f"expected pairs "
                  f"{h['chance_share']['expected_colliding_pairs_at_L']}; "
                  f"residue {h['residue_occurrences']} "
                  f"({'faces' if h['residue_faces'] else 'fails'} "
                  f"composition)")
    print(f"survivors entire: {total} (ORDER and ordinal the same "
          f"three, identity measured; VALUE none)")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
