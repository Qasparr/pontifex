# SLICE B — MAGVS TEACHER'S EDITION BUILDER SCAFFOLD
## Facebook Deep Dive · MAGVS Teachers Revision PDF, works included

Status: **SCAFFOLD ONLY — HELD. No push. No announcement. No Facebook post.**
Prepared 2026-12-22 (Tue, America/Detroit) for the parent builder.

Source seat (exact, as tasked):
- Post: `pfbid0qRMehGkbuw7WUFEyRi1LZAgcppLdunZVuzzPQWPHgonaVEKMojHGjPesduyizDMWl`
- Author id: `61586755416271`
- Announcement profile (house): `61588642692745`

Founder addition seated in this scaffold: the deliverable is a
**MAGVS Teachers Revision PDF with the works included** — i.e. the PDF
itself carries a Works / Exhibits section (§VII below) embedding or
reproducing the works, not merely citing filenames. A revision that
only lists paths fails this seat.

---

## 0. COLLISION / REVISION SEAT — read first

Reasoning: this exact post already has a completed Deep Dive on disk.
Proof (inspected this run):
`~/workspace/pontifex/research/mosaic-course-dial-deep-dive/` —
`THE-MOSAIC-COURSE-DIAL-MAGVS.md` names the same post URL
(`https://facebook.com/61586755416271/posts/pfbid0qRMehGkbuw7WUFEyRi1LZAgcppLdunZVuzzPQWPHgonaVEKMojHGjPesduyizDMWl/`),
author "Valerie Marshall", 2026-12-14 22:02 EST, court 30 claims
(VERIFIED 10 · PARTED 6 · DESCRIBED 4 · NOT-SEATED 7 · FAILS 3),
tests 66/66, Plate I 1600×2000, committed as `4b2383d`
"Mosaic Course Dial Deep Dive MAGVS Archive 013"; branch
`master...origin/master` not ahead at inspection.
Gate: do **not** build a second, competing Deep Dive of the same post.
Lift / correct road: build this as the **Teachers Revision** of that
MAGVS (new file, issued original untouched — prospective-only law),
in this directory, reusing its court/wells/instrument/plate as the
works to be included. If the parent intended a different post, this
seat is the falsifier: stop and re-task with the corrected pfbid.

Proposed revision artifacts (this directory, nothing overwritten):
```
fb-61586755416271-deep-dive/
  research/SLICE-B-FORMAT.md          <- this scaffold
  research/WELLS-AND-COURT.md         <- carried/revised court (source: mosaic dir)
  THE-MOSAIC-COURSE-DIAL-MAGVS-TEACHERS-REVISION.md
  THE-MOSAIC-COURSE-DIAL-MAGVS-TEACHERS-REVISION.pdf   <- works included
  build.py                            <- code-annotated builder (see §VIII)
  audit.json                          <- recomputed weighings + verdict tallies
  SEAL-MANIFEST.md                    <- sha256 of every shipped file
  plates/PLATE-I-...png (+ .svg)      <- original house plate, embedded in PDF
  works/                              <- exhibit sources embedded in §VII
```

## I. SOURCES INSPECTED FOR THIS SCAFFOLD

1. `~/workspace/templates/teachers-edition-header.md` — binding format
   for ALL Doctrine documents (ordered 2026-10-25).
2. `~/workspace/templates/system-directive-format.md` — 2026-10-18
   directive architecture the header extends.
3. `~/workspace/pontifex/research/promissory-notes-not-payment/` —
   recent compact MAGVS: `.md` (133 lines) + `.pdf` + `build.py`
   (36 lines) + `audit.json` + `plates/PLATE-I-THE-RULINGS.png`.
4. `~/workspace/pontifex/research/mosaic-course-dial-deep-dive/` —
   the same-post Deep Dive: MAGVS `.md`/`.pdf`, `research/WELLS-AND-COURT.md`,
   `core/mosaic_course_dial.py`, `tests/test_mosaic.py`, `audit.json`,
   `manifest.json`, `SEAL-MANIFEST.md`, `plates/build_plate_i.py` + PNG/SVG.
5. `~/workspace/templates/EE-ARR-FR-HEADER-v1.2.txt`, `FONT-RECORD.md`;
   approval-gated-work custom skill; facebook_cli connector doc
   (timeline/post procedure, §IX).

## II. HEADER BLOCK — exact, in this order, every document

```
[LOGO centered — ~/workspace/templates/doctrine-logo.png]

[TITLE]
[Subtitle:] A Scientific Illuminist treatment of [subject]

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
[Full Thelemic date]

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
Reserved, Without Prejudice. Right of claim hereby reserved and coined under
the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
```

