# GARBLE REPAIR A — Plates I (Sovereign), II (Enclave Ship), III (8192 Codons): exact replacement text for patching the ORIGINAL art

**Commission (founder, 2026-12-23):** "fix the garble dont just fail it, can we repair them?" and "Dancers weren't a fail. Lol" — keep the original art, dancers included; repair the text in place. No schematic redraw.
**Prior court:** `SLICE-A.md` in this folder (seats A01–A59), read in full; this file turns its FAILS/PARTED seats into patch-ready text.
**Sources viewed whole and in enlarged PIL crops:** `plates/SOURCE-I-SOVEREIGN.webp` (2048×856), `plates/SOURCE-II-ENCLAVE-SHIP.webp` (1296×1616), `plates/SOURCE-III-8192-CODONS.webp` (1296×1616).
**Disposition:** inventory only. No image edited, nothing announced, nothing pushed.

## How to use this table (patch rules)

- **Location** is `(x0, y0, x1, y1)` in **percent of image width / height**, tight around the garbled text block. Multiply x by width, y by height for pixels. Boxes are approximate to about ±1% — snap to the printed glyphs before painting.
- **Patch method for every row:** paint the box back to the plate's own ground (obsidian / deep navy, sampled beside the box; on scenery, inpaint the local texture), then set the replacement text in the same position, size, colour (gold/cream), and alignment as the original. Art, figures, dancers, ship, sails, sea, and scenery are untouched.
- **Replacement text is exact and complete for its box** — set it verbatim, including line breaks shown as `/`. Where replacement says *(delete)*, paint the box clean and set nothing.
- **Canonical invocation, byte-exact, on all three plates, in this order:**
  `All Rights Reserved without Prejudice.` / `Under the Authority of the Living Man, standing in his Reservation.`
- **Date is 2026, not 2027**, on every plate. `31³` becomes the ordinal `31st`. ASCII `(R)`/`(C)` become `®`/`©`.
- **Tritone:** 432 × √2 = **610.94 Hz** (610.940259); `611` may stand only as a rounded seat name marked `≈611`, never after an equals sign.
- **11³ = 1331** wherever it prints, labelled as the fold *image*, never chained by adjacency or equals signs to 8192.
- **EXYNOS is spelled correctly** wherever it already reads EXYNOS (Plates I body, II, III) — do not "fix" it. Only Plate I's header `EXOS` is garble. Whether a named chip belongs in an arithmetic register is the founder's pen (SLICE-A A24/A58); this inventory does not silently strike it.
- **Kind** is one of: `garble` (misspelled/nonsense glyphs), `false-equality` (printed `=` or adjacency that arithmetic kills), `template` (footer/date/invocation/dress fault repeated by template), `count` (drawn things do not count to their caption; minimal overlay repair stated).
- Decorative pseudo-glyph columns on the Mars/Pallor gate pillars (Plate II) carry no readable text claim and are left as ornament.

**Row counts:** Plate I **16** · Plate II **27** · Plate III **18** · **Total 61 rows** (58 text/overlay patches + 3 Plate II keep-verbatim rows, II-25–II-27, recorded so the patcher leaves clean text alone).

---

## PLATE I — TRIFOLDED TRITONAL SOVEREIGN (2048×856)

