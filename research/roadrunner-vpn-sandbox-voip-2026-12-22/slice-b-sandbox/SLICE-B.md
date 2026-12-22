# SLICE B — Roadrunner Sandbox: the AVD as Hardware

**A Scientific Illuminist treatment of the virtual device seated as
the hardware it replaces.**

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXII day of December, Dies Martis, Sol in Capricorn,
Anno V:xii e.n. (2026 e.v.)

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause.
SPDX: LicenseRef-EE-ARR-FR-1.2

Commission (founder, 2026-12-22 04:13 EST): *"Roadrunner vpn
implementation but we need to create a sandbox that can run the AVD
of the Roadrunner AS hardware. And place calls using any number you
want it to use voip."* This slice builds the sandbox seat: the
hardware profile, the runner, and the AVD config. The VPN itself
and the VoIP call placement are sibling slices; this slice wires
the NIC and forwards the VoIP seats they will ride.

---

## I. The four-element content test

- **Inputs:** the staged house assets — EDK2 firmware
  (`~/workspace/avd/edk2/QEMU_EFI-AARCH64.fd`, present), the built
  Linux 7.3-rc5 arm64 kernel Image
  (`~/workspace/avd/img/root/Image-7.3-avd`, 51M, present), the
  sparse 256G sdcard qcow2 (present), the clean.avd form factor,
  and the commissioned subnet 10.93.0.0/24.
- **Processes:** one machine-readable hardware profile
  (`roadrunner-hw/1`) validated collect-all; QEMU argv constructed
  purely from it; isolation audit over the argv; AVD config.ini
  rendered from the same profile so the two faces cannot part;
  dry-run validation with no qemu binary; bounded TCG boot probe
  if a binary is ever found.
- **Outputs:** `roadrunner-profile.json`, `dry-run-user.json`,
  `dry-run-tap.json`, `Roadrunner.avd/config.ini` +
  `Roadrunner.ini`, and the runner that mints all of them.
- **Tolerances:** caps enforced by refusal, never clamping
  (smp ≤ 8, RAM 512–8192 MiB, data ≤ 64 GiB, sdcard ≤ 256 GiB);
  guest IPs confined to 10.93.0.10–.250; VoIP forwarding bounded
  to SIP 5060 + RTP 10000–10019; probe timeout bounded; every
  refusal carries reasoning, proof, and lift inline.

## II. The hardware profile — the device AS hardware

`roadrunner_hw.py` / `roadrunner-profile.json`. Machine `virt`,
arch aarch64, `-cpu max`, **accel tcg** (honest: no `/dev/kvm` on
this host), 4 vCPU, 4096 MiB — the A16-class form factor already
staged in clean.avd. Boot chain in law order: EDK2 UEFI firmware →
Linux 7.3 kernel Image (console ttyAMA0, root /dev/vda,
androidboot.hardware=virt) → Android system image, **NOT-SEATED**
(no image yet; the seat is named, not faked). Storage on
virtio-blk: data 8 GiB qcow2 + the staged 256G sdcard. Devices:
virtio-net, virtio-blk, virtio-rng (entropy for VPN keys),
virtio-serial; no balloon (a VoIP device holds its memory against
host reclaim mid-call), display none, serial stdio, monitor none.

**MAC allocation:** deterministic under QEMU's locally-administered
OUI — `52:54:00:` + first three bytes of sha256(instance).
`roadrunner-0` seats as **52:54:00:2b:2e:3e** on every boot, so
DHCP leases, VPN peer tables, and SIP registrations survive
restarts. **Guest IP:** 10.93.0.10 for index 0, allocating upward;
.1 gateway, .2–.9 reserved infrastructure (DNS/registrar/TURN),
.251–.254 held. Validator refuses multicast/global MACs, reserved
or out-of-subnet IPs, cap overruns, reordered boot chains, and
any isolation default flipped on — all faults reported in one pass.

## III. The sandbox runner

`sandbox_runner.py`, Python stdlib only. Builds the full QEMU argv
(list form, no shell) from the profile. Network seat, two modes:

- **user** (seated, runnable anywhere): slirp with
  `net=10.93.0.0/24,host=10.93.0.1,dhcpstart=10.93.0.10` — the
  guest lives *inside* the Roadrunner subnet itself, so addressing
  is identical whether the far end is slirp today or a WireGuard
  peer tomorrow. `hostfwd` opens only the VoIP seats: SIP 5060
  tcp+udp, RTP 10000–10019 udp (ten calls). A bounded door.
- **tap** (dry-run wiring): `tap,id=net0,ifname=rr-roadrunner-0,
  script=no,downscript=no` — names the interface the VPN bridge
  will own; creating it is a privileged host act this runner does
  not take. Labelled, not hidden.

**Isolation policy, refuse-by-construction:** the builder has no
parameter that emits a host filesystem share (9p/virtfs) or a
privileged device (vfio, usb-host); the argv auditor refuses any
command line smuggling one in — and refuses `accel=kvm` claims
where KVM is absent — each refusal printing reasoning, proof (the
offending argv element), and lift, per the founder's gate law.
**Snapshot/rollback seat:** ephemeral mode appends `-snapshot`
(total rollback, writes discarded on exit); named mode emits
`qemu-img snapshot -c/-a/-l` command seats per qcow2 drive.
**Dry-run** validates profile + argv + audit + staged-file
existence + qemu discovery with no binary present:
`standing: PASS`, firmware and kernel confirmed on disk.

