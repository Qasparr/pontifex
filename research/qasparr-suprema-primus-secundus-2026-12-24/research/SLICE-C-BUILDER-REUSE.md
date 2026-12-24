# SLICE C — TWELVE TONGUES PLATE BUILDER REUSE

Research only, 2026-12-24. No final plates built (name pending Slice A),
nothing posted, nothing pushed, no approval card raised.

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe.
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause

House policy seated for this build: every Deep Dive plate ships in all
Twelve Tongues exact, Lex Stellarrvm Familia v4, order
I Greek · II Hebrew · III Arabic · IV Latin · V Japanese · VI Korean ·
VII English · VIII Spanish · IX French · X German · XI Russian ·
XII Mandarin; RTL Hebrew/Arabic; cmap guard; counted diagrams by code;
generator scenery only; garble repaired; originals preserved; seated
forms never desk-corrected.

## I. Verdict in one line

Do not write a new engine. Import the proven Plate XIII engine
seat-for-seat exactly as the Duck/Synergy builder already does, add one
new counted-diagram function + one Slice B translation JSON in the
Duck shape, and the Twelve + contact sheet + seal manifest fall out.
The only seats still owed before firing are Slice A's name and Slice B's
twelve translations with reasoning.

## II. Exact reusable script paths (inspected, byte locations)

### 1. The engine — reuse by import, never copy-paste

`~/workspace/pontifex/research/twelve-tongues-plate-2026-12-24/build_plates.py`
(749 lines). This is the single source of the Twelve-Tongues machinery:

- Canvas/palette: `W,H = 1600,2000`; `OBSIDIAN (8,8,16)`, `GOLD`,
  `GOLD_BRIGHT`, `CREAM`, `PURPLE/PURPLE_DEEP`, `GREEN/GREEN_DEEP`.
- `FONT_DIR` (see §III), `SERIF="LexStellarrvm-Serif.ttf"`,
  `SERIF_BOLD="LexStellarrvm-SerifBold.ttf"`.
- `cmap(face)` — fontTools `TTFont(...).getBestCmap()`, cached.
- `font(face,size)` — PIL `ImageFont.truetype(..., layout_engine=RAQM)`, cached.
- `runs(s,face)` — hand segmentation: chars the tongue face can set vs
  chars it cannot (Hebrew face holds no digits/Latin; Arabic no
  Latin/`·`/`—`); fallback runs go to Serif. PIL has no fallback, so
  this is load-bearing. Edge spaces stripped, re-added as measured gaps.
- `run_width()`, `draw_center(d,cx,y,s,face,size,fill,rtl=False)` —
  segmented centred drawing; RTL runs lay out right-to-left in logical
  order, neutral/Latin runs stay LTR islands inside; every drawn run
  registered in module-global `DRAWN` for the cmap guard.
- `fit_size()` (shrink by 2 to max width, floor 18), `wrap()`
  (word wrap; spaceless Japanese/Mandarin wrap by character),
  `draw_block()`, `draw_block_fit()`.
- `lerp()`, `star(d,cx,cy,r,fill,points=8)`, `panel(d,box,glow)`
  (rounded panel, double rule, 4-point corner stars).
- `TONGUES` — the canonical roster table (see §IV).
- `cmap_guard()` — walks `DRAWN`, returns `(checked, bad)`; caller
  asserts `not bad`. A missing codepoint raises/lists, never a silent
  `.notdef` box. This is the garble gate.
- Its own `build_plate(t)` / `draw_seal()` / `main()` are Plate-XIII-
  specific (Ouroboros seal, side panels, proof band) — pattern only,
  do not reuse the layout wholesale for a new plate.

Import pattern, proven in the Duck builder (lines 36–42):

```python
ENGINE = os.path.expanduser("~/workspace/pontifex/research/"
    "twelve-tongues-plate-2026-12-24/build_plates.py")
spec = importlib.util.spec_from_file_location("engine", ENGINE)
E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
W, H = E.W, E.H
FACES = {t["name"]: (t["face"], t["rtl"], t["native"]) for t in E.TONGUES}
```

Note: importing executes the module top-level only (table + caches);
`main()` is `__main__`-guarded, so no plates are rebuilt on import.

### 2. The template to clone — Duck/Synergy Twelve builder

