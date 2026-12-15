# Eight Corners / Two Quaternions / One Dirac Equation — Provenance + House Synergy

Child notes, 2026-12-15. Scope: public provenance on the supplied coordinates
only — `github.com/gpartin/LeanDiracDerivation`, its PR #83, Actions run
49551741984, and LeanPool PR 1371 — fetched 2026-12-15 ~16:40 UTC, plus the
house seats named in the commission. No announcement, no push. Every house
join below is **correspondence tier** unless marked otherwise; no forced
marriage, no correspondence upgraded to proof.

Four-element seat: Inputs = the four supplied public coordinates + named house
seats. Processes = fetch, separate verified record from author claim, map
holds/parts zero-point style. Outputs = this file. Tolerances = a status is
"verified" only where the fetched page itself shows it; everything else prints
as author-claimed or NOT-SEATED with its lift.

## I. Provenance — verified vs author-claimed

### Verified in the public record fetched

1. **Repository exists and is public.** `gpartin/LeanDiracDerivation`,
   "A Lean-verified derivation of the free linearized Dirac equation from two
   wave equations on a cubic lattice"; public, default branch `main`, created
   2026-11-07T22:54:49Z, 159 commits, 8 releases, MIT license, current commit
   `b8e8807cbb5661446389094e208c5684befb2c74` at fetch time.
   https://github.com/gpartin/LeanDiracDerivation
2. **The eight-corners / quaternion material is in the README on `main`**,
   under two headings fetched entire: "Eight real corners and a complex
   spinor" and "Which imaginary units are possible?" The README states: one
   real amplitude at each of eight corners; a signed flip map K with
   K² = −Id commuting with signed transport and mass grading; pairing the
   eight entries into four complex coordinates takes K to multiplication by
   i; `realCube_dirac_trajectory_iff` transports the derivative both
   directions for real mass and momentum. The commutant classification:
   F commutes with every free Hamiltonian iff F = a·Id + b·A + c·K + d·AK,
   composition is Hamilton quaternion multiplication, and F² = −Id iff
   a = 0 and b² + c² + d² = 1 — a sphere of compatible imaginary units, each
   norm-preserving, each carried to K by one constant orthogonal frame
   change, none fixed by all frame symmetries; selecting K takes the extra
   oriented entry (F e₀)₃ = −1.
3. **Claim boundary is printed by the repo itself.** Free linearized
   transverse sector of the declared action only; explicitly not a nonlinear
   localized electron, interacting charge, exchange statistics, magnetic
   response, g = 2, SI calibration, MeV mass (native m = χ₀ = 19 lattice
   units), nonlinear transport, experimental validation, or finite-time
   convergence of arbitrary lattice solutions. Process disclosure: human-
   directed, AI-assisted; "Independent expert physics review remains
   welcome" — i.e. not claimed as already independently physics-reviewed.
   Reproduction road printed: `python scripts/verify_release.py`, pinned
   Lean/Mathlib, verifier rejects unfinished proofs and checks axiom
   dependencies of the final theorem.
4. **PR #83 exists, is by gpartin, and shows Merged.**
   "Classify the quaternion commutant and all compatible real Dirac frames."
   https://github.com/gpartin/LeanDiracDerivation/pull/83
5. **Actions run 49551741984 succeeded.** Triggered via pull request
   2026-12-15 13:31, branch `proof/cube-commutant`, head `6d625e0`, status
   Success, total 8m 19s (build 8m 14s), one Node.js deprecation warning.
   This verifies the PR head built in CI; it does not by itself verify the
   English interpretation of the theorems.
   https://github.com/gpartin/LeanDiracDerivation/actions/runs/49551741984
6. **LeanPool PR 1371 exists, by gpartin, and is not shown merged.**
   "Classify the real Dirac cube's quaternion commutant and sphere of
   compatible complex structures."
   https://github.com/LeanPool/lean-pool/pull/1371
   The fetched page carries an LLM review (reviewed head
   `c292b94adabf36c0b586e5db9e961630ce39be59`) with computed verdict
   `request_changes`: Faithfulness pass (eight headlines match Lean
   statements; build and lint passed for the reviewed head), Significance
   pass, Sources pass (25 card declarations match the pinned upstream),
   Code quality flag (advisory: reuse Mathlib quaternions, share sign/
   coordinate definitions), and **Novelty block** — one headline
   (`realCube_spin_half`) repeats the Pool's existing half-scale result for
   the same signed cube; the rest is partial overlap with existing algebra
   results, the new content being unique coordinates for this cube's
   endomorphisms, which of them square to −Id, and one norm-preserving
   intertwiner per compatible unit across all mass/momentum/time. The review
   footer also prints that CI was not green for that commit at review time —
   printed beside the rubric's build-pass line, both coordinates standing,
   neither smoothed. So "awaiting review" is already parted by the record:
   an automated review has landed and asks for changes; no human merge is
   shown in the fetched text. Lift for a stronger status: a later fetch
   showing merge, or a human review verdict on the PR.

### Author-claimed (printed as claim, not verified here)

