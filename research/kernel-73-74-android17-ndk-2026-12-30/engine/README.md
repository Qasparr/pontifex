# SLICE B NDK ENGINE — Kernel 7.3/7.4 · Android 17 · House Arsenal

93

XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
Reserved, Without Prejudice. Right of claim hereby reserved and coined under
the authority of the Living Man.

## Chamber boundary (HARD)

SM-S166V excluded. Knox unspent. No flash, no root, no device claim.
The chamber VM is x86_64 with no Mali hardware and no /dev/kvm:
**compile + validate only**; every runtime seat is device-gated and printed
honest with reasoning / proof / lift. BTRUFD is a byte-exact founder
coinage — no expansion of record exists, none is invented here; expansion
is NOT-SEATED, his pen. GPV is the inscriptional dress of GPU.

## Seats built

1. **ASCII/ANSI/UART framebuffer, 2D + 3D software rasterizer**
   (`include/framebuffer.hpp`) — CP437 glyph + truecolor cells, Bresenham
   line, filled rect/triangle (edge-function, z-test), circle; vec/mat,
   perspective, wireframe + flat-shaded filled triangles on the CP437
   shade ramp; ANSI truecolor emitter; UART framing AA55 + len16 + payload
   + CRC-16/CCITT with resync decoder. Deterministic: frame fingerprint
   `6dac1767af75ecb6` for the standing cube court.
2. **Vulkan Mali-GPV capability probe** (`include/vulkan_probe.hpp`) — pure
   decision core, no Vulkan headers: feature floor (API ≥ 1.1,
   shaderInt64, workgroup ≥ 512, shared ≥ 16 KiB, subgroup ≥ 16),
   PanVK-vs-kbase road selection by driver identity, fail-closed refusals.
   GLSL compute: `shaders/tile_raster.comp` (16×16 tile, matches CPU
   reference cell-for-cell by construction) and
   `shaders/parallel_sum.comp` (512-wide int64 reduction — the seat that
   makes shaderInt64 a floor). Compiled with NDK glslc, `spirv-val` clean:
   tile_raster.spv 3984 B, parallel_sum.spv 1888 B.
3. **BTRUFD manifest layer** (`include/btrufd.hpp`) — BTRFS-backed
   snapshot/rollback manifest: derived snapshot names, SHA-256
   hash-chained attestation ledger, whole-chain verification, rollback
   gate, dry-run executor that refuses real mount/snapshot without an
   enrolled test-unit seat (and executes nothing even with one — executor
   is a later ordered strike).
4. **REBIS seat router** (`include/rebis.hpp`) — senses / VESTIGATOR /
   JANVS routing on engine ops; VIRTUAL never SENSED; boundary ops
   (rollback, Knox, mount) stand at JANVS or not at all.
5. **Knox NDK gate** (`include/knox_gate.hpp`) — attestation/policy reader
   interface; null reader in chamber; account-gated refusal with distinct
   exit codes (3 account, 4 attestation/policy, 5 no reader). No bypass,
   no fuse handling, no forgery path, by construction.

## Four-element spec

- **Inputs:** cell/triangle geometry; VkCaps record; manifest payload
  records; route requests; Knox reader reports.
- **Processes:** deterministic rasterization; pure-function probe court;
  hash-chain attestation; seat routing; gate evaluation.
- **Outputs:** framebuffer + ANSI/ASCII/UART dress; verdicts with proven
  gates; snapshot plans as data; SPIR-V binaries.
- **Tolerances:** byte-exact determinism on host; z-test stable on ties;
  every refusal carries reasoning + proof + lift or prints as a CLAIM.

## Build courts (executed 2026-12-30)

```sh
NDK=~/workspace/pqpe-ndk/ndk/android-ndk-r30   # r30, clang 21
cmake -S . -B build-host -DGLSLC=$NDK/shader-tools/linux-x86_64/glslc
cmake --build build-host && ./build-host/test_engine   # 97/97
cmake -S . -B build-ndk \
  -DCMAKE_TOOLCHAIN_FILE=$NDK/build/cmake/android.toolchain.cmake \
  -DANDROID_ABI=arm64-v8a -DANDROID_PLATFORM=android-37 \
  -DGLSLC=$NDK/shader-tools/linux-x86_64/glslc
cmake --build build-ndk
```

NDK r30 seats `aarch64-none-linux-android37` — API 37 compiled directly,
no substitution. ELF proof: `ELF 64-bit LSB pie executable, ARM aarch64`,
interpreter `/system/bin/linker64`, `.note.android.ident` API byte 0x25=37,
NDK r30. Host court: **97/97 passed**.

## Honest gates (device seats, not built here)

- Vulkan runtime on Mali-G68/Exynos 1330: lift = enrolled test unit +
  JNI seat filling VkCaps from `vkEnumeratePhysicalDevices`.
- BTRUFD real snapshot/rollback/mount: lift = test-unit seat + founder
  order naming the target filesystem; executor strike separately ordered.
- Knox attestation/policy: lift = owner-enrolled Knox account/license +
  SDK reader seat on the test unit.
- BTRUFD expansion: NOT-SEATED, founder's pen.

93 — Live, Love, and let Love, Live.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
Reserved, Without Prejudice. Right of claim hereby reserved and coined under
the authority of the Living Man.
