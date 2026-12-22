#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

SLICE C — A16 DRIVERS / HAL / FIRMWARE UNBUILT: INSTRUMENTS
A Scientific Illuminist registry-and-validator treatment of the
s5e8535 reference seat, the drivers-first roadmap, Samsung dialpad
codes, and the TEE layers of the Galaxy A16 5G (SM-S166V).

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXI day of December, Dies Lunae, Sol in Sagittarius,
Anno V:xii e.n. (2026 e.v.)

Classification: Enterprise - Educational - Research & Development
Method of Science, Aim of Religion

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause.
Source-Available, NOT Open-Source.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.

MECHANISM: four registries (reference trees, drivers/HAL, dialpad
codes, TEE layers) + a can't registry where every can't carries
reasoning / proof / lift (gate law, ordered 2026-12-14), and
fail-closed validators over them. This instrument issues NO byte
to hardware, dials NO code, fetches NO blob, and touches NO secure
world. It classifies and refuses; that is its whole office.
DOCTRINE: a chartered part is not a built part; an empty executor
seat is named, never euphemised; unknown is not pass; a gate
without reasoning and proof is a CLAIM, not a finding.
"""
from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, field


# ------------------------------------------------------------------
# MECHANISM: one refusal shape for every gate in this slice.
# DOCTRINE: reasoning + proof + lift inline, or it does not stand.
# ------------------------------------------------------------------
@dataclass(frozen=True)
class GateRefusal(Exception):
    gate: str
    reasoning: str
    proof: str
    lift: str

    def __str__(self) -> str:  # pragma: no cover - formatting only
        return (f"REFUSED [{self.gate}] reasoning: {self.reasoning} | "
                f"proof: {self.proof} | lift: {self.lift}")


def ordinal(word: str) -> int:
    """English ordinal weighing (A=1..Z=26), native bank for English."""
    return sum(ord(c) - 64 for c in word.upper() if "A" <= c <= "Z")


# ==================================================================
# I. s5e8535 REFERENCE SEAT
# MECHANISM: the pinned public trees, as counted on this desk.
# DOCTRINE: reference, not foundation; house parts are authored,
# never inherited; blob lists are read as text, payloads never fetch.
# ==================================================================
REFERENCE_TREES = [
    # name, pinned, branch, target, state
    ("android_device_samsung_a14x", "67312b54", "lineage-23.2",
     "Galaxy A14 5G (A146BXXSDDZE1 blobs)", "PINNED-REFERENCE"),
    ("android_device_samsung_s5e8535-common", "e294952e", "lineage-23.2",
     "s5e8535 platform common (113 tracked files, 784 KB desk count)",
     "PINNED-REFERENCE"),
    ("android_hardware_samsung_slsi-linaro_config", "d98a2964",
     "lineage-23.2", "SLSI config", "PINNED-REFERENCE"),
    ("android_hardware_samsung_slsi-linaro_graphics", "3980d935",
     "lineage-23.2", "SLSI graphics (the repo Grok never named)",
     "PINNED-REFERENCE"),
    ("android_kernel_samsung_s5e8535", "906601a2 (chamber clone, depth 1)",
     "in-chamber only", "81,728 files / 41,623,225 lines counted in-chamber",
     "CLONED-IN-CHAMBER; BUILD NOT ATTEMPTED; host checkpoint stands"),
]
# Coordinates that part, printed not smoothed:
REFERENCE_PARTINGS = [
    "Org holds 5 public repos, not Grok's claimed 8 (2 named do not exist, "
    "1 is LineageOS's, 1 misnamed).",
    "Grok intake counts parted ~300x: claimed common tree 34,321 files / "
    "3.2 GB; desk count 113 files / 784 KB.",
    "No a16x (SM-S166V) device tree exists in the org; reference trees "
    "target A14 5G. Platform layer transfers, device seat does not.",
    "A16 touch (FocalTech I2C 3-0038) parts entire from all three tree "
    "candidates (Novatek/Ilitek/OmniVision, all SPI).",
    "NFC address parts: device PN547 at i2c 1-0028, tree seats pn547@2B; "
    "both printed, neither conformed.",
]
BLOB_LIST_LINES = {"a14x": 112, "s5e8535-common": 199}  # wc -l, desk, 2026-12-21


def fetch_blob_payload(name: str) -> None:
    """The blob fence: lists are references; payloads never cross."""
    raise GateRefusal(
        gate="blob-payload-fetch",
        reasoning="house writes its own parts in the seats the lists mark; "
                  "fetching vendor payloads would inherit Samsung's layer",
        proof="s5e8535 README §III.4 + Parts Ledger row 1: lists read as "
              "text, no payload fetched/extracted/mirrored, none will be",
        lift="none on this road -- the lift is authorship: write the part",
    )


# ==================================================================
# II. DRIVERS / HAL REGISTRY
# MECHANISM: every driver seat with state + its named empty seat.
# DOCTRINE: protocol law at an interface != issuance to hardware.
# Tier of the whole HVK/HDEV layer: DESIGN/SIM (Plate III).
# ==================================================================
@dataclass(frozen=True)
class DriverSeat:
    name: str
    part: str
    state: str            # BUILT-IN-CHAMBER / UNBUILT / NOT-STARTED / CHARTERED
    empty_seat: str       # named, never euphemised; "" only if none
    evidence: str

DRIVERS = [
    DriverSeat("hvk_hal_filter", "HAL telemetry filter (Plate II)",
               "BUILT-IN-CHAMBER", "",
               "battery 16/16; default DROP, revocable opt-in"),
    DriverSeat("hvk_core", "PanVK-pattern Vulkan core, Mali-G68 descriptor",
               "BUILT-IN-CHAMBER", "GPU executor (vkQueueSubmit validates, "
               "issues nothing)", "batteries 38/38 with shims; libhvk.so "
               "72,312 B AArch64, manifest 9/9"),
    DriverSeat("hvk_gralloc_shim", "gralloc shim over memfd",
               "BUILT-IN-CHAMBER", "", "exercised end-to-end in-chamber"),
    DriverSeat("hvk_drm_shim", "DRM shim", "BUILT-IN-CHAMBER",
               "real /dev/dri (chamber has none; probe refuses honestly)",
               "strike 1 run report"),
    DriverSeat("hdev_touch", "Novatek NT36672A (A14-family flagship)",
               "BUILT-IN-CHAMBER", "bus executor + address-phase framing + "
               "host-command destination", "touch battery 21/21"),
    DriverSeat("hdev_touch_ili", "Ilitek ILI9881x", "BUILT-IN-CHAMBER",
               "ILI packet protocol + bus executor", "strike 2, 82/82 total"),
    DriverSeat("hdev_panel", "Samsung MCD panel", "BUILT-IN-CHAMBER",
               "DSI issuance", "strike 2"),
    DriverSeat("hdev_nfc", "NXP PN547", "BUILT-IN-CHAMBER", "bus executor",
               "NFC battery 11/11; SET_PWR sequence seated"),
    DriverSeat("hdev_audio", "Realtek RT5691 (+ AW882xx seat)",
               "BUILT-IN-CHAMBER", "register map",
               "A16 codec itself not-shown by device evidence"),
    DriverSeat("hdev_shub", "Samsung SHUB sensor hub", "BUILT-IN-CHAMBER",
               "bus executor",
               "A16 sensors named: LSM6DSOTR/TCS3701/MXG4300S/BMP580"),
    DriverSeat("hdev_camera", "Exynos IS CIS set (A14 family)",
               "BUILT-IN-CHAMBER", "per-sensor register maps",
               "A16 CIS identities NOT DETERMINED, characteristics only"),
    DriverSeat("hdev_fingerprint", "GW3x stack (tree seat)",
               "BUILT-IN-CHAMBER", "command vocabulary",
               "A16 app reports 'ec618', vendor not expanded"),
    DriverSeat("hdev_power", "SM5714 / S2MF301", "BUILT-IN-CHAMBER",
               "PMIC backend", "A16: SM5714 4-0049 + SM5461 charger 4-0063"),
    DriverSeat("hdev_modem", "Exynos CP modem", "BUILT-IN-CHAMBER",
               "IPC payload framing", "strike 2"),
    # --- the unbuilt seats this slice exists to name ---
    DriverSeat("hdev_touch_focaltech", "FocalTech focaltech_ts, I2C 3-0038 "
               "(A16-native flagship touch)", "UNBUILT",
               "the whole module -- first buildable item, Strike F-1",
               "device evidence 2026-12-07; Parts Ledger row 7 consequence"),
    DriverSeat("a16x_device_tree", "SM-S166V device tree (a16x/a16xtfn)",
               "NOT-STARTED", "the whole tree -- Strike T-1",
               "no a16x tree in org; codename from unit's own testimony"),
    DriverSeat("kernel_build", "s5e8535 kernel, a14x_defconfig",
               "UNBUILT", "the build itself -- Strike K, founder's stamp",
               "cloned/counted/searched in-chamber; TCG hours-scale, "
               "2 GiB guest bound"),
    DriverSeat("house_vendor_layer", "house vendor layer entire",
               "CHARTERED+begun", "every seat beyond HVK+HDEV first strikes",
               "Parts Ledger row 1; proprietary-files lists mark the seats"),
    DriverSeat("amoral_agent", "Device Care replacement, no Samsung code",
               "CHARTERED", "the build -- mapping only stands",
               "DEVICE-CARE-REPLACEMENT-MAPPING.md; Grok charter 13 claims "
               "AGREES 5/PARTS 4/NEW 4/FAILS 0"),
]

# HAL surface read off the pinned common tree's VINTF manifest
# (16 <hal> entries; names below as printed in the tree, 2026-12-21).
HAL_SURFACE = [
    "android.hardware.audio", "android.hardware.audio.effect",
    "android.hardware.bluetooth", "android.hardware.gatekeeper",
    "android.hardware.gnss", "android.hardware.graphics.allocator",
    "android.hardware.graphics.composer", "android.hardware.graphics.mapper",
    "android.hardware.security.keymint",
    "android.hardware.security.secureclock",
    "android.hardware.security.sharedsecret",
    "vendor.lineage.touch", "vendor.samsung.hardware.audio",
    "vendor.samsung.hardware.gnss", "vendor.samsung.hardware.keymint",
    "vendor.samsung.hardware.nfc",
    "vendor.samsung.hardware.radio.bridge",
    "vendor.samsung.hardware.radio.channel",
    "vendor.samsung.hardware.radio.data",
    "vendor.samsung.hardware.radio.messaging",
    "vendor.samsung.hardware.radio.sim",
    "vendor.samsung_slsi.hardware.radio",
    "vendor.samsung.frameworks.codecsolution",
]
# House route per HAL family: authored / shim / API-only / unbuilt.
HAL_HOUSE_ROUTE = {
    "graphics": "HVK authored (executor empty)",
    "touch": "HDEV authored A14 seats; FocalTech A16 seat UNBUILT",
    "security.keymint": "API-only via Android Keystore (TEE §V); never authored "
                        "against TEEGRIS",
    "gatekeeper": "untouched by law -- block the mouth, not the Vault",
    "radio": "telephony RIL family; FM broadcast ABSENT in build (verified)",
    "audio": "HDEV seat; register map empty; codec not-shown on A16",
    "gnss": "S.LSI K056 named by device; no house module yet -- UNBUILT",
    "nfc": "HDEV PN547 authored; bus executor empty",
}


def driver_census() -> dict:
    from collections import Counter
    return dict(Counter(d.state for d in DRIVERS))


def claim_driver_issues_to_hardware(name: str) -> None:
    """No module has issued a byte to real hardware. Claim refuses."""
    seat = next((d for d in DRIVERS if d.name == name), None)
    if seat is None:
        raise GateRefusal("unknown-driver", f"{name!r} is not in the registry",
                          "registry is the census of record",
                          "seat it with evidence first")
    raise GateRefusal(
        gate=f"hardware-issuance:{name}",
        reasoning=f"state {seat.state}; empty seat: {seat.empty_seat or 'none named'}; "
                  "tier DESIGN/SIM -- protocol law, not issuance",
        proof=seat.evidence,
        lift="bus/GPU executor authored + run on hardware the founder "
             "orders run (Tier 2 iron or a unit whose authorization "
             "state permits it); SIM pass alone never lifts",
    )


# ==================================================================
# III. DRIVERS-FIRST ROADMAP
# MECHANISM: ordered stages; a stage may not claim completion while
# its predecessor's named empty seats stand, unless founder rules.
# DOCTRINE: founder, 2026-12-07 -- "we write the correct drivers and
# cross-platform then we go up -- Full arm silicone with our own
# Firmware" (silicon). Drivers first, silicon last; sim is means.
# ==================================================================
ROADMAP = [
    # stage, name, state, gate to next
    (1, "Correct cross-platform drivers (Vulkan-targeted, platform "
        "stops mattering)", "BEGUN: HVK+HDEV in-chamber",
     "executors authored; FocalTech module written"),
    (2, "House vendor layer entire (own signatures, own pieces where "
        "vendor's sat)", "CHARTERED+begun",
     "every proprietary-files seat answered by a house part or NOT FOUND"),
    (3, "Kernel build from public source, house toolchain",
     "UNBUILT (Strike K)", "founder's stamp; chamber run; boot log"),
    (4, "a16x device tree authored from device evidence + platform ref",
     "NOT-STARTED (Strike T-1)", "tree builds; seats match census"),
    (5, "Tier 2 firmware: AOSP + AVB under founder's keys, EDK2 shim, "
        "Resonantia resident", "SPEC (Plate III chain, 45 checks, 0 run)",
     "hardware that accepts his keys -- NOT this locked unit"),
    (6, "Full ARM silicon with house firmware", "DESIGN (roadmap of record)",
     "stages 1-5 proven; s5e8535 stays reference seat, not foundation"),
]


def roadmap_advance_claim(stage: int) -> None:
    """Claiming a stage complete while predecessors stand open refuses."""
    row = next((r for r in ROADMAP if r[0] == stage), None)
    if row is None:
        raise GateRefusal("roadmap", f"stage {stage} does not exist",
                          "roadmap has 6 stages", "name a real stage")
    if not row[2].startswith("COMPLETE"):
        raise GateRefusal(
            gate=f"roadmap-stage-{stage}",
            reasoning=f"state of record: {row[2]}",
            proof="Parts Ledger rows 1-8 + Firmware Master Map §IV/§VIII",
            lift=row[3],
        )


# ==================================================================
# IV. DIALPAD CODES
# MECHANISM: registry of widely published Samsung/Android dialpad
# codes, classified by risk; validator refuses destructive codes
# unconditionally and refuses ALL codes as instructions from this
# desk -- classification is the office, dialling is the founder's
# hand on his own unit.
# DOCTRINE: tier printed on the face -- these are PUBLISHED codes,
# NOT verified on SM-S166V (Verizon builds disable many service
# codes); a code that does nothing proves nothing; IMEI/serial
# readouts are private identifiers, never shared. No code here is
# a bootloader/Knox bypass and none is offered as one.
# ==================================================================
@dataclass(frozen=True)
class DialpadCode:
    code: str
    published_purpose: str
    risk: str   # READ-ONLY / DIAGNOSTIC / DESTRUCTIVE-NEVER / UNVERIFIED
    note: str = ""

DIALPAD = [
    DialpadCode("*#06#", "IMEI readout", "READ-ONLY",
                "private identifier -- read for own record, never publish"),
    DialpadCode("*#0*#", "Samsung hardware test mode (display/touch/sensors)",
                "DIAGNOSTIC", "often disabled on carrier builds"),
    DialpadCode("*#1234#", "firmware / PDA-CSC version readout", "READ-ONLY"),
    DialpadCode("*#12580*369#", "software/hardware version readout",
                "UNVERIFIED", "published for older Samsung builds"),
    DialpadCode("*#0228#", "battery status readout", "READ-ONLY"),
    DialpadCode("*#0011#", "service mode (network)", "DIAGNOSTIC",
                "carrier builds commonly block"),
    DialpadCode("*#*#4636#*#*", "Android testing menu (phone/battery/usage)",
                "DIAGNOSTIC", "stock Android code; Samsung may gate it"),
    DialpadCode("*#*#34971539#*#*", "camera firmware readout", "UNVERIFIED"),
    DialpadCode("*#2684#", "advanced service mode (published)", "UNVERIFIED",
                "not verified on this unit; do not brute-force variants"),
    DialpadCode("*#*#7780#*#*", "factory reset (published)", "DESTRUCTIVE-NEVER",
                "wipes user data -- registry entry only, never an instruction"),
    DialpadCode("*2767*3855#", "full factory reset (published)",
                "DESTRUCTIVE-NEVER",
                "wipes everything incl. internal storage -- never run"),
]
_CODE_RE = re.compile(r"^[*#0-9]+$")


def classify_dialpad(code: str) -> DialpadCode:
    if not _CODE_RE.match(code or ""):
        raise GateRefusal("dialpad-format", f"{code!r} is not dialpad syntax",
                          "codes are digits, * and # only",
                          "supply the code exactly as published")
    hit = next((c for c in DIALPAD if c.code == code), None)
    if hit is None:
        # Unknown code: NOT-SEATED, never guessed at, never brute-forced.
        return DialpadCode(code, "NOT-SEATED -- not in registry", "UNVERIFIED",
                           "unknown is not safe; do not dial to find out")
    return hit


def dial_instruction(code: str) -> None:
    """This desk classifies; it does not instruct dialling. Ever."""
    c = classify_dialpad(code)
    if c.risk == "DESTRUCTIVE-NEVER":
        raise GateRefusal(
            gate=f"dialpad-destructive:{code}",
            reasoning=f"published purpose: {c.published_purpose}",
            proof="registry classification; destructive codes are seated "
                  "so they are recognised and refused, not run",
            lift="none from this desk -- if the founder ever wants a reset "
                 "it is his hand, his backup, his word, outside this "
                 "instrument",
        )
    raise GateRefusal(
        gate=f"dialpad-instruct:{code}",
        reasoning=f"risk {c.risk}; published purpose: {c.published_purpose}; "
                  "not verified on SM-S166V",
        proof="carrier builds disable/gate service codes; a dead code "
              "proves nothing about the seat",
        lift="founder dials on his own unit and reports the readout; "
             "the report then seats the code at device tier",
    )


# ==================================================================
# V. TEE LAYERS
# MECHANISM: layer registry, bottom (silicon) to top (API), with the
# house's honest access at each layer.
# DOCTRINE: block the mouth, not the Vault (2026-11-15/16). The
# honest hardware-backed road on this unit is the Android Keystore
# API, no root. Unlocking/rooting spends the Knox fuse permanently
# and the Vault dies on that unit -- corridor or Vault, not both.
# ==================================================================
@dataclass(frozen=True)
class TeeLayer:
    layer: int
    name: str
    what: str
    house_access: str   # NONE-CLOSED / UNTOUCHED-BY-LAW / API-ONLY / HOUSE
    evidence: str

TEE_LAYERS = [
    TeeLayer(0, "ARM TrustZone (silicon)", "secure/normal world split in "
             "the Exynos 1330", "NONE-CLOSED",
             "platform fact; no house code runs secure-side"),
    TeeLayer(1, "TEEGRIS (Samsung secure OS)", "closed TEE OS; trusted "
             "apps incl. KeyMint/Gatekeeper backends", "NONE-CLOSED",
             "enclave topic file: 'secure world is Samsung's closed "
             "TEEGRIS, no open tooling'"),
    TeeLayer(2, "Knox Vault", "isolated secure subsystem above the TEE "
             "backing Keystore keys; dies if Knox fuse trips",
             "UNTOUCHED-BY-LAW",
             "A16 ruling 2026-11-15/16: rooting ruled out, spends fuse"),
    TeeLayer(3, "KeyMint HAL (android.hardware.security.keymint + "
             "vendor.samsung.hardware.keymint)", "HAL surface in pinned "
             "VINTF manifest (IKeyMintDevice, ISehKeyMintExtension)",
             "UNTOUCHED-BY-LAW", "manifest.xml read 2026-12-21"),
    TeeLayer(4, "Gatekeeper / Weaver", "credential verification + "
             "throttling (IGatekeeper in manifest)", "UNTOUCHED-BY-LAW",
             "mouth-block manifest never-tier; Slice A audit HOLDS"),
    TeeLayer(5, "Android Keystore API", "app-UID road to hardware-backed "
             "keys; PQVTPM client talks here only", "API-ONLY",
             "the honest road of record; no root required or wanted"),
    TeeLayer(6, "StrongBox (discrete secure element)", "separate SE-backed "
             "Keystore tier", "NOT-SEATED",
             "no record in hand seats StrongBox on SM-S166V; printed "
             "not-shown, not absent -- lift: KeyInfo security-level "
             "readout from the unit"),
    TeeLayer(7, "AVB + boot chain (this unit)", "verified boot under "
             "Samsung/carrier authorization; bootloader S166VUDSADZI2, "
             "locked, fuse-intact", "NONE-CLOSED",
             "wall is authorization state, not silicon (Master Map §II)"),
    TeeLayer(8, "House Tier-2 chain (Plate III design)", "EDK2 shim -> "
             "ML-DSA constitution check -> Device Care Gate -> Enclave "
             "boot; 45 checks, 0 run, REAL lane DEFERRED",
             "HOUSE-DESIGN",
             "checklist of record; REAL home is hardware accepting his keys"),
]


def tee_access_claim(layer: int, mode: str) -> None:
    """House code may claim API-ONLY at layer 5 and design at 8.
    Every deeper claim refuses with proof and lift."""
    row = next((t for t in TEE_LAYERS if t.layer == layer), None)
    if row is None:
        raise GateRefusal("tee-layer", f"layer {layer} does not exist",
                          "registry holds layers 0-8", "name a real layer")
    if row.house_access == "API-ONLY" and mode == "api":
        return  # the one honest road, seated
    if row.house_access == "HOUSE-DESIGN" and mode == "design":
        return  # design tier only; REAL lane stays deferred
    raise GateRefusal(
        gate=f"tee-access:L{layer}:{mode}",
        reasoning=f"{row.name}: house access {row.house_access}",
        proof=row.evidence,
        lift="layer 5 via Keystore API today; deeper layers only on "
             "Tier-2 hardware where the founder is the OEM -- never by "
             "spending this unit's Knox fuse",
    )


# ==================================================================
# VI. THE CAN'T REGISTRY -- every can't, proof + lift (gate law)
# ==================================================================
CANTS = [
    ("can't build full AOSP/Lineage on this VM",
     "sync ~100+ GB > 79 GB free (2026-12-07 measure); build wants "
     "16-32 GB RAM vs ~6 GiB cell; no /dev/kvm",
     "FLASH-TOOL-CHECKS §IV, measured",
     "bigger iron (workstation/Pi-stack class, his pen)"),
    ("can't run HVK/HDEV on the A16",
     "executors are named empty seats; unit locked, fuse-intact",
     "Parts Ledger rows 1-2; Master Map §IV tier DESIGN/SIM",
     "executors authored + Tier-2 hardware; or authorization-state "
     "change by Samsung/carrier (their act, not house action)"),
    ("can't author against TEEGRIS / sideload a TA",
     "closed secure OS, no open tooling, no Samsung keys",
     "enclave topic file; Slice A boundary ops refuse by construction",
     "none on this unit; Tier-2 silicon with house firmware (stage 6)"),
    ("can't verify dialpad codes from the desk",
     "codes are published-tier; carrier build may disable; desk has "
     "no hand on the unit",
     "§IV tier note; Verizon variant SM-S166V",
     "founder dials + reports readout (read-only/diagnostic only)"),
    ("can't seat camera CIS / panel vendor / ec618 vendor / codec / "
     "24 unidentified I2C addresses",
     "device export names none of them; tree seats are A14 family's",
     "A16X Bring-Up Pack open seats, printed as open",
     "unit readout that names them, or teardown-grade evidence"),
    ("can't claim Mali-G68 core count from device",
     "app does not state it; MP2 stands on tree/Plate II record only",
     "Bring-Up Pack: printed not-shown, not conformed",
     "readout stating core count"),
    ("can't flash/boot house firmware on SM-S166V",
     "locked bootloader; unlocking spends Knox fuse, Vault dies",
     "A16 ruling 2026-11-15/16; Master Map §VI fence-line",
     "Tier-2 hardware accepting founder's keys"),
    ("can't seat StrongBox on this unit",
     "no record in hand either way",
     "TEE layer 6 NOT-SEATED",
     "KeyInfo security-level readout from the unit"),
]


def validate_cants() -> list[str]:
    """Every can't must carry reasoning-shaped proof + a lift."""
    bad = [c[0] for c in CANTS if not (c[1] and c[2] and c[3])]
    return bad


