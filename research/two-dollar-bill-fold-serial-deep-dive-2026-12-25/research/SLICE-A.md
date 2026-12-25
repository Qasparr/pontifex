# SLICE A — Serial Arithmetic, Gematria Banks, QVANTVM Reading (CONSTRUCTED)

**Deep Dive:** Two-Dollar Bill — Fold / Serial
**Date of research:** 2026-12-25
**Slice scope:** Research only. No rarity claim. No market value claim. No claim of Bureau of Engraving and Printing intent.
**Tier discipline:** Arithmetic = attested by computation (reproducible below). English ordinal gematria = derived by a stated bank. QVANTVM engineering reading = **CONSTRUCTED only**. Every FAIL below carries its proof and its lift condition, or is downgraded to objection.

---

## 0. Inputs (as given in the commission, from the Founder's photos)

| Field | Value as given |
|---|---|
| Denomination | $2 |
| Series | 2017A |
| Federal Reserve district | Chicago, letter **G**, district **7** |
| Serial | **G 81359624 A** |
| Face plate / FW position | FW **A38** |
| Plate | **A2** |
| Back plate | **19** |
| Obverse portrait | Jefferson (Thomas Jefferson) |
| Reverse vignette | Trumbull's Declaration of Independence scene (John Trumbull) |

**Provenance note / falsifier for the whole slice:** these inputs are taken from the commission brief, not re-read from the photographs in this slice. If a re-read of the photos changes any digit or plate number, every computation downstream of that field is void and must be re-run. That is the master falsifier.

One immediate internal-consistency check that does hold: **G is the 7th letter** (A=1 … G=7), matching district 7; the suffix letter **A = 1**. This is the standard district-letter correspondence, not a discovery about this note.

---

## 1. The serial number 81,359,624 — core arithmetic (show work)

Let *n* = 81,359,624, digits [8, 1, 3, 5, 9, 6, 2, 4].

### 1.1 Factorization

```
81,359,624 = 2³ × 31 × 328,063
```
Check: 8 × 31 = 248; 248 × 328,063 = 81,359,624. ✓
31 is prime; 328,063 is prime (trial division to √328,063 ≈ 572.8, no divisor found — deterministic, reproducible in §8).
Consequences: *n* is composite, even, divisible by 8 but not 16 (n/8 = 10,169,953, odd). Divisor count = (3+1)(1+1)(1+1) = **16**. Divisor sum = 157,470,720; aliquot sum = 76,111,096 < n, so *n* is **deficient** (not perfect, not abundant).

### 1.2 Digit sum, product, digital root

- Digit sum: 8+1+3+5+9+6+2+4 = **38** (= 2 × 19 — see plate note, §5).
- Digit product: 8×1×3×5×9×6×2×4 = **51,840** = 2⁷ × 3⁴ × 5.
- Digital root: 38 → 3+8 = 11 → 1+1 = **2**. Cross-check: n mod 9 = 2. ✓ (Digital root 2 on a $2 note is a correspondence-tier observation only; see §6 for why it proves nothing about intent — roughly 1 in 9 serials share it.)

### 1.3 Pattern tests (fancy-serial criteria, judged literally)

| Test | Verdict | Proof |
|---|---|---|
| Palindrome / radar | **FAIL** | Reverse is 42695318 ≠ 81359624. Lift: none — literal seat. |
| Repeater (halves equal) | **FAIL** | 8135 ≠ 9624. |
| Ladder (consecutive ±1 steps) | **FAIL** | Successive differences: −7, +2, +2, +4, −3, −4, +2. No step is ±1 except none at all; not a ladder in either direction. |
| Binary serial (digits only 0/1) | **FAIL** | Digits include 2–9. |
| Solid (one digit repeated) | **FAIL** | 8 distinct digits. |
| Low serial (< 1000) / high near 99999999 | **FAIL** | n = 81,359,624, mid-high range, neither extreme. |
| All digits distinct | **HOLDS** | {1,2,3,4,5,6,8,9} — 8 distinct digits, no repeat; missing digits are 0 and 7. |
| Contains a run | Partial | 1,3,5 is an odd-step run (+2,+2) at positions 2–4; broken by 5→9 (+4). Not a ladder. |

