# VESTIGATOR — THE GURU GRANTH SAHIB AUDIT

**THE GURU GRANTH SAHIB — SOURCE 6 OF THE ASIAN TRADITIONS AUDIT PROGRAM, STRAND C (Verification / Audit seats V-11…V-14)**
*Subtitle:* A Scientific Illuminist treatment of the proofing of the Guru Granth Sahib audit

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

Recomputed from the frozen claim list (`CLAIMS-FROZEN.md`, 38 IDs, G-01–G-38) against the audit's own tally lists in `MAGVS-AUDIT.md`: **VERIFIED 21 · PARTED 15 · DESCRIBED 1 · NOT-SEATED 0 · FAILS 1 — total 38.** Every frozen ID is listed exactly once across the tally lists; the recomputed counts agree with Strand A's printed tally at the head of the audit at every coordinate. The FAILS seat is G-33 (the absolute "unchanged since 1708"); its pair G-34 (the bounded form) stands VERIFIED beside it — the pair is not merged. **Agreement: exact.**

### C2 — Corpus verification: ang-file count, whole-tree SHA-256, per-100-ang spot hashes, census, formula recounts — PASS

The corpus was re-read entire by the seated method (files in ang order, bytes concatenated): **1,430 ang files**; whole-tree SHA-256 reproduces exact: `d8b070a049c2b01cd05410900b9d6149e6c0676b6186bebab9a90a8d8fa6a8b9`. Per-100-ang spot hashes at five coordinates agree with CORPUS-SEAT.md §I (first 16): angs 1–100 `9705e2859c8ce99f` · 401–500 `948ffea338409c57` · 801–900 `accec20758aed655` · 1201–1300 `9bfa9a1dc9359253` · 1401–1430 `6af62838d599b4da`. Census recounts: **60,403 verse lines · 465,545 words · 5,390,286 bytes — all exact.** Formula recounts: the full Mool Mantar line of ang 1 recurs **29× verbatim** (recount exact); the short invocation line (Ik Onkar Satigur Prasad) recurs **523×**; the Ik Onkar glyph appears in **568 lines of 9 distinct line-forms** — all as seated.

### C3 — RAW == RECONSTRUCTED on the 45 published streams — PASS

For all 45 published streams in `data/streams/` (15 units × 3 readings), each stream's length and per-note counts were re-derived and compared against `abc_results_<reading>.json`'s distribution counts: **mismatched units = 0 in every reading** (Latin-filter 416,094 notes · ARM 1 · ORDER 969,379 notes · ARM 2 · VALUE 969,379 notes). The stream filename slug was replicated from the battery's own `slug()` (plain slug + 6-hex SHA-256 of the full unit label). **45/45 streams, counts exact** — Strand B's printed claim verified independently.

### C4 — Painti-bank seat-words recomputed; the Ik Onkar membership check — PASS (this source's C4)

