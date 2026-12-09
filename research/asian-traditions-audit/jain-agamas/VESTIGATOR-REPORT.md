# VESTIGATOR — THE JAIN AGAMAS AUDIT

**THE JAIN AGAMAS — SOURCE 7 OF THE ASIAN TRADITIONS AUDIT PROGRAM, STRAND C (Verification / Audit seats V-11…V-14)**
*Subtitle:* A Scientific Illuminist treatment of the proofing of the Jain Agamas audit

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Dies Martis, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.)

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved and
coined under the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

The Vestigator proves; it does not praise. Every check prints its evidence; every discrepancy prints at its coordinate. All scripted checks were run by `vestigator_checks.py` (seated in this folder; full output at `vestigator_checks_output.txt`) on 2026-12-08.

---

## I. THE CHECKS

### C1 — Strand A tally recomputed independently — PASS

Recomputed from the frozen claim list (`CLAIMS-FROZEN.md`, 36 IDs, J-01–J-36) against the audit's own tally lists in `MAGVS-AUDIT.md`: **VERIFIED 16 · PARTED 16 · DESCRIBED 3 · NOT-SEATED 0 · FAILS 1 — total 36.** Every frozen ID is listed exactly once across the tally lists; the recomputed counts agree with Strand A's printed tally at the head of the audit at every coordinate. The FAILS seat is J-31 (the absolute "Mahavira's very words, unchanged"); its pair J-32 (the bounded form) stands VERIFIED beside it — the pair is not merged. **Agreement: exact.**

### C2 — Corpus verification: file hashes/bytes/word counts reproduced; the ḷ = 0 count; the empty seat verified as empty — PASS

