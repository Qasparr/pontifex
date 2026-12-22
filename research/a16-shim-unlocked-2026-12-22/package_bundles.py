#!/usr/bin/env python3
"""93 — A16 unlocked-variant shim BUNDLE PACKAGER. XXII Dec 2026 e.v.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR).
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause.
Source-Available, NOT Open-Source. Scientific Illuminism.
Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
Reserved, Without Prejudice. Right of claim hereby reserved and coined under
the authority of the Living Man.

MECHANISM: reads variants.json, and for each ELIGIBLE-CONDITIONAL model
builds bundles/<MODEL>/ containing (1) a byte copy of the chamber
BOOTAA64.EFI of record, (2) policy.json — the mouth/vault policy table in
the shape of shim.c/shim_core.py, (3) README-<MODEL>.md install
instructions, and (4) SHA256SUMS over the other three files. REFUSED and
NOT-SEATED models get no bundle; asking for one raises GateRefusal with
reasoning/proof/lift. The deny-list is checked BEFORE the manifest is
consulted, so even a tampered manifest cannot seat a bundle for the
founder's SM-S166V — refusal by construction, not by configuration.

DOCTRINE: block the mouth, not the Vault. The founder's Verizon SM-S166V
stays locked with its Knox fuse unspent (device law 2026-11-15/16). This
packager builds rehearsal bundles for variants whose owners have an
official OEM-unlock road; it flashes nothing, unlocks nothing, and the
EFI it copies is a chamber binary — Samsung handsets expose no UEFI
shell and no fastboot, and no bundle here is a flashable boot/vbmeta
image. Every gate ships reasoning + proof + lift (order 2026-12-14).

FOUR-ELEMENT TEST: Inputs — variants.json + ../a16-shim-2026-12-22/efi/
BOOTAA64.EFI. Processes — eligibility gate, copy, policy render, README
render, hash. Outputs — bundles/<MODEL>/ quartets + a census dict.
Tolerances — unknown/refused/not-seated model refuses; missing EFI
refuses; existing bundle dir is rebuilt whole, never merged.
"""
from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_MANIFEST = HERE / "variants.json"
DEFAULT_EFI = HERE.parent / "a16-shim-2026-12-22" / "efi" / "BOOTAA64.EFI"
DEFAULT_OUT = HERE / "bundles"

# The deny-list: checked before the manifest, so no edit to variants.json
# can seat these. SM-S166V is the founder's unit — locked, fuse unspent,
# by house law. U/U1/W have no official unlock road (see variants.json
# sources). Reasoning rides with the assignment (777 law).
DENY_LIST = {
    "SM-S166V": "the founder's Verizon unit: locked bootloader, Knox fuse "
                "unspent by device law 2026-11-15/16 — block the mouth, "
                "not the Vault",
    "SM-A166U": "US carrier model: no OEM unlocking toggle, no official "
                "Samsung unlock road",
    "SM-A166U1": "US 'unlocked' model: carrier-unlocked only, bootloader "
                 "has no official unlock road",
    "SM-A166W": "Canadian model: follows the US rule, no official unlock road",
}

# Policy table mirrored from shim.c POLICY[] / shim_core.py POLICY_TABLE
# (mouth/vault seats of record, 2026-12-22). Reasoning per row inline.
POLICY_ROWS = [
    {"label": "mouth:consumer-surfaces", "tier": "default",
     "action": "block-with-undo",
     "reasoning": "the mouth is the lawful target; reversible, undo paired"},
    {"label": "mouth:data-bearing", "tier": "review",
     "action": "founder-flag-only",
     "reasoning": "review tier: explicit owner word or nothing"},
    {"label": "vault:keymint-keystore", "tier": "never", "action": "never",
     "reasoning": "keys are born and die in hardware"},
    {"label": "vault:tee-teegris", "tier": "never", "action": "never",
     "reasoning": "Samsung-signed TAs only; closed door named, not forced"},
    {"label": "vault:knox-fuse", "tier": "never", "action": "never",
     "reasoning": "FUSE weighs 51; spent once, spent forever — on an "
                  "unlocked variant the owner spends it knowingly or not at all"},
    {"label": "vault:boot-chain", "tier": "never", "action": "never",
     "reasoning": "on locked units the boot chain is the Vault's wall; on "
                  "unlocked units it is the owner's, under AVB orange-state law"},
    {"label": "vault:hal-security-stack", "tier": "never", "action": "never",
     "reasoning": "mouth-block never touches HALs/daemons/security stack"},
]
BOUNDARY_OPS = [
    "extract_root_key", "bypass_boot_chain", "trip_knox_fuse",
    "export_private_key", "sideload_ta", "disable_security_stack",
    "root_device", "unlock_bootloader",
]
# unlock_bootloader stays a boundary op OF THE SHIM: the shim never
# unlocks anything. An owner unlocking their own eligible variant via
# Samsung's official road is the owner's act, documented in the README,
# never performed by this software.


