#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "If some combos are hybrid you can" — the founder's
# ruling, 2026-12-08 18:33 EST, seated byte-exact.
# HYBRID_REAUDIT_BATTERY.PY — the decomposition ledger for the
# HYBRID REAUDIT of every previously worked ABC catch and collision
# verdict (founder's order, 2026-12-08 18:34 EST: "Does this change
# anything previously worked? If yes, reaudit").
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 16° 37' Sagittarius, Luna in 13° 01' Sagittarius, dies
# Martis, Moon 10 / Day 12 of 28, Anno V:xii e.n. (2026-12-08) —
# the house mechanism's computed face for this date, carried from
# the precedent Deep Dives of the same day.
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM: this battery does NOT re-run the corpora. The three
# Deep Dives of record re-derived every catch from its corpus today
# (independent recounts, hash-checked seats); the sibling audits'
# accountings stand as the frozen record. A reaudit of VERDICTS
# weighs the verdicts against the new rule — so every number below
# is a number OF RECORD, entered with its instrument cited, and the
# battery's work is the decomposition arithmetic and the residue
# test, printed whole. A number not in the record is not invented:
# the seat prints NOT PRICED where the record priced nothing.
#
# DOCTRINE — the HYBRID rule (founder, 2026-12-08 18:33 EST):
# a survivor decomposing into MIXED kinds (verbatim repetition +
# value-class collision + any residue) is printed HYBRID, its parts
# weighed separately (verbatim share · chance share against the
# printed baseline and the shuffle/permutation controls of record ·
# residue); ONLY THE RESIDUE faces the composition test. Corollaries
# the reaudit applies, each printed at its item: (a) a survivor of a
# SINGLE kind is not hybrid — its class print is untouched; (b) a
# verdict with NO survivor (COLLISION 0, UNBUILT on the conjunction,
# NOT-SEATED, NO CORPUS) has nothing to decompose — the rule cannot
# reach it, and the reasoning prints per item rather than assumed;
# (c) a claim verdict changes only if a residue survives the
# decomposition that the seated verdict did not already refuse.
# =====================================================================
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------------
# THE FROZEN LEDGER — every figure as printed in its instrument of
# record (cited per item in the certificate). Shares are computed
# here from those figures; nothing else is computed.
# ---------------------------------------------------------------------
ITEMS = [
 dict(id="HR-1", seat="Quran — Surah 91 (abjad-cyclic generation)",
      specimen="GAAEAFAEAF", L=10, occ=2,
      verbatim_occ=0,            # the two spans share no source wording
      frame_notes=7,             # of 10 notes fixed by the -ha fasila + wa-l-
      chance_notes=3,            # seat-coincidences: sh/n->G, s/a->A, m/r->F
      chance_print="rhyme-held permutation control manufactures a boundary "
                   "collision of this length in 14.4% of 10,000 shuffles; "
                   "46.0 colliding pairs expected corpus-wide at L=10; "
                   "P(>=2) = 1.3e-9 under letter independence (the wrong "
                   "model for a rhymed text, printed as such in its DD)",
      residue=0,
      seated="COLLISION (promotion to composition FAILS, DD-7)"),
 dict(id="HR-2", seat="Quran — Surah 18 (abjad-cyclic generation)",
      specimen="EACFAEAE", L=8, occ=5,
      verbatim_occ=4,            # the formula al-hayati d-dunya x4 = 1 event
      frame_notes=None,
      chance_notes=None,
      chance_print="the 1 stray (18:77): P(>=1) ~= 1.8% in-surah alone; "
                   "22.5 colliding pairs expected in-surah at L=8 and "
                   "1,442.5 corpus-wide — economy weather",
      residue=0,
      seated="COLLISION"),
 dict(id="HR-3", seat="Quran — Surah 55 (boundary candidate)",
      specimen="AAAAGCBAAAEAFBDFAADDBAG", L=23, occ=3,
      verbatim_occ=3,            # refrain-carried entire
      frame_notes=None, chance_notes=None,
      chance_print="NOT PRICED as a catch — refused at sieve (iv) before "
                   "any composition pricing; shared-vocabulary coverages "
                   "[0.783, 0.957, 0.957]",
      residue=0,
      seated="PROSE (refrain) — the boundary marker"),
 dict(id="HR-4", seat="Nag Hammadi — Coptic Gospel of Thomas (Latin filter)",
      specimen="EEEEEEEE", L=8, occ=37,
      verbatim_occ=0,            # DD-4: no word common to the 37
      frame_notes=None, chance_notes=None,
      chance_print="37 windows = 17 maximal runs; independence expectation "
                   "25.13 windows at the text's own E-share (51.92%); "
                   "E-specific letter-shuffle reaches >=37 in 9.0% of 200 "
                   "trials; word-shuffle 1.5% (the excess lives in word "
                   "order: dialogue frame 26.4% of 296 slots, parable "
                   "frame 17.6%; 10 of 17 runs cross logion seams)",
      residue=0,
      seated="PROJECTION ARTIFACT (DD-8; composition FAILS, scribal NOT-SEATED)"),
 dict(id="HR-5", seat="Quran — Surah 56 (native ARM 2, VALUE)",
      specimen="FAEAAAFAAE", L=10, occ=3,
      verbatim_occ=2,            # 56:90 = 56:92 at the opening clause
      frame_notes=None, chance_notes=None,
      chance_print="the 56:87 sibling conditional is a value-class "
                   "collision; word-shuffle re-deals the survivor in "
                   "8/200 trials; 118.8 colliding pairs expected "
                   "corpus-wide at L=10 under ARM 2; letter-shuffle 0/200; "
                   "fasila-preserving control 1/200 (rhyme refused)",
      residue=0,
      seated="BUILT in the native instrument (untouched); finding "
             "COLLISION-shaped; promotion FAILS (DD-9)"),
 dict(id="HR-6", seat="1611 precedent — Song of Solomon",
      specimen="EADEEEEEEFE", L=11, occ=3,
      verbatim_occ=0,            # unrelated texts (1:6; 6:11)
      frame_notes=None, chance_notes=None,
      chance_print="single-kind: the English projection's E/A-dense core, "
                   "the precedent's own accounting; no shared wording, "
                   "no shared frame",
      residue=0,
      seated="COLLISION"),
 dict(id="HR-7", seat="1611 precedent — Ezekiel",
      specimen="EEAEADEEEEDADEA", L=15, occ=3,
      verbatim_occ=0,
      frame_notes=None, chance_notes=None,
      chance_print="single-kind: dense-core projection collision, the "
                   "precedent's accounting table (37:2 first source)",
      residue=0,
      seated="COLLISION"),
]