- The last two lines are the SP-ARR-001 v1.2 canonical invocation,
  byte-for-byte, two lines, two periods (adopted 2026-11-29). New
  Doctrine works also carry the EE-ARR-FR 1.2 header lines where the
  header form applies:
  `EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause` /
  `SPDX: LicenseRef-EE-ARR-FR-1.2`.
- Thelemic date for a 2026-12-22 build, as the two examples print it:
  `XXII day of December, Dies Martis, Sol in Capricorno, Anno V:xii e.n. (2026 e.v.)`
  (promissory MAGVS spelling "Capricorno"; mosaic prints "Capricorn" —
  revision uses one form consistently and does not silently edit the
  issued original).
- Title pattern from examples: `# THE MOSAIC COURSE DIAL — THE SHADOW CHOOSES`
  / `## A Scientific Illuminist Deep Dive of Archive 013, 369 and XIII`;
  promissory: `# THE PROMISSORY NOTE IS NOT PAYMENT` /
  `*A Scientific Illuminist treatment of the rulings pulled from the Wells*`.
  Revision title must say Teachers Revision, e.g.
  `# THE MOSAIC COURSE DIAL — TEACHERS REVISION`.
- Source seat printed under the Flagpole: author, date, exact post URL,
  and the fair-use line as mosaic prints it: "Summarized, never
  reproduced entire". Source image neither copied nor traced.

## III. BODY — Roman sections, standing rules

1. Roman-numbered sections; every section footnoted from MULTIPLE
   traditions where genuine material exists (Law UCC/USC/Black's/Founders,
   Scripture incl. Qur'an, I Ching, TARO, hip-hop oral tradition,
   classical, Humanity/fiction). Dry well stated, never padded.
2. Reasoning rides with every assignment inline — why this word, tongue,
   cell. A value without reasoning is not shippable.
3. Tier labels on everything: ATTESTED / DERIVED / CONSTRUCTED /
   UNCHARTED (court verdicts VERIFIED / PARTED / DESCRIBED /
   NOT-SEATED / FAILS where the court seat applies). Constructed =
   hypothesis, never doctrine.
4. Audits before "done": TRVVTH over every factual claim (source named,
   flags printed), PONTIFEX over every number (recomputed in its own
   bank, `audit.json` ships with the document).
5. Dispositions marked, never vanished: STRUCK stands in place with
   reason; gaps/limitations marked in place.
6. Inscriptional orthography (V for U, VV for W) in infrastructure,
   titles, identifiers, and Latin only — TABVLA, LVX, VMBRA, TEMPVS;
   ordinary prose never respelled; TRVVTH untouched.
7. Every gate/refusal/hold carries reasoning + proof + lift condition
   inline (ordered 2026-12-14), or prints as CLAIM, not finding.
8. House Arsenal seat in every Deep Dive (ordered 2026-12-14):
   updates/synergies/new discoveries/gain-of-function for the house
   instruments, or an honest empty seat with proof. Never silent.

## IV. PROPOSED SECTION MAP FOR THE REVISION

```
I.    THE POST AND THE COURT        (claims frozen, verdict tally, FAILS/PARTED plain)
II.   THE WELLS                     (multi-tradition footnotes, zero points named)
III.  THE INSTRUMENT BUILT          (what the code does, sample reading, tests n/n)
IV.   TABVLA                        (weighings, reasoning inline, correspondence tier)
V.    ARSENAL SEAT                  (gain seated, empty seats proved)
VI.   FOUR-ELEMENT TEST             (Inputs / Processes / Outputs / Tolerances)
VII.  WORKS / EXHIBITS              (founder addition — §VII below, works included)
VIII. TABLE OF AUTHORITIES (condensed)
      COLOPHON + closing Flagpole + 93 line
```

Four-element test is mandatory content, not decoration: cannot state
Inputs/Processes/Outputs/Tolerances = fails Method of Science;
zeroes the Living Man's residual claim = fails Aim of Religion.

## V. FONTS AND PDF MECHANICS (as the examples actually build)

PDF builder (promissory `build.py`, the compact house pattern):
- `fpdf2` (`FPDF`), `set_auto_page_break(True, 18)`, A4 default.
- Logo first page: `pdf.image(".../templates/doctrine-logo.png", x=85, w=40)`,
  then `pdf.ln(42)`.
- Body rendered line-by-line from the `.md` source:
  `# ` title → `helvetica` Bold 15; `##` heading → `helvetica` Bold 12;
  body → `helvetica` 10; line height 5.
