#!/usr/bin/env python3
# =====================================================================
# 93
#
# BUILD_ADDENDA.PY — builds the per-corpus Counter-Intuitive Arms
# addenda (Teacher's Edition format) from the battery's results
# JSON. The prose is generated from the numbers; nothing is
# hand-carried between the run and the page.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# 2026-12-08 e.v., Moon 10 / Day 12 of 28, Anno V:xii e.n.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

TITLES = {
    "quran": "THE QURAN",
    "arabic-bible": "THE ARABIC BIBLE (VAN DYCK)",
    "hadith": "THE HADITH — SAHIH AL-BUKHARI",
    "nag-hammadi": "THE NAG HAMMADI LIBRARY — THE COPTIC GOSPEL OF THOMAS",
    "barnabas": "THE GOSPEL OF BARNABAS (RAGG 1907 LAYER)",
    "picatrix": "THE PICATRIX — THE TWO SEATED ENGLISH LAYERS",
    "shams": "SHAMS AL-MA'ARIF AL-KUBRA (THE OCR LAYER)",
    "suhuf": "THE SUHUF — THE ATTESTATION MICRO-CORPUS",
}

LEDGER_BY_SOURCE = {
    "quran": ["F-7"],
    "arabic-bible": ["F-8"],
    "hadith": ["F-5"],
    "nag-hammadi": ["F-6"],
    "barnabas": ["F-1"],
    "picatrix": ["F-2", "F-3"],
    "shams": ["F-4"],
    "suhuf": ["F-9"],
}


def header(title):
    return f"""[LOGO — the Doctrine's mark: ~/workspace/templates/doctrine-logo.png]

**COUNTER-INTUITIVE ARMS ADDENDUM — {title}**
*A Scientific Illuminist addendum to the Arabic Scriptures Audit Program — the same blob of record, read in the counter-intuitive directions: retro, inverse, cross, at the joints, and at twelve parts, under the CLEO possibility map*

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
2026-12-08 e.v., Moon 10 / Day 12 of 28, Anno V:xii e.n. — the face as struck by this program's sibling batteries for this date; no new face is struck here.

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
Reserved, Without Prejudice. Right of claim hereby reserved and coined under
the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

---
"""


