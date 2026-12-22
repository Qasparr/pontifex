# Slice D — Cross-Platform Drivers for 963×990: Court Inventory

93 — *Method of Science, Aim of Religion.*
XXII day of December, Dies Martis, Anno V:xii e.n. (2026 e.v.)

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice).
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).
Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

Founder orders 2026-12-22: implement from what we had already if possible; where existing house drivers don't fit the 963×990 structure, rewrite firmware-fashion (seated registers, fail-closed, hash-chained policy like A16 shim, allowlist) rather than wrapping legacy shape; mark rewritten vs reused honestly. This table is that marking, generated from `drivers.COURT` so it cannot drift from code.

Policy census: {'ops': 12, 'allowed': 8, 'refused': 4, 'tiers': {'NEW': 4, 'REUSED': 3, 'REWRITTEN': 1, 'BOUNDARY': 4}}

| Seat | Verdict | Module | Reasoning | Proof | Lift |
|---|---|---|---|---|---|
| policy core (allowlist, register file, hash chain) | BUILT-REWRITTEN | drivers/policy.py | A16 shim mechanism fits; its A16/Knox seats (49 slots, countersign, phone ops) do not fit 963x990, so mechanism rewritten to 15 seated registers, reserve 1111 refused, Glagolitic pairing refused while core seats it NOT-SEATED | pontifex/research/a16-shim-2026-12-22/core/shim_core.py pattern; tests: policy/chain/registry | n/a — built |
| platform driver registry / capability seats | BUILT-NEW | drivers/platform_driver.py | no house platform registry exists to reuse or rewrite; capability must be measured per machine (Linux/macOS/Windows/Termux/ARM) | audit grep platform/sys.platform across resonance+pontifex: no registry found | n/a — built |
| seat-ledger JSON export | BUILT-NEW | drivers/export_drivers.py | ledger data REUSED from core/seats990.json; deterministic serialisation + validation vs register file is new driver law | 990/963/27 counts validated exact in tests | n/a — built |
| seat-ledger CSV export | BUILT-NEW | drivers/export_drivers.py | flat ledger for plate/spreadsheet tooling; columns in ledger order of record, LF endings so digests agree cross-platform | 991 lines (header+990) asserted in tests | n/a — built |
| ABC export | BUILT-REUSED | drivers/export_drivers.py | house write_abc spelling/round-trip fits and is reused; seat->event structure (bar per register, gates as rests) rewritten to frame; absent house writer refuses, never forks | resonance/abc/writer.py + parser round-trip asserted in tests (990 events, pitches equal) | seat house workspace where absent |
| MIDI file export | BUILT-REWRITTEN | drivers/export_drivers.py | crystal_import.to_midi is pattern/SEATS-bound and cannot carry 15 registers; rewritten firmware-fashion: format 1, track+channel per seated register, drum channel 9 skipped, gates rest with duration kept | MThd format 1 / 16 tracks / 963 note-ons asserted in tests | n/a — built |
| pitch derivation for export | BUILT-REWRITTEN | drivers/export_drivers.py | core seats no pitch, tuning unseated at build; desk convention 36+codon-value (codon756 Bank identity) for interchange only, pitch_map override seated for tuning law | policy invent_pitch_doctrine guards doctrine claim; convention printed in module header | tuning slice seats a pitch law; drivers obey it |
| glyph driver (prime/crown dress) | BUILT-REUSED | drivers/glyph_driver.py | core PRIME U+2032 / CROWN U+00B0 seats reused; dress/undress/validate against 4-bit pattern; ASCII apostrophe refuses (dress death in transit) | all 990 ledger seats validate; final seat U-prime G-prime A-crown = 1110 asserted | n/a — built |
| Glagolitic glyph/value mapping | BUILT-REUSED | drivers/glyph_driver.py | pontifex GLAGOLITIC table (34 letters, order-pricing) reused by import; values never restated from memory; block U+2C00..U+2C5F identity from unicodedata | table import + value seats asserted in tests | seat house workspace where absent |
| Lex font coverage / fallback chain | BUILT-NEW | drivers/glyph_driver.py | coverage must be measured from cmap, not claimed; stdlib TTF parser (4/6/12) so Termux/ARM seats need no fontTools. Finding: Glagolitic face 94/96 block (caudate chrivi U+2C2F/U+2C5F missing, lift named), neither fallback chain required | cmap counts asserted in tests against measured faces | seat Lex faces where absent |
| audio render driver (beds) | BUILT-REUSED | drivers/audio_driver.py | solfeggio/tritonal bed shape unchanged by codon frame; wrapping fits, rewriting would duplicate verified house instruments; policy + capability gated, WAV digest chained | resonance/studio/solfeggio_bed.py, tritonal_enclave.py render+verify seats | numpy + house tree where absent |
| Glagolitic pair assignment | NOT-SEATED | drivers/glyph_driver.py (refusal seat) | core seats all 990 pair flags NOT-SEATED; driver invention would forge doctrine | core/seats990.json not_seated.glagolitic_pairs | founder/Slice definition naming the pairing |
| reserve register R16 (1111) | NOT-SEATED | drivers/policy.py (refusal seat) | seating 1111 changes 963/990 to 1027/1056; founder/core act, never driver side-effect | core RESERVE_PATTERN; counts of record | founder order seating R16 in core |
| hardware / device drivers | NOT-SEATED | — | no hardware seated for this instrument; invented device drivers are fiction. A16 shim EFI, Roadrunner, native arms are separate seats, not this instrument's drivers | task boundary: do not invent hardware drivers with no hardware | seated hardware + register map, then policy row |
| JS / C platform abstraction | NOT-SEATED | — | no JS/C consumer seated for 963x990 yet; Python stdlib drivers are the cross-platform seat (incl. Termux). A C port belongs to the ARM firmware step, inheriting register file + allowlist + chain from policy.py | roadmap: drivers first, then ARM silicon house firmware | a seated JS/C consumer or the firmware step |

## Files

- `policy.py` — firmware core: allowlist policy table (12 ops: 8 allowed, 4 boundary-refused), seated register file R1..R15, driver registry, hash-chained measurement log.
- `platform_driver.py` — OS/arch detection + capability seats, fail-closed `require()`.
- `export_drivers.py` — ledger validate vs register file; JSON/CSV (new), ABC (house writer reused, structure rewritten), MIDI (rewritten: track+channel per register).
- `glyph_driver.py` — prime/crown dress, Glagolitic values via house table, stdlib TTF cmap coverage + Lex fallback chain.
- `audio_driver.py` — solfeggio/tritonal beds reused behind policy+capability gates, WAV digest chained.
- `test_drivers.py` — 22 tests, all pass (`python3 drivers/test_drivers.py`).

## Measured findings

- Lex Glagolitic face: 94/96 block codepoints; missing U+2C2F/U+2C5F CAUDATE CHRIVI (lift: seat pair in Lex face); carries neither prime U+2032 nor crown U+00B0. Lex Sans carries both marks, no Glagolitic. Fallback chain [LexStellarrvm-Glagolitic, LexStellarrvm-Sans] required.
- ABC export re-parses through house parser: 990 events = 963 notes + 27 gate rests, pitches exact.
- MIDI export: format 1, 16 tracks (conductor + R1..R15), 480 ticks/beat, drum channel 9 skipped.
- Pitch derivation is a named desk convention for interchange (36 + codon 6-bit value, codon756 Bank identity); tuning slice law enters via `pitch_map` override. Not doctrine.

93 — Live, Love, and let Love, Live.
