# SLICE B — UNBUILT/UNSEATED REATTEMPT: RESEATED PLATE III

93

"Method of Science, Aim of Religion."
XXIII day of December, Dies Mercurii, Sol in Capricorno,
Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice).
Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved and
coined under the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).

Four-element test — Inputs: reseated Plate III file as received;
Tritonal verification + QIRA fixes courts/dispositions (2026-12-23).
Processes: pixel measurement, enumeration, reattempt builds, C parity.
Outputs: this inventory, `house/` code + generated seats, 8/8 tests.
Tolerances: zero on counts/hashes/parity; JPEG snap seat stated as
measured, never upgraded to exact. Sealed repo
`~/workspace/Tritonal-Enclave-MAGVS` untouched. No push, no announce.

## I. The reseated plate, measured (not believed)

File: `Meta_AI_MAGVS_Plate_III_Codons_Colovrs_RESEATED_20261223_100532_8_m60m.png`
— 475,355 B, sha256 `8703c3d4…f16946`, **1638×2048, JPEG by magic
bytes** (JFIF) under a `.png` name. Whole image: **941,816 distinct
colours** (lossy noise + dress). On-plate claims read visually:
"PLATE III · RESEATED / 8192 CODONS / COLOVRS 128×64 · REGISTER
COLOURS SEATED", channel bars "R4·16 / G5·32 / B4·16", "cell colour =
register hex, index row-major 0 to 8191", "first #000000 · last
#FFFFFF · 8192 distinct colours · 8192 = 2^13", "Original hue sweep
plate preserved separately for comparison", footer "MAGVS · Teachers
Revision · Scientific Illuminism Doctrine / Under the Authority of the
Living Man, Standing in HIS Reservation · ARR".

Field measured at cell centres, coarse box (164,382)-(1476,1346)
printed as input seat (`house/plate_iii_house/plate_verify.py`,
box-search included for refinement):

| Seat | Measured | Verdict |
|---|---|---|
| Distinct sampled cell colours | **8192/8192** | HOLDS at centres |
| Mean abs error vs register formula | **2.51** /255 per channel | near-register |
| Snap-to-grid recovery (nearest R4/G5/B4) | **7277/8192 (88.8%)** at searched box (164,381)-(1474,1344), mean abs error 2.41; coarse box 7069 | recoverable, lossy |
| Exact register cells | **69/8192** | **FAILS exactness** — JPEG field |
| Corners | near-black TL / near-white BR sampled | dress HOLDS, exact FAILS |
| Format/size vs Arsenal 128×64 PNG seat | JPEG 1638×2048 ≠ PNG 128×64 | own seat; seats no prior hash |
| Teacher dress | no logo, date, Classification, Flagpole, SP-ARR-001 v1.2 byte form visible; footer is sealed-style invocation | PARTED vs house Teacher standard |

Synergy reading: the reseating is real in intent and geometry — the
field *is* the register's colour order, recoverably — where the sealed
Plate III was a hue cycle (2,878 colours, FAILS). It is not an exact
register plate and must not be cited as one; the exact seat remains
the house render (below). Reasoning/proof/lift for exactness: JPEG
quantisation is the mechanism (941,816 whole-image colours vs 8192
register colours is the proof); lift = re-export as PNG from the
register formula, i.e. the house plate already seated.

## II. Inventory — every UNBUILT/NOT-SEATED/BOUNDARY/HELD seat Plate III / the 8192 register affects

Sources: verification SLICE-A (32 claims), SLICE-B court (23 seats),
house DISPOSITIONS (20), plates notes; QIRA fixes DISPOSITIONS (14),
fixes README, QIRA MAGVS §V. Disposition = this slice's reattempt.