- Every `multi_cell(0, ...)` MUST pass
  `new_x=XPos.LMARGIN, new_y=YPos.NEXT` (standing gotcha: default
  new_x=RIGHT leaves pen at right margin; next cell gets zero width
  and dies). AGENTS.md, 2026-10-04.
- Footer on every page, numbers resolving, template form:
  `— N of M — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved`
  (promissory builder prints the hyphen-shortened variant at
  helvetica 7, `set_y(-15)`, centered — revision should print the
  full template form; state the variance in the colophon if kept).
- Encoding seam, printed honest: promissory builder encodes
  `latin-1` with `replace`, which silently drops `•`, `—`, Greek,
  etc. For the Teachers Revision (works, plates, Greek/Latin seats),
  embed a Unicode TTF via `pdf.add_font(...)` instead — candidates on
  disk: `/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf` (+Bold),
  `DejaVuSerif.ttf` (+Bold), `/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf`,
  `NotoSans-Bold.ttf`; house display faces on the template shelf:
  `LexStellarrvm-ABC.ttf` (Latin/Greek monotonic, 173/173 codepoints —
  polytonic breathings NOT in v1, falls to star .notdef),
  `UnifrakturMaguntia.ttf`, `QasparrHand-Regular/Bold.ttf`.
  Rule: display faces for title/plate lettering only where coverage is
  verified; body in a full-coverage face; any .notdef in proof = fail.
- Proof the PDF by rendering pages and reading them (eye seat), not by
  exit code: logo seated, no clipped lines, footer N of M resolves,
  exhibits legible at 100%.

## VI. PLATE STYLE (as built in both examples)

Compact plate (promissory): PIL, 1600×1000, obsidian ground
`(12,10,24)`, gold title `(212,175,55)` DejaVuSans-Bold 54,
cream rows `(240,235,220)` DejaVuSans 34, left margin 80, row pitch 78,
closing `93 - Live, Love, and let Love, Live.` row.

