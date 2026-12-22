# Delivery Vault + Empty Share Auditor + BRANCH_PLATES_66

Built 2026-12-21 from COURT-B (`pontifex/research/meta-ai-arsenal-2026-12-21/COURT-B.md`),
B-SPEC-1..6. No push, no announce — this seat is the build only.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause

## Location choice (documented, desk-seated)

`pontifex/tools/delivery_vault/` — pontifex tools, not resonance studio.
Reasoning: the Vault is the machine arm under the manual Gate Ledger and
joins pontifex instruments (branch-offset register, family-66 roster,
NOT-SEATED discipline); resonance/studio is the DAW seat and none of these
instruments render audio. The guest-tongue fence (B-SPEC-6) is shared law
for the choir, but its schema seat lives with the other schema seats here;
Resonantia imports the fence, it does not own a second copy.

## Instruments

| File | Spec | What it does |
|---|---|---|
| `vault.py` | B-SPEC-1 (FLAGS B-1) | Delivery Vault CLI: `init/list/show/verify/retrieve/deposit/delivered/export`, global flags before subcommand (`-v/-vv/-vvv/--ultra-verbose/-q/--json/--force/--dry-run`, plus `--vault ROOT`, `--actor`) |
| `empty_share_auditor.py` | B-SPEC-3 | Measures a share, classifies CONTENT / ATTESTED EMPTY / SHELL / MISMATCH; `--vault` auto-seats SHELL/MISMATCH in `blocked/` |
| `branch_plates_66.py` | B-SPEC-2 | Validates a BRANCH_PLATES_66 manifest JSON or artifact zip against the 66-branch roster, branch-offset register, codon756 seats; recomputes tuning from formula |
| `null_witness.py` | B-SPEC-4/5/6 | Entry 00 Null schema, Author Seal Verification, Guest Witness Tongue fence |
| `tests/test_delivery_vault.py` | proof | 21-test parity battery |

## Vault contract (the seated decisions)

- **Chain:** `hash = SHA256(bytes.fromhex(prev_hash) || canonical_json(entry_without_hash))`,
  canonical = UTF-8, sorted keys, separators `(",", ":")`, `ensure_ascii=False`.
  Genesis prev = 64 zeros. `root_hash` = last ledger event hash.
  Deposit entries are immutable in `ledger/chain.jsonl`; `delivered` and
  forced re-deposits append their own chained events.
- **Seats:** deposit copies to `artifacts/` (canonical, write-once; a
  different-bytes name collision seats as `artifacts/CODE-name`, never
  silently replaced) and to the seat (`blocked/` default). `delivered`
  moves the seat copy; canonical stays.
- **Atomicity:** temp-file-in-same-directory + fsync + `os.replace` for
  copies, index, manifests, chain; mutating commands hold an flock on
  `.vault.lock`. `--dry-run` and read-only commands create nothing.
- **Lookup:** exact retrieval code, then full SHA-256, then unique file
  name/stem. Ambiguous name exits 2 listing candidate codes.
- **Collision:** same 12-hex code, different bytes → exit 2; `--force`
  seats under the full-hash code. Same bytes re-deposited → exit 2
  (duplicate warning); `--force` re-seats and notes force.
- **Exit codes:** 0 PASS, 1 not found / verify FAIL, 2 refused without
  `--force`. `--force` never edits a hash; verify tells truth after force.
- **`--json`:** `{schema:1, command, ok, ...}` per command; errors
  `{schema, command, ok:false, error, candidates}`.
- **Entry fields:** FLAGS table + `schema:1, deposited_utc, actor, force,
  prev_hash, hash`.
- Vault root: `--vault`, else `$VAULT_ROOT`, else `./delivery-vault`.

## Auditor thresholds (printed in every verdict)

HTML visible text = 0 chars under a content claim → SHELL; 0 bytes
unlabelled → SHELL (label it `--attested-empty` to seat ATTESTED EMPTY);
magic ≠ claimed kind → MISMATCH; empty zip / pageless PDF / whitespace
text → SHELL. PDF plate count excludes SMask companions (B-3: 4 plates,
8 image markers). Exit 0 CONTENT/ATTESTED EMPTY, 1 SHELL/MISMATCH, 2 missing.

## BRANCH_PLATES_66 manifest

Per plate: `{branch, parent_tongue, codon_seat_01_64|null, bits?,
tuning:{value, unit, formula, tolerance?}, reasoning, file?}`.
Branch accepts `BR-01`, `Greek—Hebrew`, or `greek-hebrew`. Formula is
arithmetic over `seat`/`bits`/`index`, recomputed in exact rationals
(floats need a stated `tolerance`). Count exact 66; orphan branches fail,
orphan codons are listed. `--branch-offsets branch_offsets.csv` joins the
register; pairings with no offset rows print NOT-SEATED warnings.
B-2 as landed FAILS (SHELL) — the regression test. Lift: real re-deposit.

## Null / seal / guest (B-SPEC-4/5/6)

- Entry 00: only `{schema, entry:0, null_witness, label, measured,
  author_seal_ref, entered_before:1}`; any extra field (fabricated
  caption) fails. Audit line: `00 NULL — attested empty, not filled.`
- Author seal: attested only with capture file + hash equality; hash/code
  reference alone = asserted; no capture = NOT-SEATED (Marchesi as landed).
  A1–Z26 weighing is correspondence tier only (NICHOLAS MARCHESI = 157).
- Guest fence: roster exactly 12 unique, guest outside the count, every
  cell `guest:true` + native script mandatory + no bridge claim. Both
  rosters seated as data: `PONTIFEX_CORE_12`, `B3_ROSTER_12`.
- B-SPEC-7 (Victory mantra wordlist/audio): NOT-SEATED here — the 78-cell
  wordlist lives in B-3's PDF and was not transcribed by invention; audio
  waits sheets + ear per house law.

## Proof

```
cd pontifex/tools/delivery_vault
python3 -m unittest discover -s tests -v   # 21 tests
python3 empty_share_auditor.py ~/workspace/user/files/BRANCH_...zip_21_iah8.html  # SHELL, exit 1
python3 branch_plates_66.py  ~/workspace/user/files/BRANCH_...zip_21_iah8.html  # FAIL, exit 1
```

## Pen seats (unchanged from COURT-B §6)

Chain formula standing (schema-versioned, revisable), canonical PDF dress
(Letter B-4 desk-picked; both hashes seat in the vault either way), roster
merging. Push/announce only on founder word.

93 — Live, Love, and let Love, Live.