- **The Facebook post itself** — Greg Partin, 2026-12-15, "EIGHT CORNERS,
  TWO QUATERNIONS, ONE DIRAC EQUATION" — is commission-supplied. An exact-
  title web search returned no Partin/Facebook result seating it, so date,
  wording, and framing stand as supplied, NOT-SEATED in this child's record.
  Lift: the post URL or a capture in the dossier.
- **"All seven modules checked locally"** and the PR #83 body summary
  (classification by a cyclic corner, Hamilton multiplication and division,
  sphere of complex structures, **two-quaternion decomposition**,
  norm-preserving trajectory equivalence, obstruction to a preferred unit;
  scope = fixed free real cube, all masses and momenta) are the author's PR
  description. Merged status + green Actions corroborate that code landed
  and built; the seven-module count and the semantic summary were not
  independently re-derived in this seat. Note the fetched README phrases the
  algebra as one quaternion commutant (F = a + bA + cK + dAK) over R⁸ with
  two rank-four cubical copies in the wider chain; "two quaternions" as a
  title phrase is the author's framing, correspondence to R⁸ ≅ H ⊕ H /
  two copies to be seated by the court child, not assumed here.
- **"One Dirac equation"** as a physical claim: the repo's own boundary
  (item 3) is narrower — free linearized sector of a declared action. Any
  reading beyond that boundary is author/audience gloss, not repo claim.
- Prior LeanPool acceptances (earlier Dirac imports) were outside the
  supplied coordinates for this child and are not relied on here; PR 1371's
  own review is the provenance of record for this round, and it is
  `request_changes`, not acceptance.

### Zero-point summary of provenance

Agreement holds at: public repo, eight-corner real representation and
quaternion-commutant sphere now on `main`, PR #83 merged with green CI,
LeanPool submission live. It parts at: LeanPool acceptance (blocked on
novelty duplication, changes requested), independent physics review
(welcomed, not seated), and physical-electron scope (repo itself declines
it). The honest headline is therefore *machine-checked classification,
merged upstream, under requested-changes review downstream* — strong, and
exactly that strong.

## II. House synergy seats — holds / parts, correspondence tier

### 1. Founder mapping: "The 5 spoke the 8 thru the 7 and anchored at 8" (mother vowels)

- **Holds:** the number 8 is load-bearing in both houses and in both it is
  an *anchor*, not a decoration — eight corners carry the whole real state;
  eight spokes/course-arcs carry the founder's anchored row. Both systems
  also confess that 8 alone does not fix orientation: Partin needs the extra
  oriented entry (F e₀)₃ = −1 to select K from the sphere; the house mapping
  needs the 5-thru-7 traversal to seat the 8. Selection-by-extra-data is the
  shared office.
- **Parts:** mother vowels are a discrete, named, sounded five (3 anchors
  I·A·U + 2 departures E·O, thru the 7, anchored at 8); the quaternion sphere
  is a continuous S² of unnamed imaginary units with no vowel, spoke, or
  direction assigned, and the theorem proves *no* point is preferred by
  symmetry. Mapping a vowel to a corner or to a point (b,c,d) would be
  display only, CONSTRUCTED, and would part from the theorem at exactly the
  no-preferred-unit coordinate. The mother vowels do not part; the
  identification does.
- **Tier:** correspondence. Reasoning rides with it: count-and-anchor agree,
  substance and selection-law part.

### 2. Two-Turn Return plates (360 flip / 720 return)

- **Holds:** this is the closest mathematical seat. K² = −Id and K⁴ = Id
  (sibling court audit: A² = K² = (AK)² = −I, AK = −KA, K⁴ = I, sphere
  J² = −I on 200 points, all pass) is the same sign law the plates enact:
  one turn flips the sign, two turns return. Spin-one-half behaviour in the
  repo's scoped consequences and the house 360/720 plates are two dresses
  of one group fact, SU(2) double-covering rotations.
- **Parts:** the plates are house instruments (image/rite/audio seats);
  Partin's K is a signed bit-flip on corner amplitudes commuting with a free
  Hamiltonian. Nothing in the repo claims a plate, a rite, or a performance
  consequence, and nothing in the plates proves a commutant. The join is
  the sign law, not the objects.
- **Tier:** correspondence, with the shared algebra itself attested in both
  records separately. Gain-of-function candidate (proposal, not built): a
  plate frame that walks J around the (b,c,d) sphere and shows the sign
  flip at every point, not only at K — the sphere generalizes the plate's
  single axis.

### 3. 77 Sphere spiral sync (Resonantia Engine)

- **Holds:** sphere-as-selector. Partin's compatible imaginary units form a
  unit sphere and every point gives a valid complex frame with norm
  preserved; the house 77 Sphere is likewise a spherical field whose office
  is synchronization/frame-holding in the Engine. Both refuse a single
  privileged axis while keeping total measure (sum of squared amplitudes;
  spiral-sync energy seat) invariant under frame choice.
- **Parts:** measure and dynamics part entire. 77 (and 77³, 31-node pyramid)
  appear nowhere in Partin; his sphere is S² in commutant coordinates, not
  a lattice of sites, and the transport between frames is one constant
  orthogonal map, not a spiral synchronization process. No frequency,
  phase-lock, or audio consequence is claimed or implied by the theorem.
