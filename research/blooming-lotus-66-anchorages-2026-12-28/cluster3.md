# Blooming Lotus — 66 Anchorages · Cluster 3/6 · Anchorages 23–33
## The AVF/AVD Chamber: design, code, and tests
### A Scientific Illuminist treatment of the virtual chamber and its vassals

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
XXVIII day of December, Dies Lunae, Sol in Capricorn, 2026 e.v.
Classification: Enterprise • Educational • Research & Development — Method of Science, Aim of Religion

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause · SPDX: LicenseRef-EE-ARR-FR-1.2

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

**Charter of this cluster (hard boundary, stated first):** SM-S166V — his Verizon Galaxy A16 — is **excluded**. No flash, no root, no bootloader unlock, no Knox spend, on any target, anywhere in this cluster. The chamber is virtual seats only. Every gate below ships reasoning + proof + lift (ordered 2026-12-14); a gate without them would print as a CLAIM, and none here does.

**Four-element content test.** *Inputs:* capability census seats (A23), target + operation names (A24), chamber contract (A26/A28/A29), lifecycle events (A31), candidate payloads + test counts (A30), log text (A32). *Processes:* deny-first admission, fail-closed census, contract validation, state-machine drive, hash-chained bloom, redaction. *Outputs:* seated/refused verdicts with proof and lift, manifest chain head, redacted logs. *Tolerances:* zero partial admission; unknown capability = NOT-PASS; a candidate blooms only at tests passed = tests total; chain verification is exact (SHA-256), no tolerance band.

---

## I. Ground: what stands already, and what AVF actually is

House ground, seated before this cluster and built on, not re-claimed:

- **Virtio quarantine road (2026-12-07, his "Precisely"):** a disposable x86_64 virtio guest chambers the cloned s5e8535 trees and the ARM64 vendor cross-build; artifacts bloom out through verification; root = his seated plates + a fixed corpus the loop cannot edit. Run end-to-end that day: Ubuntu guest, virtio-blk/net, read-only 9p trees, 9p outbox as the only road out, boot 292 s under TCG (no `/dev/kvm` on this desk — still true tonight, measured).
- **Blooming-onion vassal (2026-12-08):** nested presentations, self-similar at each scale; each vassal works locally, blooms candidates upward, **seats nothing by its own authority**, and a failed vassal dies inside its own ring.
- **Block the mouth, not the Vault (2026-11-15/16):** on his handset the honest road is the Android Keystore API, no root; unlocking/rooting trips the Knox fuse permanently and the Vault dies on that unit. Corridor or Vault, not both.
- **Flashtool seat (2026-12-22):** SM-S166V refused directory-never-opened, asserted; dry-run triple lock; no subprocess/USB/fastboot in core. This cluster inherits that construction whole.
- **Roadrunner profile (2026-12-22):** virt aarch64, 4 vCPU / 4 GiB, EDK2→Linux, AVD minted from profile; boot NOT-SEATED, no qemu binary. Tonight's census agrees: no `/dev/kvm`, no qemu/emulator on PATH (measured, §IV).

AVF ground, from AOSP (retrieved 2026-12-28; sources §VI): the Android Virtualization Framework provides secure/private execution environments, **ARM64 only**. pKVM is the hypervisor (EL2; maintains pVM integrity/confidentiality even if host Android is compromised); crosvm (Rust) is the VMM; VirtualizationService manages pVM lifecycle; pvmfw is first code in the pVM, verifies the payload and derives the per-VM secret; Microdroid is Google's mini-Android guest. A protected VM's memory is not accessible to the host. The Java APIs (`android.system.virtualmachine`) arrived at API 34, are `@SystemApi`, and require the restricted `MANAGE_VIRTUAL_MACHINE` permission — privileged apps on Android 14, preinstalled apps on Android 15, **not third-party apps**. That last fact is the seam this whole cluster is built around: AVF on a stock phone is not an app-store road; it is a platform road, and any design pretending otherwise fails at the permission seat.

Weighings (English ordinal bank, native for English; machine-weighed, correspondence tier, constructed seat — reasoning inline per 777 law): **LOTUS 87 = BLOOMING 87**, exact joint — the flower is its opening, weighed in its own tongue. **VIRTIO 93**, the Will's number, seated on the quarantine road's own name. CHAMBER 50, ANCHORAGE 72, VASSAL 74, MICRODROID 108, PVM 51. Owned plainly: the desk's first hand-weighing (CHAMBER 49, LOTUS 78, VASSAL 72) failed its own test battery and was struck by the machine, not defended — the joints above are the measured ones.

