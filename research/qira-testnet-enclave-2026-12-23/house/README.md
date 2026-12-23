# QIRA Testnet Enclave — house core (Slice A)

Founder Johnathan 'Qasparr' Monroe, 2026-12-23: "$QIRA isnt exactly a thing
yet but still want the enclave to run it, testnet style until we can get
whats needed to make it real."

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source) — see
`LICENSE-EE-ARR-FR-1.2.txt`. Invocation per SP-ARR-001 v1.2.

## What this is

A double-entry **tQIRA testnet** ledger core for the enclave
(`qira_testnet/`): accounts, mint / burn / transfer of testnet units only,
a rate-limited faucet, descriptive retirement/estate earmark seats,
plan/apply with a Crown Stop S-990 seal on every plan and transaction,
a hash-chained journal (TABVLA), JSON persistence roundtrip with full
replay verification, and a dry-run CLI that writes nothing.

QIRA stands in house law as the first nonprofit token for
retirement/estate planning, testnet-first, licensed professionals before
real value, under the $0 token-revenue doctrine. The 49M figure is a
**testnet cap parameter** (rehearsal ceiling), not a supply promise.
Slice B court seat 12 (`tritonal-enclave-verification-2026-12-23`)
found the sealed bundle's real-value fee/settlement accounting in
conflict with that law; this package is the testnet re-seating.

## Hard refusals (reasoning + proof + lift, inline at every door)

| Road | Gate | Lift |
|---|---|---|
| Real-value redemption | `redeem_real_value()`, `redeem=True` flag, CLI `--redeem` | Licensed professionals seated by name + founder's pen re-seating QIRA beyond testnet |
| External transfer | `external_transfer()`, `external=True`, CLI `--external` | Same licensed gate + founder ruling |
| Fees-as-revenue | `charge_fee()`, any `fee != 0`, CLI `--fee` | Fee exactly 0; amending $0 doctrine is the founder's pen alone |
| Mainnet flag | constructor `mainnet=`/`network=`, `enable_mainnet()`, `set_network()`, per-motion `network=`, CLI `--mainnet`, persisted state claiming mainnet/non-tQIRA | Licensed professionals, measured real infrastructure, founder's pen |

Earmark seats are descriptive labels only — not retirement accounts, not
estate instruments, not advice (`advise()` refuses with its lift); the
disclaimer is sealed into every earmark journal entry and rides in
`earmark_seats()` output.

## Mechanism notes

- Postings are signed ints summing to exactly zero; supply =
  −(sys:issuance balance); trial balance is always 0; no user/earmark
  seat may go negative; amounts are plain positive ints (bool/float/str
  refused fail-closed).
- Plan/apply: planning validates + Crown-Stop-seals without writing;
  applying revalidates seal, staleness (seq/tick), balance, funds, cap,
  faucet law. The seal is integrity, **not** authentication — printed
  plainly in `core.py`.
- Journal entries hash-chain over their predecessor; `verify()` and
  persistence load replay the whole TABVLA (chain, seals, accounts,
  balances, faucet state) and refuse any disagreement, named by seat.
- Logical clock (ticks, never wall time): seals/chains reproduce
  byte-for-byte; faucet cooldown reads ticks.
- CLI: `python -m qira_testnet dry-run` (ephemeral rehearsal, JSON
  report, `persisted: false`, zero file writes) and
  `python -m qira_testnet plan` (one sealed plan, nothing applied).
  Refusals print JSON with reasoning/proof/lift, exit 2.

## Four-element content test

- **Inputs:** account ids, positive int tQIRA amounts, memos/labels,
  logical ticks, JSON state, CLI flags.
- **Processes:** plan (validate + seal) → apply (revalidate + append
  hash-chained entry); faucet rate limiting; cap enforcement; replay
  verification; JSON roundtrip; ephemeral dry-run.
- **Outputs:** sealed plans/entries, balances, supply, trial balance,
  earmark report with disclaimer, gate refusals.
- **Tolerances:** zero — postings sum to exactly 0, supply never crosses
  the cap by one unit, chain/seal verification exact (SHA-256).

## Tests

`python3 -m unittest discover -s tests -v` from this `house/` directory.

Not pushed, not announced — coordinator integrates.

93 — Live, Love, and let Love, Live.