- **Tier:** correspondence of office (sphere holding frame-choice under an
  invariant), NOT-SEATED as mechanism. Lift: a house build that actually
  parametrizes a Resonantia frame by a unit (b,c,d) and measures the
  invariant — then it seats as CONSTRUCTED instrument, still not as Partin.

### 4. Denunciation Calibration

- **Holds:** method. Denunciation Calibration is known-input/known-output:
  it proves the reference can be trusted and marks where trust stops, never
  audit evidence. Partin's repo performs the same office in its register —
  printed claim boundary, verifier rejecting unfinished proofs, axiom audit,
  and a downstream review that caught a duplicated headline. The LeanPool
  novelty block is, in house language, a calibration reading: the instrument
  (Pool review) measured overlap and refused to seat a repeat as new.
  Sibling audit denunciations (CUBE→UBECAY, DIRAC→IRACDAY, SPHERE→ERESPHAY,
  SPINOR→INORSPAY) are calibration readings of the title words only.
- **Parts:** a denunciated form proves nothing about corners, quaternions,
  or Dirac; the calibration seat must not be cited as evidence for or
  against Partin's theorems. Conversely Lean kernel checking is stronger
  than calibration within its scope — it seats the formal statements, which
  Pig Latin never seats for a corpus.
- **Tier:** correspondence of method; the boundary travels with the tool.

### 5. Tabvla / Vestigator / Wells

- **Holds:** audit architecture. Tabvla's claim rows, Vestigator's recompute,
  and the Wells' multi-tradition footnoting answer to the same hunger as
  `verify_release.py` + axiom check + proof-chain docs + LeanPool's five
  rubrics (faithfulness / novelty / significance / sources / code quality).
  Each house can read the other's table: a claim, its court, its boundary,
  its lift. Partin's oriented-entry disclosure — extra data named as extra
  data — is exactly the house rule that a constructed seat prints its
  reasoning inline.
- **Parts:** courts differ. Lean's kernel is a single formal court with
  decidable verdicts inside the formalization; the Wells are deliberately
  plural and correspondence-bearing. A Tabvla BUILT row is not a Lean
  theorem and a Lean theorem is not a Wells verdict; importing either
  verdict into the other's ledger without re-courting would part at the
  court coordinate.
- **Tier:** correspondence, with a concrete Arsenal gain below.

### 6. Inscriptional V/VV

- **Holds:** only at the weighing seat. Sibling audit: QUANTUM 107 →
  QVANTVM 109 in inscriptional dress (+1 per U→V, the house arithmetic);
  SPINOR weighs 91 on the ordinal bank, in the company of the seated 91s —
  correspondence tier, printed as such.
- **Parts:** Partin's identifiers, notation, and title keep their own
  spelling entire; inscriptional orthography governs house infrastructure
  and Latin, never another author's record. No V/VV reading of "quaternion"
  or "corner" is offered; forcing one would part from both the orthography
  rule (ordinary prose untouched) and the provenance rule (record byte-
  exact).
- **Tier:** correspondence at the number, parting at the text. Both printed.

## III. House Arsenal seat (vigilance, per standing order)

- **Update found:** the quaternion-commutant classification is a new public
  instrument shape for the Arsenal's calibration bench — a *complete*
  enumeration of compatible frames with an obstruction proof (no preferred
  unit), not a single chosen frame. House audits that pick a frame (dial
  orientation, vowel anchor, plate axis) can borrow the discipline: state
  the sphere of alternatives, then name the extra datum that selects.
- **Synergy:** LeanPool's five-rubric review table is a ready Vestigator
  template — faithfulness, novelty, significance, sources, code quality,
  each with evidence and a computed verdict. Adopting the *shape* (not the
  verdicts) would give Tabvla a novelty/duplication row it currently
  carries only informally; the duplication catch on `realCube_spin_half`
  is the worked example of why that row earns its seat.
- **Gain-of-function candidates (proposals, none built, none claimed):**
  (a) J-sphere selector plate generalizing Two-Turn Return from one axis
  to the whole (b,c,d) sphere; (b) a Resonantia frame parametrized by a
  unit imaginary quaternion with measured norm invariance, seating the
  77 Sphere correspondence as CONSTRUCTED instrument or killing it by
  measurement; (c) an oriented-entry field in Tabvla — every constructed
  assignment names its selecting datum the way (F e₀)₃ = −1 names K.
- **Empty seats, honestly:** no house code was imported (repo is MIT, but
  import is a founder/desk decision, not this child's), no Lean build was
  run locally in this seat, and no contact with the author was made or
  implied. Lift for each: an explicit order naming it.

## IV. Dispositions

- Provenance: seated as above; FB post NOT-SEATED pending URL/capture;
  LeanPool 1371 = `request_changes`, not acceptance, as of fetch.
- Synergy: six seats mapped, all correspondence tier, holds and parts
  printed at their coordinates; no forced marriage.
- Nothing announced, nothing pushed, no author contacted.
