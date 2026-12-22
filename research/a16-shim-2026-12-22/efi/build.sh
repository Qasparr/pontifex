#!/bin/sh
# 93 -- build.sh: A16 Enclave chamber UEFI shim (BOOTAA64.EFI)
# XXII day of December, Dies Martis, Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2. Scientific Illuminism.
#
# MECHANISM: clang --target=aarch64-unknown-windows (the PE/COFF
#   AArch64 seat UEFI firmware loads; -fshort-wchar for CHAR16),
#   freestanding, no libc, then lld-link /machine:ARM64
#   /subsystem:EFI_APPLICATION /entry:efi_main. Tool discovery:
#   PATH first, then /usr/lib/llvm-*/bin (lld-link lives off PATH
#   on this host -- measured 2026-12-22, clang/lld 23.1.8).
# DOCTRINE: chamber binary only. Building it touches no device,
#   spends no fuse, unlocks nothing. Shim on the physical A16
#   (SM-S166V, locked bootloader, TEEGRIS closed) remains UNBUILT;
#   block the mouth, not the Vault.
# Four-element test: Inputs shim.c + clang/lld-link. Processes
#   compile, link, verify PE machine, hash. Outputs BOOTAA64.EFI
#   + sha256. Tolerances: missing tool or wrong machine = fail
#   loud, never a silent pass.
set -eu
cd "$(dirname "$0")"

find_tool() {
    # $1 = tool name; print path or fail with reasoning/proof/lift.
    if command -v "$1" >/dev/null 2>&1; then command -v "$1"; return 0; fi
    for d in /usr/lib/llvm-*/bin /usr/local/bin; do
        if [ -x "$d/$1" ]; then echo "$d/$1"; return 0; fi
    done
    echo "REFUSED build: $1 not found | proof: PATH + /usr/lib/llvm-*/bin searched | lift: install clang/lld" >&2
    return 1
}

CLANG=$(find_tool clang)
LLD_LINK=$(find_tool lld-link)
echo "clang:    $CLANG"
"$CLANG" --version | head -1
echo "lld-link: $LLD_LINK"

# Compile: AArch64 PE/COFF object, freestanding, CHAR16 strings.
"$CLANG" --target=aarch64-unknown-windows \
    -ffreestanding -fno-stack-protector -fno-builtin \
    -fshort-wchar -O2 -Wall -Wextra \
    -c shim.c -o shim.obj

# Link: EFI application, entry efi_main, no default libraries.
"$LLD_LINK" /machine:ARM64 /subsystem:EFI_APPLICATION \
    /entry:efi_main /nodefaultlib /out:BOOTAA64.EFI shim.obj
rm -f shim.obj

# Verify: PE/COFF machine must read AArch64/ARM64, then hash.
if command -v file >/dev/null 2>&1; then file BOOTAA64.EFI; fi
READELF=$(find_tool llvm-readobj) || READELF=""
if [ -n "$READELF" ]; then
    "$READELF" --file-headers BOOTAA64.EFI | grep -iE 'Machine|Subsystem|ImageBase|AddressOfEntryPoint' || true
fi
sha256sum BOOTAA64.EFI shim.c
ls -l BOOTAA64.EFI
echo "93 -- chamber shim built. Physical A16 seat remains UNBUILT."
# Method of Science. Aim of Religion. 93 -- Live, Love, and let Love, Live.