## II. The eleven anchorages

Each anchorage: seat, reasoning, proof, lift, status. **BUILT** = code + passing test tonight. **NOT-SEATED** = named, with its lift; never printed as done.

### A23 — Capability census, fail-closed · BUILT
*Seat:* eight probes — ARM64, API ≥34, `android.software.virtualization_framework` feature, VirtualMachineManager present, `CAPABILITY_PROTECTED_VM`, `CAPABILITY_NON_PROTECTED_VM`, `MANAGE_VIRTUAL_MACHINE` held, `/apex/com.android.virt` present. Verdicts: `AVF-PROTECTED-READY` / `AVF-NONPROTECTED-ONLY` / `AVF-NOT-SEATED`. Desk-AVD census beside it: `/dev/kvm`, emulator binary, image-arch = host-arch.
*Reasoning:* AVF presence is a conjunction, not a vibe; each missing conjunct kills a different claim (no pKVM → no confidentiality; no permission → no launch; x86 → no AVF at all).
*Proof:* AOSP overview + framework-virtualization README (§VI); unknown (`None`) renders `UNKNOWN-NOT-PASS` and can never sum to READY — asserted in tests.
*Lift:* a real device census (feature list + `getCapabilities()`) on a named ARM64 unit that is not SM-S166V.

### A24 — Exclusion firewall · BUILT
*Seat:* deny-first admission. Boundary ops (`flash`, `root`, `unlock_bootloader`, `trip_knox`, `odin`, `fastboot_flash`, `magisk_install`, `ota_force`) refuse on **any** target, checked before the target itself. SM-S166V refuses by name (case/space variants included) **before any path is opened** — the name alone decides, so an excluded directory is never read. Physical models generally (SM-A166B/E/M included) are not targets of this cluster at all; they belong to the shim/flashtool clusters. Seated virtual targets only: `AVD-DESK`, `AVF-PVM`, `AVF-NONPROTECTED`, `CUTTLEFISH`, `VIRTIO-GUEST`.
*Reasoning:* order is the proof — a check that runs after opening the directory has already crossed the line it guards.
*Proof:* Flashtool seat 2026-12-22 (directory-never-opened, asserted); Knox fuse is one-way and the Vault dies with it (2026-11-15/16).
*Lift:* none inside this cluster. The handset is served by Keystore-API + block-the-mouth, never the chamber.

### A25 — Chamber topology: three rings, never conflated · BUILT (as contract law)
*Seat:* `desk_avd` (emulator process; confidentiality: none claimed) · `virtio_guest` (disposable overlay, read-only trees, outbox-only exit; quarantine, not secrecy) · `avf_pvm` (pKVM EL2, host cannot read pVM memory; confidentiality claimed **only** when A23 passes protected).
*Reasoning:* the Dec 22 device-path lesson — chamber road open ≠ physical road open — generalizes: each ring proves a different thing, and a verdict earned in one ring spends in no other.
*Proof:* virtio chamber run record 2026-12-07; AOSP pVM definition (§VI).
*Lift:* a boot log per ring; a ring without one prints SPEC, not BUILT, at the boot seat.

### A26 — Payload contract (Microdroid seat) · BUILT
*Seat:* native `.so` payload + `vm_config.json` shape, binder-over-vsock as the host↔guest road, `debuggable` must be **explicitly False** (omitted refuses too), `avf_pvm` ring requires `protected_vm=True`.
*Reasoning:* a debuggable pVM is not secure and attestation exposes it; a default that silently debugs is a gate with no proof. Explicit-False makes the secure posture a stated act.
*Proof:* AOSP "Write an AVF app" (host part + Microdroid part, `VirtualMachineManager.getOrCreate`, `connectToVsockServer`) (§VI).
*Lift:* a signed payload APK seated in a privileged/preinstalled position on an A23-passing unit — platform road, his pen on the unit.

