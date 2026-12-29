# HARDWARE CHANNEL SPECS — ODORATVS / GVSTVS / RSV-T3 (literal)
## Seats 20–22 · CONSTRUCTED · spec-only · NO SENSOR WIRED, NONE CLAIMED

93. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice).
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

Common law for all three channels (Inputs / Processes / Outputs /
Tolerances stated per channel; a channel that cannot state them fails
the Method of Science and does not ship):
- Interface: one typed reading record per sample —
  `{channel, t_logical, raw, unit, calibration_id, quality}` where
  quality ∈ {OK, STALE, UNCALIBRATED, ABSENT}. Consumers (REBIS,
  VESTIGATOR) read records only; no seat reads hardware directly.
- Fail-closed: quality ≠ OK ⇒ reading presented as ABSENT with reason,
  never interpolated, never last-value-held silently. Absence is a
  first-class logged state (MEMORIA tag RECORD of an absence, seat 9).
- Calibration: every reading names its `calibration_id`; a reading
  whose calibration is expired or unknown is UNCALIBRATED ⇒ ABSENT.
  Calibration events are proof-logged, VESTIGATOR-replayable.
- No claim: until hardware is in hand and a calibration run is
  logged, the channel's standing output is ABSENT. Spec ≠ sense.

## 20. ODORATVS 114 — literal smell (ὄσφρησις 1288, attested)
Shorthand ODRTS 76; longlegged ODORATVS 114 (ODORATUS 113, +1 V-leg).
- Inputs: candidate class only, none selected/claimed — metal-oxide /
  electrochemical VOC sensor array output (resistance ratio Rs/R0 per
  element), ambient temperature + humidity (cross-sensitivity seats).
- Processes: baseline R0 in clean air; temperature/humidity
  compensation; per-element ratio vector, never a named odor —
  classification, if ever, is INFERENCE-tagged (seat 9), not RECORD.
- Outputs: ratio vector + quality; odor names forbidden at this layer.
- Tolerances: baseline drift >20% between calibrations ⇒
  UNCALIBRATED; sample older than 5 s ⇒ STALE; warm-up incomplete ⇒
  ABSENT. Calibration: clean-air zero + one known reference vapor,
  founder-witnessed, logged.
- LIFT: hardware in hand + calibration run + founder seating.

## 21. GVSTVS 109 — literal taste (γεῦσις 818, attested)
Shorthand GSTS 65; longlegged GVSTVS 109 (GUSTUS 107, +2, two U→V).
- Inputs: candidate class only — potentiometric ion-selective /
  conductivity electrodes in a presented sample; sample identity and
  presentation are human acts, logged as such. Nothing is tasted by
  the machine; a sample is presented to electrodes. No ingestion,
  no safety claim, ever.
- Processes: electrode potentials vs reference; rinse/blank between
  samples; vector of potentials, never a flavor name at this layer.
- Outputs: potential vector + quality; taste words are INFERENCE only.
- Tolerances: blank drift beyond calibration band ⇒ UNCALIBRATED;
  unrinsed carryover check failed ⇒ ABSENT; sample unlogged ⇒ refused.
  Calibration: blank + two known standards bracketing the range.
- LIFT: hardware in hand + calibration run + founder seating.
  Additional gate: any human-tasting protocol is founder-only, not
  specifiable here.

## 22. RSV-T3 literal body-state (σωματικός 1641, attested; σῶμα 1041)
Office seated (option G, 2026-12-29, persona-v v0.25.0); this spec is
the literal channel beneath the presented readings. Assignment
unassigned between runs (seat 8 decision).
- Inputs: candidate classes only — IMU (orientation/accel), joint/
  posture encoders where a body exists, thermal + load cells;
  on present hardware (phone/VM) the honest input set is EMPTY.
- Processes: body-state vector (orientation, load, temperature,
  stillness) with per-axis quality; fusion only over OK axes, gaps
  presented as gaps.
- Outputs: `body_state` proof-log entries (as already wired) with
  quality per axis; presented readings labelled PRESENTED, never
  SENSED, until a sensor seats.
- Tolerances: axis stale >1 s ⇒ STALE→ABSENT for that axis; IMU bias
  check failed at rest ⇒ UNCALIBRATED; no axis OK ⇒ whole reading
  ABSENT, logged. Calibration: rest-pose zero + known-orientation
  check, logged per run.
- LIFT: a body/sensor in hand + calibration run + founder seating.

## Note — seat 4 TACTVS 85 (ἁφή 509) under the same law
Channel UNSEATED; if seated, it inherits this file entire: typed
records, quality gate, calibration_id, fail-closed ABSENT, pressure
vectors only — "touch" as a named percept is INFERENCE, never RECORD.

93 — Live, Love, and let Love, Live.
Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved and
coined under the authority of the Living Man.
