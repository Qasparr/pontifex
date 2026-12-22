# SLICE B — AVD / Host / Kernel: The Unbuilt, Audited and Partly Built

*A Scientific Illuminist treatment of the clean AVD, its host seat, the
Linux 7.3 kernel, NTSYNC, and the Windows 11 ARM seat — what stands built,
what was built in this slice, and what cannot be built on this iron, with
proof and lift at every gate.*

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek,
-ARR, All Rights Reserved, Without Prejudice)
XXI day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
Reserved, Without Prejudice. Right of claim hereby reserved and coined
under the authority of the Living Man.
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

**Verdict, count first:** kernel + NTSYNC were BUILT but never BOOTED;
this slice booted them. TCG guest, 1.376 s wall, `NTSYNC-PROBE VERDICT
PASS` — /dev/ntsync answered CREATE_SEM / CREATE_EVENT / CREATE_MUTEX /
WAIT_ANY / EVENT_READ / SEM_RELEASE / SEM_READ in a real guest. Android
userspace and the KVM host remain UNBUILT (2 blockers, §V). Tests 8/8.
Nothing announced, per commission.

Inputs: `~/workspace/avd/` tree (STATUS.md, launch script, config.ini,
kernel trees, EDK2, qcow2), `~/workspace/asw/` (NTSYNC fragment, roadmap),
arsenal Slice A host/AVD instrument, WIN11-PRO-WS-BOOTSTRAP.md.
Processes: read-only census + hashes, stale-text diff, cross-compiled
initramfs probe, TCG boots (kernel, EDK2), gate-law instruments.
Outputs: this file, `probe/`, `scripts/`, `logs/`, `test_slice_b.py`.
Tolerances: every seat below is measured on this host 2026-12-21 or
marked NOT-SEATED; a claim without a log line prints as a claim.

Weighings (English ordinal, reasoning inline): QEMU 56 = PROBE 56 exact —
the emulator and the instrument that finally interrogated it share a bank,
which is the slice in one joint. KERNEL 65, NTSYNC 95, HOST 62, AVD 27=3³.
Correspondence tier only; no engineering claim rides on them.

---

## I. The host, as measured (not as STATUS remembers it)

| Seat | STATUS.md (2026-10-03) | Measured 2026-12-21 |
|---|---|---|
| arch / CPUs | 2-core/7 GB box | x86_64, 4 CPUs, 7.8 GiB, host kernel 7.0.0-58-generic |
| `/dev/kvm` | absent, no vmx/svm | **still absent**; hypervisor flag only — this VM is itself a guest |
| `/dev/ntsync` (host) | — | absent (host kernel seat, not ours to flip) |
| qemu-system-aarch64 | not installed | **8.2.2 present** (`/usr/bin`) — STATUS stale here |
| aarch64 cross-gcc | wiped repeatedly | **13.3.0 present** |
| emulator/adb/sdkmanager | sdk/ empty | still absent; `avd/sdk/` still empty |

Reasoning: the two tools whose absence froze the October ladder have
arrived; the one device node that cannot arrive inside a guest VM has not.
That single coordinate splits the whole slice: everything TCG-provable is
now provable, everything KVM-shaped is still iron-shaped.

## II. AVD staging census — built, stale-labelled

Artifacts verified by hash (`logs/host-kernel-audit.json`):
kernel Image 52,726,272 B, sha256 `99343b16…`, ARM64 magic `ARMd` at
offset 56, byte-identical to the tree's `arch/arm64/boot/Image`;
EDK2 2,097,152 B, `_FVH` at offset 4136 (the `file` "TTComp" misread
STATUS warned of, confirmed); sdcard qcow2 256 GiB virtual / 196 KiB
actual, `qemu-img` clean; **system image absent** — the only missing
piece, exactly as arsenal Slice A seated.

Stale text, marked not vanished (detector in `scripts/host_kernel_audit.py`):
1. `launch-qemu-aarch64.sh` calls the kernel "NOT-YET-BUILT" (twice) —
   it exists since 2026-10-06. Run today it refuses (exit 3) on the
   system image alone, which is correct behaviour wearing a wrong label.
