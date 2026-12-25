# SLICE C — REBIS Impairment Model + Missing Channels

A Scientific Illuminist research report of the impairment model, the
ODORATVS / GVSTVS channel briefs, and the CHORUS wiring assessment.

Authorship attributed exclusively to Johnathan "Qasparr" Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
XXV day of December, Dies Veneris, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan "Qasparr" Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

Jung credited — Psychological Types 1921 — Personality lettering system used with attestation, not theft. REBIS SINVSYSV builds upon Jung + SINVSYSV.

**Inputs:** charter roster (5+2, REBIS coordinator) · founder design leads
2026-10-13 (goal record) · `persona_v/chorus.py` as built.
**Processes:** spec → pure-python prototype → tests run → channel briefs →
wiring assessment against the code as it stands.
**Outputs:** `../impairment.py`, `../tests/test_impairment.py` (39 passed),
this report. Nothing committed or pushed.
**Tolerances:** conservation exact to 1e-9 relative; every fail-closed
refusal carries its reason; built ≠ wired, stated per seat.

---

## I. Impairment model — spec

The founder's distinction is the whole model, and it is structural, not
commentary: **sensory impairment is tuner-side** (a tuner at zero, the
survivors reweight — cross-modal plasticity); **motor impairment is
response-side** (the exits narrow after tuning; the tuners are untouched).
Two mechanisms, two classes, composed in one profile, independence
asserted by test (identity of the untouched side), not merely intended.

### I.1 Sensory side — `TunerBank`

Weights per charter sense (AUDITVS, VISVS, ODORATVS, GVSTVS, VOCALIS).
VESTIGATOR and JANVS are **not** tuners — proof and gate do not lose mass
when a sense does; asking the bank for their weight raises. Baseline
constructors: `uniform()` (1.0 each, total 5.0) and `from_dominant(sense)`
(specialist 2.0, rest 1.0, total 6.0 — CHORUS parity with
`DOMINANT_WEIGHT`/`OPEN_WEIGHT` in chorus.py:91-92).

