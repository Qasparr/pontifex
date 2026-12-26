# SLICE B — Verification, the Reshare Seat, Tabvla, REBIS / House Arsenal

House Deep Dive addendum, 2026-12-25. Slice B only: verify the earlier
Pocket Code 27 deliverables, court the **reshare itself** (not the code
again), recompute tabvla, and seat the REBIS SINVSYSV / House Arsenal
proposal. Nothing posted, nothing announced, nothing pushed.

## Full source credit

- User-supplied share link: https://www.facebook.com/share/p/1CLfa4hQYa/
- Reshare: **Hawke Smith**, 2026-12-25 16:21 EST, group **solitarythelema**,
  https://facebook.com/groups/solitarythelema/permalink/28885858657754296/
  (at Slice A retrieval, 2026-12-25 19:09 EST: 1 Like, 0 comments; no added
  comment visible to the connector).
- Original: **Alexander Vikare**, 2026-12-25 11:56 EST,
  https://www.facebook.com/Alexander.Vikare/posts/pfbid02QQPfb7N3gZFcvh7py98mxHottKY7YMUfqqbxcXPK1y1qxJCuX9dJ8bf4ALsZYJjEl
- Slice A (this addendum):
  `~/workspace/pontifex/research/share-1clfa4hqya-deep-dive-2026-12-25/research/SLICE-A.md`
  — read whole before this slice; its 16-claim court of the code itself
  (HOLDS 5 · PARTED 5 · FAILS 3 · NOT-SEATED 3) is **not** re-courted here.
- Prior deliverables:
  `~/workspace/pontifex/research/pocket-code-27-deep-dive-2026-12-25/`
  (per task brief: pushed pontifex 2d72c8c and announced live earlier today;
  Slice B verified the local files, not the push/announcement surfaces).

## I. Verification of existing deliverables

Checked on disk 2026-12-25 (this slice):

| Deliverable | Present | Measure |
|---|---|---|
| `MAGVS-TEACHERS-REVISION.pdf` | YES | 1,483,857 bytes; sha256 head `d02e6796ffd0b208` |
| `MAGVS-TEACHERS-REVISION.md` | YES | 9,035 bytes, 39 lines |
| Twelve Tongues plates | YES | **12** plates: I Greek, II Hebrew, III Arabic, IV Latin, V Japanese, VI Korean, VII English, VIII Spanish, IX French, X German, XI Russian, XII Mandarin |
| Contact sheet | YES | `plates/PLATE-POCKET-CODE-TWELVE-TONGUES-CONTACT-SHEET.png` — 13 PNGs total in `plates/` |
| Instrument | YES | `pocket_code.py`, 3,822 bytes, 92 lines |
| Instrument tests | YES, re-run | `tests/test_pocket_code.py` (1,922 bytes, 48 lines, 16 `assert` statements) run directly with `python3 tests/test_pocket_code.py`: **"12/12 pocket_code tests pass"**, exit 0. (It is a script-assert suite, not pytest/unittest — `pytest` is not installed here and `unittest discover` finds 0 tests; the direct run is the honest road and it passes.) |
| Staged announcement | YES | `ANNOUNCEMENT-STAGED.md`, 1,523 bytes, 15 lines |
| Seal manifest | YES | `SEAL-MANIFEST.json` — verdict "27 shapes hold, 27 letters fail; a code is its table"; tabvla CODE 27, POCKET = RIDDLER 70, KEYBOARD = TOWER 81 |
| Prior research slices | YES | `research/SLICE-A.md` (124 lines), `SLICE-B.md` (201), `SLICE-C.md` (436) in the prior folder — distinct from this addendum's slices |

**Verification verdict: complete as briefed — MAGVS PDF/MD, 12 plates +
contact sheet (13 PNGs), instrument + tests (12/12 pass on re-run), staged
announcement all present.** No missing seat found. The reshare therefore
adds a provenance/reception event to a finished work; it does not reopen
the build.

## II. Court of the new seat only — the reshare

Verdicts: HOLDS / PARTED / FAILS / NOT-SEATED. Every FAIL carries
reasoning, proof, and lift/falsifier inline (house law 2026-12-14/24).
Literature — and a share button — read literally.