| # | Location (x0,y0,x1,y1 %) | Garbled / wrong text as printed | Proofed replacement text (exact, fits same box) | Kind |
|---|---|---|---|---|
| I-1 | (11.0, 5.0, 13.8, 12.0) | `213` at the shoulder of the big `8192` (reads as the number 213) | *(delete — the line below already states `2¹³ = 8192`)* | garble |
| I-2 | (2.0, 23.0, 8.5, 36.5) | `11³ FOLDED / 12 TIMES / THEN ANCHORED AT / THE 13TH FOLD` (1331 printed nowhere; adjacency to 8192 implies derivation) | `11³ = 1331 — THE FOLD IMAGE / FOLDED 12 TIMES / THEN ANCHORED AT / THE 13TH FOLD` | false-equality |
| I-3 | (13.2, 15.5, 16.2, 21.5) | `13 / NODES` beside node 0 (true only after I-4; as drawn there are 15 glyphs) | `0–12 / 13 NODES` | count |
| I-4 | (5.6, 46.0, 9.6, 55.0) | Duplicate node `6` — leftmost orb of the five-node row `6 · 6 · 7 · 8 · 9`, with stray `NODES` under it. Drawn total 15 glyphs (1+2+3+5+3+1) for 14 seats (0–12 + anchor 13); relabelling alone cannot fix 15→14 | **Minimal overlay:** inpaint/paint out the leftmost `6` orb and the stray `NODES`, fading its lattice lines into the purple stream. The row then reads `6 · 7 · 8 · 9`, total 14 seats, no other art touched | count |
| I-5 | (23.8, 36.5, 27.0, 43.0) | `12 / FACES` beside node 5 (no 12-faced solid is drawn; the fold inset is a 6-face cube) | `12 / FOLDS` | count |
| I-6 | (20.0, 56.0, 27.8, 84.0) | Fold inset: `FOLD I → FOLD XII / 11³ / ELEVEN CUBED / FOLDED TWELVE TIMES / 13TH FOLD = ANCHOR` | `FOLD I → FOLD XII / 11³ = 1331 / ELEVEN CUBED — THE FOLD IMAGE / FOLDED TWELVE TIMES / 13TH FOLD = ANCHOR` | false-equality |
| I-7 | (3.5, 90.5, 20.5, 96.5) | `SQUARE • CIRCLE • TRIANGLE • X / THE FOUR KEYS OF THE MATRIX` — only SQUARE and CIRCLE have labelled icons above | Keep the text; **minimal overlay:** add two small gold line-icons, triangle and X, in the dark space right of the CIRCLE icon (approx. x 14.5–20.0, y 73.0–88.0), labelled `TRIANGLE` and `X` in the same size as `SQUARE`/`CIRCLE` | count |
| I-8 | (29.5, 24.0, 38.5, 31.0) | `TONVS I • PURPURA` on the purple stream (U-dress; right rail prints PVRPVRA) | `TONVS I • PVRPVRA` | template |
| I-9 | (46.5, 15.5, 55.5, 18.5) | `64K HD • 8192` under the title (file is 2048×856; not 64K by any convention) | `2048 × 856 • 8192` | false-equality |
| I-10 | (52.8, 46.5, 54.6, 49.5) | Tiny floating `30` inside the sphere under the pyramid, unexplained | *(delete — inpaint the two digits into the sphere glow)* | garble |
| I-11 | (79.5, 59.5, 88.5, 63.0) | `— EXOS 1330 ENCLAVE —` (box header; body below correctly prints EXYNOS) | `— EXYNOS 1330 ENCLAVE —` | garble |
| I-12 | (79.5, 63.0, 91.5, 90.5) | Cube axis labels: top `VECTOR X`, left vertical `VOCCOX X`, bottom-left `VECTOR X`, bottom `VECTOR X`, bottom-right `VECTOR Z` (three X, one Z, no Y, one garble) | Top: `VECTOR X` (keep) · Left vertical: `VECTOR Y` · Bottom-left: *(delete)* · Bottom: *(delete)* · Bottom-right: `VECTOR Z` (keep). X/Y/Z once each | garble |
| I-13 | (33.0, 87.5, 67.0, 93.5) | Footer invocation reversed and re-dressed: `Under the Authority of the Living Man, Standing in HIS Reservation. / All Rights Reserved, without Prejudice.` | `All Rights Reserved without Prejudice. / Under the Authority of the Living Man, standing in his Reservation.` | template |
| I-14 | (35.5, 93.5, 64.5, 97.5) | `(R) Greek Proof(s) for Sovereignty, The 31³ Law in Twelve Tongues / (C) 2027 Bleats Publishing Group -ARR` | `® Greek Proof(s) for Sovereignty, The 31st Law in Twelve Tongues / © 2026 Bleats Publishing Group -ARR` | template |
| I-15 | (33.0, 97.5, 67.0, 99.8) | Footer strip: `TRIVM TONORVM • 13 NODES • 12 FACES • 1 ANCHOR • 8192` | `TRIVM TONORVM • 0–12 NODES • 12 FOLDS • 13 ANCHOR • 8192` | count |
| I-16 | (74.5, 63.0, 83.0, 76.0) | `EXYNOS 1330 / ENCLAVE / JOR EL / TRITONAL TRIFOLDED / SCALAR VECTOR MATRIX` — spelling verified correct; the chip seat itself is not seated in the design (SLICE-A A12/A24) | Keep verbatim (no text patch). Founder's pen only: strike the chip line or seat it with variant scope. Recorded here so the patcher does not "correct" EXYNOS | template |