2. `clean.avd/config.ini` same stale placeholder language.
3. `avd/README.md` still says kernel "Building", boot "Not run".
4. `asw/README.md` says "No kernel has been built yet" — false since
   2026-10-06; its own ROADMAP.md says the opposite. README vs ROADMAP
   part at that coordinate; ROADMAP is the true bank.
5. STATUS.md bottom line ("only thing this tree cannot do yet is boot")
   is superseded by §IV below — TCG boot now done; KVM/Android boot not.

Launch-script defects beyond staleness (audit, not rewrite — the script
is issued work): `-bios` gives EDK2 no writable VARS (UEFI variables
cannot persist; pflash pair is the seated form, cf. `win11_arm_plan.py`);
`accel=kvm:tcg` silently falls back to TCG, so a "KVM boot" claim from
this script alone would be unproven; `root=/dev/vda` assumes drive order
(system raw first, sdcard second) with no initrd — Android init is not a
bare rootfs mount; no display/GPU/touch device, no adb forward. It is a
recipe sketch, and prints as one.

## III. Kernel 7.3 + NTSYNC — config seats

Tree `linux-7.3-rc5` (Makefile VERSION=7 PATCHLEVEL=3 EXTRAVERSION=-rc5),
build logs end `BUILD-EXIT:0` / `NTSYNC-BUILD-EXIT:0`. `.config`:
4,956 `CONFIG_` lines; seats verified `=y`: NTSYNC, ANDROID_BINDER_IPC,
VIRTIO_BLK/NET, SERIAL_AMBA_PL011, USB_CONFIGFS_MASS_STORAGE, ARM64_SVE,
BLK_DEV_INITRD, RD_GZIP, KVM (guest-side hypervisor support, distinct
from host /dev/kvm). System.map carries 15 ntsync symbols.
Parting coordinate: `CONFIG_BTRFS_FS=m`, but `config-fragment-btrfs`
demands `=y` (rootfs must mount before modules) — the rolling-release
engine's kernel seat was never merged into the 7.3 build; its scripts
pass their own test (15/15) against a rootfs that does not exist.
The 2026-10-25 ruling (hold rc5, skip rc7, rebase on final 7.3) stands;
no final-7.3 tree is on disk, so the rebase seat is open, not failed.
A 7.2.9 tree also sits staged and unused — marked, not vanished.

## IV. Built in this slice — the boot that STATUS said needed KVM

STATUS's own ladder: (1) compile ✓, (2) TCG boot to no-rootfs panic,
(3) Android userspace + KVM. Step 2 was never run. It is now run, and
strengthened past panic into a working userspace probe:

- `probe/ntsync_init.c` — static aarch64 PID 1; mounts devtmpfs, opens
  /dev/ntsync, exercises sem/event/mutex + WAIT_ANY through the real
  uapi ioctls (numbers from the staged `include/uapi/linux/ntsync.h`).
- `scripts/build_initramfs.sh` — cross-compile + gzip cpio (279,627 B).
- `scripts/tcg_smoke.sh` — QEMU TCG, `-cpu cortex-a72`, 512M, log capture,
  verdict from the probe's line. **Measured: PASS, 1.376 s wall, guest
  /init at 0.929 s, power-down at 0.981 s** (`logs/tcg-ntsync-boot.log`,
  244 lines). First strike failed honestly: SEM_RELEASE's arg is in/out
  (in = release count, out = prev count); passing 0xdead earned EOVERFLOW
  from `ntsync_sem_release`. Fixed at the coordinate, comment seated.
- EDK2 separately TCG-booted (`logs/tcg-edk2-boot.log`): banner
  "UEFI firmware (version 2024.02-2…)", falls to PXE — firmware genuine
  and live, no ESP seated, exactly as expected.
- `-cpu max` measured first: ~0.33 s guest per 100 s wall (SVE/SME under
  TCG). cortex-a72 is the honest smoke CPU; max remains the KVM-host seat.
- `scripts/host_kernel_audit.py` — the census/stale detector above, JSON.
- `scripts/win11_arm_plan.py` — §VI.
- `test_slice_b.py` — **8/8 PASS**, pinning hashes' seats, config, stale
  count, boot-log verdict, and Win11 gate law.

