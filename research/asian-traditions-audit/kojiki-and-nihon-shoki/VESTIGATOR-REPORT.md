# VESTIGATOR — THE KOJIKI & NIHON SHOKI AUDIT

**THE KOJIKI & NIHON SHOKI — SOURCE 5 OF THE ASIAN TRADITIONS AUDIT PROGRAM, STRAND C (Verification / Audit seats V-11…V-14)**
*Subtitle:* A Scientific Illuminist treatment of the proofing of the Kojiki & Nihon Shoki audit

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

Recomputed from the frozen claim list (`CLAIMS-FROZEN.md`, 38 IDs, K-01–K-38) against the audit's own tally lists in `MAGVS-AUDIT.md`: **VERIFIED 25 · PARTED 7 · DESCRIBED 5 · NOT-SEATED 0 · FAILS 1 — total 38.** Every frozen ID is listed exactly once across the tally lists; the recomputed counts agree with Strand A's printed tally at the head of the audit at every coordinate. The FAILS seat is K-22 (660 BCE as history); its pair K-21 (the texts' own Jinmu arithmetic) stands DESCRIBED beside it — the pair is not merged. **Agreement: exact.**

### C2 — Corpus verification: manifest hashes per work, whole-tree SHA-256, cleaned-char recounts — PASS

Every file in `data/manifest.json` was re-hashed and re-measured: **36 files, hash/byte mismatches none** — Kojiki 3 volumes + 2 preface pages, Nihon Shoki all 30 volumes (the task ordered spot checks across the 30; the check verifies all 30, the stronger form), and the Aozora seat. The whole zh-corpus tree (35 files) SHA-256 of concatenated files in path order reproduces exact: `65b7c90c…` (full value in TABVLA §II). The cleaned-char recounts were reproduced under the published extraction law, re-entered in the check script (the recomputation does not import Strand B's engine): **Kojiki per volume 16,899 / 18,399 / 11,389, total 46,687 — exact; Nihon Shoki total 183,624 in 32,128 word-runs — exact.** The Aozora seat verifies: 524,105 bytes, SHA-256 first 16 `7f9f7a7d68789d34`.

### C3 — RAW == RECONSTRUCTED on the 12 seated streams — PASS

For all 12 published streams in `data/streams/` (9 Latin-filter units + 3 ARM 1 units), each stream's length and per-note counts were re-derived and compared against `abc_results_<reading>.json`'s distribution counts: **mismatched units = 0 in every reading** (Latin-filter 146,311 notes · ARM 1 · ORDER 71,156 notes). The stream filename slug was replicated from the battery's own `slug()` (plain slug + 6-hex SHA-256 of the full unit label). The third reading's seat prints beside the two: `abc_results_arm2_value.json` carries **status NOT-SEATED**, as seated — never run, no stream, no verdict implied.

### C4 — THE IROHA PANGRAM re-verified mechanically — PASS (this source's C4)

The seated iroha string was re-entered in the check script from PONTIFEX-WEIGHING.md §II and counted afresh: **poem length 47 kana · distinct kana 47 · every kana used exactly once: TRUE · counts other than 1: none. PASS, with the count printed: 47/47/exactly-once.** The tradition's order is a true pangram at this desk's count — verified by two independent scripts, not asserted.

### C5 — Iroha-position seat-words recomputed; the NIHONSHOKI partial accounting verified — PASS

Seat-words were recomputed kana by kana from the iroha table re-entered in the check script (katakana folded to hiragana, dakuten stripped — the published weighing law; the recomputation does not import Strand B's engine):

- **KAMI:** addends [14, 41] = **55** — exact agreement with the seated DERIVED value. **PASS, digits printed.**
- **TAMA:** addends [16, 30] = **46** — exact agreement. **PASS, digits printed.**
- **NIHONSHOKI partial accounting:** addends [4, 5, —, 42, —, 38] = **89 PARTIAL** — exact agreement with the seated PARTIAL print. The unseated kana are counted: **2 of the word's 7 kana carry no iroha seat — the syllabic nasal ん and the small ょ** — named, counted, and left unseated; no silent zero, no forced seat.

### C6 — The HYBRID accounting (9 = 9) — PASS

Survivor counts re-read from the two run JSONs and the appendix: **Latin-filter 9 + ARM 1 (ORDER) 0 = 9**; `survivor_appendix.md` prints 9 SURVIVOR lines and the total line "Total survivors across readings run: 9" — the seated accounting adds up at every coordinate (9 = 9). Both readings' verdicts read UNBUILT. ARM 2 survivors: none — the arm is NOT-SEATED and was never run; nothing is printed in its name. The accounting's verdict (all 9 HYBRID-decomposed · RESIDUE: none · NO CATCH) is Strand B's, carried, not re-judged.

### C7 — The date-face check — PASS (face of record printed)

Every Strand A/B document in this source carries the program's date face: **Dies Martis, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.)** — present in 5/5 documents checked (CLAIMS-FROZEN.md · MAGVS-AUDIT.md · CORPUS-SEAT.md · PONTIFEX-WEIGHING.md · ABC-ANALYSIS.md), and carried on this report and on the TABVLA. **This face is the program's face of record for 2026-12-08**, as seated in the Team V assignment; no new face is struck in this shell.

### C8 — Plate seated and hashed — PASS

`plates/PLATE-I-CORPVS-ABC.png` — 1536×2048, 291,030 bytes, SHA-256 `58d044454024ec2571aafc1f0f0d8cffc42141b7f51d255da46c1d90c6cf1afb` (MD5 `194a79add316839e8fc3905a7d51512a`). The hash prints in TABVLA §V.

## II. THE COUNT OF THE PROOF

**Checks run: 8 — PASS 8 · DISCREPANCY 0 · NOT REACHED 0.**

No discrepancy was found by any check in the strands' own numbers. The seated partings and unreached seats of the strands themselves (K-21 DESCRIBED beside K-22 FAILS; K-18's *issho* total census NOT REACHED; the Kokushi Taikei stubs, the JTI seat, and ARM 1's Nihon Shoki kana seat NOT REACHED; ARM 2 NOT-SEATED for Japanese) are findings of the audit, printed at their coordinates in the TABVLA — they are not discrepancies of this proof, and they stand marked, never vanished.

## III. WHAT WAS NOT CHECKED

Strand A's source-level scholarship (its courts' weighing of primary sources) is Strand A's office; the Vestigator checks arithmetic, internal consistency, hashes, streams and cross-references — it does not re-weigh A's courts. Strand B's full battery was not re-run entire in this strand; its seated streams and JSONs were re-derived against each other (C3/C6), its corpus was re-hashed entire and recounted under the published law (C2), its pangram exhibit was re-verified mechanically (C4), and its Pontifex seats were recomputed independently at the two named seats plus the partial accounting (C5). The full survivor appendix stands as Strand B generated it, censused at C6.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
