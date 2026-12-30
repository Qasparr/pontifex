# KERNEL-LANES — Linux 7.3 LTS and 7.4 Mainline Lanes for Android 17 / NDK r30

## A Scientific Illuminist treatment of the Enclave kernel configuration seats

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)

Classification: Enterprise · Educational · Research & Development
Method of Science, Aim of Religion.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

93

---

## I. The commission and the chamber boundary

Johnathan ordered 2026-12-30: build the 7.3/7.4 kernel lanes for Android 17 AOSP with the NDK, House Arsenal, Scientific Illuminism Doctrine, Blooming Lotus Manifest Method for NDK, BTRUFD filesystem, REBIS SINVSYSV, ASCII/ANSI/UART 2D+3D engine, Knox NDK, and Vulkan NDK targeting Mali GPV (inscriptional GPU; Exynos 1330 Mali-G68) hardware acceleration. This slice (Slice A) is the kernel-lanes seat of that commission: config fragments, their verification courts, and this record. It does not build a kernel image, does not boot anything, and does not touch a handset.

The chamber boundary is hard and is stated before any result, because a boundary printed after a build is an excuse and a boundary printed before it is a design:

- **SM-S166V excluded by construction.** His locked Verizon Galaxy A16 is not a target, not a test device, not a fallback. Nothing in this slice flashes, roots, unlocks, or claims boot on it. **Knox is unspent** — no fuse is spent by config fragments, and none will be spent by any later strike that stays inside this boundary.
- **Desk VM is x86_64 with no /dev/kvm** (probed 2026-12-30: `ls /dev/kvm` → ABSENT). QEMU/AVD work on this desk is emulation-speed at best; no boot claim is made here.
- **The sealed spec is read, never edited.** `~/workspace/Tritonal-Enclave-MAGVS/docs/Enclave_7_4_AOSP17_NDKr30_Spec.md` pins Linux 7.4 mainline, AOSP android17-qpr2-release / SDK 37.2 / API 37, NDK r30 LTS 30.0.16248370, arm64-v8a, 16 KB aligned native libraries. This slice builds the configuration floor under those pins and adds the 7.3 LTS lane beside the spec's 7.4 lane; it does not amend the spec.
- **The existing 7.3-rc5 tree is read-only.** `~/workspace/avd/kernel/linux-7.3-rc5` carries a built arm64 Image (51M, 2026-10-06) and in-tree build artifacts. Every operation in this slice wrote only under this directory and `/tmp`. The tree's `.config` and `arch/arm64/boot/Image` timestamps stand at 2026-10-06 after all courts ran — the witness that the tree was not modified.

### The four-element content test

- **Inputs:** `arch/arm64/configs/defconfig` from the 7.3-rc5 tree; `house-7.3.fragment` (245 requested seats); `house-7.4.fragment` (246 requested seats); host clang 23.1.8 + ld.lld; NDK r30 clang 21 at `~/workspace/pqpe-ndk/ndk/android-ndk-r30`.
- **Processes:** Blooming Lotus probe → fold → build → verify → seal, applied literally in §IX: probe the tree's Kconfig symbol index, fold fragments through `merge_config.sh` and `olddefconfig`, court every requested seat against the resolved `.config`, repair drops at their dependency coordinate, re-court.
- **Outputs:** two fragments; `verify_fragments.py` + `verify-proof.json`/`verify-proof.md`; `merge_probe.sh` + `merge-proof.json`/`merge-proof.md`; this document.
- **Tolerances:** zero silently-dropped symbols. A seat that exists in Kconfig but falls in dependency resolution prints by name with the value it fell to. A seat that cannot be proven prints as pending with its lift. Anything else would zero the Living Man's residual claim on the work — the Aim of Religion half of the test — because a config nobody can audit is a claim, not an instrument.

## II. Boundary truth: what the NDK does and does not build