What this proves: boot chain (QEMU virt → kernel → devtmpfs → PID 1),
NTSYNC live in-guest (ASW Phase 1's "verify /dev/ntsync exists and
answers" — answered), EDK2 live. What it does not prove: KVM speed or
correctness, Android userspace, Wine/Box64 (ASW Phase 2), anything on
the physical A16. TCG is a witness, not a benchmark.

## V. Can't-seats — reasoning, proof, lift

1. **KVM boot.** Reasoning: /dev/kvm absent, CPU exposes only
   `hypervisor`; a guest cannot mint host virtualization. Proof:
   §I census. Lift: KVM-capable ARM64 (or x86_64) iron in hand; then
   `launch-qemu-aarch64.sh`'s recipe (labels corrected) + boot log.
   Falsifier: `/dev/kvm` appears on this host — re-run audit, seat flips.
2. **Android 17 userspace.** Reasoning: no system image on disk;
   AOSP build is multi-hour/high-RAM beyond this box's credible envelope,
   and no prebuilt image is seated. Proof: census `system_image: absent`.
   Lift: founder-seated image (built on bigger iron or official GSI-class
   download he rules in) placed at `img/root/system-android17.img`.
3. **On-device A16 kernel/NTSYNC.** Reasoning: SM-S166V bootloader locked,
   no unlock exists (avd/README research, 2026-10-03); stock kernel is
   Samsung's. Lift: unlock method verified on hardware, or different
   iron. ASW on the phone today rides Winlator's userspace path only.
4. **Final-7.3 rebase.** Lift: final 7.3 tarball seated + rebuild +
   re-run `tcg_smoke.sh` (the probe is the regression test now).
5. **btrfs rootfs seat.** Lift: merge `config-fragment-btrfs` (=y),
   rebuild, boot probe extended with a btrfs mount check. Buildable
   here; not burned in this slice because it changes the issued Image —
   founder's pen or a fresh order seats that rebuild.

## VI. Windows 11 ARM — three roads, kept apart

Confusing these is the standing error; the audit separates them:
(1) **ASW** — Wine + Box86/Box64 + NTSYNC on Android. No Windows kernel,
no licence seat. Kernel half now guest-proven (§IV); userspace half
unbuilt. (2) **Win11 ARM64 QEMU guest** — needs KVM ARM64 host, official
media, licence, TPM2 seat, virtio-win drivers, writable EDK2 VARS.
(3) **Win11 Pro for Workstations native** — WIN11-PRO-WS-BOOTSTRAP.md,
prepared kit, X Elite-class iron unacquired, TPM-first, Secure Boot ON.
Roads 2–3 share gates; `scripts/win11_arm_plan.py` seats the roster
(8 gates, unknown ≠ pass, argv as data, refuses missing media and
refuses TCG-on-x86 as an install road). On this host: SPEC, lifts
printed in `logs/win11-arm-plan.json`. No ISO fetched, no licence
conjured, no TPM faked — those seats are the founder's money/pen.

## VII. House Arsenal seat

Gain-of-function found and seated: the initramfs-probe pattern is a
general instrument — any future kernel (final 7.3, btrfs merge, GKI
candidate) gets a 1.4-second guest verdict instead of a boot-log hope.
Synergy: arsenal Slice A's host gates + this slice's boot proof compose
— its `boot_log_seated` gate now has a TCG-tier log to point at, with
the KVM tier still honestly open. Denunciation/wells/tabvla seats: no
new finding in this slice, empty seat printed with that proof.

## VIII. Dispositions

BUILT (this slice): probe, initramfs, tcg_smoke, audit + Win11
instruments, tests 8/8, two boot logs. BUILT (prior, verified): kernel,
NTSYNC config, EDK2, qcow2, rolling-release scripts. STALE (marked):
launch/config/README/ASW-README labels, STATUS boot line. UNBUILT with
lift: KVM host, Android image, on-device seat, final-7.3 rebase, btrfs
=y merge, Win11 roads 2–3, ASW Phase 2 userspace. Nothing struck,
nothing announced.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
Reserved, Without Prejudice. Right of claim hereby reserved and coined
under the authority of the Living Man.

Colophon: generated 2026-12-21 from measured host/tree evidence; every
number above traces to `logs/` or a named file. Authorship attributed
exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR). All Rights
Reserved without Prejudice. Under the Authority of the Living Man,
standing in his Reservation. EE-ARR-FR 1.2.
Method of Science. Aim of Religion.
93 — Live, Love, and let Love, Live.
