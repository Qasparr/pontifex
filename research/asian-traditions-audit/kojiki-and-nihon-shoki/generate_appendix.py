#!/usr/bin/env python3
# =====================================================================
# 93
#
# GENERATE_APPENDIX.PY — Strand B (Japanese Bench V-06 + V-26),
# Source 5: generates survivor_appendix.md entire from the
# battery's run JSONs — every survivor with its HYBRID
# decomposition in the Assignment SSIV form, none omitted,
# none smoothed. The appendix is a generated source; the
# accounting in ABC-ANALYSIS.md reads it, never rewrites it.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-08 e.v. — the program's date face for 2026-12-08.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    lines = ["# APPENDIX — EVERY SURVIVOR WITH ITS HYBRID "
             "DECOMPOSITION (generated entire from the run "
             "outputs; the law's form, no survivor omitted)", ""]
    total = 0
    for rname in ("latin_filter", "arm1_order"):
        d = json.loads((HERE / f"abc_results_{rname}.json")
                       .read_text(encoding="utf-8"))
        lines.append(f"## Appendix — {rname}")
        lines.append("")
        if not d["survivors"]:
            lines.append("No survivors in this reading.")
            lines.append("")
        for sv in d["survivors"]:
            total += 1
            h = sv["hybrid"]
            fa = sv.get("family_accounting", {})
            lines.append(
                f"SURVIVOR [{sv['unit']}] {sv['phrase']} len "
                f"{sv['length']} x{sv['occurrences']} — "
                f"{sv['first_source']}")
            lines.append(
                f"HYBRID — verbatim share: {h['verbatim_share']} "
                f"· chance share: expected colliding pairs at "
                f"L={sv['length']}: "
                f"{h['chance_share']['expected_colliding_pairs_at_L']}"
                f" (baseline: letter-shuffle max "
                f"{h['chance_share']['letter_shuffle_max']}, "
                f"word-shuffle max "
                f"{h['chance_share']['word_shuffle_max']}, controls "
                f"seed 777, 10+10) · family accounting: variant "
                f"{fa.get('in_variant_segments')}/"
                f"{fa.get('occurrences_found')} occurrences, "
                f"song-frame {fa.get('in_song_frame_segments')}/"
                f"{fa.get('occurrences_found')} · RESIDUE: "
                f"{h['residue_occurrences']} occurrence(s) — the "
                f"residue {'faces' if h['residue_faces'] else 'fails'}"
                f" the composition test on its own.")
            lines.append("")
    lines.append(f"Total survivors across readings run: {total}")
    (HERE / "survivor_appendix.md").write_text(
        "\n".join(lines) + "\n", encoding="utf-8")
    print(f"WROTE survivor_appendix.md ({total} survivors)")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
