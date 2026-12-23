# SLICE A — Verification of Reseated Plate III (8192 Codons / Colovrs)

Date of verification: 2026-12-23. Verifier: Slice A. No push, no announcement made.

## 0. Headline verdict

**PARTED.** The reseated plate's *design* is the register: a 128 × 64 row-major field whose
cells track the register colours cell-by-cell to within JPEG error (mean absolute error
1.15/255 per channel; 8,184 of 8,192 cells recover their exact index after seat-quantization).
But the *file as delivered* is not a lossless register plate: despite the `.png` name it is a
**JPEG** (JFIF, 4:2:0 chroma subsampling), so exact-colour claims fail at the pixel level —
941,816 distinct colours in the whole image, only 279 of 8,192 sampled cell centres exactly
equal to their register colour, first cell #040004 (not #000000), last cell #FEFEFF
(not #FFFFFF). The underlying reseat appears correct; the encoding destroys the proof.
One lossless re-export would lift the gate (see §7).

## 1. Inputs and method

| Input | Path | Bytes | SHA-256 |
|---|---|---|---|
| Reseated plate (uploaded) | `~/workspace/user/files/Meta_AI_MAGVS_Plate_III_Codons_Colovrs_RESEATED_20261223_100532_8_m60m.png` | 475,355 | `8703c3d4ead4a91bb10a10ba576a24f4d4ed3f3adee955efc210bd5f92f16946` |
| House corrected plate | `~/workspace/pontifex/research/qira-testnet-enclave-2026-12-23/fixes/plates/PLATE-III-8192-CODONS-CORRECTED.png` | 351,328 | `30cf9b3f237f1358d5f5efb37a8e2b17cfa92b7e87873815826a09322291036b` |
| House raw field | `~/workspace/pontifex/research/qira-testnet-enclave-2026-12-23/fixes/plates/8192_Codons_Colovrs_Plate_128x64.png` | 15,994 | — |
| Register (sealed repo, untouched) | `~/workspace/Tritonal-Enclave-MAGVS/data/8192_Codons_Colovrs_256bit_Register.csv` | 2,225,705 | `ae1604f5a6d23dbcd853f76d668692e17a73aae9c8e6c9afe280945004c6e4d4` |

Method: Python PIL 10.2.0 + NumPy 1.26.4, parsers run sandboxed
(`/opt/hatch/bin/run-sandboxed`, inputs declared read-only, no network).
Register ground truth was re-derived, not assumed: 8,192 rows, 8,192 distinct
`hex_color_sRGB8` values, first #000000, last #FFFFFF, and for every row
`index = (R4<<9)|(G5<<4)|B4`, `R8 = R4×17`, `B8 = B4×17`, `G8 = round(G5×255/31)` —
**0 formula mismatches**. Seat value sets: R8/B8 ∈ {0,17,34,…,255} (16 values);
G8 ∈ {0,8,16,25,33,41,49,58,66,74,82,90,99,107,115,123,132,140,148,156,165,173,181,
189,197,206,214,222,230,239,247,255} (32 values). I.e. 4+5+4 = 13 bits, 2¹³ = 8,192.

Grid geometry was located from the image itself (gold frame + edge-energy periodicity),
then origin/pitch refined by coordinate descent minimizing mean absolute error against the
register under the row-major hypothesis; alternative orientations were scored at the same
geometry as controls. Cell colours were sampled three ways: single centre pixel, 3×3 median,
5×5 median.

## 2. File identity and dimensions — FAILS (as PNG)

- Magic bytes `ffd8ffe0 0010 4a46 4946` = **JPEG/JFIF**, not PNG (`89504e47…`).
  PIL reports `format=JPEG, mode=RGB`, JFIF 1.1, a 456-byte ICC profile,
  quantization tables present, chroma sampling factor 2 (4:2:0).
- Dimensions: **1638 × 2048 px**.
- Consequence: every flat cell colour is perturbed by DCT quantization + chroma
  subsampling, and the non-integer horizontal cell pitch (§4) shows the plate was also
  resampled. Exact-colour enumeration — the whole point of a register plate — cannot
  survive this encoding. This is the single root cause of every FAIL below.

## 3. Distinct colours — FAILS exact, PARTED semantic

| Scope | Distinct RGB colours |
|---|---|
| Whole reseated image | **941,816** |
| Grid crop only (x162–1472, y381–1341; 1311×961 px) | **930,429** |
| Sampled cell centres (8,192 samples, 5×5 median) | **8,192** (all mutually distinct) |
| Register colours present *exactly* anywhere in image | **1,929 / 8,192** (6,263 register colours absent exactly; 939,887 distinct colours are not register colours) |
| Each channel R, G, B (whole image) | 256 distinct values (full 0–255; JPEG noise) |

So the plate's printed claim "8192 distinct colours" is **false as an exact pixel count**
in any scope, but **true at the cell level**: the 8,192 cell centres are 8,192 distinct
colours, each within a few units of its register colour (§5). Contrast the original sealed
Plate III (2,878 colours, a hue sweep — wrong design) and the house corrected plate
(§6 — right design, lossless, exact).

## 4. Cell count and geometry — VERIFIED (128 × 64)

- Gold frame around the field: verticals at x≈160–161 and x≈1473–1474; horizontals at
  y≈378–380 and y≈1342–1343.
- Edge-energy autocorrelation peaks at pitch ≈10.24 px horizontally and ≈15.02 px
  vertically — consistent with 128 columns × 64 rows inside the frame, and with a
  horizontal resample (10.24 is not an integer pitch; vertical 15.02 ≈ 15 is near-native).
- Best fit: origin (x₀=162.53, y₀=382.13), pitch (10.2414, 15.0156) px,
  implied field extent x 162.5→1473.4, y 382.1→1343.1 — flush with the gold frame.
- Orientation controls at that geometry (MAE per channel vs register):
  row-major **1.74** (3×3 median); flip-cols 56.88; flip-rows 89.98; column-major 89.41;
  flip-both 134.50. Row-major index = row×128 + col is unambiguous.
- **Cell count 128 × 64 = 8,192: VERIFIED.**

## 5. Index mapping vs register, cell-by-cell — PARTED

Sampled cell centre vs register `hex_color_sRGB8` at the same row-major index:

| Sampling | MAE/ch | Median |err| | Max |err| | Exact cells | Euclid ≤5 | Euclid ≤10 | Seat-quantized index recovery |
|---|---|---|---|---|---|---|---|
| Centre pixel | 2.374 | 2 | 21 | 66 / 8,192 | 4,666 | 7,829 | 7,325 / 8,192 |
| 3×3 median | 1.742 | 1 | 20 | 122 / 8,192 | 6,321 | 8,147 | 8,018 / 8,192 |
| 5×5 median | **1.150** | 1 | 10 | **279 / 8,192** | 7,855 | 8,190 | **8,184 / 8,192 (99.90%)** |

- Per-channel MAE (5×5 median): R 1.188, G 0.751, B 1.512; biases ≤0.06 — no systematic
  colour shift, only zero-mean compression noise. Worst cell: index 2432 (row 19, col 0),
  sampled #4AC007 vs register #44C500, Euclidean error 10.5 — the maximum over all cells.
  No cell is off by more than 10.5 Euclidean; none is a wrong colour in design terms.
- Seat-quantized recovery (snap each channel to nearest R4/G5/B4 seat value, rebuild
  index): per-channel correct R 8,192/8,192, G 8,186/8,192, B 8,190/8,192; full index
  recovered for 8,184 cells; the 8 failures are off by exactly one seat in one channel
  (G's seats are ~8.2 units apart, so G is the fragile channel, as expected).
- **First / last:** first cell (index 0) sampled #040004, last cell (index 8191) #FEFEFF
  (5×5 median). Exact #000000 occurs 4,530 times in the image (channel-bar starts, cell
  borders) and exact #FFFFFF exactly once — but neither is the sampled corner cell.
  Claim "first #000000, last #FFFFFF": **FAILS exactly, VERIFIED to nearest seat**
  (both corners quantize to the claimed colours).
- Verdict: the mapping design is the register itself — this is not a hue sweep — but as
  delivered it is a *lossy photograph of the register*, not the register. PARTED.

## 6. Channel seats R4 / G5 / B4 — VERIFIED (to JPEG tolerance)

The three bars under the field ("CHANNEL SEATS · R4 · G5 · B4") were located
(y≈1528–1567, 1592–1629, 1654–1691) and fitted segment-by-segment:

| Bar | Segments | Sampled sequence | Exact | Max err | Seat-quantized | Monotonic |
|---|---|---|---|---|---|---|
| R4 | 16 | #000000, #100000, #220000, …, #FE0000 | 7/16 | 1 | 16/16 | yes |
| G5 | 32 | #000000, #010800, #001000, …, #00FF01 | 17/32 | 1 | 32/32 | yes |
| B4 | 16 | #000000, #010011, #000022, …, #0000FE | 5/16 | 1 | 16/16 | yes |

Segment counts 16 / 32 / 16 and the seat values (R,B step 17; G = round(G5×255/31))
are correct; every sampled segment is within 1 unit of its exact seat colour.
In the grid itself the same seats govern (§5: R seats recovered 8,192/8,192).
**R4/G5/B4 claims: VERIFIED** (exactness limited only by the JPEG encoding, §2).

## 7. Comparison with house corrected plate

| Property | Reseated (uploaded) | House corrected |
|---|---|---|
| True format | JPEG (JFIF) in a `.png` name | PNG (`89504e47…`) |
| Dimensions | 1638 × 2048 | 2400 × 3000 |
| Distinct colours, whole image | 941,816 | 21,519 (field + text/frame antialiasing) |
| Field geometry | 128×64, pitch ≈10.24×15.02 px, resampled | 128×64, pitch 15×17 px, field box (240,980)–(2160,2068) |
| Field distinct colours | 930,429 in crop; 8,192 distinct centres | **8,192 exact in crop** |
| Cell centres exact vs register | 279 / 8,192 (5×5 median) | **8,192 / 8,192**; every cell uniformly filled (8,192/8,192) |
| First / last cell | #040004 / #FEFEFF | **#000000 / #FFFFFF exact** |
| Register colours present exactly | 1,929 / 8,192 | **8,192 / 8,192** |
| Channel-seat bars | Present, 16/32/16, within 1 unit | Not present (formula printed instead) |
| Raw 128×64 companion | None | `8192_Codons_Colovrs_Plate_128x64.png`: 128×64, 8,192 distinct, 8,192/8,192 exact row-major |

The two plates agree in design (same register, same row-major 128×64 field, same
R4|G5|B4 seats). They part only in encoding: the house plate is enumerable proof
(crop it and count 8,192); the reseated plate is the same proof after lossy compression.

## 8. Gate, reasoning, proof, lift

**Gate:** the reseated file cannot be seated as *the* register plate / exact-colour proof
in its delivered form. It may be seated as a visual plate whose design is verified.

- **Reasoning:** a register plate's claim is enumerability — crop the field, count 8,192
  exact colours, read cell *i* = register row *i*. JPEG quantization + 4:2:0 chroma
  subsampling + horizontal resampling perturb every cell (MAE 1.15/ch, max Euclidean 10.5),
  so enumeration yields 930,429 field colours and only 279 exact cells.
- **Proof:** §2 (JFIF magic, sampling factor), §3 (counts), §5 (cell-by-cell table).
  Falsifier: a byte-level check showing PNG magic, or a recount finding 8,192 exact field
  colours — either would vacate this gate. Neither holds for the delivered bytes
  (SHA-256 in §1).
- **Lift:** re-export the same plate losslessly — true PNG (or any lossless format), no
  resize, integer cell pitch — ideally with a raw 128×64 companion field as the house
  plate ships. On receipt, re-run §3/§5: expected distinct field colours 8,192 exact,
  centres 8,192/8,192, corners #000000/#FFFFFF. Nothing in the design needs to change;
  the bars, geometry, mapping, and seats are already correct.

## 9. Verdict table

| Claim | Verdict |
|---|---|
| File is a PNG | **FAILS** — JPEG/JFIF, 1638×2048, 4:2:0 |
| 128 × 64 field = 8,192 cells | **VERIFIED** |
| Row-major index mapping to register | **PARTED** — design exact, pixels lossy (MAE 1.15/ch; 8,184/8,192 indices recoverable) |
| 8,192 distinct colours | **FAILS** exact (941,816 whole / 930,429 field); **VERIFIED** at cell-centre level (8,192 distinct centres) |
| First #000000 / last #FFFFFF | **FAILS** exact (#040004 / #FEFEFF); nearest-seat correct |
| Channel seats R4=16, G5=32, B4=16 | **VERIFIED** (bars + grid, within 1 unit / seat recovery) |
| Improvement over original sealed Plate III (2,878-colour hue sweep) | **VERIFIED** — reseat is the register design, not a sweep |
| Seated as exact register proof | **NOT-SEATED** pending lossless re-export (§8 lift) |

Sealed repo `~/workspace/Tritonal-Enclave-MAGVS` was read only; `git status` clean,
register CSV hash in §1. Nothing pushed, nothing announced.
