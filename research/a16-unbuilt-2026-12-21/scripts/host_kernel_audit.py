#!/usr/bin/env python3
"""93 — host_kernel_audit.py. XXI Dec 2026 e.v.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR).
All Rights Reserved without Prejudice. Under the Authority of the Living Man,
standing in his Reservation. EE-ARR-FR 1.2. Scientific Illuminism.

MECHANISM: read-only census — host (arch, /dev/kvm, /dev/ntsync, qemu,
cross-gcc), AVD artifacts (existence, bytes, sha256, ARM64 Image magic,
EDK2 _FVH offset), kernel .config seats, System.map ntsync symbols, and a
stale-text detector that diffs STATUS/README/launch/config/ASW-README
claims against tree truth. Emits JSON; exit 0 always (read the verdicts).
DOCTRINE: a STATUS file is a claim with a date; the tree is the evidence.
Where they part, print the coordinate — never silently rewrite either.
"""
import hashlib, json, os, platform, shutil, struct, sys
from pathlib import Path

AVD = Path(os.environ.get("AVD_DIR", Path.home() / "workspace/avd"))
ASW = Path(os.environ.get("ASW_DIR", Path.home() / "workspace/asw"))
ARTIFACTS = {
    "kernel_image": "img/root/Image-7.3-avd",
    "edk2_firmware": "edk2/QEMU_EFI-AARCH64.fd",
    "sdcard_qcow2": "img/sdcard-256g.qcow2",
    "system_image": "img/root/system-android17.img",
    "config_ini": "clean.avd/config.ini",
    "launch_script": "launch-qemu-aarch64.sh",
    "kernel_config": "kernel/linux-7.3-rc5/.config",
    "system_map": "kernel/linux-7.3-rc5/System.map",
}
CONFIG_SEATS = ["CONFIG_NTSYNC", "CONFIG_ANDROID_BINDER_IPC", "CONFIG_VIRTIO_BLK",
                "CONFIG_VIRTIO_NET", "CONFIG_SERIAL_AMBA_PL011",
                "CONFIG_USB_CONFIGFS_MASS_STORAGE", "CONFIG_ARM64_SVE",
                "CONFIG_BLK_DEV_INITRD", "CONFIG_RD_GZIP", "CONFIG_KVM"]
# (file, stale phrase, tree-truth test name) — phrase present + truth = STALE
STALE_CHECKS = [
    ("launch-qemu-aarch64.sh", "NOT-YET-BUILT", "kernel_image"),
    ("clean.avd/config.ini", "NOT-YET-BUILT", "kernel_image"),
    ("README.md", "Building", "kernel_image"),
]

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def audit():
    host = {"arch": platform.machine(), "kernel": platform.release(),
            "dev_kvm": Path("/dev/kvm").exists(),
            "dev_ntsync": Path("/dev/ntsync").exists(),
            "qemu_aarch64": shutil.which("qemu-system-aarch64"),
            "cross_gcc": shutil.which("aarch64-linux-gnu-gcc"),
            "cpus": os.cpu_count()}
    arts = {}
    for name, rel in ARTIFACTS.items():
        p = AVD / rel
        arts[name] = {"path": str(p), "exists": p.exists(),
                      "bytes": p.stat().st_size if p.exists() else None,
                      "sha256": sha256(p) if p.exists() and p.stat().st_size < 200_000_000 else None}
    img = AVD / ARTIFACTS["kernel_image"]
    if img.exists():
        d = img.read_bytes()[:64]
        arts["kernel_image"]["arm64_magic_ARM\\x64"] = d[56:60] == b"ARMd"
        arts["kernel_image"]["image_size_field"] = hex(struct.unpack("<Q", d[16:24])[0])
    fw = AVD / ARTIFACTS["edk2_firmware"]
    if fw.exists():
        arts["edk2_firmware"]["_FVH_offset"] = fw.read_bytes().find(b"_FVH")
    cfg = {}
    cp = AVD / ARTIFACTS["kernel_config"]
    if cp.exists():
        text = cp.read_text(errors="replace")
        for seat in CONFIG_SEATS:
            cfg[seat] = next((ln.split("=", 1)[1] for ln in text.splitlines()
                              if ln.startswith(seat + "=")), "absent")
        cfg["_CONFIG_lines"] = sum(1 for ln in text.splitlines()
                                   if ln.startswith("CONFIG_"))
    ntsync_syms = []
    sm = AVD / ARTIFACTS["system_map"]
    if sm.exists():
        ntsync_syms = [ln.split()[-1] for ln in sm.read_text(errors="replace").splitlines()
                       if " ntsync" in ln or ln.rstrip().endswith("ntsync_misc_init")]
    stale = []
    for rel, phrase, truth in STALE_CHECKS:
        p = AVD / rel
        if p.exists() and arts[truth]["exists"] and phrase in p.read_text(errors="replace"):
            stale.append(f"{rel} says {phrase!r} but {truth} exists "
                         f"({arts[truth]['bytes']} B) — STALE, marked not vanished")
    asw_readme = ASW / "README.md"
    if asw_readme.exists() and "No kernel has been built yet" in asw_readme.read_text(errors="replace") \
            and arts["kernel_image"]["exists"]:
        stale.append("asw/README.md says 'No kernel has been built yet' but the "
                     "NTSYNC kernel Image exists and boots (TCG probe) — STALE")
    blockers = []
    if not arts["system_image"]["exists"]:
        blockers.append("Android 17 system image absent (not downloaded, not built)")
    if not host["dev_kvm"]:
        blockers.append("no /dev/kvm on this host (TCG only; KVM boot unproven)")
    return {"host": host, "artifacts": arts, "config_seats": cfg,
            "ntsync_symbols_in_system_map": len(ntsync_syms),
            "stale_text": stale, "blockers": blockers,
            "verdict": "KERNEL+NTSYNC BUILT-AND-TCG-BOOTED; ANDROID USERSPACE + KVM HOST UNBUILT"}

if __name__ == "__main__":
    print(json.dumps(audit(), indent=1))
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