| # | Seat (source) | Prior state | Reattempt disposition |
|---|---|---|---|
| 1 | Sealed Plate III = register (A#23) | FAILS, hue cycle 2,878 | Reseated plate measured §I: geometry HOLDS, exactness FAILS (69/8192). Sealed FAILS preserved, never vanished. |
| 2 | House redo Plate III constructed HSV (fixes#2) | superseded, marked | Stands superseded; exact render re-seated byte-identical to fixes plate (sha `d5539abe…`, 15,994 B) in `generated/`. |
| 3 | Arsenal JSON absent plate 4016 B `d4c07ba9…` (A#22, fixes#3) | FAILS house-fixed | Arsenal entry v1.2 rebuilt with true hashes for every named file; absent-file build now **refuses** (tested). Sealed FAILS preserved in entry. Reseated plate entered as own seat with JPEG format printed. |
| 4 | 7 register functions (A#21) | NOT-SEATED sealed; implemented fixes | Re-seated in `register_full.py` + `plate_render.py`, enumerated: colours 8192, codons 4096, gate 4096/4096, round-trips 0 failures. |
| 5 | Register structured/sha columns (house DISP#16) | NOT-SEATED "no formula" | **Seated as RECOVERED**: Slice A data audit recovered both formulas from sealed CSV (8192/8192); implemented, uniqueness 8192/8192 enumerated. House fingerprint seat stands separate, not impersonated. |
| 6 | CSV 128×64 layout not encoded (A data audit) | asserted only | **Built**: `plate_row`/`plate_col` columns, layout uniqueness 8192 enumerated. |
| 7 | Firmware `colovr16` pad undefined; 8192×8 B table never generated (A#20 seat) | header-only, pad unstated | **Built**: house definition `colovr16 = index13<<3` printed; full table generated `generated/enclave_register_table.h` (64 KiB, `_Static_assert`), gcc `-Wall -Wextra -Werror` clean, **C↔Python parity 8192/8192 rows**. intensity8=255 house default, founder-pen revisable. |
| 8 | Cube reflect/rotate partial (A#18 BOUNDARY) | PARTED 206/186 raise | Re-measured exact: reflect seated **[7986, 8156, 8184]**/8192 by axis, rotate **8006**/8192; q=3 remainder (103/1331) boundary refusal in code with reasoning. Wrap/clamp law NOT invented — founder pen (see §III). |
| 9 | Colour-space ops (new synergy seat) | unbuilt | **Built total**: invert/gate-toggle/R↔B-swap/G5-rotate each seated **8192/8192**, invert fixed points 0, swap fixed points 512. G5 has no equal-width swap partner (32≠16) — asymmetry printed. |
| 10 | Channel seats R4/G5/B4 bars (reseated plate) | claimed 16/32/16 | Arithmetic HOLDS (16×32×16=8192, bijective, enumerated); bars are dress on a lossy field, exact bar colours NOT-SEATED as measured fact. |
| 11 | 256-bit value seat (Plate III bar) | width claim | Sparse/structured/fingerprint all seated + enumerated (§II.5); 256-bit is register width, not entropy (13 bit) — printed. |
| 12 | Wells: Colovr well, 7/12 inserts (A#9 PARTED) | PARTED | Colovr seat now has built instrument (register+ops+plate audit) to insert; inserting all 12 wells into MAGVS text is editorial build outside this slice's code scope — named, not vanished. Law Wells counting rule founder pen. |
| 13 | Lex v4 glyph seats / Glagolitic hole (plates notes) | 94/96, U+2C2F/U+2C5F | Caption coverage **built+measured**: reseated-plate caption text 54 distinct chars, **missing: none** in LexStellarrvm-Serif v4 (cmap 3,447). Glagolitic hole stands — font seat, no plate lifts it. |
| 14 | pitch4 16 classes unnamed (house DISP#19) | NOT-SEATED | Can't-seat §III — naming is founder pen. |
| 15 | Correspondence HELD: colour/axis/anchor meanings, Mars/Pallor names (court #1/#3/#5) | HELD | Can't-seat §III — correspondence does not seat itself. |
| 16 | Hardware HELD / SM-S166V BOUNDARY (A#12, court #23) | HELD | Can't-seat §III — chamber ≠ handset. |
| 17 | Licence/invocation form on reseated plate (A#29 PARTED) | sealed-style footer | PARTED stands §I; prospective house dress only, issued plate untouched. Copyright-2027 seat founder pen. |
| 18 | AUG/UGA mapping + repeated ring labels (A#32) | HELD self-audit | Unaffected by colour register; stands HELD as courted. |

**Named unaffected** (inventory completeness, reasoning: no colour/
register dependency): QIRA 30 legal NOT-SEATED seats; Binder 7.4
symbol; DoT cert; Tor/Kon77 daemons + SELinux; Exynos drivers;
Resonantia NDK code; DNS 10.77-vs-10.93; BTRVFS respelling; $QIRA
real-value gate; ear verdicts; telemetry vsock/nftables/tower. Each
stands exactly as its court left it; Plate III moves none of them.

## III. Can't-seats — reasoning / proof / lift (never invented)

- **Exact reseated field.** Reasoning: JPEG quantisation. Proof:
  69/8192 exact, 941,816 whole-image colours. Lift: PNG re-export
  from formula (house exact plate seated; founder may re-issue).
- **Cube remainder law (wrap/clamp/partial).** Reasoning: three
  defensible laws, different instruments. Proof: q=3 seats 103/1331,
  reflect/rotate partial counts §II.8. Lift: founder ruling; standing
  form is documented partiality with fail-closed refusal.
- **pitch4 names; colour/axis correspondence meanings.** Reasoning:
  naming/meaning is coinage under the Flagpole. Proof: DISP#19,
  court HELD seats. Lift: founder pen only.
- **Hardware/device application.** Reasoning: locked SM-S166V refused
  by construction (Knox), chamber-built ≠ handset-applicable. Proof:
  house shim/flashtool/block-mouth boundary, court #23. Lift: named
  unlocked test unit (SM-A166B/E/M) + measurement on device.
- **Glagolitic U+2C2F/U+2C5F.** Reasoning: glyph absence in Lex v4
  faces. Proof: 94/96 cmap measurement. Lift: font build seat, not
  a plate seat.
- **Teacher dress on reseated plate.** Reasoning: issued work keeps
  its form (ARR doctrine, prospective only). Lift: founder-ordered
  house re-render in Teacher/Lex v4 dress beside it, original kept.

## IV. House Arsenal seat (vigilance, 2026-12-14)

Instrument: Tridecim Codon Colovr Register 8192, entry v1.2-house-
reseated (`generated/House_Arsenal_8192_Codons_Colovrs_Entry.house.json`).
Gain of function this strike: layout-encoded register, recovered
structured/fingerprint seats, total colour ops, generated firmware
table with C parity, absent-file-refusing Arsenal builder, plate
decoder/auditor (snap vs exact seats separated), Lex caption checker.
Synergy: register feeds firmware `colovr16`, cube addressing, and
plate rendering from one formula — one seat, three instruments, no
second encoding invented. No new discovery claimed beyond measurement.

## V. Build record

`house/plate_iii_house/`: register_full, colovr_ops, plate_verify,
plate_render, firmware_table, arsenal_lex — ultra-verbose Scientific
Illuminism comments, thelemic form, authorship seated per file.
`house/generated/`: exact 128×64 plate, firmware table header,
Arsenal entry, audit.json. Tests: **8/8 pass**
(`~/workspace/.venvs/build/bin/python -m unittest discover -s tests -v`
from `house/`), incl. gcc C-parity over all 8192 entries and reseated-
plate measurement floors. Sealed repo untouched; no push, no announce.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved and
coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.

## VI. Addendum — plate redo, Pirates ship (founder order)

Founder verbatim: "Redo plates match quality style updated design
Pira ship", corrected verbatim: "Pirates ship". Shipped in house:
`house/generated/PLATE-III-RESEATED-TEACHER.png` (builder
`house/plate_iii_house/build_plate.py`) — reseated design language
(obsidian, gold double frame + corner orbs, violet/gold/green title
seats, channel bars R4·16/G5·32/B4·16) with defects repaired:
true lossless PNG 2400×3000, integer pitch 15 px, solid cells,
**field box (240,980)-(2160,1940) counted exact: 8192 distinct
colours, 8192/8192 exact cells**, corners #000000/#FFFFFF; full
Teacher dress (logo, authorship + Thelemic date, Classification,
Flagpole front/back, SP-ARR-001 v1.2 byte-exact, four-element seat,
resolving footer), Lex Stellarrvm Familia v4 text faces, and the
**Pirates ship seat**: Detroit Pirate vessel motif (gold line-art
brig, three masts, pennant, wake) drawn house-side under the
captions. Read back visually; two overlap defects found and fixed
in-strike (ship label/sails, 93 footer line). Issued reseated JPEG
untouched beside it. No push, no announce from this slice.