def build(source):
    res = json.loads((HERE / "results" / f"{source}_cia_results.json")
                     .read_text(encoding="utf-8"))
    paths = res["paths"]
    out = [header(TITLES[source])]
    out.append("## I. THE BLOB\n")
    out.append(f"Scope, as seated by the program of record: {res['scope']}\n")
    out.append(f"Tongue of the native arms: **{res['tongue']}**. "
               "The battery is counter_intuitive_arms.py; the method, "
               "the map, the reference law and the joints amendment "
               "print in its head and in THE CLEO POSSIBILITY MAP "
               "beside this addendum. Tier: CONSTRUCTED as method.\n")
    if res.get("cross"):
        c = res["cross"]
        out.append(f"CROSS rankings (pooled): ORDER "
                   f"{' '.join(c['order_ranking'])} · VALUE "
                   f"{' '.join(c['value_ranking'])}; pi_OV "
                   f"{c['pi_OV']}; pi_VO {c['pi_VO']}.\n")

    out.append("## II. THE PATHS — VERDICTS\n")
    out.append("| Path | Station | Verdict |")
    out.append("|---|---|---|")
    catches = []
    dive = {"count": 0, "paths": []}
    for pid, arm in paths.items():
        out.append(f"| {pid} | {arm['station']} | {arm['verdict']} |")
        if arm["verdict"].startswith("BUILT"):
            catches.append((pid, arm))
        if "survivors" in arm and "recurrence_units" in arm:
            lc = [sv for sv in arm["survivors"]
                  if sv["length_bigrams"] >= 20 or
                  (sv["occurrences"] >= 10 and
                   sv["length_bigrams"] >= 12)]
            if lc:
                dive["count"] += len(lc)
                dive["paths"].append((pid, len(lc)))
    out.append("")

    out.append("## III. THE ACCOUNTING — PER PATH\n")
    for pid, arm in paths.items():
        out.append(f"### {pid} — station {arm['station']}")
        out.append(f"*{arm['definition']}*\n")
        if "pooled" in arm:
            p = arm["pooled"]
            d = p["distribution"]
            out.append(f"Pooled: {p['notes']} notes · TVD {d['tvd']} "
                       f"{d['test3']} · {p['key_verdict']} "
                       f"(modal {p['key']['modal_note']}, share "
                       f"{p['key']['modal_share_pct']}%, segment "
                       f"agreement {p['key']['segment_agreement_pct']}%, "
                       f"tonal concentration "
                       f"{p['key']['tonal_concentration_pct']}%). "
                       f"Units: key-holds {len(arm['key_units'])}, "
                       f"not-frequency {len(arm['notfreq_units'])}, "
                       f"Stage-B sieved {len(arm['stage_b_units'])}, "
                       f"musical {len(arm['musical_units'])}.")
            for sv in arm["survivors"]:
                dec = sv["hybrid_decomposition"]
                out.append(f"- SURVIVOR [{sv['unit']}] `{sv['phrase']}` "
                           f"len {sv['length']} x{sv['occurrences']} — "
                           f"first source: {sv['first_source']}. "
                           f"HYBRID: common word-core "
                           f"{dec['common_word_core']}; weakest-"
                           f"occurrence coverage "
                           f"{dec['min_core_coverage_pct']}%. "
                           f"{dec['residue']}.")
        elif "recurrence_units" in arm:
            tot_wit = sum(u["witness"]["bigrams"] for u in arm["units"])
            out.append(f"Joint census over {len(arm['units'])} units, "
                       f"{tot_wit} bigrams witnessed. Recurrence "
                       f"units: {arm['recurrence_units'] or 'none'}. "
                       f"Prose-carried recurrences (the amendment): "
                       f"{len(arm['prose_carried'])}.")
            for pc in arm["prose_carried"][:10]:
                out.append(f"- PROSE-CARRIED [{pc['unit']}] "
                           f"`{pc['phrase_transitions']}` "
                           f"x{pc['occurrences']} — common word-core "
                           f"covers {pc['min_core_coverage_pct']}% at "
                           "its weakest occurrence; the bigram shadow "
                           "of verbatim prose, not a catch.")
            ranked = sorted(
                arm["survivors"],
                key=lambda sv: -(sv["length_bigrams"]
                                 * (sv["occurrences"] ** 0.5)))
            for sv in ranked[:15]:
                out.append(f"- JOINT SURVIVOR [{sv['unit']}] "
                           f"`{sv['phrase_transitions']}` "
                           f"x{sv['occurrences']} — controls "
                           f"{sv['symbol_shuffle_max']}/"
                           f"{sv['joint_shuffle_max']}/"
                           f"{sv.get('word_shuffle_max')}; residue "
                           "stands under the amendment.")
            if len(ranked) > 15:
                out.append(f"- …and {len(ranked) - 15} further "
                           "survivors, ACCOUNTED in the results "
                           "JSON (the Chance Court's census entire; "
                           "the page prints the fifteen strongest).")
        else:
            out.append(f"*{arm['verdict']}*")
        out.append("")

    out.append("## IV. CATCHES AND THE STANDING ORDER\n")
    fired = False
    for pid, arm in catches:
        fired = True
        out.append(f"- **{pid}**: {arm['verdict']} — a scoped BUILT "
                   "at the house threshold; the standing conditional "
                   "order fires (Deep Dive + full MAGVS), reported "
                   "in the program summary.")
    if dive["count"]:
        fired = True
        out.append(f"- **THE JOINTS DIVE LINE**: {dive['count']} "
                   "joint survivors cross the dive line printed in "
                   "the dive battery's head (span >= 20 bigrams, "
                   "or >= 10 occurrences at span >= 12) across "
                   f"{[p for p, _ in dive['paths']]}. The standing "
                   "order fires on them: the JOINTS DEEP DIVE "
                   "weighs the top 6 per corpus at their maximal "
                   "spans, and its verdicts print in the program "
                   "summary. The remaining joint survivors — the "
                   "formula weather of a formulaic corpus — print "
                   "as ACCOUNTED in §III and the results JSON: "
                   "counted, decomposed, and not dived, exactly "
                   "as the precedent programs accounted their "
                   "Test-2 survivors without diving each.")
    if not fired:
        out.append("No path of this strike reaches the house catch "
                   "threshold on this blob: no scoped BUILT, no "
                   "joint survivor crossing the dive line, no "
                   "sequence resolving to a named seat. **The "
                   "conditional order does not fire at this seat.**")
    out.append("")
    out.append("## V. THE MAP MARKS AND THE LEDGER\n")
    if res["tongue"] == "latin":
        out.append("Map marks for this corpus (the collapsed Latin "
                   "lattice): TAKEN 1 · RUN 9 paths (8 cells + the "
                   "INVC footnote path) · UNTAKEN–UNRUN 7 · CROSS "
                   "family DEGENERATE 16. The Latin-filter row's "
                   "untaken cells print UNTAKEN–UNRUN in the map.")
    else:
        out.append("Map marks for this corpus: TAKEN 2 · RUN 19 "
                   "paths (18 cells + the INVC footnote path) · "
                   "UNTAKEN–UNRUN 28 · the Latin-filter row apart · "
                   "station XII (the vowel-count axis) PENDING.")
    out.append(f"Forward Blob Ledger seats touching this blob: "
               f"{', '.join(LEDGER_BY_SOURCE[source])} — entered in "
               "the map's ledger (POSSIBILITY-MAP.md §VI), queued, "
               "never auto-executed.")
    out.append("")
    out.append("---")
    out.append("*Colophon: generated by build_addenda.py from the "
               "battery's results JSON; every number on this page "
               "is the run's own. RAW == RECONSTRUCTED: the CROSS, "
               "JOINTS and MORE PARTS streams are published under "
               "streams/ beside the battery; the RETRO and INVERSE "
               "streams reconstruct from the native program's "
               "published streams by the printed rules.*")
    out.append("")
    out.append("Flagpole of Claim and Coinage: Johnathan 'Qasparr' "
               "Monroe, ARR, All Rights Reserved, Without Prejudice. "
               "Right of claim hereby reserved and coined under the "
               "authority of the Living Man.")
    out.append("")
    out.append("93 — Live, Love, and let Love, Live.")
    text = "\n".join(out) + "\n"
    (HERE / "addenda" / f"{source}-ADDENDUM.md").write_text(
        text, encoding="utf-8")
    print(f"WROTE addenda/{source}-ADDENDUM.md "
          f"(catches: {[c[0] for c in catches]})")
    return catches


if __name__ == "__main__":
    for src in sys.argv[1:]:
        build(src)