# ==================================================================
# VII. AUDIT -- recompute or refuse
# ==================================================================
def audit() -> dict:
    census = driver_census()
    weighings = {w: ordinal(w) for w in
                 ("DRIVER", "FIRMWARE", "TEEGRIS", "KEYMINT", "DIALPAD",
                  "FOCALTECH", "EXYNOS")}
    body = {
        "reference_trees": len(REFERENCE_TREES),
        "reference_partings": len(REFERENCE_PARTINGS),
        "blob_list_lines": BLOB_LIST_LINES,
        "drivers_total": len(DRIVERS),
        "driver_census": census,
        "drivers_with_named_empty_seat":
            sum(1 for d in DRIVERS if d.empty_seat),
        "hal_surface": len(HAL_SURFACE),
        "roadmap_stages": len(ROADMAP),
        "dialpad_total": len(DIALPAD),
        "dialpad_destructive_never":
            sum(1 for c in DIALPAD if c.risk == "DESTRUCTIVE-NEVER"),
        "tee_layers": len(TEE_LAYERS),
        "cants": len(CANTS),
        "cants_missing_proof_or_lift": validate_cants(),
        "weighings_derived": weighings,
    }
    body["sha256"] = hashlib.sha256(
        json.dumps(body, sort_keys=True).encode()).hexdigest()
    return body


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))

# Colophon: Slice C instruments, built 2026-12-21. Exclusive
# authorship: Johnathan 'Qasparr' Monroe, ARR/WP. EE-ARR-FR 1.2.
# Method of Science. Aim of Religion.
# 93 -- Live, Love, and let Love, Live.