The corpus was re-read entire by the extraction law re-implemented in the check script (cut at each file's final `<hr>`, markup stripped, entities unescaped — the law as printed in CORPUS-SEAT.md §III): **5 files · 662,636 bytes · 72,366 words**, whole-tree SHA-256 reproduces exact: `67ffc18360aca75116e454c476fc03197e287952f5339774535a16bcf9f06bce`. Per-file reproduction (bytes · SHA-256 first 16 · words · segments): ayarangu 107,185 · `0800daacf18d2f71` · 9,452 · 1,016 — suyagadu 96,232 · `df06bc575d6b308a` · 11,389 · 675 — uttaraju 254,324 · `56a6513876805c0b` · 29,380 · 2,039 — dasaveyu 92,388 · `75127e0f7b8ca94e` · 10,187 · 757 — isibhasu 112,507 · `72e4d931d25ebbc8` · 11,958 · 941 — all as seated. **The ḷ count on the seated stream: 0 — VERIFIED** (the Prakrit order's parting from Pali's seat, confirmed in the corpus, not merely asserted from the grammar). Outside-order tokens reproduce: ś 39, ṣ 14, ṛ 4, ḥ 6. **The empty seat verified as empty:** the corpus directory holds exactly the five seated files — **no Dṛṣṭivāda file is present; the PASS is the absence, printed as such.** The Dṛṣṭivāda's seat stands in the TABVLA census as a row of 0 files / 0 bytes, as Strand B seated it.

### C3 — RAW == RECONSTRUCTED on the 10 published streams — PASS

For all 10 published streams in `data/streams/` (5 units × 2 readings run), each stream's length and per-note counts were re-derived and compared against `abc_results_<reading>.json`'s distribution counts: **mismatched units = 0 in both readings** (Latin-filter 139,409 notes · ARM 1 · ORDER 344,722 notes). The stream filename slug was replicated from the battery's own `slug()` (plain slug + 6-hex SHA-256 of the full unit label). **10/10 streams, counts exact** — Strand B's printed claim verified independently.

### C4 — The three 77 FINDs recomputed independently; the ṚṢABHA fail-closed verified — PASS (this source's C4)

All values were recomputed from the 40-seat varṇamālā table re-entered in the check script (the recomputation does not import Strand B's engine):

- **The table:** 40 seats, 40 distinct — the order as printed in PONTIFEX-WEIGHING.md §II.
- **USABHA (DERIVED position bank):** addends [5, 38, 1, 32, 1] = **77** — exact agreement with FIND 1 as seated, at its DERIVED tier. **PASS, digits printed.**
- **The fail-closed, verified mechanically:** ṚṢABHA tokenizes to nothing in the Prakrit order — **unseated letters ṛ (U+1E5B) and ṣ (U+1E63)**; PĀRŚVA likewise fails closed — **unseated letter ś (U+015B)**. The failure is §II's parting arriving inside the weighing, exactly as Strand B printed it; the Prakrit forms (USABHA, PĀSA = 70) stand beside the citation spellings, never merged.
- **SYĀDVĀDA (English ordinal):** letters S Y A D V A D A, addends [19, 25, 1, 4, 22, 1, 4, 1] = **77** — FIND 2 exact. **PĀRŚVA (English ordinal):** letters P A R S V A, addends [16, 1, 18, 19, 22, 1] = **77** — FIND 3 exact (the English bank folds the diacritics to its own letters, ś → S, in its own court).
- **Internal agreements:** JINA = 48 = ĀGAMA; ANEKĀNTAVĀDA = 166 = SYĀDVĀDA — both in the DERIVED bank, recomputed exact.

### C5 — The census arithmetic, printed as a check — PASS

**11 + 12 + 6 + 4 + 10 + 2 = 45** (J-01, VERIFIED under its counting law); **11 + 12 + 4 + 4 + 1 = 32** (J-03, VERIFIED). The **84** (J-02) stands **PARTED**: attested in the tradition's accounting, its enumeration NOT REACHED — the missing 39 are not manufactured, and no arithmetic for the 84 is seated or implied by this check. The TABVLA prints the 84 as a parted seat, never a list.

### C6 — The HYBRID accounting (31 + 70 = 101) — PASS

Survivor counts re-read from the two run JSONs and the appendix: **Latin-filter 31 + ARM 1 (ORDER) 70 = 101**; `survivor_appendix.md` prints 101 SURVIVOR lines — the seated accounting adds up at every coordinate (101 = 101). Both readings run read UNBUILT; ARM 2 was never run (C8). The accounting's verdict (all 101 HYBRID-decomposed · RESIDUE: none · NO CATCH) is Strand B's, carried, not re-judged.

### C7 — The date-face check — PASS (face of record printed)

Every Strand A/B document in this source carries the program's date face: **Dies Martis, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.)** — present in 5/5 documents checked (CLAIMS-FROZEN.md · MAGVS-AUDIT.md · CORPUS-SEAT.md · PONTIFEX-WEIGHING.md · ABC-ANALYSIS.md), and carried on this report and on the TABVLA. **This face is the program's face of record for 2026-12-08**, as seated in the Team V assignment; no new face is struck in this shell.

### C8 — The battery's table is the printed table; ARM 2's NOT-SEATED seat — PASS

The varṇamālā table inside `jain_abc_battery.py` (the table the streams were built from) and the table inside `pontifex_weighing.py` were both compared letter by letter against the table re-entered in the check script from PONTIFEX-WEIGHING.md §II: **both agree, 40/40 letters in order** — the streams were built from the printed table, verified, with no coordinate of divergence to print. (The battery writes its table with `\uXXXX` escapes; the comparison decodes them, letter against letter.) ARM 2's seat verifies in its JSON: `abc_results_arm2_value.json` carries status **NOT-SEATED** — the arm was never run and never forced, exactly as the Assignment (§V) seats it for Prakrit.

### C9 — Plate seated and hashed — PASS

`plates/PLATE-I-CENSUS-LOSS-ABC.png` — 1536×2048, 276,379 bytes, SHA-256 `b3e400c5040a82b92b39b82ece3dd6f3354458ccaa068716410f2fd8205bdf30`. The hash prints in TABVLA §VII.

## II. THE COUNT OF THE PROOF

**Checks run: 9 — PASS 9 · DISCREPANCY 0 in the strands' seated numbers · NOT REACHED 0.**

One discrepancy was found, at its coordinate, outside every seated number: the header comment of Strand B's `pontifex_weighing.py` (its Table (a) mechanism note) reads "ḷ occurs 0 times in **72,371** seated words" against the seated census of **72,366** words (CORPUS-SEAT.md §I; reproduced exact at C2). The comment is stale by 5 words; the ḷ = 0 finding itself verifies at C2, and no seated number, table, stream or verdict anywhere in the strands carries the 72,371 figure — it lives in that one code comment only. Printed here, marked, never vanished; the file is Strand B's and is not edited by this strand.

The seated partings and unreached seats of the strands themselves (J-31 FAILS beside J-32 VERIFIED; the 84's enumeration NOT REACHED; the Pūrvas DESCRIBED, never weighed as contents; the Jain eLibrary PDFs and the Digambara corpora NOT REACHED as machine text; the independent frequency table NOT REACHED) are findings of the audit, printed at their coordinates in the TABVLA — they are not discrepancies of this proof, and they stand marked, never vanished.

## III. WHAT WAS NOT CHECKED

Strand A's source-level scholarship (its courts' weighing of primary sources) is Strand A's office; the Vestigator checks arithmetic, internal consistency, hashes, streams and cross-references — it does not re-weigh A's courts. Strand B's full battery was not re-run entire in this strand; its seated streams and JSONs were re-derived against each other (C3/C6), its corpus was re-read and re-hashed entire and recounted (C2), its Pontifex seats were recomputed independently entire at the named seats (C4 — the three 77s, both fail-closed spellings, both internal agreements), its battery's table was verified as the printed table (C8), and the census arithmetic was printed as a check (C5). The full survivor appendix stands as Strand B generated it, censused at C6.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