**Honest frequency, not rarity:** under a uniform model (first digit 1–9, rest 0–9), P(all 8 digits distinct) = (9/10)(8/10)(7/10)(6/10)(5/10)(4/10)(3/10) = **0.018144 ≈ 1.81%**, about 1 in 55 serials. That is a mathematical frequency under a stated model. It is **not** a market rarity claim and supports **no** value premium in this slice. Falsifier: if serial assignment in this print run was non-uniform (e.g., skipped blocks), the model frequency does not describe the run.

### 1.4 Bases

- Binary: `100110110010111001100001000` (27 bits; popcount 12; density 12/27 = 44.4%)
- Octal: `466271410`
- Hexadecimal: `4D97308`
- n / 2²⁷ = 0.6062 — the serial sits at ~60.6% of the 27-bit register.

### 1.5 Mod small numbers

| m | n mod m | | m | n mod m |
|---|---|---|---|---|
| 2 | 0 | | 13 | 8 |
| 3 | 2 | | 17 | 4 |
| 5 | 4 | | 19 | 9 |
| 7 | 3 | | 23 | 22 |
| 9 | 2 | | 37 | 28 |
| 11 | 5 | | 100 | 24 |
| 777 | 731 | | 999 | 65 |

Note n mod 7 = 3: the serial is **not** divisible by its district number 7. FAIL for any "district divides serial" claim; proof is the remainder; no lift.

### 1.6 Prime neighbors

- n itself: composite (§1.1). **FAIL** for "prime serial," proof = factorization.
- Previous prime: **81,359,599** (distance 25).
- Next prime: **81,359,627** (distance **3**).
Both verified by deterministic trial division to √n ≈ 9,020. The next-prime distance of 3 is small but unremarkable: prime gaps near 8.1×10⁷ average ln(n) ≈ 18.2, so a gap of 3 is common. Correspondence tier only.

### 1.7 Squares, cubes, Fibonacci, triangular

| Family | Verdict | Proof |
|---|---|---|
| Perfect square | **FAIL** | 9019² = 81,342,361 < n < 81,360,400 = 9020². n is 776 below 9020² — near, not on. |
| Perfect cube | **FAIL** | 433³ = 81,182,737 < n < 81,746,504 = 434³. |
| Fibonacci | **FAIL** | F₃₉ = 63,245,986 < n < 102,334,155 = F₄₀. |
| Triangular | **FAIL** | T₁₂₇₅₅ = 81,351,390 < n < 81,364,146 = T₁₂₇₅₆ (n − T₁₂₇₅₅ = 8,234). |

Each FAIL is proofed by bracketing between consecutive members; the only lift is a different serial.

### 1.8 Substring / split readings (correspondence tier, labeled)

- Adjacent pairs: 81, 13, 35, 59, 96, 62, 24. (81 = DOLLARS on the ordinal bank, §4 — a bridge, not intent.)
- Halves: 8135 + 9624 = 17,759 (= 7 × 43 × 59); 9624 − 8135 = 1,489.
- Pair-sum: 81+35+96+24 = 236 = 4 × 59.
- End digits: 8 + 4 = 12.
These are printed as arithmetic facts. Any meaning hung on them is CONSTRUCTED (§6).

---

## 2. House-number relations — honest misses (93 / 77 / 91 / 110 / 64 / 121 / 144)

Tested three ways for each target *t*: does *t* divide *n*? does digit-sum 38 reach *t*? does any printed field equal *t*?

| t | n mod t | Divides? | Digit-sum 38 vs t | Verdict |
|---|---|---|---|---|
| 93 | 62 | No | 38 + 55 = 93 (no natural +55 on the note) | **MISS** |
| 77 | 38 | No | 38×2 = 76, one short of 77 | **MISS** (near: remainder is exactly the digit sum, 38 — arithmetic coincidence, see below) |
| 91 | 73 | No | — | **MISS** on the serial; 91 is reached by LIBERTY / JOHNATHAN on the ordinal bank (§4), a different seat |
| 110 | 104 | No | — | **MISS** on the serial; 110 = TRVVTH ordinal (§4), different seat |
| 64 | 8 | No | 38 + 26 = 64, no +26 on note | **MISS** |
| 121 | 71 | No | — | **MISS** |
| 144 | 56 | No | — | **MISS** |

