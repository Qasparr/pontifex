#!/usr/bin/env python3
"""93 — Build-everything host + AVD SPEC scripts instrument. XXI Dec 2026 e.v.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR).
All Rights Reserved without Prejudice. Under the Authority of the Living Man,
standing in his Reservation. EE-ARR-FR 1.2. Scientific Illuminism.

MECHANISM: host-gate evaluator (BOOTSTRAP s0 gates, fail-closed: unknown is
not pass) + AVD staging census against the real ~/workspace/avd tree +
QEMU argv built as DATA (dry-run). DOCTRINE: staging BUILT != host BUILT;
iron unacquired, nothing booted — any boot claim without a boot log is a
CLAIM. Discovery seated here: launch-qemu-aarch64.sh is STALE — it calls the
kernel NOT-YET-BUILT, but img/root/Image-7.3-avd (52,726,272 B) exists since
2026-10-06; the missing piece is the AOSP system image, not the kernel.
"""
import hashlib, json, os
from pathlib import Path
from knox_shim_spec import GateRefusal, ordinal

WEIGHINGS = {w: ordinal(w) for w in ("HOST","ENCLAVE","AVD","QEMU","KERNEL")}
# HOST=ENCLAVE 62 exact joint; AVD 27=3^3; reasoning inline per 777 law.

HOST_GATES = {  # BOOTSTRAP.md s0 + HOST-DRAFT, each with its lift
 "iron_acquired": "owned workstation in hand (ARM64 X-Elite-class road or x86_64 alternate)",
 "tpm2_enabled": "TPM 2.0 present+enabled in firmware, cleared if second-hand (s0.3)",
 "secure_boot_on": "Secure Boot ON for bootstrap (s0.4); OFF argument is a separate day",
 "virt_extensions": "full virtualization extensions exposed (Hyper-V/WSL2 or KVM) (s0.1)",
 "storage_pool_sized": "storage sized for the pool, not merely an OS (s0.5)",
 "media_verified": "official install media hash-verified before boot",
 "kvm_available": "/dev/kvm present on the AVD host",
 "boot_log_seated": "a real boot log — the only proof a boot happened",
}
def evaluate_host_gates(state):
    """state: gate -> True/False/None(unknown). Unknown NEVER passes."""
    unknown_keys = set(state) - set(HOST_GATES)
    if unknown_keys:
        raise GateRefusal("host_gates", f"unseated gate names {sorted(unknown_keys)}",
                          "gate roster is BOOTSTRAP s0", "founder seats the gate")
    rows = {g: ("PASS" if state.get(g) is True else
                "FAIL" if state.get(g) is False else "UNKNOWN-NOT-PASS")
            for g in HOST_GATES}
    verdict = "HOST-BUILT" if all(v == "PASS" for v in rows.values()) else "SPEC"
    return {"gates": rows, "verdict": verdict,
            "lifts": {g: HOST_GATES[g] for g, v in rows.items() if v != "PASS"}}

AVD_PIECES = {  # relative to ~/workspace/avd
 "firmware_edk2": "edk2/QEMU_EFI-AARCH64.fd",
 "kernel_image": "img/root/Image-7.3-avd",
 "sdcard_qcow2": "img/sdcard-256g.qcow2",
 "system_image": "img/root/system-android17.img",
 "config_ini": "clean.avd/config.ini",
 "launch_script": "launch-qemu-aarch64.sh",
}
def census_avd(avd_dir):
    avd_dir = Path(avd_dir); out = {}
    for name, rel in AVD_PIECES.items():
        p = avd_dir / rel
        out[name] = {"path": str(p), "exists": p.exists(),
                     "bytes": p.stat().st_size if p.exists() else None}
    # Stale-script detector: script text vs tree truth.
    stale = []
    lp = avd_dir / AVD_PIECES["launch_script"]
    if lp.exists() and out["kernel_image"]["exists"]:
        if "NOT-YET-BUILT" in lp.read_text(errors="replace"):
            stale.append("launch script calls kernel NOT-YET-BUILT; Image-7.3-avd exists "
                         f"({out['kernel_image']['bytes']} B) — script stale, marked not vanished")
    out["_stale_notes"] = stale
    out["_verdict"] = ("STAGING-BUILT" if out["firmware_edk2"]["exists"]
                       and out["kernel_image"]["exists"] and out["config_ini"]["exists"]
                       else "STAGING-PARTS")
    out["_missing"] = [k for k, v in out.items()
                       if isinstance(v, dict) and not v["exists"]]
    return out

def parse_config_ini(path):
    cfg = {}
    for line in Path(path).read_text(errors="replace").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line: continue
        k, v = line.split("=", 1); cfg[k.strip()] = v.split("#")[0].strip()
    return cfg

def build_qemu_argv(avd_dir, memory_mb=4096, smp=4, hostfwd=None):
    """Argv as data. Refuses unsafe shapes; executes nothing."""
    if not (512 <= memory_mb <= 65536):
        raise GateRefusal("qemu_argv", f"memory {memory_mb}MB outside 512..65536",
                          "config.ini hw.ramSize=4096 seat", "seat a sane envelope")
    if not (1 <= smp <= 64):
        raise GateRefusal("qemu_argv", f"smp {smp} outside 1..64", "launch script -smp 4",
                          "seat a sane envelope")
    if hostfwd:
        raise GateRefusal("qemu_argv", "hostfwd exposes guest ports to the host network",
                          "enclave fabric law: no third-party path, nodes hold own addresses",
                          "founder ruling naming the forwarded seat")
    avd = Path(avd_dir)
    argv = ["qemu-system-aarch64", "-machine", "virt,accel=kvm:tcg", "-cpu", "max",
            "-m", f"{memory_mb}M", "-smp", str(smp),
            "-bios", str(avd/AVD_PIECES["firmware_edk2"]),
            "-kernel", str(avd/AVD_PIECES["kernel_image"]),
            "-append", "console=ttyAMA0,38400 root=/dev/vda "
                       "androidboot.hardware=virt androidboot.verifiedbootstate=orange",
            "-drive", f"file={avd/AVD_PIECES['system_image']},format=raw,if=virtio",
            "-drive", f"file={avd/AVD_PIECES['sdcard_qcow2']},format=qcow2,if=virtio",
            "-device", "virtio-net-device,netdev=net0", "-netdev", "user,id=net0",
            "-serial", "stdio", "-display", "none", "-monitor", "none"]
    return {"argv": argv, "dry_run": True,
            "argv_sha256": hashlib.sha256("\0".join(argv).encode()).hexdigest()}

def launch_readiness(avd_dir, kvm_present=None, qemu_present=None):
    c = census_avd(avd_dir)
    if kvm_present is None: kvm_present = Path("/dev/kvm").exists()
    if qemu_present is None:
        qemu_present = any(Path(d, "qemu-system-aarch64").exists()
                           for d in os.environ.get("PATH", "").split(":") if d)
    blockers = [f"missing:{m}" for m in c["_missing"]]
    if not kvm_present: blockers.append("no /dev/kvm (TCG only — very slow or fail)")
    if not qemu_present: blockers.append("qemu-system-aarch64 not installed")
    return {"ready": not blockers, "blockers": blockers, "census_verdict": c["_verdict"],
            "label": "SPEC (host) / staging census above; boot unproven without boot log"}

if __name__ == "__main__":
    print(json.dumps({"weighings": WEIGHINGS}, indent=1))
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
