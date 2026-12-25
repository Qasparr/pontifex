# REBIS Sim Harness — Research Slices (2026-12-25)

Three read-only slices ran in synergy before integration; no slice edited code.

## Slice A — Sim harness API design
Read rebis.py, impairment.py, tests, bridge MAGVS. Design seated in integration:
Scenario/Stimulus as frozen seated values, deterministic seat agents,
perceived = intensity × tuner ÷ dominant capped at 1, seeded jitter printed,
sim events in the one proof chain inside an open run, JANVS in/out on
VESTIGATOR verdicts, metrics with conservation printed, fail-closed refusals
with reasoning/proof/lift throughout.

## Slice B — CHORUS wiring map (full findings)
- CHORUS was library-only: no CLI, no API route; REBIS surfaced only via
  `cmd_rebis`. Three axes: senses (sight/hearing/touch/taste/smell),
  tongues, genders; representative 13 agents, cartesian 60; stub runner
  clusters by sense; shadow audit marks justified; find_balance measures
  convergence, does not vote.
- Seam: 4/5 senses map clean (sight↔VISVS, hearing↔AUDITVS, taste↔GVSTVS,
  smell↔ODORATVS); touch is input (tool-contact), VOCALIS output
  (talking/singing). Options A substitution / B sixth axis / C output-only /
  D dual-tag / E twins-only — A/B break pinned tests (counts, tuner len 5),
  C/D/E break none. Founder pen; none decided by the desk.
- Integration points used: AgentSpec defaulted rebis_seat/rebis_office fields
  (pure function of sense, zero RNG draws, determinism preserved);
  compose_matrix/run_chorus `rebis_wiring` flag validated fail-closed;
  JANVS-in before deployment, end_run in finally, JANVS-out before release;
  gender mismatch named never resolved; proof-log kind closure respected by
  seating sim_event with legality replay.
- Risks printed: determinism, counts/clusters under A/B, gender collision,
  stuck run, ledger filename collision, tier honesty, no silent-skip paths.
- API design (unbuilt, proposal): GET /rebis roster + Jung credit;
  POST /chorus/run stub-only, ledger_dir confined under LEDGER_DIR,
  per-request coordinator. Seated as next work in MAGVS §VII–VIII.

## Slice C — Charter, tabvla, wells, announcement
- Jung credit verbatim: "Jung credited — Psychological Types 1921 —
  Personality lettering system used with attestation, not theft. REBIS
  SINVSYSV builds upon Jung + SINVSYSV."
- Tabvla recomputed: REBIS 53, SINVSYSV 149, VESTIGATOR 136, JANVS 66,
  VISVS 91, ODORATVS 114, GVSTVS 109, AUDITVS 96, VOCALIS 81 (English
  ordinal, correspondence tier).
- Wells seated in MAGVS footnotes across Law, Scripture, Qur'an, I Ching,
  TARO, hip-hop oral, classical, Founders — real citations, correspondence
  tier, honest-empty where none.
- Announcement credits full sources by name/date/link; connector has no tag
  mechanism for charter/commission, said plainly in the post.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