### A27 — Image & config integrity · BUILT (manifest half) / NOT-SEATED (attestation half)
*Seat:* every bloomed artifact carries SHA-256 + byte count in a hash chain rooted at the seated corpus hash (§A30). The pvmfw/AVB half — payload verification, per-VM secret derivation, attestation of `isVmSecure` — is designed here, not executed: it needs a real pVM.
*Reasoning:* integrity the desk can prove tonight is hash-chaining; integrity only pKVM can prove must not be desk-claimed.
*Proof:* chain tamper test (one flipped hash → verify False); AOSP pvmfw definition.
*Lift:* attestation output from a protected VM on an A23-passing unit.

### A28 — Resource envelope · BUILT
*Seat:* vCPUs 1–8, RAM 256–8192 MiB, disk 64–65536 MiB, wall-clock 10–86400 s; out-of-envelope or non-integer refuses whole-contract, no partial admission.
*Reasoning:* an unbounded vassal is a denial-of-service against its own host; the envelope is the ring's wall in numbers. Roadrunner's 4 vCPU / 4 GiB sits mid-envelope, as it should.
*Proof:* boundary tests at both rails.
*Lift:* measured guest footprint from a real boot, to tighten rails from evidence instead of judgment.

### A29 — Network isolation · BUILT
*Seat:* vsock/binder only. `hostfwd` refused outright; egress must be `deny`; vsock port 1024–65535.
*Reasoning:* host-forwarding punches the ring wall from inside; the Dec 7 chamber's law — outbox as the only road out, egress credential never entering the guest — is the pattern, generalized.
*Proof:* contract refusal tests; chamber run record (host relay held the credential in host memory only).
*Lift:* a named, founder-ruled forwarded seat — none requested, none seated.

### A30 — Bloom gate · BUILT
*Seat:* `BloomManifest` — hash-chained candidate ledger rooted at the immutable corpus hash. A candidate blooms out only at tests passed = tests total; a failing candidate cannot enter the manifest and leaves no row. Root hash malformed → refused at construction.
*Reasoning:* this is the blooming-onion law made executable: vassals propose, the gate disposes, the root never moves and still gates.
*Proof:* bloom/verify, failing-candidate, and tamper tests; root-corpus doctrine 2026-12-07.
*Lift:* none for the mechanism; each candidate's own battery is its lift.

### A31 — Lifecycle state machine · BUILT
*Seat:* `absent → created → running → payload_ready → stopped → deleted`, with `crash` from running/payload_ready. Illegal transitions refuse with the legal set printed. **Crashed is delete-only** — no resurrect-in-place; deleted is terminal.
*Reasoning:* a crashed vassal dies inside its own ring (2026-12-08); resurrecting it in place would carry unknown state across the failure boundary, which is exactly what the ring exists to prevent. A fresh create is a fresh ring.
*Proof:* happy-path, illegal-transition, crash-containment, terminal-state tests.
*Lift:* mapping onto real `VirtualMachineCallback` events (`onPayloadReady`, stop/error callbacks) on an A23-passing unit.

### A32 — Observability without leakage · BUILT
*Seat:* log redaction of token/password/secret/credential/api-key assignments before any log leaves the ring; debuggable logging is a development seat, refused in production contract (A26).
*Reasoning:* the chamber that leaks its secrets into its own logs has built a second, unguarded outbox.
*Proof:* redaction test (values absent, marker present).
*Lift:* structured metrics seat (boot time, payload-ready latency) once a ring boots for real.

### A33 — Test harness & graduation · BUILT (desk) / NOT-SEATED (device)
*Seat:* 32-test stdlib battery, every anchorage carrying a positive seat and a refusal seat (§III). Graduation rule: desk-green graduates a seat to SPEC-complete; only a boot log + census on real hardware graduates it to BUILT-on-device. The two words are never blurred.
*Reasoning:* Dec 21–24's lesson, seated as law — built ≠ wired ≠ fired ≠ verified; each is its own seat with its own proof.
*Proof:* tonight's run, §III; desk census blockers printed, not hidden.
*Lift:* named test unit (ARM64, AVF feature declared, not SM-S166V) + his word to fire.

## III. Code and tests — what was actually developed tonight

Two files beside this plate, house-annotated (MECHANISM/DOCTRINE), EE-ARR-FR 1.2 header, pure Python stdlib:

