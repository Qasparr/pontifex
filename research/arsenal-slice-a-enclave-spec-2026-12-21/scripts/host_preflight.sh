#!/usr/bin/env bash
# 93 — Host/AVD preflight. XXI Dec 2026 e.v. Authorship: Johnathan 'Qasparr'
# Monroe (Greek, -ARR). All Rights Reserved without Prejudice. EE-ARR-FR 1.2.
# MECHANISM: read-only census of this machine against BOOTSTRAP s0 + AVD
# staging. DOCTRINE: unknown is not pass; staging BUILT != host BUILT;
# nothing here installs, boots, or writes. Exit 0 = census printed (gates
# may still be SPEC — read the verdict line, not the exit code alone).
set -u
AVD_DIR="${AVD_DIR:-$HOME/workspace/avd}"
echo "== host gates (this machine, read-only) =="
[ -e /dev/kvm ] && echo "kvm_available: PASS" || echo "kvm_available: FAIL (no /dev/kvm)"
command -v qemu-system-aarch64 >/dev/null && echo "qemu: PASS $(command -v qemu-system-aarch64)" || echo "qemu: FAIL (not installed)"
[ -d /sys/firmware/efi ] && echo "uefi: present" || echo "uefi: UNKNOWN-NOT-PASS (no /sys/firmware/efi)"
ls /dev/tpm* >/dev/null 2>&1 && echo "tpm_device: present (version unproven here)" || echo "tpm2_enabled: UNKNOWN-NOT-PASS (no /dev/tpm*)"
echo "iron_acquired/tpm2/secure_boot/virt/storage/media/boot_log: UNKNOWN-NOT-PASS unless founder seats them (BOOTSTRAP s0)"
echo "== AVD staging census: $AVD_DIR =="
for rel in edk2/QEMU_EFI-AARCH64.fd img/root/Image-7.3-avd img/sdcard-256g.qcow2 img/root/system-android17.img clean.avd/config.ini launch-qemu-aarch64.sh; do
  if [ -e "$AVD_DIR/$rel" ]; then echo "present: $rel ($(stat -c%s "$AVD_DIR/$rel") B)"; else echo "MISSING: $rel"; fi
done
echo "verdict: SPEC (host) — boot unproven without KVM host iron + system image + boot log"
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