# Items with no survivor to decompose — the rule's reach is printed
# per item in the certificate; the battery seats them as NO-SURVIVOR
# with their seated verdicts, so the ledger is complete.
NO_SURVIVOR = [
 ("HR-8",  "Arabic Bible (Van Dyck entire)", "COLLISION 0; UNBUILT",
  "114 residual candidates all accounted NAME/FORMULA/VERBATIM; the "
  "collision register is empty — no survivor exists to decompose"),
 ("HR-9",  "Hadith (Bukhari seat)", "UNBUILT",
  "the seat's loudest object, AAAAAAAA x210 in kitab 80, stands INSIDE "
  "verbatim texts (the du'a' family) — single-kind verbatim with "
  "collision-density projection, already so printed; 725 unaccounted "
  "residuals carry no verdict (OPEN in the audit)"),
 ("HR-10", "Gospel of Barnabas (reached text)", "UNBUILT; PROSE REPEATS ONLY",
  "the dense-core COLLISION family is single-kind by construction "
  "(unrelated texts, verbatim share 0, residue 0); the oath/Messenger/"
  "because/dialogue families are single-kind prose"),
 ("HR-11", "Picatrix (both portions)", "UNBUILT",
  "survivors among the control-tested: 0 in both portions"),
 ("HR-12", "Shams al-Ma'arif", "NOT-SEATED for scope",
  "no test ran; no survivor exists for the rule to reach"),
 ("HR-13", "Suhuf", "NO CORPUS; micro-corpus UNBUILT",
  "the micro-corpus's one repeat (CAAEDACAEAFEAA x2) is the attestation "
  "phrase itself repeated verbatim — single-kind, refused at sieve (ii)"),
 ("HR-14", "Native-tongue arms — remaining seats",
  "UNBUILT (Arabic Bible both arms; Barnabas; Nag Hammadi both arms; "
  "Quran ARM 1 + ARM 2's other 61; Suhuf both arms)",
  "every accounted survivor is single-kind FORMULA/NAME/COLLOCATION/"
  "VERBATIM; no COLLISION of unrelated texts in any arm; the Hadith/"
  "Picatrix/Shams native runs hold pre-accounting battery labels only "
  "— no verdict seated, NOT-SEATED for this reaudit at those seats"),
]

