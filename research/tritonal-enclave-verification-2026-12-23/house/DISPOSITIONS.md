# DISPOSITIONS — corrected vs sealed, marked never vanished

Tritonal Enclave house redo (Slice C), 2026-12-23.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice).
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
Binding: EE-ARR-FR 1.2 (Source-Available, NOT Open-Source).

The sealed repo `~/workspace/Tritonal-Enclave-MAGVS` stands
untouched as read-only source. It was read as text only — never
executed, imported, or modified (execution-risk boundary noted
at the seat). Every correction below was derived by arithmetic
from the sealed text, not by running it.

| # | Seat | Sealed state | House disposition |
|---|------|--------------|-------------------|
| 1 | 11³ fold claim | README: "11 cubed folded twelve times" | **FAILS arithmetic**: 12×1331=15972≠8192. True form: 4096=3×1331+103 per anchor. Twelve/thirteen language kept as correspondence only. |
| 2 | q=3 stratum | Partial stratum (103/1331 cells) never printed | Printed as `STRATUM_SIZES=(1331,1331,1331,103)`; reflect/rotate partiality named with proof+lift. Measured: reflect_axis0 seated 7986/8192, rotate 8006/8192. |
| 3 | reflect axis | axis unchecked (3→IndexError, −1→silent z) | Validated 0..2, fail-closed. |
| 4 | hexagram encode_frame | anchor/slot count unvalidated (anchor=2 overflowed 64 bits) | Fully validated via the tridecim encoder. |
| 5 | tone_exact_hz | panel=−1 wrapped to 972 base; slot=−1 to octave | Seats 0..2 enforced. |
| 6 | seed_overlay | any int accepted | 0..8191 enforced; inverse added. |
| 7 | bases32/rgba16/decode_packed64 | negative/over-wide words wrapped by shifts | Word range [0,2⁶⁴) enforced everywhere. |
| 8 | anchor check | `anchor in (0,1)` accepted True and 1.0 | Plain-int validator; bool/float/str refused. |
| 9 | anchor vs seed gate | ambiguity unstated (word anchor vs seed bit 12) | Independence default (wire-compatible); `strict_anchor_consistency` opt-in refusal. Founder's pen revises. |
| 10 | panel_seed_matrix | rounded Hertz named "seed" | Renamed `panel_tone_matrix_hz_rounded`; exact matrix beside it; rank-one proven by residual, not asserted. |
| 11 | scale_intensity | negative/NaN/inf silently clamped | Refused; saturation stated; `scale_intensity_exact` refuses saturation. Round-half-even printed. |
| 12 | transpose | ragged rows silently truncated (zip) | Rectangular enforced. |
| 13 | Vector slots | any object with attributes accepted | `Scalar` type enforced. |
| 14 | firmware pack/unpack | declared, never implemented; CRC/parity/header/endian undefined | Implemented in Python reference; CRC-16/CCITT-FALSE, even parity, header v1, MSB-first — all printed as HOUSE definitions. C impl HELD. |
| 15 | cell11 range | 11-bit field, range unstated | 0..1330 enforced (1331..2047 name no cell). |
| 16 | register structured/sha columns | no formula in sealed src | NOT-SEATED, not impersonated. House fingerprint defined in `registers.row_fingerprint`. |
| 17 | exact_tone octave | `sqrt2**2` float seat (house court measured 864.0000000000002 Hz) | Slot factors seated exact (1, √2, 2); octave exact 864.0. |
| 18 | inverses missing | decode_frame/flow, bases32→word, rgba16→word, seed_from_overlay absent | All added, round-trip tested. |
| 19 | pitch4 seat | 16 pitch classes unnamed | Printed as number seat; naming NOT-SEATED, founder's pen. |
| 20 | glyph seats | — | Lex Stellarrvm **v4** (31 faces, Glagolitic 94/96 hole), never v3 (founder follow-up 2026-12-23). |

Kept entire where the sealed form was right: the 64-bit layout
(anchor+3×21, shifts 63/42/21/0), packed64 (1+9×7), UCAG
mapping U00 C01 A10 G11, AUG magic 0x23, panel bases
432/648/972, 27×303=8181+11 remainder, 64×128 overlay,
9×84=756 manifest frame, Mars/Pallor gate names.

Boundary refusals seated in code: locked SM-S166V refused by
construction (unlocked SM-A166B/E/M only), $QIRA real value
gated on licensed professionals (testnet seated), hardware
claims HELD until measured on device.

93 — Live, Love, and let Love, Live.