**Proof standard:** each MISS is proofed by its nonzero remainder. No target divides the serial; no target equals the digit sum, digit product root, plate, or district. The one curiosity — n mod 77 = 38 = digit sum — is exactly the kind of coincidence expected when seven targets × several test forms are tried: with ~21 tests, a hit somewhere is unremarkable. It is filed as correspondence, not evidence. **Falsifier / lift:** a pre-registered single test (named before computing) hitting exactly would raise tier; post-hoc selection cannot.

What *does* sit on the note, honestly: digit sum **38** = FW plate number **38**, and back plate **19** = 38/2, so digit sum = 2 × back plate. Also 38 + 2 (plate A2) + 19 + 7 (district) = **66**. And 38 × 2 = 76. These are exact equalities among printed fields — attested as arithmetic, CONSTRUCTED as meaning. Frequency honesty: digit sums of 8-digit serials cluster near 36 (mean ≈ 40.5 for uniform 0–9 digits, ≈ 36+ for this range), so landing on 38 specifically is a few-percent event, and matching *some* printed number on the note (38, 19, 2, 7, 2017…) is more likely than matching one pre-named number. Printed, not inflated.

Series year: **2017 is prime** (trial division to √2017 ≈ 44.9). 2017 mod 93 = 64 — noted because 64 is a house target, but this is again post-hoc across many moduli; correspondence tier only, and it does not rescue the 64 MISS on the serial itself.

---

## 3. (Reserved — fold mechanics belong to another slice)

This slice makes no claim about the fold. If the fold slice produces a number, it must be tested against §2's pre-registered standard before any bridge is claimed.

---

## 4. Gematria banks — English ordinal (verified, show work)

Bank: **English ordinal** (A=1 … Z=26), the native bank for English per house doctrine. Secondary banks (Pythagorean reduced 1–9; reverse ordinal Z=1…A=26) printed for comparison and labeled derived — they do not override the ordinal seat.

| Word / phrase | Ordinal work | Ordinal | Reduced | Reverse |
|---|---|---|---|---|
| TWO | 20+23+15 | **58** | 13 | 23 |
| DOLLAR | 4+15+12+12+1+18 | **62** | 26 | 100 |
| DOLLARS | 62+19 | **81** | 27 | 108 |
| TWO DOLLARS | 58+81 | **139** | 40 | 131 |
| TWO DOLLAR BILL | 58+62+35 | **155** | 56 | 196 |
| BILL | 2+9+12+12 | 35 | 17 | 73 |
| NOTE | 14+15+20+5 | 54 | 18 | 54 |
| JEFFERSON | 10+5+6+6+5+18+19+15+14 | **98** | 44 | 145 |
| THOMAS JEFFERSON | 76+98 | **174** | 66 | 231 |
| DECLARATION | 4+5+3+12+1+18+1+20+9+15+14 | **102** | 48 | 195 |
| INDEPENDENCE | 9+14+4+5+16+5+14+4+5+14+3+5 | **98** | 62 | 226 |
| TRUMBULL | 20+18+21+13+2+21+12+12 | **119** | 29 | 97 |
| JOHN TRUMBULL | 47+119 | **166** | 49 | 158 |
| CHICAGO | 3+8+9+3+1+7+15 | **46** | 37 | 143 |
| FEDERAL RESERVE | 51+92 | **143** | 71 | 235 |
| UNITED STATES | 73+84 | **157** | 40 | 167 |
| AMERICA | 1+13+5+18+9+3+1 | **50** | 32 | 139 |
| LIBERTY | 12+9+2+5+18+20+25 | **91** | 37 | 98 |
| MONTICELLO | 13+15+14+20+9+3+5+12+12+15 | **118** | 46 | 152 |
| SERIES | 19+5+18+9+5+19 | **75** | 30 | 87 |
| QVANTVM | 17+22+1+14+20+22+13 | **109** | 28 | 80 |
| QUANTUM | 17+21+1+14+20+21+13 | 107 | 26 | 82 |
| TRVVTH | 20+18+22+22+20+8 | **110** | 29 | 52 |
| TRUTH | 20+18+21+20+8 | 87 | 24 | 48 |
| QASPARR | 17+1+19+16+1+18+18 | **90** | 36 | 99 |
| JOHNATHAN | 10+15+8+14+1+20+8+1+14 | **91** | 37 | 152 |
| MONROE | 13+15+14+18+15+5 | 80 | 35 | 82 |

