# GARBLE REPAIR B — Plates IV, V, VI: Exact Replacement Text for Patching the Original Art

**Order (Johnathan 'Qasparr' Monroe, 2026-12-23):** "fix the garble dont just fail it, can we repair them?"
**Answer: yes.** Every fault below is repaired **in place on the original art** — cover-patch the
garbled block with a matched dark plate patch and typeset the proofed replacement over it; for
drawn-count faults, the minimal overlay (clone/swap/respace inside the existing panel) is named.
No schematic redraw of any plate. No image edited by this slice; this file is the patch sheet.

**Sources:** `plates/SOURCE-IV-CIRCLE.webp`, `plates/SOURCE-V-AXONEME.webp`,
`plates/SOURCE-VI-PAVORE.webp` (each 1296×1616), viewed full + PIL crops enlarged 2×.
Prior court: `research/SLICE-B.md` (seats B-01…B-39) — this sheet converts every FAILS / PARTED /
garble seat into patch text, and adds garble found on this pass (marked ★ NEW).

**Coordinates:** `(x0, y0, x1, y1)` in **percent of width / height**, tight around the garbled
block, origin top-left. Read off the crops; tolerance ±1.5% — the patcher re-registers each box
on the full-res file before cutting. Pixel box = (% × 1296/100, % × 1616/100).

**Kinds:** `TEXT` glyph/word garble · `NUM` wrong/stale number · `FALSE-EQ` printed equality that
is arithmetically false · `DRAWN` drawn count/order contradicts its caption (overlay repair) ·
`TEMPLATE` plate-number / year / footer / ARR form · `HOLD` unseated claim — replacement given is
the honest patch if the founder does not seat the claim; seating it is his pen, one line either way.

**Proof spine (recomputed, exact):** 9×910+2 = 8192 · 910×6 = 5,460 · 9×5,460 = **49,140**,
49,140+12 central = **49,152** · 910×3 = 2,730 bases · 864 = 9×96 = 36×24 · 8×96 = 768 ·
432×√2 = 610.940259 (611 is rounding, print ≈ or 610.94) · PAVORE 16+1+22+15+18+5 = **77**
(printed addends sum to 72) · FORTYFOUR = 144 · IV = F–A–C in C major.

**Canonical ARR (SP-ARR-001 v1.2), to replace every footer invocation, two lines byte-exact:**
> All Rights Reserved without Prejudice.
> Under the Authority of the Living Man, standing in his Reservation.

---

## Plate IV — SOURCE-IV-CIRCLE ("Magickal Circle of Transformation") — 24 patches