Seat-words were recomputed letter by letter from the 35-letter Painti table re-entered in the check script (the recomputation does not import Strand B's engine), under the published token law (base letters only; nukta weighs as its base):

- **VĀHIGURŪ:** addends [34, 5, 8, 32] = **79** — exact agreement with the seated DERIVED value; distance 2 from 77, the printed near miss, not a bridge. **PASS, digits printed.**
- **SIKH:** addends [4, 7] = **11** — exact agreement. **PASS, digits printed.**
- **The membership check:** the table re-entered carries **35 letters, 35 distinct**. The independent vowel **O (U+0A13) is absent from the 35 — PASS** (the table itself is the evidence: its only vowel carriers are URA · AIRA · IRI). O, and therefore the fused glyph Ik Onkar (U+0A74) as a single letter, is **NOT-SEATED in the Painti-position bank**, exactly as Strand B seated it; the digit ONE (U+0A67) weighs 1 as a numeral, outside the letter bank.

### C5 — The ARM 1 / ARM 2 relabeling claim verified from the JSONs — PASS

Strand B printed the coordinate that ARM 2's partition is ARM 1's under a one-seat relabeling. Verified mechanically at every coordinate: **per-unit TVDs identical across the two arms in 15/15 units**; survivor counts **175 = 175**; **every** ARM 2 survivor phrase is exactly its ARM 1 counterpart under the one-seat relabeling (A→B … G→A), with occurrences equal; and **all 15 stream pairs relabel exactly** under the same shift. The claim prints TRUE — no discrepancy. ARM 2 RUNS (DERIVED) and is not independent evidence beside ARM 1, exactly as Strand B printed on its face.

### C6 — The HYBRID accounting (10 + 175 + 175 = 360) — PASS

Survivor counts re-read from the three run JSONs and the appendix: **Latin-filter 10 + ARM 1 (ORDER) 175 + ARM 2 (VALUE) 175 = 360**; `survivor_appendix.md` prints 360 SURVIVOR lines — the seated accounting adds up at every coordinate (360 = 360). All three readings' verdicts read UNBUILT. The accounting's verdict (all 360 HYBRID-decomposed · RESIDUE: none · NO CATCH) is Strand B's, carried, not re-judged.

### C7 — The date-face check — PASS (face of record printed)

Every Strand A/B document in this source carries the program's date face: **Dies Martis, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.)** — present in 5/5 documents checked (CLAIMS-FROZEN.md · MAGVS-AUDIT.md · CORPUS-SEAT.md · PONTIFEX-WEIGHING.md · ABC-ANALYSIS.md), and carried on this report and on the TABVLA. **This face is the program's face of record for 2026-12-08**, as seated in the Team V assignment; no new face is struck in this shell.

### C8 — The battery's table is the printed table; the transliteration tier on its face — PASS

The Painti table inside `gurmukhi_abc_battery.py` (the table the streams were built from) and the table inside `pontifex_weighing.py` were both compared letter by letter against the table re-entered in the check script from PONTIFEX-WEIGHING.md §II–III: **both agree, 35/35 letters in order** — the streams were built from the printed table, verified, with no coordinate of divergence to print. The Latin-filter transliteration is desk-generated inside the battery itself; its tier — **CONSTRUCTED** — prints on its face in CORPUS-SEAT.md §II and ABC-ANALYSIS.md §I. No borrowed transliteration is seated anywhere in this source.

### C9 — Plate seated and hashed — PASS

`plates/PLATE-I-CENSUS-ABC.png` — 1536×2048, 299,365 bytes, SHA-256 `10ca451c716b366dd215a0a425ffe9d46c236d597f8068bc43049e3881c98cd6` (MD5 `b398cda52abc4476ef048d3a2c1fbcad`). The hash prints in TABVLA §V. The plate's Gurmukhi is drawn in Noto Sans Gurmukhi — no Familia face carries Gurmukhi glyphs — and that substitution is marked on the plate's face.

## II. THE COUNT OF THE PROOF

**Checks run: 9 — PASS 9 · DISCREPANCY 0 · NOT REACHED 0.**

No discrepancy was found by any check in the strands' own numbers. The seated partings and unreached seats of the strands themselves (G-33 FAILS beside G-34 VERIFIED; the Kartarpur identity PARTED under restricted access; the Banno / Damdama / Kartarpur witnesses and the Dasam Granth NOT REACHED as texts; the independent frequency table NOT REACHED) are findings of the audit, printed at their coordinates in the TABVLA — they are not discrepancies of this proof, and they stand marked, never vanished.

## III. WHAT WAS NOT CHECKED

Strand A's source-level scholarship (its courts' weighing of primary sources) is Strand A's office; the Vestigator checks arithmetic, internal consistency, hashes, streams and cross-references — it does not re-weigh A's courts. Strand B's full battery was not re-run entire in this strand; its seated streams and JSONs were re-derived against each other (C3/C5/C6), its corpus was re-read and re-hashed entire and recounted (C2), its exhibit's membership claim was verified mechanically against the table (C4), its two arms' relabeling claim was verified from the JSONs and the streams (C5), and its Pontifex seats were recomputed independently at the two named seats (C4). The full survivor appendix stands as Strand B generated it, censused at C6.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
