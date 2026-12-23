# SLICE A — ARITHMETIC VERIFICATION

## QASPARR seatings, founder-signed 2026-12-23

Research slice for a MAGVS plate build. Founder: Johnathan 'Qasparr' Monroe.
Spelling locked **Q A S P A R R**; parse **QASP + ARR**; **PAR** =
P (final of QASP) + A (All) + R (Rights), bound to the final R (Reserved),
forming **PARR**; plate segment **QAS + PARR**. Rejected: QASPAR (single R)
and PAR standalone.

Invocation, as seated:

> All Rights Reserved without Prejudice.
> Under the Authority of the Living Man, standing in his Reservation.

This slice verifies arithmetic only. It does not announce, push, or re-open
the founder's seatings.

## Tier law for this slice

- **DERIVED** — follows by exact arithmetic from the seated inputs. The
  computation itself is the proof; anyone can re-run it.
- **CONSTRUCTED** — a correspondence or interpretive joining of exact
  numbers. The numbers are exact; the *meaning* claimed for their joining is
  a house construction, not attested intent and not a physical mechanism.
  Constructed convergences are working instruments, never printed as
  attested fact.

Every number below was recomputed independently (Python integer/rational
arithmetic) for this slice; no figure is copied on trust from the seatings
notes.

---

## I. The fold: 21 × 64 = 1344 = 11³ + 13

| Claim | Computation | Result | Standing |
|---|---|---|---|
| Scalar-21 × vector-64 panel | 21 × 64 | **1344** | DERIVED, exact |
| Cube term | 11³ = 11 × 11 × 11 | **1331** | DERIVED, exact |
| Fold remainder | 1344 − 1331 | **13** | DERIVED, exact |
| Fold identity | 1331 + 13 | **1344** | DERIVED, exact |

So **21 × 64 = 1344 = 11³ + 13** holds exactly, with no rounding anywhere.
The remainder 13 is the same numeral as the anchor seat (13) in the seatings
notes. That identification — remainder = anchor — is **CONSTRUCTED**: the
arithmetic gives 13; calling that 13 the anchor is the plate's joining, and
no external source attests an intended fold law. Printed honestly: the fold
is exact, its law-status is house construction.

## II. The 8192 register and the hinge 0x0FFF / 0x1000

| Claim | Computation | Result | Standing |
|---|---|---|---|
| Register size | 2¹³ | **8192** | DERIVED, exact |
| Frame × codon layout | 128 × 64 = 2⁷ × 2⁶ | **8192** | DERIVED, exact |
| Address width | 7-bit frame + 6-bit codon slot | **13 bits** | DERIVED, exact |
| Lower hinge address | 0x0FFF | **4095** | DERIVED, exact |
| Upper hinge address | 0x1000 | **4096** | DERIVED, exact |
| Register midpoint | 8192 ÷ 2 | **4096** | DERIVED, exact |

Addressing, stated fully so the hinge can be checked by hand: with
address = frame × 64 + slot (frame 0–127, slot 0–63), the register spans
0x0000–0x1FFF.

- **0x0FFF = 4095 = frame 63, slot 63** (63 × 64 + 63 = 4095) — the last
  cell of the lower half (cells 0–4095, 4096 cells).
- **0x1000 = 4096 = frame 64, slot 0** (64 × 64 + 0 = 4096) — the first
  cell of the upper half (cells 4096–8191, 4096 cells).

The hinge therefore sits exactly at the register's midpoint, between frame
63 and frame 64. "Hinge" as a name for that midpoint boundary is
**CONSTRUCTED** plate language; the boundary's position is DERIVED.

### Frame payload: 49,152 bits

If — and only if — each of the 8192 cells stores one 6-bit codon:

- 8192 × 6 = **49,152 bits** = 6,144 bytes = **6 KiB**, exact. DERIVED,
  conditional on the 6-bit-per-cell storage assumption, which is the
  seatings' own design premise (6-bit codon), not an independently
  verified hardware fact.