| # | Location % (x0,y0,x1,y1) | Garbled as printed | Proofed replacement (exact, fits box) | Kind |
|---|---|---|---|---|
| IV-01 | (4.5, 10.3, 15.5, 11.6) | `PLATE VII — OBSIDIAN` | `PLATE IV — OBSIDIAN` | TEMPLATE |
| IV-02 | (83.5, 10.3, 97, 11.6) | `REVISION No. VII / 8192` | `REVISION No. IV / 8192` | TEMPLATE |
| IV-03 | (80, 97.2, 97, 98.4) | `FIG. VII — 8192 → 49,152` | `FIG. IV — 8192 → 49,152` | TEMPLATE |
| IV-04 ★ | (46.5, 6.8, 50.5, 8.6) | small `OF` centred under `MAGICKAL CIRCLE OF` (title reads "…CIRCLE OF / OF TRANSFORMATION") | *(blank patch — delete the small OF; title then reads MAGICKAL CIRCLE OF TRANSFORMATION)* | TEXT |
| IV-05 | (33, 12.3, 68, 13.8) | `8192 CODONS TO 49,152 BIT — 49.152 MHz` | `8192 CODONS — 49,152 BIT TOTAL` (MHz is unseated, B-08; if founder seats a clock, instead: `8192 CODONS — 49,152 BIT · 1 ms FRAME @ 49.152 MHz`) | HOLD |
| IV-06 | (13.5, 15.2, 27, 17.5) | `OUTER RING — 64 CODON TYPES / EACH 5.625°` over a ring of ~41 tokens with duplicates (IV-07) | `64 CODON TYPES IN KEY / EACH 5.625° · RING: SAMPLE ARC` (honest minimal patch; full repair = IV-07 overlay) | DRAWN |
| IV-07 | ring band (11, 14, 89, 72) | Duplicate tokens: AAA×2, ACU×4, AGC×2, AGG×2, AUC×2, CCC×3, GAC×2, GCA×2, GCC×2; `AUO` (O is not a base); drop colours inconsistent with key (e.g. GGG red, GCA red, AUC blue) | Relabel duplicates in place, clockwise, recolouring each drop to its **first base** per key (A green · C blue · G gold · U red): AAA#2→`AUA`, ACU#2→`AUU`, ACU#3→`CAA`, ACU#4→`CAC`, AGC#2→`CAG`, AGG#2→`CAU`, AUC#2→`CCA`, CCC#2→`CCG`, CCC#3→`CCU`, GAC#2→`CGA`, GCA#2→`CGC`, GCC#2→`CGG`, AUO→`CGU`. Every token then distinct. **Full repair (preferred if 64-on-ring is wanted):** overlay 64 machine-placed labels at 5.625° steps around the existing ring band, first-base blocks A/C/G/U × 16, drops recoloured by first base — art, flows and orbs untouched; then IV-06 keeps its original wording. | DRAWN |
| IV-08 | (63, 19.5, 82, 24) arc text | `384 BIT — 64 CODONS × 6 BIT PER SET…` (trailing garble) | `384 BIT — 64 CODONS × 6 BIT` | TEXT |
| IV-09 | (70, 61, 82, 66.5) arc text | `49 BIT — 6 CODONS` (false: 6 codons = 36 bit) | `384 BIT — 64 CODONS` | FALSE-EQ |
| IV-10 | (13, 38, 17.5, 57) left arc microtext | illegible glyph string `…384 BIT COD…2…` | `128 SETS × 64 CODONS = 8192` (rotated along arc, matching right-arc style) | TEXT |
| IV-11 ★ | centre tube ring (40, 36, 61, 52) | **12** gold outer tubes drawn around the central pair (clock positions), captioned `9+2 AXONEME` — drawn 12+2, not 9+2 (SLICE-B missed this; count verified on crop) | Minimal overlay: paste a corrected 9-tube ring (clone one existing tube, rotate copies at 40° steps) over the tube-ring disc only, keeping centre pair, glow and orbs. Do **not** relabel to 12+2 — 9×910+2 is the spine. | DRAWN |
| IV-12 | nine orbs, e.g. (46, 25.5, 54, 30.5) and 8 mates | gibberish micro-labels `HI / 13 / IH / BL…` on each doublet orb | `D1`…`D9` clockwise from top orb, one per orb | TEXT |
| IV-13 | (39, 57.5, 62, 62.5) | `CENTRAL PAIR — 2 ANCIENT CODONS / TWO CENTRAL POINTS` ("ancient" unseated, codons unnamed, B-10) | `CENTRAL PAIR — 2 CODONS · 12 BIT / TWO CENTRAL POINTS` (if founder names the two codons, insert them here) | HOLD |
| IV-14 | (3, 29.5, 12, 31) | `♂VECTOR • HEAT • MOTION` (stray glyph) | `VECTOR • HEAT • MOTION` | TEXT |
| IV-15 | (78.5, 66, 81, 76) vertical axis text | `TRANSFORMATION / 001752 MHz` (rotated garble) | `TRANSFORMATION` only (drop the MHz garble; cf. IV-05) | TEXT |
| IV-16 | (85, 75.5, 94, 77) | `49.152 MHz` under waveform | `49,152 BIT FRAME` (or `1 ms @ 49.152 MHz` if clock seated, IV-05) | HOLD |
| IV-17 | (42, 88.5, 66, 90) core box | `SCALAR: 432 ROOT • 611 TRITONE • 864 OCTAVE` | `SCALAR: 432 ROOT • 610.94 TRITONE • 864 OCTAVE` | NUM |
| IV-18 ★ | (59, 86, 72, 89.5) core box brace | `{ D1 • D2 • D2 •···• D9 }` (D2 twice) | `{ D1 • D2 • D3 •···• D9 }` | TEXT |
| IV-19 | (76, 90.5, 97, 93.5) base-key foot | `NODE LATTICE: 0 THROUGH 12 / WITH 13 ANCHOR / EXYNOS 1330` (unseated, anchor count ambiguous, B-13) | `NODES 0–12 · ANCHOR = 13th SEAT` and delete `EXYNOS 1330` line — or founder seats EXYNOS/1330 with definition and it stays. Note 11³ = 1331 ≠ 1330 (VI-13); resolve together. | HOLD |
| IV-20 | (28.5, 93.8, 74, 96.2) footer | `Under the Authority of the Living Man, Standing in HIS Reservation. All Rights Reserved, without Prejudice. / (R) Greek Proof(s) for Sovereignty, The 31³ Law in Twelve Tongues (C) 2027 Bleats Publishing Group -ARR` | Line 1–2 canonical ARR (head of this file). Line 3: `© 2026 Bleats Publishing Group — ARR` (2027→2026; Greek-proof/31³ claim deleted unless the proof is printed on the face or founder seats 31³ = 29,791 — then restore that clause with © 2026). | TEMPLATE |
| IV-21 | (33, 97.2, 52, 98.4) | `SCIENTIFIK ILLVMINISM` (K undeclared; header prints SCIENTIFIC) | `SCIENTIFIC ILLVMINISM` | TEXT |
| IV-22 | (3.5, 81, 23, 93) Expansion box drops | 8-codon row ~8 drops, 64-codon row ~12 drops (counts schematic, unlabelled) | Add micro-caption at box foot: `drops schematic — not to count` (numbers in box are all exact, B-04; no other change) | DRAWN |
| IV-23 | (31.5, 83, 41, 92) core-box mini icon | 12 outer tubes + 5 centre dots in the mini 9+2 icon | Overlay corrected mini icon: 9 tubes at 40° + 2 centre dots (clone from IV-11 repair, scaled) | DRAWN |
| IV-24 | (76, 80.5, 97, 82.5) | `BASE COLOUR KEY — 64 TYPES` | Keep **only if** IV-07 full overlay is done; with minimal IV-06 patch change to `BASE COLOUR KEY — 4 BASES · 64 TYPES IN KEY` | DRAWN |

