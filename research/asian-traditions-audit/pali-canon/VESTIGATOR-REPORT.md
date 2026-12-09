# VESTIGATOR — THE PALI CANON / TIPIṬAKA AUDIT

**THE PALI CANON / TIPIṬAKA — SOURCE 2 OF THE ASIAN TRADITIONS AUDIT PROGRAM, STRAND C (Verification / Audit seats V-11…V-14)**
*Subtitle:* A Scientific Illuminist treatment of the proofing of the Pali Canon audit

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

Recomputed from the frozen claim list (`CLAIMS-FROZEN.md`, 36 IDs, P-01–P-36) against the audit's own tally lists in `MAGVS-AUDIT.md`: **VERIFIED 20 · PARTED 10 · DESCRIBED 5 · NOT-SEATED 0 · FAILS 1 — total 36.** Every frozen ID is listed exactly once across the tally lists; the recomputed counts agree with Strand A's printed tally at the head of the audit at every coordinate. The FAILS seat is P-31, the absolute closure claim, as seated. **Agreement: exact.**

### C2 — Corpus tree against CORPUS-SEAT.md — PASS

The seated tree at `data/corpus/sutta/` was re-walked entire: **5,764 files · 22,786,236 bytes** — both exact against the seat. The whole-tree SHA-256, recomputed by the seated method (SHA-256 over the concatenated bytes of every file, files in path order), is **`2b1f1791504bd7b38d7b73ac4a8145eb5617b4ade4c10e806d40be2582ea0928`** — identical with the seated value, digit for digit. All **24 per-book concatenated hashes** (first 16 hex) were recomputed over each book's directory and agree with CORPUS-SEAT.md's table at every seat — DN `331aa59aadb74abc` · MN `7a24953b5d799b54` · SN `9b18a79baac60f6b` · AN `553f01730cd202b3`, and the twenty Khuddaka books likewise, 24/24 OK. *One coordinate of this check's own history prints, per the house rule that its instruments' corrections stand in the open:* the check's first run returned FAIL at this seat because its table parser read the Saṁyutta and Aṅguttara file-count cells (`1,819` / `1,408`) with a digits-only pattern and dropped those two rows (22/24 verified, all other quantities exact). The parser was corrected to the table's own comma form and the check re-run entire: **24/24, PASS**. The corpus was never touched; the discrepancy was the check's, and it stands marked here, not vanished.

### C3 — RAW == RECONSTRUCTED on the seated streams — PASS

For all 48 published streams in `data/streams/` (24 units × 2 readings run), the stream's length and per-note counts were re-derived and compared against `abc_results_<reading>.json`'s distribution counts: **mismatched units = 0 in every reading** (Latin-filter 4,623,148 notes · ARM 1 · ORDER 11,621,193 notes). The stream filename slug was replicated from the battery's own `slug()` (plain slug + 6-hex SHA-256 of the full unit label — the desk correction that keeps Therāpadāna and Therīpadāna in separate files). Zero-count seats print in the JSON counts but write no characters to a stream (the Latin-filter's seat F = 0 in nearly every unit — roman Pali carries no letter *f*; ABC-ANALYSIS.md §I) — the comparison is zero-filled at that coordinate and holds entire. The third reading's seat prints beside the two: `abc_results_arm2_value.json` carries **status NOT-SEATED**, as seated — never run, no stream, no verdict implied.

### C4 — KAMMA and BUDDHA recomputed independently — PASS

Both finds were recomputed letter by letter through the seated banks, re-entered in `vestigator_checks.py` from PONTIFEX-WEIGHING.md §§II–III and the Katapayadi table — the recomputation does not import Strand B's engine, so an engine error cannot certify itself:

- **KAMMA (FIND 1):** tokens [k, a, m, m, a] → DERIVED position bank [9, 1, 33, 33, 1] = **77** — exact agreement with AXONEME = 77 English ordinal = עז = 77 Hebrew mispar hechrechi. **PASS, digits printed.**
- **BUDDHA (FIND 2):** DERIVED position bank [31, 5, 26, 27, 1] = **90** (the seated value; no bridge claimed at that seat); Katapayadi Sanskrit-bank comparison, digits units-first [3, 9] → **93** — exact agreement with θέλημα = 93 Greek isopsephy. **PASS, digits printed.**
- **Near misses recomputed at their distances:** SUTTA [38, 5, 24, 24, 1] = **92** (distance 1 from 93); DHAMMA [27, 1, 33, 33, 1] = **95** (distance 2 from 93) — both agree with the seated values, printed as near misses, never smoothed.

### C5 — The 1,181-survivor HYBRID accounting — PASS

Survivor counts re-read from the two run JSONs: **Latin-filter 618 + ARM 1 (ORDER) 563 = 1,181** — the seated accounting adds up at every coordinate. The appendix census agrees: `survivor_appendix.md` carries **1,181 SURVIVOR lines and 1,181 HYBRID decomposition lines** — every survivor decomposed, none omitted. ARM 2 survivors: none — the arm is NOT-SEATED and was never run; nothing is printed in its name. The accounting's verdict (RESIDUE: none surviving · NO CATCH) is Strand B's, carried, not re-judged.

### C6 — The date-face check — PASS (face of record printed)

Every Strand A/B document in this source carries the program's date face: **Dies Martis, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.)** — present in 5/5 documents checked (CLAIMS-FROZEN.md · MAGVS-AUDIT.md · CORPUS-SEAT.md · PONTIFEX-WEIGHING.md · ABC-ANALYSIS.md), and carried on this report and on the TABVLA. **This face is the program's face of record for 2026-12-08**, as seated in the Team V assignment; no new face is struck in this shell.

### C7 — Plate seated and hashed — PASS

`plates/PLATE-I-CORPVS-ABC.png` — 1536×2048, 296,908 bytes, SHA-256 `d0e81b74be42e5eeccc3d96d9ef8fab484ec258b861c367a3100c56f3cab4a74` (MD5 `edcaf700e439cc1ea36e745634a5cfd8`). The hash prints in TABVLA §V.

## II. THE COUNT OF THE PROOF

**Checks run: 7 — PASS 7 · DISCREPANCY 0 · NOT REACHED 0.**

No discrepancy was found by any check in the strands' own numbers. The one discrepancy of the run was this office's own (C2's first-run parser, corrected and re-run entire, printed at C2's coordinate). The seated partings of the strands themselves (the national-edition partings inside Strand A's verdicts; the CSCD witness, the script streams, and the independent frequency table NOT REACHED in Strand B) are findings of the audit, printed at their coordinates in the TABVLA — they are not discrepancies of this proof, and they stand marked, never vanished.

## III. WHAT WAS NOT CHECKED

Strand A's source-level scholarship (its courts' weighing of primary sources) is Strand A's office; the Vestigator checks arithmetic, internal consistency, hashes, streams and cross-references — it does not re-weigh A's courts. Strand B's full battery was not re-run entire in this strand; its seated streams and JSONs were re-derived against each other (C3/C5), and its Pontifex finds were recomputed independently at both FIND seats and both near-miss seats (C4). The full survivor appendix stands as Strand B generated it, censused at C5.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