The sealed spec states it and this slice repeats it at the coordinate where confusion is cheapest: **the NDK builds userspace native code. It does not build the kernel and it does not build platform HAL services.** Kernel builds with LLVM Clang and LLD. HAL services build in the AOSP tree with Soong. Enclave engine source dual-builds both ways — NDK CMake for store/app seats, Android.bp for platform seats.

Consequences that govern every later section:

1. "Knox NDK" and "Vulkan NDK" are userspace seats. There is no NDK road into the kernel's Knox-adjacent machinery (there is no mainline "Knox" symbol to seat — Knox is Samsung's vendor stack, and on the chamber lane its honest equivalents are SELinux enforcing, dm-verity, signed modules, and the hardening seats in the fragments). Vulkan reaches the GPU through the userspace loader and ICD; the kernel half is the DRM driver seat (§VII). Naming the boundary is not a refusal — it is the map that keeps each strike aimed at a seat that exists.
2. The kernel toolchain seat is clang/lld, and the desk has two clangs: host clang 23.1.8 and NDK r30 clang 21. The merge court used host clang with `--target=aarch64-linux-gnu -fintegrated-as` for Kconfig's compiler probes. Which clang compiles the eventual Image — host, NDK, or AOSP's prebuilt — is a pin for the build strike, recorded in the terminal remainder (§X), not silently decided here.
3. Android 17 = API 37. The fragments seat the kernel floor AOSP 17 assumes (Binder, binderfs, SELinux, BPF, io_uring, fscrypt, dm-verity); they do not claim AOSP 17 userspace boots on them. That claim belongs to a boot strike in QEMU/AVD, which this desk's missing KVM makes slow and which nobody has run yet.

## III. The two lanes

### Lane 7.3 — the LTS floor (tree on desk, fully courted)

Web-verified in the parent handoff: Linux 7.3 is the 2026 LTS, supported to October 2028. The desk holds 7.3-rc5 source and a built Image, so this lane is the one that can be *proven* today. `house-7.3.fragment` requests 245 seats; the symbol court seats 245/245 in the tree and the merge court keeps 245/245 exact through `olddefconfig` (§IX). This is the lane to build the chamber on: QEMU virt first, AVD second, protected-VM guest third — the sealed spec's synergy order, with the same pins in all three and no lane hiding what it is.

Binder on this lane is the **C implementation** (`CONFIG_ANDROID_BINDER_IPC=y`) with binderfs (`CONFIG_ANDROID_BINDERFS=y`). The reasoning is read from the tree, not remembered: in 7.3-rc5 both implementations exist and are mutually exclusive — `ANDROID_BINDER_IPC_RUST` depends on `RUST && MMU && NET && !ANDROID_BINDER_IPC` (`drivers/android/Kconfig:17`) — and `ANDROID_BINDERFS` depends on `ANDROID_BINDER_IPC` alone (`drivers/android/Kconfig:30`). AOSP 17 expects binderfs. Seating Rust Binder on the LTS lane today would therefore *lose* binderfs in this tree, and would also fail to build on this desk at all: `rustc` and `bindgen` are both ABSENT (probed). The C seat is not nostalgia; it is the only seat that closes.

### Lane 7.4 — the mainline spearhead (delta seats pending source)

Web-verified in the parent handoff: Linux 7.4 released 2026-12-20; the C Binder was removed and Rust Binder is the sole implementation. No 7.4 tree is on this desk. `house-7.4.fragment` therefore carries the identical 242-seat common floor plus a 4-seat delta, each delta seat marked in-file `# SEAT-PENDING-7.4:` and reported by both courts as pending — neither passed nor failed:

