#!/usr/bin/env python3
"""93 — Blooming Lotus Cluster 3: AVF/AVD chamber, Anchorages 23-33.
XXVIII Dec 2026 e.v. Authorship attributed exclusively to Johnathan
'Qasparr' Monroe (Greek, -ARR).
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
Scientific Illuminism. Method of Science, Aim of Religion.

MECHANISM: a pure, dry-run policy core for the AVF/AVD chamber. It
evaluates capability censuses, refuses excluded targets and boundary
operations BEFORE any path is opened, validates payload/resource/
network contracts, drives a lifecycle state machine, and seals bloom
candidates into a hash-chained manifest. It executes nothing: no
subprocess, no adb, no USB, no socket, no flash, no root, no Knox
spend. DOCTRINE: SM-S166V (his Verizon Galaxy A16) is excluded by
construction — refused at the name, directory never opened, exactly
as the Flashtool seat (2026-12-22) proved. A chamber claim without a
boot log is a CLAIM, not a finding; unknown capability is NOT-PASS.
"""
import hashlib, json, re

# ── Anchorage 24: exclusion firewall ──────────────────────────────────
# Reasoning: the excluded seat is named, not inferred. Deny runs first,
# before allowlist, before any filesystem touch — order is the proof.
EXCLUDED_TARGETS = {"SM-S166V"}            # his handset; Knox unspent
# Chamber targets are virtual seats only. No physical model is a target
# of this cluster at all; B/E/M belong to the shim/flashtool clusters.
VIRTUAL_TARGETS = {"AVD-DESK", "AVF-PVM", "AVF-NONPROTECTED", "CUTTLEFISH", "VIRTIO-GUEST"}
BOUNDARY_OPS = {"flash", "root", "unlock_bootloader", "trip_knox",
                "odin", "fastboot_flash", "magisk_install", "ota_force"}

class GateRefusal(Exception):
    """Every gate ships reasoning + proof + lift (ordered 2026-12-14)."""
    def __init__(self, seat, reasoning, proof, lift):
        super().__init__(f"{seat}: {reasoning}")
        self.seat, self.reasoning, self.proof, self.lift = seat, reasoning, proof, lift
    def as_dict(self):
        return {"seat": self.seat, "verdict": "REFUSED", "reasoning": self.reasoning,
                "proof": self.proof, "lift": self.lift}

def admit_target(target, op="run_chamber"):
    """Deny-first admission. Returns seat dict or raises GateRefusal.
    Never opens a path: the name alone decides, so an excluded
    directory is never read (asserted in tests by construction)."""
    t = str(target).strip().upper()
    if op in BOUNDARY_OPS:
        raise GateRefusal("A24/op", f"operation {op!r} is a boundary op",
            "cluster charter: no flash/root/Knox spend; Knox fuse is one-way, Vault dies",
            "none inside this cluster; a separate commission on a dedicated test unit")
    if t in EXCLUDED_TARGETS:
        raise GateRefusal("A24/target", f"{t} is excluded by construction",
            "SM-S166V = his Verizon A16, locked bootloader; Flashtool seat 2026-12-22 refused it directory-never-opened",
            "none; the handset is served by Keystore-API + block-the-mouth, never the chamber")
    if t not in VIRTUAL_TARGETS:
        raise GateRefusal("A24/target", f"{t!r} is not a seated virtual target",
            f"seated targets: {sorted(VIRTUAL_TARGETS)}",
            "seat the target by name with its capability census (A23)")
    return {"target": t, "op": op, "verdict": "ADMITTED-DRY-RUN"}