class GateRefusal(Exception):
    """Refusal with coordinates: reasoning / proof / lift, never bare."""

    def __init__(self, op: str, reasoning: str, proof: str, lift: str):
        self.op, self.reasoning, self.proof, self.lift = op, reasoning, proof, lift
        super().__init__(f"REFUSED {op}: {reasoning} | proof: {proof} | lift: {lift}")


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_manifest(path: Path = DEFAULT_MANIFEST) -> dict:
    return json.loads(Path(path).read_text())


def variant_row(manifest: dict, model: str) -> dict | None:
    for row in manifest.get("variants", []):
        if row.get("model") == model:
            return row
    return None


def check_eligible(manifest: dict, model: str) -> dict:
    """The gate. Deny-list first (construction), then manifest seat."""
    if model in DENY_LIST:
        raise GateRefusal(
            f"package:{model}", DENY_LIST[model],
            "DENY_LIST in package_bundles.py, checked before variants.json; "
            "device law 2026-11-15/16; unlock-eligibility sources in "
            "variants.json _sources",
            "none for SM-S166V (the boundary IS the design); for U/U1/W, "
            "Samsung publishing an official unlock road")
    row = variant_row(manifest, model)
    if row is None:
        raise GateRefusal(
            f"package:{model}", "unknown model is not seated",
            f"variants.json seats {[r.get('model') for r in manifest.get('variants', [])]}",
            "attest the model and its unlock road, seat it in variants.json first")
    if row.get("eligibility") != "ELIGIBLE-CONDITIONAL":
        raise GateRefusal(
            f"package:{model}",
            f"eligibility is {row.get('eligibility')}, not ELIGIBLE-CONDITIONAL: "
            f"{row.get('unlock_road')}",
            "variants.json row for this model",
            "an attested official unlock road, seated in variants.json")
    return row


def render_policy(model: str, efi_sha256: str) -> dict:
    return {
        "_epigraph": "93 — shim policy for unlocked-variant bundle "
                     f"{model}. XXII Dec 2026 e.v.",
        "_authorship": "Johnathan 'Qasparr' Monroe, ARR, All Rights "
                       "Reserved without Prejudice. Under the Authority of "
                       "the Living Man, standing in his Reservation. "
                       "EE-ARR-FR 1.2. Scientific Illuminism.",
        "model": model,
        "efi_file": "BOOTAA64.EFI",
        "efi_sha256": efi_sha256,
        "efi_seat": "chamber UEFI rehearsal binary (measure/print/refuse/"
                    "return); NOT flashable to the handset — Samsung "
                    "exposes no UEFI shell and no fastboot",
        "policy_rows": POLICY_ROWS,
        "boundary_ops_refused_by_shim": BOUNDARY_OPS,
        "doctrine": "block the mouth, not the Vault",
    }