| Delta seat | 7.3-rc5 standing (proven) | 7.4 standing |
|---|---|---|
| `CONFIG_RUST=y` | exists (`init/Kconfig`); drops in resolution — no rustc/bindgen on desk | source-verification-pending |
| `CONFIG_ANDROID_BINDER_IPC_RUST=y` | exists (`drivers/android/Kconfig:17`); drops — depends on `RUST` | source-verification-pending; web claim: sole Binder |
| `CONFIG_ANDROID_BINDERFS=y` | exists; drops on this lane — 7.3 ties it to the C driver | dependency in 7.4 unknown — pending |
| `CONFIG_ANDROID_BINDER_DEVICES="binder,hwbinder,vndbinder"` | exists (`drivers/android/Kconfig:42`); drops — depends on either Binder | source-verification-pending |

`CONFIG_ANDROID_BINDER_IPC` is deliberately **not** listed in the 7.4 fragment. If 7.4 source still carries it, that is a finding against the web claim, to be printed when the tree lands — not silently seated in advance. This is the sealed-prediction discipline applied to a config file: the hypothesis is frozen, the court is named, the kill condition is readable.

The merge court confirms the prediction exactly: against the 7.3-rc5 tree, the 7.4 fragment keeps 242/246 and drops precisely the 4 pending seats, each for the reason stated above. That is not a failure of the fragment; it is the fragment correctly refusing to pretend a 7.3 tree is a 7.4 tree. **Lift:** land 7.4 source on the desk, install rustc + bindgen at the versions 7.4's `Documentation/rust/` requires, re-run both courts against the 7.4 tree. Until then every 7.4 claim in this document carries its pending mark.

### Why two lanes and not one

The LTS lane is the floor that cannot move under the chamber while it is being built; the mainline lane is where the Rust Binder transition, and whatever follows it, is courted early while the cost of a wrong seat is a config line instead of a rebuild. The common floor is byte-identical between the fragments except the Binder delta (verified by diff: the only differing requested seats are `ANDROID_BINDER_IPC` vs `ANDROID_BINDER_IPC_RUST` + `RUST`), so a seat proven on 7.3 is a seat whose 7.4 risk is isolated to the delta. That isolation is the whole point of the two-lane design.

## IV. The common floor, seat by seat

Every seat below carries its reasoning inline in the fragments themselves (the 777 rule: an assignment without its reasoning is not shippable). This section is the map; the fragments are the territory.

