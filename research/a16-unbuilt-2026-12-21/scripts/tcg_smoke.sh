#!/usr/bin/env bash
# 93 — tcg_smoke.sh. XXI Dec 2026 e.v. Authorship attributed exclusively to
# Johnathan 'Qasparr' Monroe (Greek, -ARR). All Rights Reserved without
# Prejudice. Under the Authority of the Living Man, standing in his
# Reservation. EE-ARR-FR 1.2. Scientific Illuminism.
# MECHANISM: boot the staged 7.3-rc5 Image + NTSYNC initramfs under QEMU
# TCG (no /dev/kvm on this host), capture the serial log, verdict from the
# probe's own line. -cpu cortex-a72, not max: max turns on SVE/SME under
# TCG and measured ~0.33s guest time per 100s wall (2026-12-21); the probe
# needs no vector crypto. DOCTRINE: TCG proves the boot chain and the
# ioctl answers; it proves nothing about speed, KVM, or Android userspace.
set -u
cd "$(dirname "$0")/.."
KERNEL="${KERNEL:-$HOME/workspace/avd/img/root/Image-7.3-avd}"
INITRD="${INITRD:-probe/initramfs-ntsync.cpio.gz}"
LOG="${LOG:-logs/tcg-ntsync-boot.log}"
TIMEOUT="${TIMEOUT:-600}"
[ -e "$KERNEL" ] || { echo "FAIL: kernel missing: $KERNEL"; exit 3; }
[ -e "$INITRD" ] || { echo "FAIL: initramfs missing: $INITRD (run scripts/build_initramfs.sh)"; exit 3; }
command -v qemu-system-aarch64 >/dev/null || { echo "FAIL: qemu-system-aarch64 not installed"; exit 3; }
[ -e /dev/kvm ] && echo "note: /dev/kvm present — this script still runs TCG by design" \
                || echo "note: no /dev/kvm — TCG emulation, expect minutes"
mkdir -p "$(dirname "$LOG")"
timeout "$TIMEOUT" qemu-system-aarch64 \
  -machine virt -cpu cortex-a72 -m 512M -smp 1 \
  -kernel "$KERNEL" -initrd "$INITRD" \
  -append "console=ttyAMA0 earlycon=pl011,0x09000000 loglevel=7 panic=-1 rdinit=/init" \
  -nographic -serial mon:stdio -monitor none > "$LOG" 2>&1
rc=$?
echo "qemu exit=$rc log=$LOG lines=$(wc -l < "$LOG")"
grep -E "Linux version|NTSYNC-PROBE|Kernel panic" "$LOG" || true
if grep -q "NTSYNC-PROBE VERDICT PASS" "$LOG"; then echo "VERDICT PASS"; exit 0; fi
echo "VERDICT FAIL-or-TIMEOUT (see $LOG)"; exit 1
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