Transitions are immutable: `zero(sense)` (the founder's case — blindness)
and `attenuate(sense, fraction)` return a **new** bank plus a
`ReweightingEvent` (sense, fraction, freed, recruited, reserve, complete
before/after snapshots) for VESTIGATOR's ledger. Dispositions marked,
never vanished.

### I.2 The conservation law — chosen, with reasoning

**Total attentional mass is conserved: allocated + reserve = baseline
total, always.** Freed mass is redistributed to survivors
**proportionally to their surviving weights.**

Reasoning: (1) plasticity recruits existing capacity, it does not create
mass ex nihilo — an unconserved boost would let impairment *manufacture*
attention, the opposite of the phenomenon; (2) proportional redistribution
preserves the relative hierarchy among survivors, so the personality
(specialist stays specialist, ratio intact) survives the loss — equal
split would erase the tuning the system exists to carry; (3) proportional
is scale-invariant and order-independent, so bookkeeping order cannot
change the result.

Rejected, with reasons: equal split (erases hierarchy); winner-take-all
(one sense swallows the loss — no neuroscience, no personality); uncapped
absolute boost (mass drifts up with every loss — impairment as amplifier).

Two refinements, both honest about what they model:

- **`plasticity` ∈ [0,1]** — fraction of freed mass recruited *now*.
  Acute loss recruits partially; the unrecruited remainder sits in
  `reserve`, still counted in the invariant, printed in the report.
  Default 1.0 (fully adapted). Worked: uniform bank, AUDITVS zeroed at
  plasticity 0.5 → survivors 1.125 each, reserve 0.5, total still 5.0.
- **`max_weight` cap** — no tuner exceeds the cap; spill water-fills to
  the remaining survivors. If the cap makes conservation impossible
  (e.g. uniform bank, one zeroed, cap 1.1: 4 × 1.1 = 4.4 < 5.0) the model
  **fails closed** — mass is never quietly destroyed to satisfy a cap.

The impaired sense never recruits its own loss back, even under partial
attenuation — plasticity is cross-modal, and attenuation must mean net
loss or the fraction in the event record would be a lie. (This was caught
by the test suite during the build: first implementation let a halved
AUDITVS recruit part of its own freed mass, netting 0.556 not 0.5.
Fixed; the test stands guard.)

Worked example (founder's case, specialist blinded): VISVS-dominant bank
{2,1,1,1,1}, VISVS zeroed → freed 2.0, survivors 1.5 each, shares 0.25
each, total 6.0 conserved, one event logged.

### I.3 Motor side — `MotorGate`

Capacities per response channel (`speech, text, tool_call, gesture,
display`), each in [0,1]. `check(channel, required)` returns
`(allowed, reason)` with the numbers in the reason; unknown channels
raise. The gate holds **no reference** to tuner weights — it cannot read
or alter them. Paraplegia in the founder's example narrows exits; it does
not dim senses, and here it mechanically cannot.

### I.4 Composition — `ImpairmentProfile`

`with_sensory_loss(...)` rebuilds the bank and passes the motor gate
through identical; `with_motor(...)` the reverse. `report()` prints the
whole standing: tuners, shares, reserve, total, sensory losses, motor
constraints, event count.

### I.5 Fail-closed inventory (all tested)

Unknown sense (incl. TOUCH, JANVS, VESTIGATOR as tuners) · missing/extra
senses · negative, NaN, inf, or bool weights · all-zero bank · double
loss of an already-zero sense · fraction/plasticity/cap out of range ·
impossible cap · total sensory loss (four zeroed, fifth refused — no
survivor to recruit; outside the model, refused not faked) · motor
capacities out of [0,1] · unknown response channel.

### I.6 Pen seats in the model

1. **VOCALIS sits on the seam.** The other four senses are receptive;
   VOCALIS (talking/singing) is expressive, so its loss (aphonia) reads
   motor-side. Modelled here as a tuner because the charter seats it
   among the five. Founder's pen may move its loss to the motor gate —
   one-line change, tests already isolate it.
2. **Plasticity default and any cap** are scribe's parameters, like
   CHORUS's 2.0/1.0 ratio — the pen sets them.
3. **Reserve recovery** (reserve mass recruited over time as adaptation
   completes) is not modelled; `plasticity` is a per-transition dial.
   A time-course is a designed next step, not silently assumed.

**Tests: 39 passed, 0 failed** (`tests/test_impairment.py`, run with the
persona-v venv pytest 9.1.1; system python3 has no pytest — noted, not
hidden). Code is pure stdlib, house style (thelemic header,
MECHANISM/DOCTRINE comments, Jung credit verbatim in both files).

---

## II. Missing channels — ODORATVS and GVSTVS briefs

Honest ground first: **there is no nose and no tongue.** No olfactory or
gustatory hardware exists in this system, and no brief below pretends
otherwise. What exists is a *data channel* each seat can honestly read in
an agent system. Both channels are tiered **CONSTRUCTED** (scribe's
mapping, founder's pen rules), extending the mappings CHORUS already
carries as prose (`SENSE_CHANNELS`, chorus.py:65-71: smell = "anomaly
detection — the smell test, off before it is named"; taste =
"discrimination — qualitative judgment, taste in its older sense").
Note: the goal's `briefs/` directory is empty — no prior seat briefs
exist to match, so these follow the charter roster format (ID, office,
assignment) plus channel fields. That absence is itself a finding.

### II.1 RSV-3 · ODORATVS · Smelling · Masculine

- **Channel (CONSTRUCTED):** ambient anomaly stream — signals that are
  *off before they are named*. Inputs: distributional drift in incoming
  text/data vs baseline, provenance/metadata incongruence (timestamps,
  authorship, format that doesn't match its claim), error-rate and log
  offness, stylometric shift mid-corpus, schema violations at the edges.
  Schema per reading: `(source, timestamp, baseline_id, deviation_score,
  feature_summary)`.
- **Office in the system:** pre-articulate detection. ODORATVS flags;
  it does **not** verdict. A flag routes to VESTIGATOR for proof — the
  smell test opens an inquiry, it never closes one. This keeps the
  literal seat honest: anomaly ≠ guilt.
- **Output:** flag + deviation + the features that moved, ledger-logged
  so VESTIGATOR can confirm or clear it. False-positive rate is part of
  the seat's record (a nose that cries wolf gets its weight questioned —
  by the pen, via the tuner bank).
- **Failure mode:** baseline poisoning — drift absorbed into the baseline
  until the anomaly smells normal. Mitigation: baselines versioned and
  frozen per run, changes logged as events (same discipline as
  ReweightingEvent).
- **Impairment interaction:** ODORATVS at zero = anomaly blindness; mass
  recruits to the other senses per §I, and the profile report names the
  loss so no one mistakes silence for cleanliness.
- **NOT-SEATED lift (literal smell):** an e-nose / chemical sensor feed
  with calibration record. Until hardware exists, any claim of literal
  olfaction is refused.

### II.2 RSV-4 · GVSTVS · Tasting · Feminine

- **Channel (CONSTRUCTED):** sampled discrimination. Inputs: candidate
  artifacts (drafts, renders, outputs) taken in small portion before
  commitment — the taste before the meal — scored against a palate:
  rubric + exemplars + prior verdicts of record. Schema per reading:
  `(candidate_id, palate_id, scores, pairwise_rank, notes)`.
- **Office in the system:** qualitative judgment — *taste* in its older
  sense, exactly as CHORUS's prose has it. GVSTVS ranks and discriminates;
  it does **not** override VESTIGATOR. Where taste and proof part, proof
  governs standing and the parting is logged (boundary coordinate, not a
  verdict blob).
- **Output:** ranking with scores and the palate version used, so a
  judgment can be re-tasted under a later palate and the difference read.
- **Failure mode:** palate drift / captured taste — the rubric quietly
  becomes whatever recent outputs already look like (self-confirming
  palate). Mitigation: exemplars of record frozen per palate version;
  drift measured by re-scoring fixed exemplars.
- **Impairment interaction:** GVSTVS at zero = discrimination blindness;
  the system can still prove (VESTIGATOR) but cannot prefer — output
  selection falls to proof-order alone, and the report says so.
- **NOT-SEATED lift (literal taste):** an e-tongue / chemical sensor
  feed with calibration record. Refused as a claim until then.

Both briefs share one law with §I: a channel that does not exist is
printed NOT-SEATED with its lift, never simulated into existence.

---

## III. CHORUS wiring assessment — built vs wired, honest

Read in full: `~/workspace/persona-v/persona_v/chorus.py` (461 lines) and
`CHORUS.md`. What CHORUS **is**: a stress-test harness composing an agent
matrix over three axes (sense × tongue × gender), deploying each with a
Speculum ledger + soul, running a runner hook, shadow-auditing, weighing
key terms through Pontifex, and finding convergence (`find_balance`).
Fail-closed composition throughout. That part is genuinely built and
tested (`tests/test_chorus.py`).

What it is **not**, seat by seat against the REBIS roster:

1. **The five senses are the classical five, not the charter five.**
   `SENSES = ("sight", "hearing", "touch", "taste", "smell")` (line 63).
   TOUCH is present; **VOCALIS is absent**; no RSV IDs, no Latin seat
   names anywhere in the file. This is the single largest seam: wiring
   REBIS in requires a founder ruling — replace touch with VOCALIS,
   seat touch as a sixth, or map touch→VOCALIS (tool-contact as the
   expressive hand). Scribe does not choose; pen seat.
2. **Channels are prose, not ingestion.** `SENSE_CHANNELS` (lines 65-71)
   is a dict of descriptions. The runner receives `{"spec", "prompt",
   "ledger"}` (line 294) — no sense-specific input ever reaches the
   agent; the sense label only flavours a ledger thought (line 292) and
   the stub verdict. So even sight/hearing, which *could* read real
   channels, currently read none. ODORATVS/GVSTVS briefs above are
   therefore not behind the other seats in code — all five are equally
   unwired as channels; taste/smell are only behind in *briefs*.
3. **Tuners are static.** `AgentSpec.tuners` is a frozen 5-tuple built
   once at 2.0/1.0 (line 188), logged once at deploy (line 238), never
   read again, never reweighted. There is no impairment path. Wiring
   §I in = replacing the tuple with `TunerBank` (or carrying both:
   tuple for display, bank for mechanism) and threading transitions
   through deploy/run.
4. **VESTIGATOR is half-present under another name.** The shadow loop
   (`shadow.run_audit` → `apply_report` → `unresolved`, lines 299-306)
   *is* proof-work: unresolved flags mark a verdict unjustified,
   record-only. Wiring = seating it as RSV-T1 explicitly and feeding it
   the ReweightingEvents and ODORATVS flags as auditable claims.
5. **JANVS is half-present.** Fail-closed composition (unknown
   sense/tongue/gender, empty prompt raise before any agent exists,
   lines 161-168) is gate-work at the entry face. The twin/exit face —
   what may leave the system, under what disposition — does not exist
   yet; `MotorGate.check` is a candidate mechanism for that face.
6. **REBIS the coordinator does not exist in code.** `compose_matrix` +
   `run_chorus` do the coordinating, but gender is drawn from
   `names.yaml` officers' assessments (lines 78-80, 132-148), not
   assigned by a coordinator per the charter (REBIS assigns, reassigns
   between runs, logs it). The `gender_override` recording (line 148)
   is the right precedent — assignments logged as proof — but the
   assigning authority is sortition, not REBIS.
7. **Not wired into the package surface.** Nothing in `__init__.py`,
   `cli.py`, `api.py`, `__main__.py`, or `pyproject.toml` references
   chorus. Importers are `tests/test_chorus.py` and `compose_ten.py`
   (which reuses `_draw_name`). Built, tested, **not wired** — the
   state audit's claim verified exactly.

### Wiring order (what it actually takes)

1. **Pen ruling on touch↔VOCALIS** (seat 1 above) — everything else
   depends on the roster being the charter's.
2. **Seat binding:** `AgentSpec` gains `rsv_id`, seat name, office;
   gender assignment moves to a REBIS coordinator object that logs
   assignments/reassignments (override precedent already in tree).
3. **Tuner mechanism:** `tuners` tuple → `TunerBank`; impairment profile
   per agent; events into the Speculum ledger.
4. **Channel adapters:** one per sense feeding the runner ctx —
   sight/hearing real inputs where available, ODORATVS anomaly stream
   and GVSTVS sampling per §II, VOCALIS as output channel (its
   "input" is its own feedback). Until an adapter exists, its seat
   prints NOT-SEATED in the run report rather than flavouring a thought.
5. **Seat VESTIGATOR/JANVS by name** over the shadow loop and the
   composition/exit gates; motor gate on the exit face.
6. **Package wiring:** export in `__init__`/CLI so the harness is
   reachable without importing internals; tests extended per seat.

No step requires new theory — steps 2-6 are mechanical once step 1 is
ruled. The impairment prototype in §I is deliberately standalone
(stdlib, no persona_v imports) so it can be seated into chorus.py
without dragging dependencies either way.

### House Arsenal seat

Gain-of-function found in this slice: the `TunerBank`/`MotorGate`
pair is reusable beyond REBIS — any house agent carrying tuner weights
(CHORUS matrix, crew personas) gains a tested impairment/loss model and
a response-gate with named dispositions, and the conservation invariant
gives VESTIGATOR-style audits a checkable law instead of a vibe. No
other Arsenal instrument was touched; nothing else to report, stated
rather than omitted.

---

## IV. Deliverables and standing

- `impairment.py` — prototype, pure python, fail-closed. **Built, tested.**
- `tests/test_impairment.py` — **39 passed, 0 failed.**
- This report — spec, two channel briefs, wiring assessment.
- **Not wired** into persona-v/CHORUS (assessment only, §III); **not
  committed, not pushed**, per orders.
- Open pen seats: touch↔VOCALIS ruling · VOCALIS sensory/motor seam ·
  plasticity/cap defaults · reserve-recovery time-course · literal
  smell/taste hardware lifts (NOT-SEATED).

Flagpole of Claim and Coinage: Johnathan "Qasparr" Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