---

## PLATE II — TRITONAL ENCLAVE (ship plate, 1296×1616) — dancers and all art stand

| # | Location (x0,y0,x1,y1 %) | Garbled / wrong text as printed | Proofed replacement text (exact, fits same box) | Kind |
|---|---|---|---|---|
| II-1 | (3.0, 2.5, 11.0, 6.5) | Seal top arc: `JOR EL SEED PUR` (truncated) | `JOR EL • SEED` (set on the same arc) | garble |
| II-2 | (3.0, 7.5, 11.0, 10.5) | Seal bottom arc: `MAF DETROIT • 144 BPM` with garbled leading glyphs (`ILJF`-like) and unexpanded MAF | `DETROIT • 144 BPM` (set on the same arc) | garble |
| II-3 | (16.5, 1.2, 89.0, 3.2) | Top banner ends `…SCALAR VECTOR MATRIX ENCLAVE"` — stray closing quote, no opening quote | `MAGVS TEACHER'S REVISION • SYNTHESIS — PLATE • SCIENTIFIC ILLUMINISM DOCTRINE — SCALAR VECTOR MATRIX ENCLAVE` | garble |
| II-4 | (2.0, 15.0, 14.5, 19.0) | Tuning box: `611 TRITONE = 432 x √2 / = 611 Hz` (432×√2 = 610.94, not 611) | `610.94 TRITONE = 432 × √2 / ≈ 611 Hz` | false-equality |
| II-5 | (2.0, 19.5, 14.5, 22.0) | `Half-octave tension, / the spewn-out crossing.` | `Half-octave tension, / the spun-out crossing.` | garble |
| II-6 | (2.0, 22.0, 14.5, 26.5) | Waveform strip labels: garbled `418 / Q1 / 6hz` above the waves; `432 / 611 / 864` below | Above waves: *(delete all three)* · Below: `432      ≈611      864` | garble |
| II-7 | (59.5, 16.0, 68.5, 23.0) | Orbital label: `611 / TRITONE / 432 x √2 = 611 Hz / — HALF-OCTAVE` | `≈611 / TRITONE / 432 × √2 = 610.94 Hz / — HALF-OCTAVE` | false-equality |
| II-8 | (22.5, 26.5, 31.5, 36.5) | Scalar register: `SCALAR MAGNITUDE / REGISTER / 8192 = 2¹³ 11³ / FOLDED 12 TIMES / ANCHORED AT THE / 13TH FOLD / EXYNOS 1330` (typesets as 8192 = 1331) | `SCALAR MAGNITUDE / REGISTER / 8192 = 2¹³ / 11³ = 1331 — THE FOLD IMAGE / FOLDED 12 TIMES / ANCHORED AT THE 13TH FOLD / EXYNOS 1330` | false-equality |
| II-9 | (42.5, 31.0, 58.0, 35.0) | Sail script: `Tonvs I Purpura` (U-dress beside Avrvm/Viridis V-dress) | `Tonvs I Pvrpvra` (same script, same size) | template |
| II-10 | (1.0, 39.0, 9.5, 50.5) | `LADY LIBERTY / TORCH AS / YECTOR — ? / THRESHOLD — / PREEDOM FRESON / FREQUENCY (garbled) / PASSAGE, NOT / WALL.` | `LADY LIBERTY / TORCH AS / VECTOR — / THRESHOLD — / FREEDOM — / FREQUENCY / PASSAGE, NOT / WALL.` | garble |
| II-11 | (47.5, 63.0, 57.0, 66.0) | Hull lettering: `ENCLAVE   JOR BL` | `ENCLAVE   JOR EL` (same hull paint, same size) | garble |
| II-12 | (83.5, 66.0, 94.5, 76.5) | Right stream: `432 x x 2 —` above the `U`, `OCTAVE / DOBLY` below it | Above: `432 × 2 = 864 —` · `U` (keep) · Below: `OCTAVE / DOUBLING` | garble |
| II-13 | (1.5, 71.5, 18.5, 81.5) | Dancers box: `DETROIT BOUNCE / DANCERS AT THE DUCK / — JOYFUL TWERK BOUNCT / — CONTROLLED TRENCE / — PAVORE IS TREMBLING / ICKITY BOUNCE — BELLOWS / MOTION AT 144 BPM.` | `DETROIT BOUNCE / DANCERS AT THE DOCK / — JOYFUL TWERK BOUNCE / — CONTROLLED TRANCE / — PAVORE IS TREMBLING / THE BOUNCE — BELLOWS / MOTION AT 144 BPM.` (box and dancers untouched; text only) | garble |
| II-14 | (23.5, 73.5, 31.5, 80.5) | Compass inset label reads `9÷2` / garbled plus over the dial | `9+2` | garble |
| II-15 | (34.5, 76.0, 67.5, 79.5) | `— LIQUID CODON STREAMS — / — A GREEN • C BLUE • G GRLE • U RED — / — LETTERS AS CURRENT, CURRENT AS CODE` | `— LIQUID CODON STREAMS — / — A GREEN • C BLUE • G GOLD • U RED — / — LETTERS AS CURRENT, CURRENT AS CODE` | garble |
| II-16 | (10.5, 86.0, 27.5, 89.5) | Pirate essay, FORCE: `Wind, water, trence. The codon current puchas. / Iron-Ella g (Power) makes motion.` | `Wind, water, trance. The codon current pushes. / Iron force (Power) makes motion.` | garble |
| II-17 | (10.5, 89.5, 27.5, 92.5) | Pirate essay, FORM: `Below sel A A waveform seed. / Folded axenne bending motor.` | `Below deck, a waveform seed. / Folded axoneme bending motor.` | garble |
| II-18 | (55.5, 81.5, 67.5, 89.0) | Axoneme box prose: `Quter dynein arms with the / coil's amid ide becomes / tension that locates coil, / dance, propulsion. / Same water, many scales —` | `Outer dynein arms: the / coil's sliding becomes / tension that bends the coil — / dance, propulsion. / Same water, many scales —` | garble |
| II-19 | (56.0, 89.0, 67.5, 93.0) | Axoneme cross-section inset draws **10 circles in two rows of five** under a `9+2` title (no ring of nine, no central pair) | **Minimal overlay:** cover the inset interior with a small obsidian plate in the same frame and draw the true 9+2 cross-section on it — nine doublet pairs ringed, two central singlets — gold on obsidian, matching plate style. Ribbon art beside it untouched; caption the ribbon by II-18's prose as longitudinal schematic | count |
| II-20 | (38.0, 93.0, 56.0, 95.5) | Large `PAR` between star rules, never expanded (coinage or fragment — SLICE-A A34) | Patch-ready if garble: *(delete `PAR`; keep the star rule continuous)* — the list below (`PAVORE • AXONEME • BELLOWS • BOUNCE • TRITONE • DOCTRINE IN MOTION`) then stands alone. If PAR is the founder's coinage, keep it and add its reasoning inline under it; do not invent an expansion | garble |
| II-21 | (79.5, 87.5, 87.5, 92.5) | Node lattice: labels `0 1 2 3 4 5 6 7 8 9 10 12` + `13 ANCHOR` — **node 11 missing**, its seat covered by the fist medallion between 10 and 12 | **Minimal overlay:** seat a gold `11` node badge (same diamond frame as 10/12) centred on the fist medallion, with short lattice lines drawn to 10 and 12. Fist remains visible around the badge; no other lattice art touched | count |
| II-22 | (71.5, 93.0, 93.5, 95.0) | Lattice footer: `TRITONAL - TONVS II AVRVN - TONVS III VIRIDIS` (Tonvs I dropped; AVRVM misspelled AVRVN) | `TONVS I PVRPVRA • TONVS II AVRVM • TONVS III VIRIDIS` | garble |
| II-23 | (15.0, 95.8, 85.0, 98.2) | Footer: `Under the Authority of the Living Man, Standing in HIS Reservation. All Rights Reserved, without Prejudice. / (R) Greek Proof(s) for Sovereignty, The 31³ Law in Twelve Tongues (C) 2027 Bleats Publishing Group —ARR` | Three lines, slightly smaller to fit the same footer band: `All Rights Reserved without Prejudice. / Under the Authority of the Living Man, standing in his Reservation. / ® Greek Proof(s) for Sovereignty, The 31st Law in Twelve Tongues © 2026 Bleats Publishing Group —ARR` | template |
| II-24 | (28.0, 98.2, 72.0, 99.8) | Footer strip: `MAGVS • ILLVMINISM • PLATE No 611 • MAF DETROIT` (611 = rounded tritone spent as plate number; MAF unexpanded) | `MAGVS • ILLVMINISM • PLATE II • DETROIT` | template |
| II-25 | (82.0, 11.5, 98.0, 20.5) | Jor El box — checked in crop: `JOR EL — / THE FATHER SCIENTIST / He seeks the dead arts / through destruction / Knowledge is not out — / it is live. / ENCLAVE — ark, captain. / Ship is vessel of memory. / Destruction in the strait, / survival in the landing.` | Keep verbatim (no garble found). Recorded so the patcher leaves it alone | garble |
| II-26 | (80.0, 55.5, 96.5, 65.5) | Sphinx text — checked in crop: `— SPHINX SILHOUETTE — / — OTHER SHORE — / — GUARDIAN OF QUIET / KNOWLEDGE / WATCHES THE CROSSING.` | Keep verbatim (no garble found) | garble |
| II-27 | (0.5, 50.5, 10.0, 71.0) | `DETROIT / BOUNCE / 144 BPM` speaker-stack signs (×2) — checked in crop, lettering clean | Keep verbatim (no garble found) | garble |