# ── Anchorage 23: capability census, fail-closed ──────────────────────
# AVF facts (AOSP, retrieved 2026-12-28): AVF is ARM64-only; pKVM is
# the hypervisor; crosvm is the VMM; VirtualizationService manages
# lifecycle; Microdroid is the mini-Android guest; Java APIs arrived
# API 34, @SystemApi, MANAGE_VIRTUAL_MACHINE restricted (privileged
# apps Android 14; preinstalled apps Android 15).
CAPABILITY_SEATS = {
    "arch_arm64": "AVF supported only on ARM64 devices (AOSP overview)",
    "api_level_34plus": "android.system.virtualmachine APIs introduced API 34",
    "feature_virtualization_framework": "android.software.virtualization_framework declared",
    "vmm_present": "VirtualMachineManager system service non-null",
    "cap_protected_vm": "CAPABILITY_PROTECTED_VM reported by getCapabilities()",
    "cap_non_protected_vm": "CAPABILITY_NON_PROTECTED_VM reported",
    "permission_manage_vm": "MANAGE_VIRTUAL_MACHINE held (restricted; not third-party)",
    "apex_virt_present": "/apex/com.android.virt present (crosvm/VirtualizationService)",
}
def census_avf(state):
    """state: seat -> True/False/None. Unknown NEVER passes."""
    unknown = set(state) - set(CAPABILITY_SEATS)
    if unknown:
        raise GateRefusal("A23", f"unseated census seats {sorted(unknown)}",
            "census roster is CAPABILITY_SEATS", "seat the probe with its source")
    rows = {s: ("PASS" if state.get(s) is True else
                "FAIL" if state.get(s) is False else "UNKNOWN-NOT-PASS")
            for s in CAPABILITY_SEATS}
    protected = all(rows[s] == "PASS" for s in
                    ("arch_arm64", "api_level_34plus", "feature_virtualization_framework",
                     "vmm_present", "cap_protected_vm", "permission_manage_vm", "apex_virt_present"))
    nonprot = all(rows[s] == "PASS" for s in
                  ("arch_arm64", "api_level_34plus", "vmm_present",
                   "cap_non_protected_vm", "permission_manage_vm"))
    verdict = "AVF-PROTECTED-READY" if protected else \
              "AVF-NONPROTECTED-ONLY" if nonprot else "AVF-NOT-SEATED"
    return {"seats": rows, "verdict": verdict,
            "lifts": {s: CAPABILITY_SEATS[s] for s, v in rows.items() if v != "PASS"}}

def census_desk_avd(kvm_present, qemu_present, image_arch, host_arch):
    """Desk AVD ring: acceleration needs /dev/kvm and arch match;
    TCG translation is a labelled fallback, never silently 'ready'."""
    blockers = []
    if not kvm_present: blockers.append("no /dev/kvm — TCG only (slow, labelled)")
    if not qemu_present: blockers.append("qemu/emulator binary absent")
    if image_arch != host_arch:
        blockers.append(f"image {image_arch} != host {host_arch} — no acceleration")
    return {"ready_accelerated": not blockers, "blockers": blockers,
            "label": "ACCELERATED" if not blockers else "TCG-OR-BLOCKED"}

# ── Anchorages 25-29: chamber contract ────────────────────────────────
# A25 topology: three rings, never conflated. Desk AVD (emulator/QEMU)
# proves code; virtio quarantine guest processes untrusted trees;
# on-device AVF pVM is the only ring with pKVM confidentiality.
RINGS = {"desk_avd": {"isolation": "emulator process", "confidentiality": "none claimed"},
         "virtio_guest": {"isolation": "disposable overlay, RO trees, 9p outbox only",
                          "confidentiality": "quarantine, not secrecy"},
         "avf_pvm": {"isolation": "pKVM EL2, host cannot read pVM memory",
                     "confidentiality": "protected (if census A23 passes)"}}
_NAME = re.compile(r"^[a-z][a-z0-9_]{2,63}$")
def validate_contract(c):
    """A26 payload + A28 envelope + A29 network, one fail-closed pass."""
    errs = []
    if not _NAME.match(str(c.get("vm_name", ""))): errs.append("vm_name shape")
    if c.get("ring") not in RINGS: errs.append(f"ring not seated: {c.get('ring')!r}")
    # A26: Microdroid payload is a native shared library + vm_config.json;
    # debuggable=true voids the security claim, so production refuses it.
    if not str(c.get("payload_binary", "")).endswith(".so"): errs.append("payload must be native .so")
    if c.get("debuggable") is not False: errs.append("debuggable must be explicitly False")
    if c.get("ring") == "avf_pvm" and c.get("protected_vm") is not True:
        errs.append("avf_pvm ring requires protected_vm=True")
    # A28 envelope: bounded CPU/RAM/disk/wall-clock; unbounded = refused.
    for k, lo, hi in (("vcpus", 1, 8), ("ram_mib", 256, 8192),
                      ("disk_mib", 64, 65536), ("wall_clock_s", 10, 86400)):
        v = c.get(k)
        if not isinstance(v, int) or not lo <= v <= hi:
            errs.append(f"{k}={v!r} outside {lo}..{hi}")
    # A29 network: vsock/binder only; hostfwd and open egress refused.
    if c.get("hostfwd"): errs.append("hostfwd refused (no host-network exposure)")
    if c.get("egress") not in (None, "deny"): errs.append("egress must be deny")
    if c.get("vsock_port") is not None and not (1024 <= c["vsock_port"] <= 65535):
        errs.append("vsock_port outside 1024..65535")
    if errs:
        raise GateRefusal("A26/A28/A29", "; ".join(errs),
            "contract seats A26 payload, A28 envelope, A29 vsock-only network",
            "repair the named seat; no partial admission")
    return {"vm_name": c["vm_name"], "ring": c["ring"], "verdict": "CONTRACT-SEATED",
            "isolation": RINGS[c["ring"]]["isolation"]}

