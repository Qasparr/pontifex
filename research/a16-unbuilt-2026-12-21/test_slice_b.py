#!/usr/bin/env python3
"""93 — test_slice_b.py. XXI Dec 2026 e.v.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR).
All Rights Reserved without Prejudice. Under the Authority of the Living Man,
standing in his Reservation. EE-ARR-FR 1.2. Scientific Illuminism.
MECHANISM: asserts the audit's measured seats + the Win11 gate law + the
seated TCG boot log verdict. DOCTRINE: tests pin evidence, not hopes —
if the tree changes, the failing coordinate prints.
Run: python3 -m pytest test_slice_b.py -q   (or plain python3 test_slice_b.py)
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "scripts"))
from host_kernel_audit import audit
from win11_arm_plan import evaluate, build_argv, GATES

A = audit()
LOG = (Path(__file__).parent / "logs/tcg-ntsync-boot.log").read_text(errors="replace")

def test_kernel_image_real():
    k = A["artifacts"]["kernel_image"]
    assert k["exists"] and k["bytes"] == 52_726_272 and k["arm64_magic_ARM\\x64"]

def test_ntsync_config_and_symbols():
    assert A["config_seats"]["CONFIG_NTSYNC"] == "y"
    assert A["ntsync_symbols_in_system_map"] > 10

def test_edk2_genuine():
    assert A["artifacts"]["edk2_firmware"]["_FVH_offset"] == 4136

def test_blockers_named_not_hidden():
    assert any("system image" in b for b in A["blockers"])
    if not A["host"]["dev_kvm"]:
        assert any("/dev/kvm" in b for b in A["blockers"])

def test_stale_text_detected():
    assert len(A["stale_text"]) >= 3  # launch, config.ini, ASW README at least

def test_tcg_boot_log_pass():
    assert "Linux version 7.3.0-rc5" in LOG
    assert "NTSYNC-PROBE VERDICT PASS" in LOG
    assert "WAIT_ANY -> 0 index=0" in LOG

def test_win11_unknown_never_passes():
    assert evaluate({})["verdict"] == "SPEC"
    assert evaluate({g: True for g in GATES})["verdict"] == "READY"
    try:
        evaluate({"bogus_gate": True}); assert False
    except ValueError:
        pass

def test_win11_argv_refuses_missing_media():
    try:
        build_argv("/nonexistent.iso", "/nonexistent.qcow2",
                   "/nonexistent.fd", "/nonexistent-vars.fd"); assert False
    except ValueError as e:
        assert "missing" in str(e)

if __name__ == "__main__":
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for fn in fns:
        fn(); print(f"PASS {fn.__name__}")
    print(f"{len(fns)}/{len(fns)} PASS")
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
