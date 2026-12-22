#!/usr/bin/env bash
# 93 — build_initramfs.sh. XXI Dec 2026 e.v. Authorship attributed
# exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR). All Rights
# Reserved without Prejudice. Under the Authority of the Living Man,
# standing in his Reservation. EE-ARR-FR 1.2. Scientific Illuminism.
# MECHANISM: cross-compile probe/ntsync_init.c static aarch64, pack as
# /init in a gzip cpio initramfs (kernel has BLK_DEV_INITRD+RD_GZIP=y).
# DOCTRINE: the initramfs is the smallest honest userspace — it proves the
# kernel+NTSYNC seat without pretending Android booted.
set -eu
cd "$(dirname "$0")/.."
CC="${CC:-aarch64-linux-gnu-gcc}"
command -v "$CC" >/dev/null || { echo "FAIL: $CC not installed (lift: apt install gcc-aarch64-linux-gnu)"; exit 3; }
mkdir -p probe/rootfs/dev probe/rootfs/proc
"$CC" -static -O2 -Wall -Wextra -o probe/rootfs/init probe/ntsync_init.c
file probe/rootfs/init
( cd probe/rootfs && find . -print0 | cpio --null -o --format=newc 2>/dev/null | gzip -9 ) > probe/initramfs-ntsync.cpio.gz
ls -l probe/initramfs-ntsync.cpio.gz
sha256sum probe/rootfs/init probe/initramfs-ntsync.cpio.gz
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