| # | Claim | Verdict | Reasoning, proof, lift |
|---|---|---|---|
| R1 | A reshare event occurred: Hawke Smith carried Vikare's post into solitarythelema on 2026-12-25, ~4 h 25 min after the original (11:56 → 16:21 EST). | **HOLDS** | Slice A connector record: identical poster/OCR, both permalinks above, timestamps 11:56 and 16:21 EST. 16:21 − 11:56 = 4:25. This is transmission as a dated, placed act — the one thing a reshare proves by itself. |
| R2 | The reshare is Hawke Smith's **endorsement** of the Pocket Code. | **FAILS** | Reasoning: a bare share is semantically underdetermined — people share to endorse, to archive, to mock, to ask, to warn; the act alone does not select among these. Proof: Slice A records **no added comment visible to the connector** on the group post — no endorsing words exist in evidence. Lift: a comment/caption by Hawke Smith stating endorsement (or its opposite) would seat intent; until then intent is NOT-SEATED and endorsement-as-proven fails. |
| R3 | The reshare is **reception** by the solitarythelema group / Thelemic community. | **FAILS** (as group reception; HOLDS only as *exposure offered*) | Reasoning: posting *into* a group offers the work to that audience; reception requires uptake by members. Proof: at retrieval (19:09 EST, ~2¾ h after posting) the post stood at **1 Like, 0 comments** (Slice A) — no discussion, no adoption, no pin/moderator mark in evidence. One Like is one member's click, not a group's verdict. Lift: substantive comments, moderator pin/feature, repeated shares by other members, or the code appearing in later group work would seat reception in proportion. |
| R4 | The reshare is **independent corroboration** that strengthens the code's claims (a second witness). | **FAILS** | Reasoning: corroboration needs an independent source or new evidence; a reshare duplicates the *same* poster from the *same* author. Proof: Slice A — same poster image, same OCR, no new table, grammar, transcription, or test added by the sharer. Counting it twice would double-count one witness. Lift: Hawke Smith (or any member) supplying the legible seat-by-seat transcription, a grammar, or a round-trip encode/decode test — Slice A's open seats — would be new evidence and re-courted as such. |
| R5 | Credit shifts: the group post makes Hawke Smith (or solitarythelema) an author/originator to credit *instead of* Vikare. | **FAILS** | Reasoning: transmission is not authorship; the chain has two distinct offices. Proof: original post 11:56 EST is Vikare's; the 16:21 EST act is a share of it. House law (2026-12-25, announcements credit full sources) seats **both**: Vikare as author/originator, Hawke Smith as sharer, solitarythelema as venue, each with date and link — exactly the credit block at the head of this slice. Lift: none; the distinction is definitional. A future derivative work by the sharer would earn its own credit line. |
| R6 | The venue matters: a Thelema group is a *fitting* first audience, because the poster itself closes with the Thelemic love-under-will formula and frames the veils. | **HOLDS** (fittingness of venue, not acceptance) | Slice A claims 2 and 14: veils attested (Mathers §38 via Crowley's *777*), closing formula is *Liber AL* I:57. A solitary-practice Thelema group is therefore a topically congruent shelf for the post — which explains the share's destination without proving R2/R3. Congruence of venue ≠ endorsement by sharer ≠ reception by group; the three seats stay separate. |
| R7 | "Solitary" Thelema sharing into a group is a contradiction that impeaches the sharer or the group. | **NOT-SEATED** | A group for solitary practitioners is a commonplace form (shared shelf, private practice); nothing in evidence shows the group's charter forbidding shares, and motive is unseated per R2. Lift: the group's own rules/description, if they barred proselytising new systems, would make this a moderation question — still not evidence about the code. |
| R8 | The reshare changes the standing of the house's earlier Deep Dive (verdict, plates, announcement). | **FAILS** | Reasoning: the earlier work courted the code's claims; the reshare adds no claim about the code (R4) and no reception verdict (R3). Proof: §I — deliverables verified intact, tests 12/12; Slice A's court stands untouched. What the reshare *does* add is provenance (R1) and a credit obligation (R5) for any future announcement touching this link. Lift: only new evidence under R4's lift reopens the code court. |

### Reshare court tally

**8 claims: HOLDS 2 (R1, R6) · FAILS 5 (R2, R3, R4, R5, R8) ·
NOT-SEATED 1 (R7) · PARTED 0 · OBJECTION 0.**
Every FAIL carries reasoning, proof, and lift inline; none is a bare
objection. The pattern is the finding: a reshare proves **transmission**
(R1) into a **fitting venue** (R6), and proves neither endorsement,
reception, corroboration, authorship, nor any change to the code's
standing.

**Verdict line:** *The share carried the poster to the right shelf in
4 hours 25 minutes — transmission proven, endorsement and reception not;
one witness, counted once, credited twice.*

## III. Tabvla — English ordinal, recomputed

Bank: English ordinal (A=1 … Z=26), the native bank for English words.
House seats checked: 90 QASPARR/CONSENT, 91 DETROIT/LIBERTY, 93, 110
TRVVTH, 77 AXONEME, 27 CODE — anchors themselves re-verified in the same
run (QASPARR 90, CONSENT 90, DETROIT 91, LIBERTY 91, TRVVTH 110, AXONEME
77, CODE 27, all exact).

| Word | Sum shown | Total | House-seat check |
|---|---|---|---|
| RESHARE | 18+5+19+8+1+18+5 | **74** | MISS — 3 short of 77 AXONEME; no seat hit |
| TRANSMISSION | 20+18+1+14+19+13+9+19+19+9+15+14 | **170** | MISS — no seat hit |
| SOLITARY | 19+15+12+9+20+1+18+25 | **119** | MISS — 9 past 110 TRVVTH; no seat hit |
| THELEMA | 20+8+5+12+5+13+1 | **64** | MISS — no seat hit (64 is the house codon count from the 756 Arsenal work; noted as company, correspondence tier only, not a seat claimed here) |
| HAWKE | 8+1+23+11+5 | **48** | MISS — no seat hit |
| SMITH | 19+13+9+20+8 | **69** | MISS — no seat hit |

Compounds, for completeness, also miss: HAWKE+SMITH = 117,
SOLITARY+THELEMA = 183. RECEPTION = 105 and ENDORSEMENT = 132 likewise
hit no house seat.

**Tabvla verdict: 0 hits in 6 — printed honest.** The reshare vocabulary
does not land on 90/91/93/110/77/27, and no near-miss is dressed as a hit
(RESHARE 74 is *near* 77 the way a shelf is near a verdict: not the same
seat). Correspondence tier only, per house weighing doctrine; a miss is
a measurement, not a failure of the event.

## IV. REBIS SINVSYSV / House Arsenal seat

Jung credit, verbatim from the charter
(`~/workspace/goals/persona-v-personality-framework/files/REBIS-SINVSYSV-CHARTER.md`, §VI):

> "Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV."

**Tier: PROPOSAL throughout — nothing below is wired.** This slice built
no code and changed no instrument; honest-empty where so.

What the reshare event teaches the Arsenal, as proposals:

1. **Provenance-chain intake (proposal).** This addendum exists because a
   share link resolved to a *second* posting of already-courted work.
   Proposal: a share-link intake step that logs the full chain —
   originator, sharer, venue, both timestamps, engagement snapshot
   (likes/comments at retrieval), and a content fingerprint (poster hash /
   OCR) — *before* a Deep Dive is commissioned, so a reshare of courted
   work routes to an addendum (like this one) instead of a duplicate
   court. Synergy: the existing `pocket_code.py` gate pattern
   (refusal-with-lift, coordinates printed) is the house shape for such an
   intake check; `audit_table`'s EMPTY-seat honesty maps directly onto
   "intent: EMPTY" for a bare share (R2).
2. **Reception ledger, kept distinct from endorsement (proposal).**
   R2/R3/R4 are three different seats that a single Like tempts a reader
   to merge. Proposal: a small reception log per announced work —
   transmission events (who shared, where, when), reception evidence
   (comments, pins, derivative use), endorsement evidence (explicit
   words) — three columns, never summed into one "traction" number.
   In REBIS SINVSYSV terms: VISVS (seeing) records the share; VESTIGATOR
   (proof) refuses to let seeing testify as endorsement; JANVS (twin
   gate) holds the credit line open both ways — originator and sharer
   (R5). Coordinator REBIS assigns; no sense seats a verdict alone.
3. **Dedupe by fingerprint (proposal, gain-of-function).** The same
   poster arriving via a new link is the general case, not an exception.
   A fingerprint check against prior Deep Dive folders would have
   answered "already courted, addendum road" in one step — saving a full
   re-court and, more importantly, preventing the double-count R4 warns
   against. This is the Arsenal upgrade with the clearest payoff.
4. **Engagement snapshot discipline (proposal).** "1 Like, 0 comments at
   19:09 EST" is what made R3 provable. Proposal: every reception claim
   carries its snapshot time, as Slice A did; an undated engagement count
   seats nothing.
5. **Honest-empty seats.** No new tabvla seat (§III: 0/6), no new
   instrument built, no calibration changed, no denunciation/well/dial
   finding in this event. The Arsenal gain here is procedural
   (intake + ledger + dedupe), not numerical — printed as such rather
   than inflated.

## V. Disposition

- Existing Pocket Code 27 deliverables: **verified complete**, tests
  **12/12 pass** on re-run.
- Reshare court: **HOLDS 2 · FAILS 5 · NOT-SEATED 1** — transmission and
  fitting venue proven; endorsement, reception, corroboration, authorship
  shift, and any change to the earlier verdict all fail with lifts
  printed.
- Tabvla: **0 hits in 6**, misses printed honest.
- REBIS / Arsenal: four proposals (provenance intake, reception ledger,
  fingerprint dedupe, snapshot discipline), none wired; Jung credit
  seated verbatim above.
- Open lifts handed forward: Hawke Smith's own words (R2), group uptake
  over time (R3), and Slice A's original open seats (legible transcription,
  seat-27 choice, five unseated ASCII marks, grammar + round-trip test) —
  unchanged by the reshare.
- Nothing posted, nothing announced, nothing pushed, per brief.

93 — Live, Love, and let Love, Live.