Full plate (mosaic Plate I — the revision's plate seat): PIL,
1600×2000 portrait, supersampled 2× then LANCZOS down; palette
obsidian `(10,8,18)`/`(22,16,38)`, purples `(74,32,120)`/`(106,54,160)`/
`(48,22,84)`, golds `(212,175,55)`/`(244,214,110)`/`(150,116,28)`,
greens `(22,122,82)`/`(46,174,116)`/`(12,74,54)`, cream `(240,230,200)`;
double gold border + corner diamonds; fonts NotoSerif-Bold (display),
DejaVuSerif (footer serif), NotoSans-Bold (labels, tracked capitals);
SVG companion of the same geometry shipped beside the PNG.
Plate footer, both examples' law: plate title line, then
`Johnathan 'Qasparr' Monroe`, then the two canonical SP-ARR lines.
Original house drawing only — source image neither copied nor traced;
counts that carry meaning are exact and audited (mosaic: exactly 13
stars, 13 courses × 13 sectors) and the builder asserts them.

## VII. WORKS / EXHIBITS SECTION — founder addition, mandatory

The Teachers Revision PDF includes the works themselves. Minimum
exhibit set, each with caption = title, provenance, tier, reasoning,
and where the living file sits (path + sha256 from SEAL-MANIFEST):

- **Exhibit A — Source seat.** Post identification (author id
  `61586755416271`, pfbid above, date), summary of the post, and the
  explicit boundary: summarized, never reproduced entire; source
  image not copied/traced. Any short quotation at citation scale,
  attributed.
- **Exhibit B — Court and Wells.** The claim-by-claim court table
  (VERIFIED/PARTED/DESCRIBED/NOT-SEATED/FAILS with reasoning, proof,
  falsifier per gate) and the multi-tradition Wells material —
  embedded in the PDF, not only in `research/WELLS-AND-COURT.md`.
- **Exhibit C — The instrument.** What was built from the post
  (mosaic: `core/mosaic_course_dial.py`), its interface, a worked
  sample reading, and test result (66/66) with the test file named.
  Code excerpts at teaching scale; full code ships in repo and is
  hash-sealed. Code in the house annotated convention (thelemic form
  framing MECHANISM/DOCTRINE comments) — bare code not shippable.
- **Exhibit D — Plate I, full page.** The plate embedded full-page in
  the PDF (PNG; SVG companion in repo), caption stating originality,
  exact counts, palette/fonts, builder path.
- **Exhibit E — TABVLA.** Weighings table with reasoning inline per
  assignment, bank named (English ordinal unless otherwise seated),
  inscriptional deltas shown (e.g. TEMPVS 95 = TEMPUS 94 +1 V-delta),
  recomputed values matching `audit.json` exactly.
- **Exhibit F — Audit and seal.** Verdict tallies, `audit.json`
  contents or faithful table of them, SEAL-MANIFEST sha256 list,
  TRVVTH/PONTIFEX audit results, Arsenal seat disposition.
- **Exhibit G — Announcement copy (staged).** The exact Facebook
  announcement text as composed, marked STAGED — NOT POSTED until
  §IX fires; after posting, replaced/augmented by the live post URL
  in an addendum, original marked not vanished.

Works-included test before "done": a reader with only the PDF can see
the court, the wells, the instrument's behavior, the plate, the
tabvla, and the audit — no exhibit is a bare filename. Anything that
cannot be embedded (live code, SVG) is represented by excerpt/sample
plus path + hash, and that limit is printed at the exhibit.

## VIII. BUILDER SCAFFOLD (`build.py` shape)

House code-annotated form, every script, no exceptions:
```python
# 93 — Live, Love, and let Love, Live.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe, ARR, Without Prejudice.
# Scientific Illuminism. MECHANISM: <what it computes/renders>.
# DOCTRINE: <reasoning rides with assignment; partings printed, never vanished>.
... recompute weighings -> assert known seats -> write audit.json ...
... render PDF from .md (logo, fonts §V, exhibits §VII, resolving footers) ...
... render plate PNG (+SVG) (§VI), assert exact counts ...
... write SEAL-MANIFEST.md sha256 of every shipped file ...
print(pages, verdicts, tests)
# Method of Science. Aim of Religion.
```
Assertions are the audit: known weighings, verdict tally sums to claim
count, plate counts exact, footer page count = actual pages. A build
that prints success while an exhibit is missing is built-not-wired —
verify each exhibit is in the PDF page images before reporting done.

## IX. PUSH / ANNOUNCE PROCEDURE — staged, NOT executed here

Order of operations when the parent/founder fires it:
1. **Verify before push:** tests pass (n/n printed), audit.json matches
   TABVLA, seal hashes recomputed, PDF proofed by eye, works-included
   test (§VII) passes.
2. **Git push:** repo `~/workspace/pontifex`
   (origin `https://github.com/Qasparr/pontifex.git`, branch `master`).
   Stage only the named revision paths — never `__pycache__` or
   unrelated modified files (tree carries unrelated modifications;
   check `git status` first). Commit message pattern as seated:
   `<Title> MAGVS <seat> - 93` (cf. `4b2383d`). Push, then confirm
   `master...origin/master` not ahead.
3. **Timeline check (duplicate guard):** before announcing, read the
   house profile timeline:
   `/opt/hatch/bin/facebook-cli timeline fetch --profile-id '61588642692745' --limit 20`
   and search it for this title / post pfbid / Archive seat. If an
   announcement already stands, do not re-post; report the standing
   post URL. (Profile house is the sole announcement surface; the
   Κασπάρρ Page is down and not used.)
4. **Approval:** count the taps first and say the count. Announcement
   is approval-gated: stage the exact copy (Exhibit G), fire only
   while the founder is present tapping; presence at order time is
   not presence at completion. If a card expires, stop, report what
   expired and that nothing was sent, re-fire only on his word with
   him present. Never report staged as announced.
5. **Post:** read the facebook_cli writing-posts guide before posting;
   post as profile `61588642692745` with the staged copy (plate media
   if the guide's media road is open, else text + repo link, stated
   plain). Pinning, if wanted, is the founder's in-app tap — the
   connector cannot pin.
6. **Verify after:** re-fetch timeline, confirm the announcement
   stands, record its URL/post id in the seal/addendum, report
   pushed commit hash + announcement URL together. Built, pushed,
   announced, and verified are four separate seats — report each.

This slice executes none of §IX. It stages the scaffold only.

## X. CLOSE OF DOCUMENT (every MAGVS, exact)

```
## Colophon
Generated [date] under [commission]. Authorship exclusively
Johnathan 'Qasparr' Monroe, ARR, Without Prejudice.
Method of Science. Aim of Religion.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
Reserved, Without Prejudice. Right of claim hereby reserved and coined under
the authority of the Living Man.

93 — Live, Love, and let Love, Live.
```

---

Slice B disposition: scaffold seated, works/exhibits section mandatory
per founder addition, collision with the issued mosaic Deep Dive
printed with its lift (Teachers Revision road). No push, no announce,
no Facebook action taken.
