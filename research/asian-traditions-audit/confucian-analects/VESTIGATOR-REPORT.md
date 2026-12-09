# VESTIGATOR — THE CONFUCIAN ANALECTS AUDIT

**THE CONFUCIAN ANALECTS — SOURCE 4 OF THE ASIAN TRADITIONS AUDIT PROGRAM, STRAND C (Verification / Audit seats V-11…V-14)**
*Subtitle:* A Scientific Illuminist treatment of the proofing of the Confucian Analects audit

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

Recomputed from the frozen claim list (`CLAIMS-FROZEN.md`, 37 IDs, C-01–C-37) against the audit's own tally lists in `MAGVS-AUDIT.md`: **VERIFIED 27 · PARTED 8 · DESCRIBED 0 · NOT-SEATED 0 · FAILS 2 — total 37.** Every frozen ID is listed exactly once across the tally lists; the recomputed counts agree with Strand A's printed tally at the head of the audit at every coordinate. The FAILS seats are C-22 (the Shijing deletion) and C-23 (the Five-Classics editorship), as seated. The Five Classics seat (MAGVS-AUDIT.md §VII) carries no frozen claims and enters no tally — confirmed: no claim ID in the frozen list belongs to it. **Agreement: exact.**

### C2 — Corpus verification: the 15,948 / 501 recount, per-pian checks, manifest/index hashes — PASS

The Analects was **recounted from the seated extraction JSON itself** (`data/corpus/analects_pian.json`, SHA-256 `a3753030…`, matching the seated value digit for digit): every section's Han count re-derived from its text under the published counting law (Han characters only — CJK Unified Ideographs + Extension A + compatibility ideographs), and every pian's totals spot-checked entire. The recount reproduces the seat exact: **20 pian, all present in the index's order · 501 sections · 15,948 Han characters**, per-pian mismatches **none (20/20 exact)**, and every section's printed `han` field re-derived exact. The manifest agrees (`manifest.json`: han_total 15,948, sections_total 501, per-pian tables exact). The census coordinates reproduce with it: tradition's 492 vs corpus 501 = **9 over**; the seated index page's round claim 12,000 vs counted 15,948 = **3,948 over**. The index wikitext hash verifies: SHA-256 `860af499…`, matching. The instrument copy verifies: `Unihan_IRGSources.txt` SHA-256 `e2c484cd…` **at both seats — this folder and Source 3's — byte-identical**, matching CORPUS-SEAT.md §II's printed copy.

### C3 — RAW == RECONSTRUCTED on the 40 seated streams — PASS

For all 40 published streams in `data/streams/` (20 units × 2 readings run), each stream's length and per-note counts were re-derived and compared against `abc_results_<reading>.json`'s distribution counts: **mismatched units = 0 in every reading** (Latin-filter 10,918 notes · ARM 1 · ORDER 15,948 notes — the latter exactly the corpus's 15,948 Han characters, 0 dropped). The stream filename slug was replicated from the battery's own `slug()` (plain slug + 6-hex SHA-256 of the full unit label). The third reading's seat prints beside the two: `abc_results_arm2_value.json` carries **status NOT-SEATED**, as seated — never run, no stream, no verdict implied.

### C4 — LUNYU and REN stroke-bank seats recomputed independently — PASS

Both seats were recomputed character by character from the seated Unihan copy (`Unihan_IRGSources.txt`, kTotalStrokes parsed afresh in the check script — the recomputation does not import Strand B's engine, so an engine error cannot certify itself):

- **論語 LUNYU:** addends [15, 14] = **29** — exact agreement with the seated DERIVED value. **PASS, digits printed.**
- **仁 REN:** addends [4] = **4** — exact agreement with the seated DERIVED value. **PASS, digits printed.**
- **Cross-checks:** 義 YI recomputed [13] = **13** and 道 DAO recomputed [13] = **13** — the internal agreement 義 = 道 = 13 reproduces. The no-bridge print also reproduces: no recomputed seat agrees with a named seat (77 / 93 / 441 / 666 / 777), and none stands within distance 2 of one.

### C5 — The no-survivor HYBRID accounting — PASS

Survivor counts re-read from the two run JSONs: **Latin-filter 0 + ARM 1 (ORDER) 0 = 0** — the seated accounting adds up at every coordinate. The repeat-field decomposition totals reproduce from the run JSONs' per-unit phrase records: Latin-filter **102** distinct maximal repeats — sieve (i) identical-core **10**, sieve (ii) formula-coverage **11**, testable after (i)–(ii) **11**, survivors **0**; ARM 1 **53** repeats — sieve (i) **25**, sieve (ii) **13**, testable **1**, survivors **0**. The appendix census agrees: `survivor_appendix.md` prints "No survivors in this reading." for both readings run. The formula family was recounted at the seat: sections containing 子曰 number **385 of 501** — Strand B's prose-family count reproduces exact. ARM 2 survivors: none — the arm is NOT-SEATED and was never run; nothing is printed in its name. The accounting's verdict (RESIDUE: none · NO CATCH) is Strand B's, carried, not re-judged.

### C6 — The date-face check — PASS (face of record printed)

Every Strand A/B document in this source carries the program's date face: **Dies Martis, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.)** — present in 5/5 documents checked (CLAIMS-FROZEN.md · MAGVS-AUDIT.md · CORPUS-SEAT.md · PONTIFEX-WEIGHING.md · ABC-ANALYSIS.md), and carried on this report and on the TABVLA. **This face is the program's face of record for 2026-12-08**, as seated in the Team V assignment; no new face is struck in this shell.

### C7 — Plate seated and hashed — PASS

`plates/PLATE-I-CORPVS-ABC.png` — 1536×2048, 302,649 bytes, SHA-256 `afa7e1c898fc151426b14264954ede48eb184b198e3423fb215f6659777cf82e` (MD5 `7637a181f1ed482b7478585d6d4bfd4f`). The hash prints in TABVLA §VI.

## II. THE COUNT OF THE PROOF

**Checks run: 7 — PASS 7 · DISCREPANCY 0 · NOT REACHED 0.**

No discrepancy was found by any check in the strands' own numbers. The one false number of the program's record at this source — the extraction's first-draft 18,005 (the div-label leak) — was Strand B's own, caught and corrected by Strand B before any battery ran, and stands marked at its coordinate in CORPUS-SEAT.md §II and at C2 above; this office's recount confirms the corrected 15,948, it does not discover it. The seated partings of the strands themselves (the C-08/C-09 census spreads inside Strand A's verdicts; the ctext, Dingzhou and frequency-table seats NOT REACHED in Strand B) are findings of the audit, printed at their coordinates in the TABVLA — they are not discrepancies of this proof, and they stand marked, never vanished.

## III. WHAT WAS NOT CHECKED

Strand A's source-level scholarship (its courts' weighing of primary sources) is Strand A's office; the Vestigator checks arithmetic, internal consistency, hashes, streams and cross-references — it does not re-weigh A's courts. Strand B's full battery was not re-run entire in this strand; its seated streams and JSONs were re-derived against each other (C3/C5), its corpus was recounted from the seated extraction (C2), and its Pontifex seats were recomputed independently at the two named seats plus the internal-agreement cross-checks (C4). The full survivor appendix stands as Strand B generated it, censused at C5.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