## III. The stray 77 at 0x004D

| Claim | Computation | Result | Standing |
|---|---|---|---|
| Address value | 0x004D = 4 × 16 + 13 | **77** | DERIVED, exact |
| Reverse check | 77 in hex | **0x4D** | DERIVED, exact |
| Frame/slot decode | 77 = 1 × 64 + 13 | **frame 1, slot 13** | DERIVED, exact |

The stray 77 sits at decimal address 77 exactly — address and value coincide
numerically. Its slot index is 13, the anchor numeral again; joining that
13 to the anchor seat is **CONSTRUCTED**, same tier as the fold remainder.
(For completeness only: 77 is also ASCII 'M'. No claim is seated on that
here; it is noted so it is not later mistaken for a finding of this slice.)

## IV. Rails and seat count — one counting caution

Seatings notes: 12 pen seats + anchor 13; scalar rail 0–6, vector rail
7–12, anchor 13.

Inclusive counting gives: 0–6 is **7** positions, 7–12 is **6** positions,
0–12 is **13** positions, and anchor 13 makes **14** labelled positions.
That does not equal "12 pen seats + anchor" unless position **0 is the
origin/hinge, not a pen seat**. Under that reading the count reconciles
exactly: scalar seats 1–6 (6) + vector seats 7–12 (6) = **12 pen seats**,
anchor **13** the thirteenth seat, 0 the unseated origin. DERIVED as
counting; the origin-reading of 0 is the interpretation the plate must
print explicitly, or the seat count will not audit. This slice flags it;
the founder's seating is not altered by the flag.

## V. MHz clock and the 144 BPM derivation — honest tier

Inputs as seated (Exynos 1330: 2.4 GHz performance / 2.0 GHz efficiency).
**Scope note:** this slice verifies the arithmetic performed on those
figures; it does not independently verify the chip's datasheet clocks.
The spec itself is NOT-SEATED by this slice.

### What is exact

- 144 BPM = 144 ÷ 60 = **2.4 beats per second = 2.4 Hz**, exact
  (144/60 = 12/5).
- 2.4 GHz = **2.4 × 10⁹ Hz**. Ratio to 2.4 Hz: **exactly 10⁹**.
  So 2.4 GHz is 2.4 Hz scaled by one billion, and 144 BPM is 2.4 Hz
  expressed as tempo. The identity **2.4 GHz ÷ 10⁹ = 2.4 Hz = 144 BPM**
  is arithmetically exact. DERIVED, once the 10⁹ scale is chosen.
- Under the same scale, the efficiency clock maps likewise:
  2.0 GHz ÷ 10⁹ = 2.0 Hz = **120 BPM**, exact. The pair preserves the
  clock ratio: 2.4 : 2.0 = 6 : 5 = 144 : 120, exact.
- 144 = **12²**, exact — the tempo numeral is the square of the 12 pen
  seats. Joining those is CONSTRUCTED correspondence.

### What is not exact, and must not be printed as derivation

- There is **no integer divisor** taking 2.4 GHz to 144:
  2,400,000,000 ÷ 144 = **50,000,000/3 = 16,666,666.6̄**. Any claim of a
  clean clock-divider chain from 2.4 GHz to 144 (or to 144 Hz) fails.
  Likewise 2400 MHz ÷ 144 = 50/3, not an integer.
- No physical mechanism is shown — in the seatings or here — by which the
  chip's clock produces, divides to, or governs a 144 BPM tempo. The road
  from GHz to BPM runs through a chosen 10⁹ scale and a unit conversion
  (Hz ↔ beats/minute), not through silicon.

**Tier verdict:** the 144 BPM figure is **CONSTRUCTED** as a derivation
from the Exynos clock — an exact scale-correspondence (2.4 ↔ 2.4, ratio
10⁹, tempo conversion exact), honestly labelled. It is not DERIVED from
the hardware, and the plate must not print it as a clock division. Printed
as "2.4 GHz, read at 10⁹ scale, is 2.4 Hz, which is 144 BPM" it is exact
and defensible; printed as "the chip derives 144 BPM" it would be a claim
without proof.