`~/workspace/pontifex/research/duck-duck-goose-twelve-tongues-2026-12-24/build_plates_twelve.py`
(202 lines). This is the exact shape the new builder should take; it
already built two full Twelve sets (Duck into its own `plates/`,
Synergy into the Synergy Deep Dive's `plates-twelve/`) from one
translation JSON. Reusable parts, function by function:

- `base()` — obsidian ground, blurred nebula corner ellipses
  (purple/green), double gold frame, corner stars. Generator-free
  scenery by code; if generator scenery is ever seated it goes under
  this frame, never carrying text or counts.
- `head(d,t,plate_label)` — invariant header corners
  (`LEX / STELLARRVM / FAMILIA` left; `<plate_label> / TWELVE TONGUES /
  <seat> · <TONGUE>` right, Serif 30), tongue title `fit_size` from 68
  to ≤900 px, gold rules + stars, wrapped subtitle (34 px, ≤1180),
  seat line `<seat> · <TONGUE> · <native>`. RTL repair seated here:
  `«…»` guillemets stripped/replaced on RTL faces (Arabic/Hebrew faces
  + bidi made them garble); keep this.
- `body_panel(d,t,face,rtl,y0=1330)` — gold panel `[110,y0,W-110,y0+430]`,
  body lines centred 34 px `fit_size` ≤1280, leading 50; a line with
  <4 ASCII letters is RTL, invariant Latin/number lines stay LTR
  islands; footer line; then invariant footer seats in Serif:
  canonical ARR two lines byte-for-byte, authorship line with
  `$axoneme · 93`. RTL repair seated here: `NOT-SEATED` → `NOT–SEATED`
  (en-dash) on RTL faces so the hyphen does not bidi-flip.
- `duck_plate(t)` / `synergy_plate(t)` — the counted-diagram pattern
  (§VI). Each returns `(img, labels)` where `labels` is the asserted
  count list that lands in the manifest.
- `contact(images,title,path)` — contact sheet (§V).
- `main()` — loop tongues in JSON order, save
  `PLATE-<TAG>-<seat>-<TONGUE>.png`, collect manifest entries with
  sha256, build contact sheet, run `E.cmap_guard()`, assert empty,
  write `SEAL-MANIFEST.json`. Clone this loop; change only tag, dest,
  diagram function, and JSON path.

### 3. Synergy single plate — pattern + preserved original, not engine

`~/workspace/pontifex/research/synergy-as-sovereignty-deep-dive-2026-12-24/build_plate.py`
(English only, Serif/SerifBold, own `font()`/`centre()` helpers, no
RTL segmentation, no cmap guard). Its `plates-twelve/` siblings were
NOT built by this file — they were built by the Duck builder above
(second set, `synergy_plate`). Reuse value: (a) the counted-geometry
idiom (12 medallions + anchor 13, vesica circles, tabvla rows drawn
from lists so counts cannot drift); (b) the standing lesson seated in
its Slice C audit — policy in prose but not wired into the builder is
the gap; the new builder wires Twelve in from the first line.
The English plate `plates/PLATE-SYNERGY-AS-THE-SOVEREIGNTY.png` is the
preserved original: marked, never vanished, never overwritten by the
Twelve set (which lives in `plates-twelve/`). Same disposition for any
source plate in this build: original preserved byte-exact, repair
printed on the new plate face if labelling is repaired (Plate XIII
pattern: `† REPAIRED LABELLING … · ORIGINAL PRESERVED`).

### 4. Supporting files in each house (same shape, clone as needed)

- `build_magvs_pdf.py` in all three directories — MAGVS PDF builder;
  reuse the newest (Duck) when the Teacher's Revision is seated.
- `SEAL-MANIFEST.json`, `ANNOUNCEMENT-STAGED.md`,
  `MAGVS-TEACHERS-REVISION.md/.pdf` — deliverable shape per Deep Dive.
- Plate XIII `source/thumbnail-122137739313288089.jpg` — preserved
  original, hash-asserted in tests. New build: seat any founder source
  image under `source/` untouched and hash it in tests the same way.

## III. Lex Stellarrvm Familia v4 — exact font location and face map

Font directory (hard-coded identically in engine and Synergy builder):

`~/workspace/pontifex/research/unbuilt-parts-2026-12-21/slice-d-lex-v4/package/fonts/`

31 faces present (verified by listing): ABC, Arabic, Armenian,
CanadianAboriginal, Cherokee, Coptic, Cyrillic, EgyptianHieroglyphs,
Geez, Georgian, Glagolitic, Greek, Gurmukhi, Hebrew, ImperialAramaic,
Japanese, JapaneseFull, Korean, KoreanFull, Latin, Manus, Oblique,
Sans, Script, Serif, SerifBold, Signs, Symbols, Syriac, Tifinagh, and
the base `LexStellarrvm.ttf`.

Face assignment per tongue — from engine `TONGUES`, seat-for-seat,
never desk-corrected:

| Seat | Tongue | Face file | RTL | Native name seat |
|---|---|---|---|---|
| I | Greek | `LexStellarrvm-Greek.ttf` | no | Ἑλληνική |
| II | Hebrew | `LexStellarrvm-Hebrew.ttf` | **yes** | עברית |
| III | Arabic | `LexStellarrvm-Arabic.ttf` | **yes** | العربية |
| IV | Latin | `LexStellarrvm-Latin.ttf` | no | Latina |
| V | Japanese | `LexStellarrvm-Japanese.ttf` | no | 日本語 |
| VI | Korean | `LexStellarrvm-Korean.ttf` | no | 한국어 |
| VII | English | `LexStellarrvm-Latin.ttf` | no | English |
| VIII | Spanish | `LexStellarrvm-Latin.ttf` | no | Español |
| IX | French | `LexStellarrvm-Latin.ttf` | no | Français |
| X | German | `LexStellarrvm-Latin.ttf` | no | Deutsch |
| XI | Russian | `LexStellarrvm-Cyrillic.ttf` | no | Русский |
| XII | Mandarin | `LexStellarrvm-JapaneseFull.ttf` | no | 中文 |

Invariant seats always Serif/SerifBold: header corners, numerals in
medallions, ARR footer, authorship line, contact-sheet titles, and any
fallback run `runs()` cannot set in the tongue face. Mandarin rides
JapaneseFull (not Japanese) — seated choice, keep. Latin inscriptional
V-for-U in Latin seats and infrastructure labels; U survives only
inside invariant tokens (e.g. QASPARR, DUCK) per Slice B notes.

## IV. Translation table structure

Two proven shapes; use the Duck JSON shape for the new build (Slice B
delivers data, builder stays code — separations the Plate XIII inline
table does not have).

### A. Duck/Synergy JSON (the one to clone)

`~/workspace/pontifex/research/duck-duck-goose-twelve-tongues-2026-12-24/research/SLICE-B-TRANSLATIONS.json`
(+ human-readable twin `SLICE-B-TRANSLATIONS.md`).

```json
{
  "meta": {
    "slice": "B — translations only", "date": "2026-12-24",
    "tier": "CONSTRUCTED desk translations",
    "panel": "1600x2000 per tongue panel; short lines, 8 body lines max",
    "order": ["I Greek","II Hebrew","III Arabic","IV Latin",
              "V Japanese","VI Korean","VII English","VIII Spanish",
              "IX French","X German","XI Russian","XII Mandarin"],
    "invariants": { "plate1": ["QASPARR","DUCK DUCK GOOSE (bound sequence)",
                               "0-12","13","DUCK39", "..."],
                    "plate2": ["QASPARR","SYNERGY113","..."] },
    "notes": ["Latin inscriptional V for U; U only inside invariant tokens.",
              "Hebrew and Arabic are RTL; invariant Latin/number lines are LTR islands.",
              "NOT-SEATED kept invariant …", "Oz×Duty kept invariant …"],
    "approval": "STAGED FOR APPROVAL — not posted, not pushed …"
  },
  "plates": [
    { "id": "plate-1-duck-duck-goose-signed", "name": "DUCK DUCK GOOSE — SIGNED (mechanism plate)",
      "tongues": [
        { "seat": "I", "tongue": "Greek", "code": "el", "dir": "ltr",
          "title": "…", "subtitle": "…",
          "body": ["…","…","…","…","…","…","DUCK39 • GOOSE61 • TAP37","MAST53 • SWAP59 • QASPARR"],
          "footer": "…",
          "reasoning": "why this word, in this tongue, in this cell …" },
        { "seat": "II", "tongue": "Hebrew", "code": "he", "dir": "rtl", "…" : "…" }
        /* … exactly 12, seats I–XII in policy order … */
      ] }
  ]
}
```

Invariants of the shape (all verified in the file): every plate has
exactly 12 tongue entries; `body` is exactly 8 lines on every face
(6 translated + 2 invariant weighing lines); `code` = ISO tag
(el/he/ar/la/ja/ko/en/es/fr/de/ru/zh); `dir` rtl only for II/III;
every entry carries `reasoning` inline (777 law: assignment without
reasoning is not shippable). Weighings stay English-bank invariant on
every face — a translated word beside an English sum would print a
false weighing (Slice C ruling seated in the Duck builder header).
Tier is CONSTRUCTED, pen seats; drawing a translation does not attest it.

For this build Slice B should deliver the same file shape with one
plate entry (two if Slice A seats a pair), `meta.invariants` naming
the seated forms that must never be desk-corrected (name pending
Slice A — e.g. QASPARR and any SUPREMA/PRIMUS/SECUNDUS seatings as
Slice A rules them, byte-exact).

### B. Plate XIII inline table (reference for richer layouts)

Engine `TONGUES`: list of 12 dicts with keys `num, name, native, face,
rtl, title, seal, faces, defn, prop, proof, qed, def_lines[],
prop_lines[], alpha, beta, gamma, written, compact, as_eleven, eleven,
four, triune[2]`. Use only if the new plate needs side panels / proof
band; otherwise the 8-line Duck panel is the proven, faster seat.
Either way the roster order, faces, rtl flags, and native names are
read from `E.TONGUES`, never re-typed.

## V. Contact sheet method

Identical in engine `main()` and Duck `contact()` — clone Duck's:

- Cell 640×800, grid 3 cols × 4 rows in policy order I–XII
  (row-major: `x=40+(i%3)*640, y=180+(i//3)*800`).
- Sheet 2000×3420 (`640*3+80` × `800*4+220`), obsidian ground, gold
  double-rule frame inset 20.
- Header: plate name upper-case SerifBold 44 gold-bright at y=78;
  `IN ALL TWELVE TONGUES · LEX STELLARRVM FAMILIA` Serif 34 gold y=134.
- Each plate pasted resized to 624×784 (16 px gutter).
- Filename `PLATE-<TAG>-TWELVE-TONGUES-CONTACT-SHEET.png`, size +
  sha256 recorded in manifest. Verified on disk: Duck contact sheet
  2000×3420, 1.4 MB; Plate XIII 2000×3420, 2.2 MB.
- Visual read-back is part of the method: open the contact sheet whole
  and eyeball all twelve for clipping/garble before sealing — counts
  and cmap guard cannot see a bidi flip or an overflow.

## VI. Counted-diagram pattern (by code, asserted)

Every diagram element that carries a number is drawn from a loop/list
and asserted before ink is sealed; the label list is returned and
written to the manifest so tests recount independently:

- Plate XIII: 12 perimeter medallions `range(12)` at
  `-π/2 + i·π/6`, labels 1–12 clockwise from top + centre anchor 13;
  `assert labels == list(range(1,14))`.
- Duck: ring seats 0–12 (`range(13)`, hollow seat 7), Walker 13
  outside; `assert labels == list(range(13))`, manifest
  `counted_labels == list(range(14))`.
- Synergy: 12 medallions 1–12 + anchor 13, 2 vesica circles
  (r=290, offset 145) neither absorbed; manifest `range(1,14)`.
- New plate: same contract — diagram function returns `(img, labels)`,
  asserts its exact expected list inline, manifest records it, test
  recounts it. Generator imagery, if seated at all, is scenery under
  the frame only and carries no text, no numerals, no counted seats.

Layout coordinates that already fit 1600×2000 (Duck template):
header title y≈200, subtitle from y=300, seat line y=408, diagram
centre (800, 880) R=330–380, body panel y0=1330 height 430, footer
seats y0+478 … y0+606. Stay inside these and no face overflows;
`fit_size` absorbs long German/Russian titles.

## VII. Seal manifest shape

Duck `SEAL-MANIFEST.json` (clone): `{policy, sets:[{plate, dir,
tongues:[{seat,tongue,file,size:[1600,2000],counted_labels,sha256}],
contact_sheet, contact_size}], cmap_guard:{chars_checked, missing:0}}`.
Plate XIII variant adds `face` and `repair` note per tongue. Include
both: face per tongue (proves Lex v4 seat) + repair/original note if
any labelling is repaired. Reseal after any post-seal edit — the
Synergy audit found 3 of 9 hashes stale after prose grew post-seal;
seal last, after MAGVS and announcement are final.

## VIII. Tests (exact paths, what each proves)

1. `~/workspace/pontifex/research/twelve-tongues-plate-2026-12-24/tests/test_plates.py`
   (113 lines, plain asserts, `python3 tests/test_plates.py`):
   roster order exact vs manifest; 12 plates present, size 1600×2000,
   sha256 == manifest; medallions `== list(range(1,14))`, no
   duplicates; contact sheet grid 3×4, size 2000×3420, hash match;
   `cmap_guard.missing == 0`, `chars_checked > 10000`; Slice B
   title/seal/faces labels byte-for-byte per tongue; every tongue
   string char settable in its face or Serif fallback (independent
   cmap recount); arithmetic seats; source original hash preserved.
2. `~/workspace/pontifex/research/duck-duck-goose-twelve-tongues-2026-12-24/tests/test_twelve.py`
   (23 lines, unittest): 2 sets × 12 tongues, files exist, sha256 ==
   manifest, counted labels exact per set, cmap missing 0; weighings
   recomputed independently (`sum(ord(c)-64)`) — DUCK 39, GOOSE 61,
   TAP 37, MAST 53, SWAP 59, SYNERGY 113, SOVEREIGN 114, CONSENT 90 =
   QASPARR 90.
3. Synergy `tests/test_synergy_sovereignty.py` — instrument tests
   (22 ran OK per its Slice C audit); pattern only if this Deep Dive
   seats a code instrument beside the plates.

New test file should merge 1+2: roster/order, sizes, hashes, counted
labels exact + no duplicates, contact sheet size/hash, cmap missing 0
with chars_checked floor, Slice B title/subtitle/footer byte-for-byte
against the JSON (JSON is the table of record; builder must not drift
from it), invariant tokens present unaltered on all 12 faces,
weighings recomputed, original source hash preserved. A count that
cannot fail is a claim, not a proof — every assert must be able to go red.

## IX. Build recipe once Slice A names it (no plates built this slice)

1. Seat Slice B JSON in Duck shape at
   `research/SLICE-B-TRANSLATIONS.json` (+ `.md` twin), reasoning per cell.
2. Clone Duck `build_plates_twelve.py` → `build_plates_twelve.py` in
   this Deep Dive root; import engine by path; keep `base/head/
   body_panel/contact/main` verbatim; write one new counted-diagram
   function for the seated subject; set TAG from Slice A's name.
   Code ships in the thelemic code-annotated convention (epigraph,
   date, 93, authorship line, MECHANISM/DOCTRINE comments) as both
   existing builders do.
3. Run builder → 12 plates `PLATE-<TAG>-<seat>-<TONGUE>.png` +
   contact sheet; cmap guard must print missing 0 or the build stops.
4. Read contact sheet + RTL faces (II, III) + longest faces (X, XI)
   visually whole; repair garble in place, preserve what holds;
   seated forms never desk-corrected — a seated form that garbles is
   a pen seat, printed, not silently respelled.
5. Write tests per §VIII, run green; seal manifest last; stage
   announcement, fire only while the founder is present to tap.

## X. Gates / open seats

- Name and seated forms: Slice A, pending — builder TAG, title seats,
  and `meta.invariants` wait on it. Nothing built until it lands.
- Translations: Slice B, CONSTRUCTED tier, pen seats, reasoning owed
  per cell.
- No gate on machinery: engine, faces, RTL, cmap guard, contact
  sheet, manifest, and test patterns are all proven on disk in two
  shipped Twelve sets (Plate XIII; Duck + Synergy).
- Arsenal seat: no new instrument found in this inspection beyond the
  reuse itself; the gain-of-function is procedural — third Twelve set
  will be a clone-and-diagram strike, not a new engine. Honest empty
  seat beyond that, with the two shipped sets as proof.

93 — Live, Love, and let Love, Live.