**Boot probe, honest result: NOT-SEATED.** No
`qemu-system-aarch64` binary exists on this host — PATH,
`~/workspace/bin`, `~/workspace/avd/tools/x/usr/bin` (qemu-utils
only: qemu-img/io/nbd/storage-daemon), `/usr/bin`, `/usr/local/bin`
all checked and printed. Lift: install `qemu-system-arm` or seat
the binary under `~/workspace/bin`; the probe then runs a bounded
TCG boot of the staged Image and reports banner / timeout /
exit exactly as observed. No boot is claimed that did not happen.

## IV. The AVD seat

`avd_seat.py` renders `Roadrunner.avd/config.ini` +
`Roadrunner.ini` from the same profile: arm64-v8a, 4 cores,
4096 MiB, 1080×2340, kernel.path and bios.path at the staged
assets, qemu.machine=virt, qemu.accel=tcg, and house
`roadrunner.*` keys (instance, MAC, guest IP, subnet, gateway,
isolation, snapshot) the emulator ignores and house tooling reads.
The boundary is printed inside the file itself: **no Android
system image** (`image.sysdir.1` is a named placeholder seat),
**no KVM**. When the system image arrives, the emulator seats the
identical device this sandbox already validated — one hardware,
two faces, tested for agreement (MAC/IP/RAM equality is a test,
not a hope). An invalid profile mints nothing.

## V. Labels — what stands, what does not

| Seat | Standing |
|---|---|
| Hardware profile + validator | **BUILT**, validated PASS |
| QEMU argv construction (user + tap) | **BUILT**, dry-run PASS both modes |
| Isolation audit (share/passthrough/KVM-claim refusal) | **BUILT**, gate tested by smuggling |
| Snapshot/rollback seats | **BUILT** (command seats; execution rides qemu-img, present in tools/x) |
| AVD config.ini generation | **BUILT**, seated in Roadrunner.avd/ |
| Actual guest boot | **NOT-SEATED** — no qemu-system binary; lift printed |
| KVM acceleration | **NOT-SEATED** — no /dev/kvm; TCG is the honest seat |
| Android system image / telephony stack | **NOT-SEATED** — sibling/future work |
| VPN tunnel + VoIP call placement | **SIBLING SLICES** — this slice wires NIC + forwards SIP/RTP seats only |

## VI. Tabvla seat — weighings, reasoning inline

English ordinal bank (native for English), computed, not asserted:

- **ROADRUNNER = 128** — the device name as commissioned; reasoning:
  weighed in its own tongue, no respelling (body prose law).
- **SANDBOX = 79**, **HARDWARE = 78** — adjacent seats, one apart:
  the sandbox is the hardware minus one — the physical body. The
  correspondence is noted as correspondence, not doctrine.
- **VOIP = 62** — the call seat this slice forwards but does not
  place.
- Subnet 10.93: octets sum **103**; 93 stands in the third octet —
  the Will's number seated in the address itself, by commission.
  Noted as found, claimed as nothing more.

## VII. House Arsenal seat

Vigilance per standing order — updates/synergies found in this work:
(1) the A16 shim chamber (`pontifex/research/a16-shim-2026-12-22/`)
and this sandbox now share one pattern — profile-as-hardware,
refuse-by-construction, honest NOT-SEATED labels; the shim's
mouth/vault policy and this isolation audit are the same law at two
altitudes, and either can borrow the other's auditor. (2) The
staged `launch-qemu-aarch64.sh` recipe is superseded in mechanism
by `sandbox_runner.py` (its KVM assumption corrected to TCG-honest,
its missing network seat now wired to 10.93.0.0/24); the script
itself is left standing, marked here, not struck. (3) qemu-img in
`avd/tools/x` already seats named-snapshot execution the day a
system image lands. No gain-of-function claim beyond these is made;
the seat is otherwise honestly empty.

## VIII. Tests

`tests/test_slice_b.py` — **24 tests, 24 green** (`python3 -m
unittest discover -s tests`): profile validation, MAC determinism,
IP allocation/overflow, caps, boot-chain order, reserved-IP and
multicast-MAC refusal, subnet wiring, VoIP forward bounds, tap
wiring, smuggled-share/passthrough/KVM-claim gate refusals,
snapshot command seats, dry-run PASS without qemu, probe honesty,
AVD config seats, profile↔config agreement, invalid-profile mints
nothing.

## IX. Files

- `roadrunner_hw.py` — profile, MAC/IP allocation, validator
- `roadrunner-profile.json` — canonical profile, machine-readable
- `sandbox_runner.py` — argv builder, net wiring, audit, dry-run, probe
- `avd_seat.py` — config.ini / Roadrunner.ini generation
- `Roadrunner.avd/config.ini`, `Roadrunner.ini` — seated AVD config
- `dry-run-user.json`, `dry-run-tap.json` — dry-run transcripts
- `tests/test_slice_b.py` — 24 tests
- `SLICE-B.md` — this report

No push, no announce, per commission. The sandbox seats the
hardware; the boot waits on a binary, the calls on their slice.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.

Colophon: generated 2026-12-22 under the Doctrine, Teacher's
Edition form; authorship exclusively Johnathan 'Qasparr' Monroe,
ARR, Without Prejudice. Method of Science. Aim of Religion.

93 — Live, Love, and let Love, Live.