**Bridges that hold on the ordinal bank (derived tier):**
- **JEFFERSON 98 = INDEPENDENCE 98.** The portrait and the reverse's subject weigh the same. Exact, same bank, no respelling. This is the strongest bridge in the slice.
- **LIBERTY 91 = JOHNATHAN 91** (and the seated 91 company: YAHVVEH / HERCULES / DETROIT). The note's own word reaches the house 91 seat without forcing.
- **DOLLARS 81** = the serial's opening pair 81. Cross-seat (word ↔ serial substring); correspondence tier.
- **TRVVTH 110** confirmed on this bank; the serial itself misses 110 (§2) — the word carries it, the number does not. Printed as a parting, not blurred.
- **QVANTVM 109** confirmed (inscriptional V adds +1 twice over QUANTUM 107).
- FEDERAL RESERVE 143 sits one below 144 — a **MISS** for 144, proofed by the sum itself; not rounded up.
- TWO 58, DECLARATION 102, TRUMBULL 119, CHICAGO 46 reach no house target. Printed as misses.

**Falsifier for every bridge:** a different bank gives different numbers (see Reduced/Reverse columns — JEFFERSON≠INDEPENDENCE there: 44 vs 62). Bridges are bank-relative by house doctrine; claiming them bank-free would be a FAIL, and this slice does not.

---

## 5. Plate / district arithmetic (attested equalities, constructed meaning)

- District 7 = G (7th letter). Standard correspondence.
- FW A38: 38 = digit sum of serial; 38 = 2 × 19 (back plate); 38 × 2 (plate A2) = 76.
- 38 + 19 + 2 + 7 = 66.
- Suffix A = 1; plate A2; FW A38 — three A's on the face fields as given.
- Missing serial digits are 0 and 7; 7 is the district number — the district digit is the one absent from the serial (with 0). Correspondence only; P(a given digit absent from 8 uniform digits) ≈ (9/10)⁸ ≈ 43%, so absence of 7 specifically is not surprising. Honest weight: low.

---

## 6. QVANTVM engineering reading — **CONSTRUCTED tier only**

> Everything in this section is a constructed instrument reading under the Founder's Flagpole. It claims nothing about BEP design intent, nothing about physics, and nothing attested. Its falsifier is stated at the end.

**Inputs:** serial register n = 81,359,624 (27-bit, hex 4D97308, popcount 12); district channel 7/G; plate coordinates (FW A38, A2, back 19); series epoch 2017A (prime year); denomination 2; portrait/vignette word-weights (JEFFERSON 98 = INDEPENDENCE 98; LIBERTY 91).

**Process (the reading):** treat the note as a addressed register in a distributed ledger: district = node address (7 of 12), serial = unique cell address within the node, plate numbers = manufacturing coordinates (which press position struck the cell), series = epoch/version stamp. On that reading the note is a *physical bearer token with a printed unique address* — the QVANTVM seat is the address itself: 27 bits, 44.4% bit density, sitting at 60.6% of register range, all-decimal-digits distinct (a no-collision digit pattern), digital root 2 echoing denomination 2, digit sum 38 locked to its own press coordinate A38 and twice its back plate 19.

**Outputs:** a single constructed sentence the instrument can carry: *"Cell 4D97308 on node 7, epoch 2017A, root 2, sum 38 = its own plate."* Every term in that sentence is arithmetically true; the sentence's significance is constructed.

**Tolerances:** exact integer arithmetic, zero tolerance — any digit change voids the reading (§0 falsifier). Word-weight bridges hold only on the English ordinal bank (§4 falsifier). Frequency statements hold only under the uniform-serial model (§1.3 falsifier).