- **Process model:** namespaces (UTS/IPC/USER/PID/NET), cgroups (memcg, freezer, cpusets, sched, pids, BPF, blk), seccomp + filter, PSI. Android isolates apps by uid + SELinux + seccomp-bpf inside cgroups; without these seats init and zygote have no floor.
- **BPF:** `BPF_SYSCALL` + JIT + `BPF_JIT_ALWAYS_ON` (interpreter seat removed from the attack surface) + `BPF_LSM`. AOSP's netd and cgroup hooks ride eBPF; this is a floor, not an option.
- **io_uring + NTSYNC:** io_uring is the async I/O road for the house engine and BTRUFD tooling. NTSYNC (`drivers/misc/Kconfig`, tristate upstream, built-in here) is the NT synchronization-primitive seat — Wine/Proton-class workloads and sync-object research — seated built-in so the chamber proves it without a module load.
- **SELinux + audit + integrity:** SELinux with bootparam, audit, securityfs, Yama, Landlock, an explicitly ordered `CONFIG_LSM="landlock,lockdown,yama,selinux,bpf"`, IMA/EVM, keys, trusted keyring. Two remembered symbols were courted and found **absent** in 7.3-rc5 — `SECURITY_SELINUX_DISABLE` and `DEFAULT_SECURITY_SELINUX` do not exist in this tree and are not listed. A fragment that listed them would be lying in a way `olddefconfig` would silently forgive; the symbol court exists precisely to catch that class of lie.
- **dma-buf / sync:** `SYNC_FILE`, `SW_SYNC`, `UDMABUF`, dma-buf heaps + system heap — the gralloc/HWC substrate. `ASHMEM` and `ION` were courted and are **absent** (ashmem is gone from the tree; memfd replaced it). `MEMFD_CREATE=y` is seated instead. The prior AVD fragment recorded the same finding; this slice re-proved it against the index rather than inheriting it.
- **Modules and hardening:** signed modules only (`MODULE_SIG_ALL`, SHA256) — the matched-pair driver discipline of §VIII made mechanical; `IKCONFIG_PROC` so the running kernel can testify to its own config; stack protector strong, fortify, strict kernel/module RWX, init-on-alloc/free, hardened usercopy, freelist randomization/hardening, shuffle page allocator. Perf, ftrace, kprobes, uprobes for observability. ZRAM/ZSMALLOC/SWAP for the memory seat Android expects.
- **Network floor:** NET/INET/IPV6, netfilter/nftables (netd's floor), cfg80211/mac80211 as modules, Bluetooth as module, RFKILL built-in. The SoC WiFi/BT drivers are tier-1 forward-port work (§VIII); the stack they land on is seated now.
- **Input/media/sound substrate:** evdev, HID, I2C, SPI, GPIO, regulator, thermal, cpufreq, cpuidle, RTC, power supply, watchdog, V4L2 + mem2mem, ALSA SoC substrate. Videobuf2 seats are `=m` with the reasoning printed in-file: they are promptless tristates whose value is selector-driven, and a direct `=y` fell to `=m` in the merge court. `=m` is their honest seat until a built-in codec driver selects them upward.

## V. Filesystems: the BTRUFD root and the Android seats

`CONFIG_BTRFS_FS=y` — built-in, never `=m` — is the BTRUFD seat. The reasoning is mechanical: the rootfs must mount before any module can load, so a modular btrfs cannot be a root filesystem without an initramfs detour. The prior `config-fragment-btrfs` recorded the same law for the rolling-release engine; this fragment seats it in the house floor with POSIX ACLs, and the merge court confirms it resolves `=y` (defconfig had it `=m`; the fragment's redefinition is one of the 15 merge warnings, all of them deliberate `=m`→`=y` promotions of boot-path seats, printed in `merge-proof.md`).

Beside it, the Android filesystem seats: **F2FS** (`=y`, xattr/ACL/security/compression/stat) because it is /data's native tongue; **EROFS** (`=y`, xattr/ACL/security/ZIP/ZSTD) because it is the compressed read-only system/vendor seat; **overlayfs** (`=y`, redirect-dir/index/xino-auto) for writable-over-readonly chamber work; EXT4 and VFAT for interchange images; tmpfs with xattr/ACL; squashfs; FUSE + virtio-fs for host-shared trees. `FS_ENCRYPTION=y` is fscrypt — the remembered `FSCRYPT` symbol does not exist in 7.3-rc5 (courted, absent) — and `FS_VERITY=y` seats fs-verity beside dm-verity.

Device-mapper is all built-in because it sits on the boot path: `DM_CRYPT` (metadata/file encryption under fscrypt), `DM_VERITY` + `DM_VERITY_FEC` (Android verified boot), `DM_SNAPSHOT` (the virtual A/B road), `DM_INTEGRITY`, `DM_UEVENT`, `DM_BUFIO`, loop, initrd with zstd/xz/gzip ramdisk seats.

One open seat is recorded, not decided: the resolved config carries `CONFIG_ARM64_4K_PAGES=y` (defconfig's default). The sealed spec's 16 KB alignment pin governs native *library* alignment in userspace; kernel page size (4K vs 16K) is a separate seat with its own costs (16K pages change btrfs/F2FS block-size arithmetic and driver assumptions). This slice leaves defconfig's 4K standing and prints the seat here for the Architect's pen. Nothing is silently flipped.

## VI. Virtio, vsock, and the UART first light

The chamber's only hardware truth is QEMU virt, so virtio is built-in across the board: PCI + MMIO transports, blk, net, console, balloon, input, pmem (with `LIBNVDIMM=y` seated after the merge court proved `VIRTIO_PMEM` absent without it — a dependency found by court, not by memory), virtio-fs, virtio-iommu, hw-random. **Vsock** (`VSOCKETS`, `VIRTIO_VSOCKETS`, diag) is the host↔guest control road — the REBIS/AVF lair seat, and the channel a protected-VM guest uses to speak to its host without a network stack in between.

UART is the first light and the last witness, and it is the kernel half of the ASCII/ANSI/UART 2D+3D engine: PL011 (`ttyAMA0`, QEMU virt's console) with earlycon so the kernel speaks before drivers load, 8250 + DesignWare for the PCI serial seat, and `SERIAL_SAMSUNG` + console as the Exynos UART forward seat — tier-0 console on any future bare-metal lane. VT + framebuffer console seat the text canvas the engine draws on before any GPU exists. An engine that can draw on a UART and a framebuffer console is an engine that can be debugged on hardware that has nothing else working yet; that ordering is deliberate.

USB gadget/configfs seats the device-side road Android composes at runtime: mass-storage, serial, ACM, NCM, RNDIS, FunctionFS (`USB_CONFIGFS_F_FS` + `USB_F_FS` for adb's road), DWC2/DWC3 controller forward seats, XHCI/EHCI/storage host side for chamber images.

## VII. DRM and the Mali GPV seat — stated without inflation

Three DRM seats, three different standings, none blurred:

1. **`DRM_VIRTIO_GPU=y` (+ KMS)** is the chamber display: QEMU virtio-gpu, the 2D+3D engine's first accelerated canvas, built-in because the chamber boots to it.
2. **`DRM_PANFROST=m`** is the Midgard/Bifrost Mali driver seat (`drivers/gpu/drm/panfrost/Kconfig`: "Panfrost (DRM support for ARM Mali Midgard/Bifrost GPUs)").
3. **`DRM_PANTHOR=m`** is the CSF-based Mali driver seat (`drivers/gpu/drm/panthor/Kconfig`: "Panthor (DRM support for ARM Mali CSF-based GPUs)").

The Mali-G68 in the Exynos 1330 is a Valhall-generation part. Per the parent handoff's web verification: Panfrost upstream stands at GLES 3.1 class support for its generations, and PanVK (the Vulkan driver) is blank/experimental upstream for this class of hardware. **This slice therefore claims no Mali-G68 acceleration.** What it seats is the *configuration floor* — both Mali DRM drivers as modules, dma-buf/sync substrate built-in, SMMU seats present — so that whichever road matures (Panfrost/PanVK upstream, or the vendor kbase blob road, which stays separate and matched-pair per §VIII) lands on a prepared floor instead of a bare one. The modules-not-built-in choice is the matched-pair discipline: GPU kernel driver and userspace blob swap together, never baked into the boot seat. Vulkan through the NDK is a userspace loader seat (§II); its kernel half is exactly these DRM seats and nothing more is claimed.

`DRM_SIMPLEDRM` + `DRM_FBDEV_EMULATION` seat the simple-framebuffer fallback so a display exists even where no accelerated driver binds.

## VIII. Tiers and the driver forward-port rule

The sealed spec's tiers govern what the fragments seat now versus what they prepare for:

- **Tier 0 (boot critical):** device tree, pinctrl, clock, power domain, SMMU, UFS, PMIC, thermal, cpufreq, display, touch, USB. The fragments seat every tier-0 name that *exists upstream*: `ARCH_EXYNOS`, `COMMON_CLK_SAMSUNG`, `PINCTRL_SAMSUNG`/`PINCTRL_EXYNOS`/`PINCTRL_EXYNOS_ARM64`, `DRM_EXYNOS=m`, `EXYNOS_ACPM_PROTOCOL`, `ARM_SMMU`/`ARM_SMMU_V3`, `SCSI_UFSHCD` + platform, MMC, thermal/cpufreq/cpuidle/regulator/watchdog/RTC/power-supply, USB DWC2/DWC3, Samsung UART. Courted and **absent** in 7.3-rc5: `CLK_SAMSUNG_EXYNOS1330`, `DRM_SAMSUNG`, `UFS_EXYNOS`, `SND_SOC_SAMSUNG`. Exynos 1330 clock, display, and UFS seats are therefore vendor forward-port work between the upstream anchors — recorded here as remainder, not wished into the fragment.
- **Tier 1 (daily):** GPU (§VII), audio, camera, modem link, WiFi, Bluetooth, GNSS, fingerprint, sensor hub. Stacks seated; SoC drivers are forward ports.
- **Tier 2 (accelerators):** video codec, NPU, ISP extras. V4L2 mem2mem substrate seated at its honest `=m`; the rest is remainder.

The forward-port rule, from the sealed spec, unamended: **no vendor 5.15 module loads on 7.3 or 7.4.** Vermagic, KMI symbols, and internal APIs all moved. Every SoC driver is forward-ported from vendor source or replaced by a mainline driver. GPU kernel driver and userspace blob stay a matched pair from the same release. A config fragment cannot repeal this rule; it can only make the floor ready and print which seats are anchors and which are absences. That is what this slice does.

## IX. Blooming Lotus applied: probe, fold, build, verify, seal

The method was run, not invoked. Each phase left an artifact:

**Probe.** Before any fragment was written, the tree was indexed: 1,943 Kconfig files, 21,639 distinct symbols (`config` and `menuconfig` both counted — counting only `config` prints false absences for `NET`, `DRM`, `USB_GADGET`, `CGROUPS`, and their kin, a trap measured during the probe). Candidate seats were courted against the index first; the absences in §IV/V/VIII (ASHMEM, ION, FSCRYPT, the Exynos 1330 seats, the SELinux remembered symbols) are probe findings, not afterthoughts. Toolchain census probed in the same pass: host clang 23.1.8 present, ld.lld present, gcc present, `aarch64-linux-gnu-gcc` ABSENT, `rustc` ABSENT, `bindgen` ABSENT, `/dev/kvm` ABSENT.

**Fold.** `merge_config.sh -m` folded defconfig + fragment into `/tmp` for both lanes (exit 0 both). Resolution was attempted two ways, both recorded in `merge-proof.json`: (1) `make O=/tmp/... olddefconfig` — **refused, exit 2**, "The source tree is not clean, please run 'make ARCH=arm64 mrproper'". The probe does not mrproper the tree; that would destroy the built Image's seat to satisfy a config check. Reasoning, proof, lift: the refusal is kbuild's own guard over in-tree artifacts (proof: the log tail in `merge-proof.json`); the lift is a pristine tree or an out-of-tree build directory from a clean checkout — neither required, because road 2 exists. (2) The tree's own prebuilt `scripts/kconfig/conf --olddefconfig`, run from a `/tmp` cwd with the env the Makefile normally seats (`srctree`, `SRCARCH=arm64`, `CC=clang`, `CLANG_FLAGS=--target=aarch64-linux-gnu -fintegrated-as`, `LD=ld.lld`, `KCONFIG_CONFIG` in `/tmp`). Exit 0 both lanes. This is the same resolver make would invoke; it writes only in `/tmp`. Two dead ends on the way are recorded for the next desk: invoking `conf` on `arch/arm64/Kconfig` directly fails with syntax errors (the entry point is the root `Kconfig`, which sources `scripts/Kconfig.include` first), and omitting `-fintegrated-as` fails the assembler check ("unknown assembler invoked").

**Build.** No kernel was compiled in this slice, and none is claimed. The build seat is the next strike (§X); what this slice builds is the *proof* that the configuration floor closes.

**Verify.** Two courts, both re-runnable:

| Court | 7.3 lane | 7.4 lane |
|---|---|---|
| Symbol court (`verify_fragments.py`) | 245 requested, **245 seated**, 0 missing, 0 duplicates | 246 requested, 242 seated, **4 pending-7.4**, 0 missing, 0 duplicates |
| Merge court (`merge_probe.sh`) | merge exit 0, conf exit 0, **245/245 kept exact**, 0 dropped | merge exit 0, conf exit 0, 242/246 kept, **4 dropped = exactly the pending delta** |

The first merge-court run dropped 3 seats on the 7.3 lane, and each drop was repaired at its dependency coordinate, then re-courted — the fold actually folding: `CRYPTO_USER_API` (promptless tristate; direct `=y` fell to `=m`) replaced by its prompted AF_ALG children HASH/SKCIPHER/AEAD, which select the parent; `VIRTIO_PMEM` absent → `LIBNVDIMM=y` seated (its stated dependency); `V4L2_MEM2MEM_DEV`/`VIDEOBUF2_*` promptless selector-driven tristates → honest `=m` with reasoning in-file. Final 7.3 resolved `.config`: 5,109 `CONFIG_` lines, with `ANDROID_BINDER_IPC=y`, `ANDROID_BINDERFS=y`, `BTRFS_FS=y`, `F2FS_FS=y`, `EROFS_FS=y`, `OVERLAY_FS=y`, `DM_CRYPT=y`, `DM_VERITY=y`, `SECURITY_SELINUX=y`, `VIRTIO_VSOCKETS=y`, `DRM_VIRTIO_GPU=y`, `DRM_PANFROST=m`, `DRM_PANTHOR=m`, `SERIAL_AMBA_PL011=y`, `USB_CONFIGFS=y`, `NTSYNC=y`, `IO_URING=y`, `BPF_SYSCALL=y`, `MODULE_SIG_ALL=y` all witnessed in the resolved file.

**Seal.** The fragments, courts, and proofs in this directory are the sealed record of the strike. Nothing was committed, pushed, or announced by this slice, per commission.

**House Arsenal seat.** The two court scripts are the arsenal gain from this strike: a symbol court that counts menuconfig seats (killing the false-absence class) and a merge court that records both resolution roads and diffs every seat. Both are reusable against any future fragment — 7.4 tree, GKI fragment, vendor defconfig — by pointing them at the tree. Synergy: the same probe-fold-verify shape courts the 777 tables (assignment + reasoning) and the REBIS seats (claim + proof + lift); the instrument is one, the seats are many. No other arsenal instrument was touched; that absence is printed rather than padded.

## X. Terminal remainder, with lifts

Nothing below is silently dropped. Each seat names what would lift it.

1. **7.4 source court.** The 4 pending delta seats stand unproven against 7.4. *Lift:* land Linux 7.4 source on the desk; re-run `verify_fragments.py` and `merge_probe.sh` against it; print whether `ANDROID_BINDER_IPC` is truly gone and what `ANDROID_BINDERFS` depends on there.
2. **Rust toolchain.** `rustc` and `bindgen` ABSENT; Rust Binder cannot build on this desk on either lane. *Lift:* install both at the versions the target tree's `Documentation/rust/quick-start.rst` requires (7.4's, once landed), then court `RUST_IS_AVAILABLE` resolving `=y`.
3. **Kernel Image build.** No Image was compiled from these fragments. *Lift:* a build strike — pristine tree or clean out-of-tree directory (the current tree's in-tree artifacts refuse `O=`), pinned clang (host 23.1.8 vs NDK r30 clang 21 vs AOSP prebuilt — Architect's pin), `ARCH=arm64 LLVM=1`, fragment merged, Image + modules + dtbs produced and hashed.
4. **Boot proof.** No boot is claimed; `/dev/kvm` ABSENT makes QEMU arm64 emulation slow but not impossible. *Lift:* QEMU `virt` boot of the built Image to a UART console (`ttyAMA0`), then AVD/AOSP 17 userspace over it. Until then "Android 17 floor" means config floor, printed as such everywhere in this document.
5. **Exynos 1330 tier-0 forward ports.** Clock, display (DECON), UFS, pinctrl data, PMIC/thermal for the 1330 do not exist upstream (courted absences, §VIII). *Lift:* vendor source forward-port per the rule in §VIII, or upstream submission — either is its own commission, and neither touches SM-S166V.
6. **Mali-G68 acceleration.** No claim seated (§VII). *Lift:* Panfrost/PanVK upstream reaching the G68 with a court-able userspace, or the vendor kbase matched pair forward-ported — measured on chamber or test hardware, never asserted from a fragment.
7. **Kernel page-size seat.** 4K standing by defconfig default; 16K undecided (§V). *Lift:* Architect's pen, with btrfs/F2FS block-size consequences courted before the flip.
8. **REBIS SINVSYSV / engine kernel seats.** This slice seats their floor (vsock, io_uring, NTSYNC, UART/VT/DRM canvas, BPF) but no house misc driver, manifest ioctl, or measured-log seat — the sealed spec's kernel placement — is in these fragments. *Lift:* the Enclave misc-driver strike adds its own Kconfig seat and fragment lines, courted by the same two scripts.
9. **AOSP 17 / HAL / VINTF / SELinux policy.** Userspace and platform seats, outside a kernel fragment by construction (§II). *Lift:* the AOSP-tree strike; the kernel floor it stands on is this document.

## XI. Files of record

All under `~/workspace/pontifex/research/kernel-73-74-android17-ndk-2026-12-30/kernel/`:

- `house-7.3.fragment` — 245 seats, C Binder + binderfs, fully courted.
- `house-7.4.fragment` — 246 seats, Rust Binder delta pending source.
- `verify_fragments.py` — symbol court; writes `verify-proof.json`, `verify-proof.md`.
- `merge_probe.sh` — merge + olddefconfig court; writes `merge-proof.json`, `merge-proof.md`; scratch in `/tmp/house-kernel-merge-probe` (ephemeral).
- `KERNEL-LANES.md` — this record.

Re-running either court overwrites its proof files with fresh measurements; the fragments are the input, the proofs are always derived, never hand-edited.

---

### Table of Authorities (condensed)

- Sealed spec: `~/workspace/Tritonal-Enclave-MAGVS/docs/Enclave_7_4_AOSP17_NDKr30_Spec.md` (pins, boundary truth, driver rule, tiers) — read, never edited.
- Tree of record: `~/workspace/avd/kernel/linux-7.3-rc5` — `drivers/android/Kconfig` (Binder seats, lines 4/17/30/42), `drivers/gpu/drm/panfrost/Kconfig`, `drivers/gpu/drm/panthor/Kconfig`, `drivers/virtio/Kconfig` (VIRTIO_PMEM dependency), `scripts/Kconfig.include`, root `Kconfig` entry point.
- Prior fragments: `~/workspace/avd/kernel/config-fragment-avd`, `config-fragment-btrfs` (ashmem absence, btrfs-root law — re-proved, not inherited).
- Web-verified facts via parent handoff 2026-12-30: Linux 7.4 released 2026-12-20, C Binder removed / Rust Binder sole; 7.3 LTS to Oct 2028; Android 17 = API 37; Mali-G68 Valhall, Panfrost GLES 3.1 class, PanVK blank/experimental upstream.
- House law: EE-ARR-FR 1.2 header (seated 2026-11-29, `~/workspace/templates/EE-ARR-FR-HEADER-v1.2.txt`); every gate ships reasoning + proof + lift (2026-12-14); reasoning rides with every assignment (2026-10-18).

### Colophon

Generated 2026-12-30 by the desk under Johnathan's commission, Slice A kernel lanes. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice). Every measured number in this document was produced by the courts named beside it on this date; every unmeasured claim carries its pending mark and lift. Method of Science. Aim of Religion.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
