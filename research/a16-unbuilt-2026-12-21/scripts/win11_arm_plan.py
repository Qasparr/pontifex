#!/usr/bin/env python3
"""93 — win11_arm_plan.py. XXI Dec 2026 e.v.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR).
All Rights Reserved without Prejudice. Under the Authority of the Living Man,
standing in his Reservation. EE-ARR-FR 1.2. Scientific Illuminism.

MECHANISM: Windows 11 ARM64 guest seat as DATA — gate roster + QEMU argv
builder that refuses unsafe/incomplete shapes and executes nothing. Two
distinct roads are kept apart: (1) Win11 ARM64 as a QEMU `virt` guest on a
KVM ARM64 host, (2) Win11 Pro for Workstations on native Snapdragon X
Elite-class iron (WIN11-PRO-WS-BOOTSTRAP.md, prepared kit, iron unacquired).
Neither is ASW: ASW is Wine+Box64+NTSYNC on Android, no Windows kernel.
DOCTRINE: no ISO is fetched, no licence is conjured, no TPM is faked here.
Unknown is not pass; the plan prints its lifts instead of booting.
"""
import hashlib, json, os
from pathlib import Path

GATES = {  # gate -> lift (what would seat it)
    "iron_or_kvm_host": "ARM64 KVM host (guest road) or X Elite-class iron (native road, BOOTSTRAP s0.1)",
    "official_media": "official Microsoft Win11 ARM64 image, hash-verified (BOOTSTRAP sI.1; no third-party ISO, ever)",
    "licence": "a licence the founder holds — the desk does not supply or bypass one",
    "tpm2": "TPM 2.0 present+enabled (native) or swtpm seated by founder ruling (guest)",
    "secure_boot": "Secure Boot ON for bootstrap (BOOTSTRAP s0.4); OFF is a separate day's decision",
    "virtio_win_drivers": "virtio-win ARM64 drivers for guest storage/net (guest road only)",
    "edk2_vars_writable": "pflash VARS copy writable — -bios alone cannot persist UEFI variables",
    "storage_pool_sized": "storage sized for pool + rollback headroom (BOOTSTRAP s0.5)",
}

def evaluate(state):
    unknown = set(state) - set(GATES)
    if unknown:
        raise ValueError(f"unseated gate names {sorted(unknown)}; roster is GATES")
    rows = {g: ("PASS" if state.get(g) is True else
                "FAIL" if state.get(g) is False else "UNKNOWN-NOT-PASS")
            for g in GATES}
    return {"gates": rows,
            "verdict": "READY" if all(v == "PASS" for v in rows.values()) else "SPEC",
            "lifts": {g: GATES[g] for g, v in rows.items() if v != "PASS"}}

def build_argv(iso, disk, edk2_code, edk2_vars, memory_mb=8192, smp=4):
    """Guest-road argv as data. Refuses missing pieces; executes nothing."""
    for label, p in [("iso", iso), ("disk", disk),
                     ("edk2_code", edk2_code), ("edk2_vars", edk2_vars)]:
        if not Path(p).exists():
            raise ValueError(f"{label} missing: {p} — lift: seat it per GATES, "
                             "the plan does not fetch or fabricate it")
    if not Path("/dev/kvm").exists():
        raise ValueError("no /dev/kvm: Win11 ARM64 under TCG on x86_64 is not a "
                         "credible install road — lift: KVM ARM64 host iron")
    argv = ["qemu-system-aarch64", "-machine", "virt,accel=kvm",
            "-cpu", "host", "-m", f"{memory_mb}M", "-smp", str(smp),
            "-drive", f"if=pflash,format=raw,readonly=on,file={edk2_code}",
            "-drive", f"if=pflash,format=raw,file={edk2_vars}",
            "-drive", f"file={disk},format=qcow2,if=virtio",
            "-drive", f"file={iso},format=raw,if=none,id=cdrom,readonly=on",
            "-device", "usb-storage,drive=cdrom",
            "-device", "virtio-net-device,netdev=net0",
            "-netdev", "user,id=net0",
            "-device", "ramfb", "-device", "qemu-xhci",
            "-device", "usb-kbd", "-device", "usb-tablet"]
    return {"argv": argv, "dry_run": True,
            "argv_sha256": hashlib.sha256("\0".join(argv).encode()).hexdigest(),
            "note": "TPM seat intentionally absent from argv until its gate is ruled"}

if __name__ == "__main__":
    print(json.dumps({"this_host": evaluate({
        "iron_or_kvm_host": Path("/dev/kvm").exists(),
        "official_media": False, "licence": None, "tpm2": None,
        "secure_boot": None, "virtio_win_drivers": False,
        "edk2_vars_writable": False, "storage_pool_sized": None})}, indent=1))
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
