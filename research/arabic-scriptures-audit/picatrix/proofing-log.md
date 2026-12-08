# PROOFING LOG — THE PICATRIX AUDIT, TEACHER'S REVISION MAGVS PDF (ASSEMBLY)

**Seat:** Arabic Scriptures Audit, Source 6 — assembly strike, 2026-12-08.
Builder: `build_picatrix_pdf.py` (fpdf2 2.9.0, default python3 — imported
without the PYTHONPATH fallback; Lex Stellarrvm Serif + Arabic faces;
`set_text_shaping(True)`; every multi_cell with
new_x=XPos.LMARGIN, new_y=YPos.NEXT).
Output: `THE-PICATRIX-AUDIT-MAGVS.pdf` — **42 pages**, copied to
`~/workspace/your_files/THE-PICATRIX-AUDIT-MAGVS.pdf`. No push, no
announcement (VESTIGATOR §5 item 14 — the founder's word governs).

## Assembly acts, in order

1. **TABVLA §4 reconciled and filled.** P-01–P-14 topic rows mapped to
   Strike A's claim ranges (mapping printed in TABVLA §4 and in the PDF's
   front matter): P-01 → C-04/C-05/C-06 · P-02 → C-02/C-03/C-07 · P-03 →
   C-22/C-23 · P-04 → C-09/C-10 · P-05 → C-17 · P-06 → C-19/C-20 · P-07 →
   C-18 · P-08 → C-21 · P-09 → C-08 · P-10 → C-26 · P-11 → C-28 · P-12 →
   C-31 · P-13 → C-24 · P-14 → C-10. TOTAL row seated whole: VERIFIED 15 ·
   PARTED 7 · DESCRIBED 6 · NOT-SEATED 2 · FAILS 2 = 32. Strike C's
   frozen-state sentence stands marked with an assembly note, not vanished.
2. **Plates IV–V built** (`plate_tally()` / `plate_weighing()` added to
   `build_plates.py`, same palette/faces/frame helpers) and **read back
   visually before seating**. Plate V failed its first read-back (the ABC
   verdict line overflowed both frame edges at 27 pt) and was rebuilt on
   two lines and re-read — failure and repair both stand here, marked.
   Plate IV passed first read-back.
3. **Arabic shaping tested before the build** (per PDF-BUILD-NOTE §2):
   one-line test PDF rendered غاية الحكيم in the Lex Stellarrvm Arabic
   face with shaping on — glyphs joined and correct; read back from a
   raster. In the PDF: Arabic seats in the title line and in pure-Arabic
   table cells (the Arabic face); letter-by-letter breakdown cells stay
   in Serif with the Arabic letters stripped and the abjad arithmetic
   carried — no tofu anywhere (verified on pp. 1, 13, 30, 31, 42 rasters).
4. **Build defects found and repaired, marked not vanished:** (a) the
   p. 1 tally table wrapped "VERIFIED" mid-word (column too narrow) —
   first-column floor added; (b) the aḥaqq breakdown cell seated in the
   Arabic face by a naive letter test and rendered near-invisible —
   the pure-Arabic cell test now requires nothing but Arabic +
   punctuation in the cell. Both repairs re-verified on rasters.

## Partings printed, not smoothed (assembly coordinates)

- **Latin census:** BPHV headline "twenty manuscripts" · TABVLA's
  enumeration of the reached BPHV list = 23 entries (L1–L23) · Strike A's
  fetched lists report c. 25 items incl. excerpts. Three counts, three
  coordinates — printed in the PDF front matter and at P-13/C-24.
- **P-11:** Ritter 1933 VERIFIED catalogue-grade (C-28); the 1927 "first
  published" act (Hartner, as reported) NOT REACHED in Strike A — seat
  left open in TABVLA Table 4 and the PDF.
- **ABC scope:** UNBUILT binds P1/P2 only; Arabic/Latin originals
  NOT REACHED — scope law on the PDF's face (§III head) and Plate V.

## VESTIGATOR §5 — THE 14-POINT CHECKLIST, RUN AGAINST THE FINISHED PDF

1. **PASS** — Doctrine logo heads p. 1; title block, authorship line,
   full Thelemic date (doctrine_date.py road, DE421), Classification,
   Flagpole front, SP-ARR-001 v1.2 invocation byte-exact (verified in
   text extraction, front and colophon).
2. **PASS** — Footers resolve: "— N of 42 —" on all 42 pages ({nb}
   alias); extraction shows "— 1 of 42 —" … "— 42 of 42 —"; footer
   string occurs 42 times as page furniture (+1 quoted in §V text).
3. **PASS** — Tally agreement: (a) Strike A instrument = (b) TABVLA
   Table 4 as filled = (c) Plate IV = (d) PDF (head table p. 1, §I,
   §IV Table 4, colophon): VERIFIED 15 · PARTED 7 · DESCRIBED 6 ·
   NOT-SEATED 2 · FAILS 2 · TOTAL 32 everywhere. (e) Announcement: none
   exists — item 14 holds. The builder also asserts the tally strings
   in both source instruments before writing a page.
4. **PASS** — Plates I–V embedded pp. 37–41, each captioned with its
   source table/instrument; Plates IV–V read back against TABVLA §4 /
   Strike B before seating; Plates I–III carry Strike C's B-5/B-6/B-7
   read-backs.
5. **PASS** — Tier labels throughout (extraction counts: ATTESTED 47 ·
   DERIVED 22 · CONSTRUCTED 5, plus UNCHARTED vocabulary in the format
   notes); no CONSTRUCTED material promoted.
6. **PASS** — NOT REACHED seats survive (33 occurrences in extraction),
   including the VESTIGATOR §3 consolidated list (Arabic census A3/A4,
   Hebrew census A5, C2, L10 shelfmark, L19 extent, Pingree sigla,
   Arabic chapter divisions, 1927 act, BPHV counting rule).
7. **PASS** — "Yehuda ben Moshe (?)" and "Aegidius de Thebaldis (?)"
   print with "(?)" (extraction-verified; also TABVLA §3 and P-06).
8. **PASS** — Both ascriptions print wherever authorship is stated
   (al-Majrīṭī ×10, al-Qurṭubī ×10 in extraction), with Strike A's
   verdicts marked (C-04 FAILS, C-06 VERIFIED).
9. **PASS** — TABVLA Tables 1–4 rendered whole as real table rows,
   reasoning columns intact (rasters pp. 23–32 spot-read).
10. **PASS** — Dispositions marked, never vanished: C-04's failed
    attribution printed with its disposition; Strike C's frozen-state
    sentences carry assembly marks; Plate V's first-build failure is
    logged above.
11. **PASS** — Table of Authorities present; Colophon present; Flagpole
    closes the document; "93 — Live, Love, and let Love, Live." last
    (p. 42 raster-verified).
12. **PASS** — Four-element content test stated in the PDF (front
    matter: Inputs / Processes / Outputs / Tolerances).
13. **PASS** — TRVVTH: Strike A's audit is §I entire, claims frozen
    before weighing; PONTIFEX: Strike B's batteries ship beside the
    instruments (`picatrix_weighing_battery.py` — ALL CHECKS PASS;
    `picatrix_abc_battery.py`, `data/abc_results.json`), and the
    builder's tally gates ran clean at build time.
14. **PASS (held)** — No push, no announcement made by this strike;
    delivery is to the coordinator only, publication on the founder's
    word.

**Result: 14 of 14 — 13 PASS, item 14 PASS as held (no publication).**

93 — Live, Love, and let Love, Live.