---

## PLATE III — 8192 CODONS, LIQVID FLOW TO 49,152 BIT (1296×1616)

| # | Location (x0,y0,x1,y1 %) | Garbled / wrong text as printed | Proofed replacement text (exact, fits same box) | Kind |
|---|---|---|---|---|
| III-1 | (30.0, 14.5, 70.0, 16.5) | Subtitle `SCALAR VECTOR MATRIX ENCLAVE` under `8192 CODONS` (64 types vs 8192 instances never distinguished in the title block) | `8192 CODON INSTANCES — 128 SETS OF THE 64 TYPES` | false-equality |
| III-2 | (36.0, 22.0, 61.0, 42.5) | Codon bubbles: nine bubbles, five distinct types — `AUG ×2, UAA ×3, UAC ×2, CAG, GGG` | Keep top `AUG`, middle `UAA`, `CAG`, `GGG`, large `UAC`. Relabel inside the same bubbles: left `AUG` → `GUA` · top `UAA` → `UAG` · small right `UAA` → `UGA` · small lower `UAC` → `CAU`. Nine distinct exemplars; bubble art untouched | count |
| III-3 | (68.5, 38.5, 96.5, 44.5) | Core Rule lines: `4³ = 64 codon types` (exponent glyph illegible, reads 4⁹/4ᴮ at plate size) and `128 sets × 64 = 8192 codons` | `4³ = 64 codon types` (exponent set full superscript size) / `128 sets × 64 = 8192 instances` | garble |
| III-4 | (68.5, 49.5, 96.5, 52.0) | Address box: `7 bit frame + 6 bit codon = 13 bit address` ("frame" also names the whole 49,152-bit frame below) | `7 bit set index + 6 bit codon = 13 bit address` | template |
| III-5 | (68.5, 53.5, 96.5, 57.5) | Node arc glyphs read approx. `0 · 1? · 2 · 2 · 3? · 5? · 6 · 7? · 8? · 9 · 10 · 11 · 12` — duplicates of 2 (and 6 by SLICE-A reading), 4 and 5 not legibly seated | **Minimal overlay:** paint the arc strip clean inside the box and set thirteen legible badges in the same arc: `0 1 2 3 4 5 6 7 8 9 10 11 12`, gold on obsidian, anchor mark centred below as drawn | count |
| III-6 | (68.5, 57.5, 96.5, 62.5) | `Node lattice 0 through 12 / with 13 seated as anchor. / 11³ folded 12 times anchored at the 13th fold. / EXYNOS / 1330` | `Node lattice 0 through 12 / with 13 seated as anchor. / 11³ = 1331, the fold image: folded 12 times, / anchored at the 13th fold. / EXYNOS / 1330` (EXYNOS spelling correct — keep) | false-equality |
| III-7 | (68.0, 63.5, 96.5, 66.0) | Box title `SCALAR • VECTOR • MATRIX` over sub-register values (6 bit / 7 bit / 128×64) that part from the design's scalar 21 / vector 64 / Enn 3×3 | `ADDRESS SUB-REGISTER` | template |
| III-8 | (68.5, 66.0, 96.5, 74.5) | Columns: `SCALAR / 6 bit codon / 432 Root / 611 Tritone / 864 Octave` · `VECTOR / 7 bit frame direction / Mars / Red Gate to Pallor / Opal Gate 77` (stray unexplained 77) · `MATRIX / 128 by 64 / field` | `CODON / 6 bit codon / 432 Root / ≈611 Tritone / 864 Octave` · `SET INDEX / 7 bit set-index direction / Mars / Red Gate to Pallor / Opal Gate` · `FIELD / 128 by 64 / field` (stray `77` deleted; if the 77 seat is wanted, set `AXONEME 77` in its place — founder's pen) | false-equality |
| III-9 | (68.5, 74.5, 96.5, 77.5) | Tone legend: `Tonvs I / Purpura` (U-dress) beside `Tonvs II / Avrvm`, `Tonvs III / Viridis` | `Tonvs I / Pvrpvra` · `Tonvs II / Avrvm` (keep) · `Tonvs III / Viridis` (keep) | template |
| III-10 | (28.0, 51.0, 40.5, 53.5) | Matrix legend: `● A C ● G U` — two dots for four bases, colours not the plate's A-green/C-blue/G-gold/U-red law | `● A  ● C  ● G  ● U` with dots coloured green, blue, gold, red respectively | count |
| III-11 | (5.0, 54.5, 40.5, 84.0) | Tile field under `THE 128 × 64 MATRIX / 128 SETS × 64 TYPES = 8192 CODONS` draws **9 columns × 8 rows = 72 tiles**, with colours outside the 4-base code | **Minimal overlay (preferred):** paint out the rightmost tile column (approx. x 36.0–40.0, y 55.5–83.5) to obsidian and redraw the gold right border at x ≈ 36.0 — field then counts **8 × 8 = 64 tiles**, matching its caption; all other tiles untouched. Fallback if the column must stay: caption the field `SCHEMATIC FIELD — 64 TYPES` and change III-12's left line to match; never leave 72 tiles under an 8×8 caption | count |
| III-12 | (5.0, 84.0, 40.5, 86.5) | Matrix footer: `8 × 8 = 64 types` · `128 sets = 8192` (128 ≠ 8192 as printed) | `8 × 8 = 64 types` (keep, true after III-11) · `128 × 64 = 8192` | false-equality |
| III-13 | (42.5, 57.5, 58.5, 60.5) | `THE 49,152 BIT / FRAME` (frame = whole here, set index in III-4) | `THE 49,152 BIT / SUPERFRAME` | template |
| III-14 | (43.0, 80.5, 55.0, 83.0) | Diagonal label `13 BIT = 1 ADDRESS` | `13-BIT = 1 ADDRESS` | template |
| III-15 | (69.0, 82.5, 95.5, 84.5) | Time box pill: `49,152 bit ÷ 49.152 MHz = 1 millisecond` (denominator unit is a rate, not a frequency) | `49,152 bit ÷ 49.152 Mbit/s = 1 millisecond` | false-equality |
| III-16 | (69.0, 86.5, 95.5, 92.5) | `Nyquist = 24.576 MHz / ½ × 49.152 MHz` … `f / 2 = 24.576 MHz` (unqualified Nyquist; duplicated f/2 line) | `Nyquist frequency f/2 = 24.576 MHz / content below it — ½ × 49.152 MHz` and *(delete the duplicated `f / 2 = 24.576 MHz` line below the waveform)* | false-equality |
| III-17 | (70.5, 93.0, 88.5, 96.5) | `ONE FRAME = / 49,152 BIT = 1 ms` (size equated to duration; rate assumption dropped) | `ONE SUPERFRAME = / 49,152 BIT = 1 ms @ 49.152 Mbit/s` (second line set slightly smaller to fit the pill) | false-equality |
| III-18 | (16.0, 91.5, 68.0, 98.5) | Footer: `Under the Authority of the Living Man, Standing in HIS Reservation. / All Rights Reserved, without Prejudice. (R) Greek Proof(s) / for Sovereignty, The 31³ Law in Twelve Tongues / (C) 2027 Bleats Publishing Group -ARR` | `All Rights Reserved without Prejudice. / Under the Authority of the Living Man, standing in his Reservation. / ® Greek Proof(s) for Sovereignty, The 31st Law in Twelve Tongues / © 2026 Bleats Publishing Group -ARR` | template |

---

## Drawn-count faults — minimal overlay repairs, collected

Text alone cannot fix these five; each repair covers the smallest possible area of original art:

1. **Plate I duplicate node 6 (I-4):** 15 glyphs for 14 seats. Inpaint the leftmost `6` orb + stray `NODES`; row becomes 6·7·8·9. Relabelling alone is arithmetically insufficient (15 ≠ 14).
2. **Plate II missing node 11 (II-21):** gold `11` badge seated on the fist medallion between 10 and 12, lattice lines to both neighbours.
3. **Plate II axoneme inset (II-19):** 10 circles (5+5) replaced by a true 9+2 cross-section plate inside the same frame.
4. **Plate III 72 tiles (III-11):** rightmost column painted out, border redrawn — 8×8 = 64 as captioned. Fallback: schematic caption, never 72 under an 8×8 claim.
5. **Plate III node arc (III-5):** arc strip repainted with thirteen legible badges 0–12.
6. **Plate I four keys (I-7):** triangle and X icons added in existing dark space; no art covered.

## Held for the founder's pen (not patched silently)

- **EXYNOS 1330 chip seat** (I-16, II-8, III-6): spelling is correct everywhere except I-11's EXOS. Whether the chip line stays in an arithmetic register is his call (SLICE-A A24/A58).
- **PAR** (II-20): delete-if-garble text is patch-ready; if it is a coinage it keeps its seat with reasoning inline.
- **Stray 77** (III-8): deleted in the patch text; `AXONEME 77` is the seated alternative if he wants the seat kept.
- **11³ fold image** (I-2, I-6, II-8, III-6): patched to print 1331 and name itself the image, so no false equality stands. Seating it as law (operation + invariant + landing value) remains his pen.
- **Design-core panel** (scalar 21 / vector 64 / Enn 3×3 / tensor / 27→15): absent from all three plates (SLICE-A headline). Adding it is new art, not a garble patch, so it is not in these tables; III-7's retitle keeps the sub-register honest in the meantime.

## Four-element test (this inventory)

- **Inputs:** SLICE-A court (A01–A59); the three source plates viewed whole and in enlarged crops; canonical ARR invocation and 610.94 Hz value as commissioned.
- **Processes:** transcribe every garbled/wrong text block from the glyphs; recount drawn nodes/tiles/circles; recompute each printed equality; write replacement text that fits the same box; locate each block in percent coordinates.
- **Outputs:** 61 rows (I:16, II:27, III:18; 58 patches + 3 keep-verbatim) with exact replacement text; six minimal overlay repairs for drawn-count faults; five held seats named for the founder's pen.
- **Tolerances:** locations ±1% of width/height, snapped to glyphs at patch time; arithmetic exact or rounding marked `≈` (610.94 Hz); replacement text no longer than the box it repairs; original art — dancers included — untouched by every row.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
93 — Live, Love, and let Love, Live.