# ── Anchorage 31: lifecycle state machine ─────────────────────────────
# Blooming-onion law: a vassal seats nothing by its own authority and
# dies inside its own ring. Illegal transitions refuse, never coerce.
TRANSITIONS = {"absent": {"create"}, "created": {"run", "delete"},
               "running": {"payload_ready", "stop", "crash"},
               "payload_ready": {"stop", "crash"},
               "stopped": {"run", "delete"}, "crashed": {"delete"},
               "deleted": set()}
_NEXT = {"create": "created", "run": "running", "payload_ready": "payload_ready",
         "stop": "stopped", "crash": "crashed", "delete": "deleted"}
class Chamber:
    def __init__(self, contract):
        self.contract = validate_contract(contract)
        self.state, self.log = "absent", []
    def step(self, event):
        if event not in TRANSITIONS[self.state]:
            raise GateRefusal("A31", f"{event!r} illegal from {self.state!r}",
                f"legal: {sorted(TRANSITIONS[self.state])}",
                "drive the legal path; crash containment = delete, never resurrect-in-place")
        self.state = _NEXT[event]; self.log.append(event)
        return self.state

# ── Anchorages 27/30/32: manifest chain, bloom gate, redaction ────────
def _h(b): return hashlib.sha256(b).hexdigest()
class BloomManifest:
    """Hash-chained candidate ledger. Root corpus is immutable input;
    candidates bloom OUT through this gate and seat nothing alone."""
    def __init__(self, root_corpus_sha256):
        if not re.fullmatch(r"[0-9a-f]{64}", root_corpus_sha256 or ""):
            raise GateRefusal("A30", "root corpus hash malformed",
                "root = seated plates + fixed corpus the loop cannot edit (2026-12-07)",
                "supply the seated root hash")
        self.root, self.rows, self.head = root_corpus_sha256, [], root_corpus_sha256
    def bloom(self, name, payload: bytes, tests_passed: int, tests_total: int):
        if tests_total <= 0 or tests_passed != tests_total:
            raise GateRefusal("A30", f"{name}: tests {tests_passed}/{tests_total}",
                "bloom gate: candidate must pass its whole battery to exit the ring",
                "repair inside the ring; failed vassal dies in its ring")
        row = {"name": name, "sha256": _h(payload), "bytes": len(payload),
               "tests": f"{tests_passed}/{tests_total}", "prev": self.head}
        row["chain"] = _h(json.dumps(row, sort_keys=True).encode())
        self.rows.append(row); self.head = row["chain"]
        return row
    def verify(self):
        prev = self.root
        for r in self.rows:
            if r["prev"] != prev: return False
            body = {k: r[k] for k in ("name", "sha256", "bytes", "tests", "prev")}
            if _h(json.dumps(body, sort_keys=True).encode()) != r["chain"]: return False
            prev = r["chain"]
        return prev == self.head

_SECRET = re.compile(r"(?i)(token|password|secret|credential|api[_-]?key)\s*[:=]\s*\S+")
def redact_log(text):
    """A32: observability without leakage — secrets never leave the ring
    in a log line; debuggable logs are a development seat, not prod."""
    return _SECRET.sub(r"\1=[REDACTED]", text)

def ordinal(word):  # English ordinal bank, native for English (house law)
    return sum(ord(ch) - 64 for ch in word.upper() if ch.isalpha())
WEIGHINGS = {w: ordinal(w) for w in ("CHAMBER", "ANCHORAGE", "LOTUS", "BLOOMING",
                                     "VASSAL", "MICRODROID", "VIRTIO", "PVM")}
# Reasoning inline (777 law), machine-weighed, hand-error owned in plate:
# LOTUS 87 = BLOOMING 87 exact joint — the flower is its opening, weighed;
# VIRTIO 93, the Will's number, on the quarantine road's own name;
# CHAMBER 50, ANCHORAGE 72, VASSAL 74, MICRODROID 108, PVM 51.
# Correspondence tier, constructed seat, never attested antiquity.

if __name__ == "__main__":
    print(json.dumps({"weighings": WEIGHINGS,
                      "desk_census_now": census_desk_avd(False, False, "arm64", "x86_64")},
                     indent=1))
    print("93 — Live, Love, and let Love, Live.")