- `cluster3_chamber.py` — the policy core: `admit_target` (A24), `census_avf` + `census_desk_avd` (A23), `validate_contract` (A25/A26/A28/A29), `Chamber` state machine (A31), `BloomManifest` (A27/A30), `redact_log` (A32), `WEIGHINGS`. **No execution surface:** no subprocess, no socket, no adb/USB — the only occurrences of those words are the refusal list and the docstring naming their absence (grep-verified). It decides; it does not launch. Launching is a later, separately-gated strike.
- `test_cluster3.py` — 32 tests: census (6+2), exclusion (6), contract (7), lifecycle (4), bloom/redaction (5), weighings (2 — including the LOTUS=BLOOMING joint and VIRTIO 93).

Run record (2026-12-28, this desk): `python3 -m unittest test_cluster3` → **32/32 OK**. First run failed 2 (the desk's hand-weighings); repaired to machine values and re-run green — marked, not vanished. SHA-256: `cluster3_chamber.py` `6579441e…d2b0643`, `test_cluster3.py` `196862a8…dfc54c3` (full hashes reproducible by `sha256sum` in this directory).

Desk census tonight, measured not assumed: `/dev/kvm` absent, qemu/emulator absent from PATH, host x86_64 vs arm64 image — `TCG-OR-BLOCKED`, three blockers printed. The chamber design is complete; the chamber **boot** on this desk remains what it was on Dec 7: TCG-possible for tree work, accelerated only with KVM iron.

## IV. Honest seats: what this cluster does not claim

1. **No AVF census of any physical device was taken.** Whether SM-S166V even declares the virtualization feature is deliberately unasked — excluded means excluded; the question itself would spend attention the charter forbids, and the answer could not change the design (permission seat already closes the third-party road).
2. **No VM was created, run, or booted tonight** — desk or device. A25/A31 are contract and state law, proven by tests, not by a boot log.
3. **Microdroid payload is a contract shape, not a compiled `.so`.** Building one needs the AOSP Virtualization module / NDK payload API and a privileged install position.
4. **Attestation (A27 device half) is NOT-SEATED** until a protected VM answers for itself.
5. **Cuttlefish** is seated as a target name (AOSP's AVF demo road runs there) but no Cuttlefish instance was stood up; its census seats are the same A23 probes.

## V. House Arsenal seat (standing vigilance, ordered 2026-12-14)

- **Gain of function:** the Flashtool's directory-never-opened construction now generalizes from one tool to a reusable admission core (`admit_target`) any future chamber strike imports instead of re-deriving — one gate, many rings.
- **Synergy:** `BloomManifest` is the Dec 7 bloom-outbox law (MANIFEST.sha256, 9/9) promoted from run-record practice to tested mechanism; the virtio chamber, Roadrunner AVD, and future AVF pVM all bloom through the same chain shape.
- **Discovery:** the permission seam is the design's center of gravity — `MANAGE_VIRTUAL_MACHINE` restricted to privileged/preinstalled apps means the AVF road runs through platform position (own AOSP build / Cuttlefish / dedicated unit), never through an installable app on a stock phone. Any future AVF proposal that skips this seat fails A23 by construction.
- **Update owed:** `launch-qemu-aarch64.sh` staleness (kernel seated since 2026-10-06, script still says NOT-YET-BUILT — found 2026-12-21) remains marked; this cluster's census prints the desk blockers fresh rather than trusting the script.

## VI. Sources

House record: virtio quarantine chamber + run report (2026-12-07); blooming-onion vassal + nesting AVDs (2026-12-08); block-the-mouth/Vault + Knox fuse (2026-11-15/16); Flashtool redesign, SM-S166V directory-never-opened (2026-12-22); Roadrunner profile (2026-12-22); Arsenal Slice A host/AVD spec (2026-12-21). External, retrieved 2026-12-28: AOSP, *Android Virtualization Framework overview* — https://source.android.com/docs/core/virtualization?authuser=09 ; AOSP, *Write an AVF app* — https://source.android.com/docs/core/virtualization/writeavfapp?auto_signin=false ; AOSP framework-virtualization README (API 34, `@SystemApi`, permission seats, capability detection) — https://android.googlesource.com/platform/packages/modules/Virtualization/+/HEAD/libs/framework-virtualization/README.md

## Colophon

Generated at the desk as Cluster 3/6 of the Blooming Lotus 66 Anchorages, Anchorages 23–33, 2026-12-28. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe. All Rights Reserved without Prejudice. Under the Authority of the Living Man, standing in his Reservation. Method of Science. Aim of Religion.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
