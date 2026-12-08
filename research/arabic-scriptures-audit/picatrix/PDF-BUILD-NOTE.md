# PDF-BUILD-NOTE — PICATRIX / GHAYAT AL-HAKIM, TEACHER'S REVISION MAGVS PDF

**Seat:** Strike C build plan, so the coordinator's assembly is mechanical once Strikes A (MAGVS audit verdicts) and B (Pontifex + ABC numbers) land. Nothing in this note builds the PDF now; it fixes the road so assembly is a drop-in, not a design session.

## 0. Preconditions (all must hold before step 1)

- Strike A's verdicts seated in TABVLA.md Table 4 (verdict column + TOTAL row filled whole).
- Strike B's numbers seated in Table 4's Pontifex column; B-11 in VESTIGATOR.md §2 closed.
- Plate IV built from the filled Table 4 (and Plate V if Strike B seats one) via `build_plates.py` — add `plate_tally()` / `plate_weighing()` functions there, same palette/faces/frame helpers; read back per VESTIGATOR B-5 road.
- The §3 NOT REACHED list in VESTIGATOR.md re-checked: any seat closed by A/B's deeper reading is updated in TABVLA first — the PDF never diverges from the tables.

## 1. Form (Teacher's Edition, per `~/workspace/templates/teachers-edition-header.md`)

- Doctrine logo (`~/workspace/templates/doctrine-logo.png`) centred at the head.
- Title block: title, subtitle "A Scientific Illuminist treatment of …", authorship line (Johnathan 'Qasparr' Monroe, Greek, -ARR), full Thelemic date computed at build time by the canonical road (`~/workspace/custom-skills/doctrine-date-format/doctrine_date.py`, DE421 — never hand-computed), Classification line, Flagpole front.
- Body in Roman-numbered sections: I. The Audit (Strike A) · II. The Tables (TABVLA whole, reasoning columns intact) · III. The Proofing (VESTIGATOR) · IV. The Plates · then Table of Authorities, Colophon, closing Flagpole + "93 — Live, Love, and let Love, Live."
- Multi-tradition footnotes per section where genuine material exists; a dry well is stated, never padded.
- Tier labels (ATTESTED / DERIVED / CONSTRUCTED / UNCHARTED) print with every claim and table.
- Four-element content test stated in the PDF (Inputs / Processes / Outputs / Tolerances) — carried from the instruments.
- Page footers, resolving: "— N of M — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved".

## 2. Toolchain (fpdf2)

- Environment note (2026-12-08, this VM): `fpdf` is **not importable** in the current python3 (`ModuleNotFoundError: No module named 'fpdf'`). Assembly step 0: `pip install fpdf2` (or locate the house venv used by prior builds, e.g. the Familia deep-dive builder `pontifex/research/familia-coverage-deep-dive/build_deep_dive_pdf.py` — follow that builder's structure, fonts, and page dress where it exists).
- Fonts: Lex Stellarrvm Serif + SerifBold from `~/workspace/pontifex/fonts/lex-stellarrvm/` (register with `add_font(..., uni=True)`); Arabic-script strings (e.g. غاية الحكيم) need the Lex Stellarrvm Arabic face from the same folder or a Noto Arabic fallback — test-render one Arabic line and read it back before the full build; if shaping fails in fpdf2, print the transliteration + a note rather than broken glyphs.
- **The multi_cell pen gotcha (standing lesson, AGENTS.md 2026-10-04):** `multi_cell(w=0, ...)` leaves the pen at the RIGHT margin; a second bare `multi_cell` then dies with "Not enough horizontal space…". Every `multi_cell` in the builder passes `new_x=XPos.LMARGIN, new_y=YPos.NEXT` explicitly (from `fpdf.enums import XPos, YPos`). No exceptions, including table cells and captions.
- Resolving footers: build in **two passes** — pass 1 with a placeholder total, count pages, pass 2 with the true M (or use fpdf2's `{nb}` alias via `alias_nb_pages()`). Verify the printed M equals the PDF's real page count after the build (checklist item 2).
- Plates embed at full text width from `plates/*.png`; captions name the source table (checklist item 4).
- Tables: render TABVLA Tables 1–4 as real table rows (not screenshots); the reasoning column is a column, never a footnote — reasoning rides with the assignment.

## 3. Assembly sequence

1. Fill TABVLA Table 4 from A/B; rebuild Plates IV(/V); run VESTIGATOR battery B-10 (tally agreement across A instrument ↔ TABVLA ↔ plates).
2. Write `build_picatrix_pdf.py` in this folder in the code-annotated house convention (thelemic header, MECHANISM/DOCTRINE comments — bare code is not shippable), modelled on the Familia deep-dive PDF builder.
3. Build; extract the PDF's text; diff every tally number, chapter count, and census figure in the extraction against TABVLA (scripted grep, not eyeball).
4. Run VESTIGATOR §5 checklist top to bottom; log the run in this folder (`proofing-log.md`, ultra-verbose, failures marked not vanished).
5. Deliver the PDF to the coordinator. **No push, no announcement from the builder** — publication waits on the founder's word (checklist item 14).

## 4. Known risks, printed in advance

- fpdf2 absent from the current environment (see §2) — resolve at assembly step 0, not mid-build.
- Arabic glyph shaping (§2) — the one typographic risk; test first.
- The 20-vs-23 Latin census seam (P-13): the PDF prints Strike A's resolution *and* the seam's coordinates; it never silently picks one number.
- Era-date variants in the prologue colophons (P-05): print as evidence, not as a single cleaned date.