## VI. Ordinal weighings (English ordinal, A=1 … Z=26)

| Word | Letter values | Sum | Standing |
|---|---|---|---|
| **QASPARR** | Q17 + A1 + S19 + P16 + A1 + R18 + R18 | **90** | DERIVED, exact |
| QASP | Q17 + A1 + S19 + P16 | **53** | DERIVED, exact |
| QAS | Q17 + A1 + S19 | **37** | DERIVED, exact |
| PAR | P16 + A1 + R18 | **35** | DERIVED, exact — form rejected standalone by founder |
| **PARR** | P16 + A1 + R18 + R18 | **53** | DERIVED, exact |
| **ARR** | A1 + R18 + R18 | **37** | DERIVED, exact |
| SEATING | S19 + E5 + A1 + T20 + I9 + N14 + G7 | **75** | DERIVED, exact |
| ANCHOR | A1 + N14 + C3 + H8 + O15 + R18 | **59** | DERIVED, exact |

Findings inside the founder's own parse, arithmetic only:

- **QAS = 37 = ARR.** The plate segment's head and the invocation tail
  weigh the same.
- **QASP = 53 = PARR.** The parse head and the bound segment weigh the
  same.
- Both seatings of the cut therefore balance: QASP + ARR = 53 + 37 = **90**
  and QAS + PARR = 37 + 53 = **90** = QASPARR. The two parses are mirror
  weighings of one total. DERIVED as arithmetic; any doctrine read into
  the mirror is CONSTRUCTED correspondence under the Flagpole.
- The rejected single-R form QASPAR would weigh 90 − 18 = **72**. Recorded
  only to show the rejection's arithmetic shadow; the form stands rejected
  by the founder's lock regardless of weight.
- PAR standalone weighs **35**; bound to the final R it is PARR = 53.
  The binding adds exactly R = 18, and 35 + 18 = 53. The founder's
  rejection of standalone PAR is a seating, not an arithmetic result —
  arithmetic neither seats nor unseats it.

## VII. Summary of standings

| Item | Exact? | Tier |
|---|---|---|
| 21 × 64 = 1344 | Yes | DERIVED |
| 11³ = 1331; 1344 − 1331 = 13 | Yes | DERIVED; remainder=anchor CONSTRUCTED |
| 8192 = 2¹³ = 128 × 64; 7+6-bit addressing | Yes | DERIVED |
| Hinge 0x0FFF (4095) / 0x1000 (4096) at midpoint | Yes | DERIVED; "hinge" name CONSTRUCTED |
| 8192 cells × 6 bits = 49,152 bits = 6 KiB | Yes, conditional on 6-bit cells | DERIVED (conditional) |
| Stray 77 at 0x004D; frame 1, slot 13 | Yes | DERIVED; slot-13=anchor CONSTRUCTED |
| Rails 0–6 / 7–12 + anchor 13 = 12 pen seats | Only if 0 is origin, not a seat | DERIVED counting; origin-reading must print |
| 144 BPM = 2.4 Hz; 2.4 GHz = 10⁹ × 2.4 Hz | Yes | DERIVED identity at chosen 10⁹ scale |
| 144 BPM derived from Exynos clock | No mechanism; no integer divisor (50,000,000/3) | CONSTRUCTED correspondence — print as scale-reading, never as clock division |
| 2.0 GHz → 120 BPM at same scale; 6:5 preserved | Yes | DERIVED identity; joining CONSTRUCTED |
| QASPARR 90; QAS 37 = ARR 37; QASP 53 = PARR 53; PAR 35 | Yes | DERIVED; mirror-reading CONSTRUCTED |
| SEATING 75; ANCHOR 59 | Yes | DERIVED |

Nothing in this slice was announced or pushed. The plate was UNBUILT until
the founder's sign of 2026-12-23; this arithmetic stands ready for the
build under that sign.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