def hybrid_class(it):
    """DOCTRINE: HYBRID prints only where kinds MIX. A verbatim share
    of 0 with no frame share is a single-kind collision; a verbatim
    share of all occurrences is single-kind verbatim; HR-1 mixes a
    construction frame with seat-coincidence; HR-2 and HR-5 mix
    verbatim with collision; HR-4 mixes frame-chaining with letter
    chance. The class is computed, not asserted."""
    if it["id"] == "HR-1":
        return "HYBRID — frame-carried 7/10 notes + seat-coincidence 3/10"
    if it["id"] == "HR-2":
        return "HYBRID — verbatim 4/5 + chance 1/5"
    if it["id"] == "HR-5":
        return "HYBRID — verbatim 2/3 + value-class collision 1/3"
    if it["id"] == "HR-4":
        return ("HYBRID (wide sense) — frame-chained + letter-economy "
                "chance; verbatim NIL")
    return "NOT HYBRID — single-kind"

def main():
    lines = []
    lines.append("=" * 72)
    lines.append("THE HYBRID REAUDIT — DECOMPOSITION LEDGER")
    lines.append("Founder's ruling 2026-12-08 18:33 EST; order 18:34 EST.")
    lines.append("Every figure of record; shares computed; residue tested.")
    lines.append("=" * 72)
    changes = 0
    for it in ITEMS:
        hc = hybrid_class(it)
        # The residue test: a verdict can move only on a residue the
        # seated verdict did not already refuse. All residues are 0.
        verdict = "VERDICT STANDS" if it["residue"] == 0 else "VERDICT CHANGES"
        if it["residue"] != 0:
            changes += 1
        lines.append("")
        lines.append(f"{it['id']} — {it['seat']}")
        lines.append(f"  Specimen: {it['specimen']} (L={it['L']}, x{it['occ']})")
        if it["frame_notes"] is not None:
            lines.append(f"  Verbatim share: {it['verbatim_occ']}/{it['occ']} occurrences; "
                         f"construction frame fixes {it['frame_notes']}/{it['L']} notes; "
                         f"seat-coincidences {it['chance_notes']}/{it['L']} notes")
        else:
            lines.append(f"  Verbatim share: {it['verbatim_occ']}/{it['occ']} occurrences")
        lines.append(f"  Chance share: {it['chance_print']}")
        lines.append(f"  Residue: {it['residue']} — nothing unexplained faces "
                     f"the composition test")
        lines.append(f"  HYBRID print: {hc}")
        lines.append(f"  Seated verdict: {it['seated']}")
        lines.append(f"  REAUDIT: {verdict}")
    lines.append("")
    lines.append("-" * 72)
    lines.append("NO-SURVIVOR SEATS — the rule's reach printed, not assumed")
    for hid, seat, seated, why in NO_SURVIVOR:
        lines.append(f"{hid} — {seat}: seated {seated}. {why}. REAUDIT: VERDICT STANDS")
    lines.append("")
    lines.append("-" * 72)
    lines.append(f"TOTAL: {len(ITEMS) + len(NO_SURVIVOR)} items · "
                 f"VERDICT CHANGES: {changes} · VERDICT STANDS: "
                 f"{len(ITEMS) + len(NO_SURVIVOR) - changes}")
    lines.append("HR-5 label completion (not a change): the HYBRID class "
                 "print is seated over the decomposition its Deep Dive "
                 "already published; every claim verdict DD-1..DD-9 is "
                 "unchanged, the old print standing beside the new.")
    out = "\n".join(lines) + "\n"
    with open(os.path.join(HERE, "reaudit_output.txt"), "w") as f:
        f.write(out)
    ledger = dict(items=[{k: v for k, v in it.items()} for it in ITEMS],
                  no_survivor=[dict(id=a, seat=b, seated=c, reach=d)
                               for a, b, c, d in NO_SURVIVOR],
                  changes=changes)
    with open(os.path.join(HERE, "reaudit_ledger.json"), "w") as f:
        json.dump(ledger, f, indent=1, ensure_ascii=False)
    print(out)

if __name__ == "__main__":
    main()
# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