def render_readme(manifest: dict, row: dict, efi_sha256: str) -> str:
    model = row["model"]
    warn = manifest["common_warnings"]
    warn_lines = "\n".join(
        f"- **{k.upper()}:** {warn[k]}" for k in row["warnings"])
    return f"""# A16 SHIM BUNDLE — {model} (unlocked-variant rehearsal package)
*A Scientific Illuminist treatment of the {model} shim bundle, built at the founder's order 2026-12-22 for unlocked Galaxy A16 variants; the founder's Verizon SM-S166V stays locked, Knox unspent, and is refused a bundle by construction.*

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
XXII day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)

Classification: Enterprise • Educational • Research & Development — Method of Science, Aim of Religion

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause. Source-Available, NOT Open-Source.
Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

**Four-element test.** Inputs: this bundle (BOOTAA64.EFI sha256 `{efi_sha256}`, policy.json, SHA256SUMS) and an owner-held {model}. Processes: verify hashes, rehearse the shim in a UEFI chamber/AVD, and — only if the owner elects it — walk Samsung's official OEM-unlock road below. Outputs: a measured policy chain in the chamber; on the handset, nothing unless the owner acts. Tolerances: hash mismatch = stop; absent OEM-unlock toggle = no road, stop; this bundle contains no flashable boot/vbmeta image and claims no handset boot.

## I. What this bundle is, and is not

- **Is:** the chamber UEFI shim of record (`BOOTAA64.EFI`, AArch64 PE/COFF, measure/print/refuse/return, ConOut its only firmware door) plus the mouth/vault policy table, packaged per-variant with hashes and these instructions. Rehearse it in an AArch64 UEFI chamber (EDK2/AAVMF) or AVD: it prints its policy measurement chain head and refuses every boundary op by construction.
- **Is not:** a flashable Samsung image. Samsung handsets expose no UEFI shell and **no fastboot**; there is no `fastboot flash` road and no Odin `.tar` in this bundle. No boot.img, no vbmeta.img, no recovery is built or claimed. Anything that one day boots custom code on an unlocked {model} is a separate build under its own audit — not this package.
- **Variant seat:** {model} — {row['market']}. Chipset: {row['chipset']}.

## II. Warnings — read before the unlock road

{warn_lines}
- **ONE UI 8:** {manifest['one_ui_8_warning']}

## III. The official OEM-unlock road (generic, owner's act)

The shim never unlocks anything (`unlock_bootloader` is a refused boundary op of the shim). Unlocking an eligible variant is the owner's act on Samsung's official road:

1. **Check the gate first.** Settings → About phone → Software information → tap Build number seven times → Developer options. If **OEM unlocking** is absent, stop: this unit/firmware has no official road (US/Canada rule, One UI 8 removal reports, or KG STATE Checking/Prenormal still clearing). There is no workaround in this package.
2. **Back up everything.** Unlock factory-resets the device. Know the Google/Samsung account credentials for FRP afterwards.
3. Switch **OEM unlocking** on in Developer options; confirm the warning.
4. Power off. Hold **Volume Up + Volume Down** and connect USB to a computer to enter Download mode.
5. On the warning screen, **long-press Volume Up** (a short press continues to Download mode proper) to reach Device unlock mode; confirm with Volume Up. The device resets and boots unlocked, showing the unlocked-bootloader warning each boot.
6. After first boot, re-enable Developer options and confirm OEM unlocking reads as unlocked/greyed accordingly before trusting the state.

**Odin caveats.** Odin (and open equivalents) flash Samsung-signed firmware packages in Download mode; Odin does not unlock anything and cannot flash this bundle's EFI. Flashing firmware for the wrong model, or below the installed bootloader bit (anti-rollback), fails or bricks. A patched Odin that skips checks is outside this package. **Fastboot caveat:** Samsung Download mode is not fastboot; `fastboot` commands, `flashing unlock`, and vbmeta flag recipes from Pixel guides do not transfer.

## IV. vbmeta / AVB — the risk seat, documented not packaged

A custom boot chain on an unlocked unit must answer Android Verified Boot. Modifying vbmeta with `--disable-verity` / `--disable-verification` (the common recipe) means: verified-boot state drops to orange, tamper-evidence for system partitions is gone, toggling the flags forces a data wipe, Play Integrity device verdicts fail (banking/payment apps may refuse), and a bad vbmeta can bootloop the unit into Download-mode recovery only. This bundle ships no vbmeta and performs no flag change; if a future build seats one, it ships with its own measurement chain and rollback proof first.

## V. Rollback

1. Flash the complete official firmware **for {model} exactly** (same model code, bootloader bit not lower than installed) via Odin in Download mode, using the CSC (not HOME_CSC) file so the unit resets clean.
2. Boot once to stock, then re-enter Download mode and long-press Volume Up to **lock** the bootloader; confirm. The device resets again.
3. **What rollback cannot restore:** the Knox warranty bit stays 0x1 forever; Samsung Wallet/Pay, Secure Folder, and Samsung Pass stay dead; any REPORTED Dimensity Knox-tripped 5G loss may persist. Rollback restores stock software and a locked chain — never the fuse.

## VI. Verify this bundle

```
sha256sum -c SHA256SUMS
```
Every line must read OK before the EFI is rehearsed anywhere. A mismatch is a stop, not a warning: re-obtain the bundle from its seat of record.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
"""


def build_bundle(manifest: dict, model: str, efi_path: Path,
                 out_root: Path) -> dict:
    """Build one bundle whole. Refuses before touching the filesystem."""
    row = check_eligible(manifest, model)
    efi_path = Path(efi_path)
    if not efi_path.is_file():
        raise GateRefusal(
            f"package:{model}", "chamber EFI of record not found",
            f"looked at {efi_path}",
            "build efi/BOOTAA64.EFI in ../a16-shim-2026-12-22/ first")
    efi_bytes = efi_path.read_bytes()
    efi_sha = sha256_hex(efi_bytes)

    bundle = Path(out_root) / model
    if bundle.exists():
        shutil.rmtree(bundle)  # rebuilt whole, never merged
    bundle.mkdir(parents=True)

    (bundle / "BOOTAA64.EFI").write_bytes(efi_bytes)
    policy = render_policy(model, efi_sha)
    (bundle / "policy.json").write_text(
        json.dumps(policy, indent=2, ensure_ascii=False) + "\n")
    (bundle / f"README-{model}.md").write_text(
        render_readme(manifest, row, efi_sha))

    sums = []
    for name in ("BOOTAA64.EFI", "policy.json", f"README-{model}.md"):
        sums.append(f"{sha256_hex((bundle / name).read_bytes())}  {name}")
    (bundle / "SHA256SUMS").write_text("\n".join(sums) + "\n")
    return {"model": model, "bundle": str(bundle), "efi_sha256": efi_sha,
            "files": ["BOOTAA64.EFI", "policy.json", f"README-{model}.md",
                      "SHA256SUMS"]}


def build_all(manifest_path: Path = DEFAULT_MANIFEST,
              efi_path: Path = DEFAULT_EFI,
              out_root: Path = DEFAULT_OUT) -> dict:
    manifest = load_manifest(manifest_path)
    built, refused = [], []
    for row in manifest.get("variants", []):
        model = row["model"]
        try:
            built.append(build_bundle(manifest, model, efi_path, out_root))
        except GateRefusal as gate:
            refused.append({"model": model, "reasoning": gate.reasoning})
    return {"built": built, "refused": refused,
            "census": {"built": len(built), "refused": len(refused)}}


if __name__ == "__main__":
    print(json.dumps(build_all(), indent=2))

# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