**Stands untouched on IV:** 9×910+2, 5,460/doublet, 12-bit central, expansion chain, 128×64,
7+6=13 address, Mars/Pallor gates, base key A/C/G/U colours.

---

## Plate V — SOURCE-V-AXONEME ("Axoneme 9+2") — 21 patches

| # | Location % (x0,y0,x1,y1) | Garbled as printed | Proofed replacement (exact, fits box) | Kind |
|---|---|---|---|---|
| V-01 | (12, 2.8, 36, 4.2) | `MAGVS TEACHER'S REVISION PLATE` (no plate numeral on face) | `MAGVS TEACHER'S REVISION PLATE · PLATE V` | TEMPLATE |
| V-02 | (24, 11.3, 76, 12.8) | `AXONEME OF THAT SCALE — 49,152 BIT • 49.152 MHz` | `AXONEME OF THAT SCALE — 49,152 BIT TOTAL` (MHz HOLD as IV-05) | HOLD |
| V-03 | (1.5, 24.5, 13, 27.5) | `8-TUBULE: / 10 protofilaments` | `B-TUBULE: / 10 protofilaments` | TEXT |
| V-04 ★ | transverse disc (9, 16.5, 50, 55) | **12 outer doublets** drawn (clock spacing) under `OUTER DOUBLET MICROTUBULE x9` / `TRANSVERSE SECTION — 9+2 ARRANGEMENT` — drawn 12+2 (SLICE-B B-15 said nine correctly drawn; recount on crop: 12) | Minimal overlay: paste corrected disc inside the existing rim — clone one drawn doublet, place 9 copies at 40° steps, keep central pair, spokes, rim and all labels. Caption then true. | DRAWN |
| V-05 | channel row (60.5, 46.5, 84.5, 56.5) | Eight tubes numbered `1 2 3 4 5 6 8 9` — **channel 7 missing**, one tube short (B-15) | Minimal overlay: respace the row strip — clone tube 6 as tube 7, set nine tubes evenly across (60.5–84.5), numerals `1 2 3 4 5 6 7 8 9`. Streams above untouched; tube feet land under the same four colour flows. | DRAWN |
| V-06 | (86, 43.5, 96.5, 56) stat block | Stale 126-layer: `9 CHANNELS / 192 CODONS / 9 COUBLETS / 14 CODONS PER DOUBLET / 42 BASES PER DOUBLET / 54 BIT PER CHANNEL` (B-16: 192, 14, 42, 54 all false under the 8192 design; 54 false under every layer) | Whole-block replacement, same line count: `9 CHANNELS` / `910 CODONS` / `9 DOUBLETS` / `910 CODONS PER DOUBLET`→ shorten `PER DOUBLET: 910` / `2,730 BASES PER DOUBLET` / `5,460 BIT PER CHANNEL`. Typeset: `9 CHANNELS · 9 DOUBLETS` / `910 CODONS PER DOUBLET` / `2,730 BASES PER DOUBLET` / `5,460 BIT PER CHANNEL` / `+2 CENTRAL · 12 BIT` | NUM |
| V-07 | (79, 52.5, 84.5, 56) | gibberish microtext block under tubes 8–9 | *(blank patch — delete; or micro-caption `910 × 9 + 2 = 8192`)* | TEXT |
| V-08 | (61, 56.8, 84, 58.3) | `49,152 BIT TOTAL = 9 × 5,460 BIT` — **false equality** (9×5,460 = 49,140; central 12 dropped, B-17) | `49,152 BIT TOTAL = 9 × 5,460 + 12 CENTRAL` | FALSE-EQ |
| V-09 | (38.5, 79.5, 47, 81.8) | dimension `754 nm` under a panel titled `864 nm SEGMENT` (B-18; 754 is no multiple of 96 or 24) | `864 nm` — **but see V-10**: only 8 repeat capsules are drawn, so pair with V-10 overlay; if overlay declined, honest patch is `768 nm = 8 × 96 nm SHOWN` and title (V-11) changes instead. | NUM |
| V-10 ★ | longitudinal strip (15.5, 64.5, 88, 77.5) | 8 repeat capsules drawn for `864 nm = 9 × 96 nm REPEATS` | Minimal overlay: clone one capsule, compress strip to 88% width, set **9 capsules** evenly inside the same frame; dimension line then spans 9×96 = 864 nm and V-09 = `864 nm` stands. (Fallback honest-caption road in V-09.) | DRAWN |
| V-11 | (4, 60.3, 37, 62) | `LONGITUDINAL VIEW — 864 nm SEGMENT` | Keep with V-10 overlay. Fallback: `LONGITUDINAL VIEW — 768 nm SHOWN · 864 nm = 9 REPEATS` | DRAWN |
| V-12 ★ | (71.5, 80.3, 95, 83.5) side box | `864 nm = 36 × × 24 nm DYNEIN STEPS` (double ×) | `864 nm = 36 × 24 nm DYNEIN STEPS` | TEXT |
| V-13 | (8.5, 65.5, 13, 76.5) left inset | garbled micro-diagram + illegible microtext beside `96 nm` bracket; bracket spans the diameter, not a repeat length | Blank-patch the micro-diagram; keep `96 nm REPEAT / radial spoke / dynein periodicity` and add under it: `repeat along shaft →` with the arrow horizontal. Delete the vertical `96 nm` bracket labels. | TEXT |
| V-14 | (33, 62.5, 50, 65) | `24 nm DYNEIN / outer dynein arm spacing` with bracket spanning ~one capsule width (≠24 nm at drawing scale) | Keep text; shrink bracket to ¼ capsule width (24 = 96/4) over one dynein feather pair. Text-only fallback: `24 nm DYNEIN STEP (schematic)` | DRAWN |
| V-15 | (39.5, 84.8, 62.5, 93.5) Scale Mapping inner box | Whole box garbled/mispaired: `5,460 bit /hannel / 49,152 bit hannel`, `49.152 Mz carrier`, `611 … Tritone`, `128 by 64`, `EXYNOS … 1330`, leader dots misaligned (B-23) | Whole-box replacement, 10 rows, fits box: `8192 codons — 910/doublet + 2 central` / `2,730 bases — per doublet` / `5,460 bit — per channel` / `49,140 + 12 = 49,152 bit total` / `Scalar 432 Root` / `610.94 Tritone` / `864 Octave` / `Vector — Mars to Pallor` / `Matrix 128 × 64` / `7 bit frame + 6 bit codon = 13 bit`. (Nodes/EXYNOS rows deleted per IV-19 HOLD; MHz row deleted per V-02.) | TEXT |
| V-16 | (18, 56.3, 42, 57.8) | `TRANSVERSE SECTION — 9+2 ARRANGEMENT` | Keep **only after** V-04 overlay (then true). No text change. | DRAWN |
| V-17 | (46, 18, 56, 23) | `CENTRAL PAIR / 2 singlets • / 13 protofilaments / each` | `CENTRAL PAIR / 2 singlets · / 13 protofilaments / each` (bullet placement only — optional) | TEXT |
| V-18 | (61.5, 14.5, 96, 16) | `A • C • G • U FLOW INTO NINE CHANNELS` over 8 tubes | Keep after V-05 overlay (then true). No text change. | DRAWN |
| V-19 | (14, 94.8, 88, 98.3) footer | `Under the Authority of the Living Man, Standing in HIS Reservation. All Rights Reserved, without Prejudice. (R) / Greek Proof(s) for Sovereignty, The 31³ Law in Twelve Tongues (C) 2027 Bleats Publishing Group -ARR` | Canonical ARR two lines (head of file) + `© 2026 Bleats Publishing Group — ARR` (Greek/31³ HOLD as IV-20) | TEMPLATE |
| V-20 | (2, 8.3, 38, 10) header | `8192 CODONS — 910 PER DOUBLET + 2 CENTRAL — 5,460 BIT PER CHANNEL` | Stands — exact. Listed so patcher does not touch it. | — |
| V-21 ★ | (86, 43.5, 96.5, 45) in V-06 block | `9 COUBLETS` | Covered by V-06 replacement (`9 DOUBLETS`) — named separately so it is not missed if block is patched line-by-line | TEXT |

