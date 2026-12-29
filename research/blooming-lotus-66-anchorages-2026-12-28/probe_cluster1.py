# 93 — Blooming Lotus Cluster 1 probe. Authorship attributed exclusively to
# Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice.
# MECHANISM: read-only environment inventory; executes nothing from the repos
# it inventories. DOCTRINE: Method of Science, Aim of Religion — every seat
# reports measured state, never a handset claim. SM-S166V excluded chamber;
# Knox unspent by construction (nothing here touches a handset).
import os, platform, shutil, json
HOME = os.path.expanduser("~")
WS = os.path.join(HOME, "workspace")
def exists(p): return os.path.exists(os.path.join(WS, p))
def probe():
    return {
      "host": {"system": platform.system(), "machine": platform.machine(),
               "kernel": platform.release(), "python": platform.python_version(),
               "cpus": os.cpu_count()},
      "virt": {"dev_kvm": os.path.exists("/dev/kvm"),
               "qemu_aarch64": shutil.which("qemu-system-aarch64"),
               "qemu_x86_64": shutil.which("qemu-system-x86_64"),
               "adb": shutil.which("adb"), "emulator": shutil.which("emulator")},
      "tools": {t: shutil.which(t) for t in
                ["python3","gcc","clang","git","ffmpeg","java","gradle","aarch64-linux-gnu-gcc"]},
      "repos": {r: exists(r) for r in
                ["resonance","avd","bleat-enclave","enclave-desktop","s5e8535","persona-v","Tritonal-Enclave-MAGVS"]},
      "avd_artifacts": {a: exists(os.path.join("avd", a)) for a in
                ["clean.avd/config.ini","edk2/QEMU_EFI-AARCH64.fd","img/sdcard-256g.qcow2",
                 "kernel/linux-7.3-rc5/arch/arm64/boot/Image","launch-qemu-aarch64.sh","STATUS.md"]},
      "handset": {"access_claimed": False, "target_excluded": "SM-S166V",
                  "knox": "unspent — no handset touched by this probe"},
    }
if __name__ == "__main__":
    print(json.dumps(probe(), indent=2))