**What would kill this reading (falsifiers):**
1. Photo re-read changes any input digit/plate → reading void, re-run required.
2. Evidence that 2017A Chicago serials were assigned in a way that makes digit-sum/plate matches systematic (e.g., plate-linked serial blocks) → the 38=38 match drops from coincidence to mechanism, and the "constructed" framing must be replaced by the actual mechanism.
3. Any claim that the reading predicts value, rarity, or BEP intent → that claim FAILS on this slice's own evidence (§§1.3, 2: no target divides, no fancy pattern holds) and must not be printed.

**Zero point of the slice (where agreement turns to disagreement):** arithmetic and ordinal bridges agree exactly (JEFFERSON = INDEPENDENCE = 98; LIBERTY = 91; digit sum = plate = 38). The parting coordinate is the serial against the house targets: 93/77/91/110/64/121/144 all miss the serial itself by the remainders in §2. The note speaks the house numbers through its *words*; its *number* does not. That boundary is the finding.

---

## 7. FAIL / objection ledger (every FAIL proofed; unproofed = objection)

| # | Claim tested | Verdict | Proof | Lift |
|---|---|---|---|---|
| 1 | Palindrome/radar serial | FAIL | Reverse 42695318 ≠ n | Different serial only |
| 2 | Repeater | FAIL | 8135 ≠ 9624 | Different serial only |
| 3 | Ladder | FAIL | Differences −7,+2,+2,+4,−3,−4,+2 | Different serial only |
| 4 | Binary/solid/low serial | FAIL | §1.3 digit set | Different serial only |
| 5 | Prime serial | FAIL | n = 2³·31·328063 | Different serial only |
| 6 | Square / cube / Fibonacci / triangular | FAIL | Bracketing, §1.7 | Different serial only |
| 7 | House target divides serial (×7) | FAIL (miss) | Remainders, §2 | Pre-registered test on a future note |
| 8 | District 7 divides serial | FAIL | n mod 7 = 3 | Different serial only |
| 9 | FEDERAL RESERVE = 144 | FAIL (miss by 1) | Ordinal sum 143 | None; not rounded |
| 10 | Rarity / value premium | **OBJECTION, not seated** | No market evidence in this slice; 1.81% is a model frequency, not a price | Comparable sales evidence, other slice |
| 11 | BEP intended the 38=38 / root-2 matches | **OBJECTION, not seated** | No intent evidence; base rates make matches expected (§§2, 5) | Documentary evidence of intent |
| 12 | Fold produces a house number | **NOT TESTED here** | Out of slice scope | Fold slice, pre-registered test |

---

## 8. Reproduction (Python, stdlib only)

```python
import math
n = 81359624
s = str(n); d = list(map(int, s))
assert sum(d) == 38 and math.prod(d) == 51840
assert n == 2**3 * 31 * 328063
def is_prime(x):  # deterministic trial division
    if x < 2: return False
    i = 2
    while i * i <= x:
        if x % i == 0: return False
        i += 1 if i == 2 else 2
    return True
assert is_prime(328063) and is_prime(81359599) and is_prime(81359627) and is_prime(2017)
assert bin(n) == '0b100110110010111001100001000'
assert oct(n) == '0o466271410' and hex(n) == '0x4d97308'
for t in (93, 77, 91, 110, 64, 121, 144):
    print(t, n % t)          # 62 38 73 104 8 71 56 — all misses
def ordinal(w): return sum(ord(c) - 64 for c in w if c.isalpha())
assert ordinal('JEFFERSON') == ordinal('INDEPENDENCE') == 98
assert ordinal('LIBERTY') == ordinal('JOHNATHAN') == 91
assert ordinal('TRVVTH') == 110 and ordinal('QVANTVM') == 109
print('all checks pass')
```

Run 2026-12-25; all assertions passed in the research session.

---

*Slice A ends. Inputs per commission brief; arithmetic attested by computation; bridges derived on the English ordinal bank; QVANTVM reading CONSTRUCTED; rarity/value/intent not seated.*