**Stands untouched on V:** protofilament account 207+26=233, diameter ~250 nm, 96/24 nm
periodicities as numbers, function box, base colours, header account.

---

## Plate VI — SOURCE-VI-PAVORE ("44 FOVR PAVORE / Accordion IV") — 23 patches

*Note: `ACCORDION IV` and chord `IV` are the subdominant, not the plate number — they stay.
Only plate-number seats change IV→VI.*

| # | Location % (x0,y0,x1,y1) | Garbled as printed | Proofed replacement (exact, fits box) | Kind |
|---|---|---|---|---|
| VI-01 | (10, 93.3, 29, 94.8) | `PLATE IV • FOVR • REVISION` | `PLATE VI • FOVR • REVISION` | TEMPLATE |
| VI-02 | (95.3, 6, 97.3, 21) right margin, vertical | `DOCTRINA • REVISIO • FAVORE • IV` (FAVORE for PAVORE; IV for VI) | `DOCTRINA • REVISIO • PAVORE • VI` | TEXT |
| VI-03 | (74, 93.3, 91, 94.8) | `FAVORE • MMXXIV` (2024, against ©2027 on same face) | `PAVORE • MMXXVI` | TEMPLATE |
| VI-04 | (66.5, 74.5, 84, 76.3) | `16+1+22+15+15+3 = 77` — **false**: left side = 72 (R printed 15, E printed 3; B-27) | `16+1+22+15+18+5 = 77` | FALSE-EQ |
| VI-05 | (12.5, 77.3, 24.5, 78.8) | `ROOT • THIRD • CIFTH` | `ROOT • THIRD • FIFTH` | TEXT |
| VI-06 | (68, 65.8, 84, 67.5) | `NUMEROLOGY — AIZ26` (1 rendered I) | `NUMEROLOGY — A1Z26` | TEXT |
| VI-07 | (14.5, 21.5, 19.5, 25) bellows label 3 | `3 / BELLOWS / ♀-glyph` (FOLDS missing, garbled glyph) | `3 / BELLOWS / FOLDS` (match labels 1, 2, 4) | TEXT |
| VI-08 | (2.5, 21.5, 24, 25) labels 1–4 vs chord box `12 folds` | Four folds numbered; 12 claimed; pleats drawn unnumbered (B-36) | Add micro-caption under label row: `FOLDS 1–4 OF 12 SHOWN` (fits (2.5, 25, 24, 26.2) over accordion top edge) | DRAWN |
| VI-09 | (40, 79.8, 57, 81.3) etymology foot | `NEW DESIGN — ACCOUNT` (truncated; account of what never stated) | `NEW DESIGN — ACCOUNTED ABOVE` — or, if it was meant as the 8192 account: `8192 ACCOUNT — 9 × 910 + 2` (fits, and is exact). Patcher uses the second unless founder rules otherwise. | TEXT |
| VI-10 | (60, 85.3, 72, 87.3) over G panel | `MATRIX / honnetz` and `EXYNOS` floating over the Stradella panels | `MATRIX / TONNETZ` ; delete `EXYNOS` (HOLD, IV-19) or move it to chord box if seated | TEXT |
| VI-11 | Stradella panels (19.5, 85, 81, 92.5) | Panels ordered `C MAJOR TONIC | F SUBDOMINANT | G DOMINANT` — Stradella fifth-order is **F–C–G** (B-33); 2 button rows for a 6-row system; `I` over C panel, `IV` over F panel, no `V` over G; stray `C` glyph over G panel; `F` button letter inside F panel, `G` at far right of G panel | Minimal overlay: **swap the C and F panel blocks** (cut-paste with their captions and I/IV markers) → order `F SUBDOMINANT (IV) | C MAJOR TONIC (I) | G DOMINANT (V)`; add `V` marker over G panel matching I/IV style; blank the stray `C` glyph; add micro-caption under panels: `SCHEMATIC — 2 OF 6 STRADELLA ROWS` at (38, 92.5, 62, 93.5). Claim text `I • IV • V ARE ADJACENT` then true as drawn. | DRAWN |
| VI-12 | (21, 84, 27, 86.3) | `432 Root / 611 Tritone` | `432 Root / 610.94 Tritone` | NUM |
| VI-13 | (27.5, 68.5, 36.5, 74) chord-box right column | `144 BPM, 12 folds / 11³ folded / 13 Anchor / Nodes 0 through 12` (unseated parameters, B-35; 11³=1331 vs EXYNOS 1330) | `144 = 12² · 12 folds` / `11³ = 1331 folded` / `13th seat = Anchor` / `Nodes 0 through 12` — every line then exact as printed; BPM returns only if founder seats it as a tempo. | HOLD |
| VI-14 | (27.5, 74, 36.5, 79.5) | `Tonvs I Purpura / Tonvs II Avrvm / Tonvs III Viridis` — pitch-C purple collides with base-C blue (B-14); F and C both purple in chord diagram | Keep Latin dress; add disambiguator line under chord: `pitch colours ≠ base colours` at (12, 79.8, 25, 81), and recolour chord-diagram C (letter + dot) blue to match base key, F gold, A green. Tonvs lines then read I=F gold… — patcher recolours Tonvs I swatch gold, II green (A), III blue (C) to match, or deletes colour words: `Tonvs I · II · III — F · A · C`. Second form preferred, fits box. | TEXT |
| VI-15 | (11, 69.5, 25, 72) chord letters | `IV = F A C` with C purple | Recolour C blue (see VI-14); text unchanged | DRAWN |
| VI-16 | (48.5, 46, 56, 50) hexagon corner | `IV` at corner **and** `IV` again above C hexagon, `ONE CORNER • MEETING POINT` | Delete the second `IV` (keep corner IV + caption) | TEXT |
| VI-17 | (76, 31, 88, 48) reed plate stamps | stamped micro-garble on reed plate (`SCREW??`, `0.7`-like glyphs) | Blank-patch stamps to plain brushed metal (clone plate texture); `screw` labels stand | TEXT |
| VI-18 | (71, 24.5, 96, 62) free-reed panel | 3 `screw` labels for 6+ screws drawn | Add 3 matching `screw` leader labels to unlabelled screws, or caption `screws (3 of 6 labelled)` under panel title. Caption preferred (one patch). | DRAWN |
| VI-19 | (2.5, 65.8, 10.5, 80.5) chord-box left column | `4 bases / 3 positions / 6 bits per codon / 64 codon types / 128 × 64 = 8192 / 24,576 bases / 49,152 bit / 7 bit frame + 6 bit codon = 13 bit` | Stands — all exact. Listed so patcher does not touch it. | — |
| VI-20 | (66.5, 68.5, 84, 73) | `FORTYFOUR / 6+15+18+20+25+6+15+21+18 = 144` | Stands — exact (U=21, English dress, B-28). Optional micro-note: `English dress, U=21`. | — |
| VI-21 | (11, 94.8, 89, 98.3) footer | `Under the Authority of the Living Man, Standing in HIS Reservation. All Rights Reserved, without Prejudice. (R) Greek Proof(s) for Sovereignty, / The 31³ Law in Twelve Tongues (C) 2027 Bleats Publishing Group -ARR` | Canonical ARR two lines (head of file) + `© 2026 Bleats Publishing Group — ARR` (Greek/31³ HOLD as IV-20) | TEMPLATE |
| VI-22 | (4.5, 3.5, 13.5, 11) top-left seal | seal microtext garbled (`LEX STELLARRVM FAMILIA` ring partly illegible, centre glyphs) | Overlay clean seal: ring text `LEX STELLARRVM · FAMILIA ·`, centre `L ✦ F` — or blank microtext ring, keep star geometry. | TEXT |
| VI-23 | (34, 18.3, 66, 19.8) | `8192 CODONS, SCALAR VECTOR MATRIX ENCLAVE` | Stands as title claim; wiring to Trifolded core is B-38 founder seat, not garble. No patch. | HOLD |

**Stands untouched on VI:** FORTYFOUR 144 + addends, PAVORE 77 total, 44=4×11, 144=12²,
77=7×11, IV=F–A–C, hexagon labels F ROOT / A THIRD / C FIFTH, etymology gloss, tremor panel.

---

## Patch order (do in this sequence; each plate independent)

1. **False equalities first** (quotable errors): VI-04, V-08, IV-09.
2. **Stale/missing counts**: V-06 (+V-21), V-05, V-04, IV-11, IV-23, V-09+V-10, IV-06+IV-07.
3. **Word garble**: V-03, VI-05, VI-02, VI-07, VI-10, IV-04, IV-18, IV-21, V-07, V-12, V-13, VI-09, VI-17, VI-22, IV-08, IV-10, IV-12, IV-14, IV-15, VI-06, VI-16.
4. **Rounding**: IV-17, VI-12, V-15 (610.94 everywhere; never bare 611).
5. **Order/schematic honesty**: VI-11, VI-08, IV-22, V-14, VI-14/15, VI-18.
6. **Template**: IV-01/02/03, V-01, VI-01/03, footers IV-20 / V-19 / VI-21 (canonical ARR + © 2026).
7. **HOLD seats — founder pen, patch text ready either way**: MHz clock (IV-05/16, V-02),
   EXYNOS 1330 + node lattice (IV-19, V-15, VI-10, VI-13), central codons named or not (IV-13),
   144 BPM (VI-13), Greek-proof/31³ footer clause (IV-20, V-19, VI-21), Trifolded wiring (VI-23, B-38).

## Counts

| Plate | Patches | of which DRAWN overlay | FALSE-EQ | HOLD |
|---|---|---|---|---|
| IV Circle | 24 | 6 | 1 | 4 |
| V Axoneme | 21 | 6 | 1 | 2 |
| VI Pavore | 23 | 5 | 1 | 3 |
| **Total** | **68** | **17** | **3** | **9** |

★ NEW beyond SLICE-B: IV-04 (duplicate OF), IV-11 + IV-23 + V-04 (**12 outer tubes/doublets
drawn, not 9** — the largest drawn-count fault in the slice), IV-18 (D2 twice), V-10 (8 capsules,
not 9 repeats), V-12 (36 × × 24), V-13, V-21 named, VI-17, VI-18, VI-22.
SLICE-B correction owned here: B-15's "transverse section (nine outer doublets correctly drawn)"
is wrong — twelve are drawn (V-04).

*Patch sheet only. No image edited, nothing announced, nothing pushed.*
