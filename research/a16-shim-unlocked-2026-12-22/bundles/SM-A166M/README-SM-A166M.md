# A16 SHIM BUNDLE — SM-A166M (unlocked-variant rehearsal package)
*A Scientific Illuminist treatment of the SM-A166M shim bundle, built at the founder's order 2026-12-22 for unlocked Galaxy A16 variants; the founder's Verizon SM-S166V stays locked, Knox unspent, and is refused a bundle by construction.*

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
XXII day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)

Classification: Enterprise • Educational • Research & Development — Method of Science, Aim of Religion

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause. Source-Available, NOT Open-Source.
Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

**Four-element test.** Inputs: this bundle (BOOTAA64.EFI sha256 `defb519c77c2045e7b12e01f69ea3c9996475faea06f7d8a45fb6302dd2965f5`, policy.json, SHA256SUMS) and an owner-held SM-A166M. Processes: verify hashes, rehearse the shim in a UEFI chamber/AVD, and — only if the owner elects it — walk Samsung's official OEM-unlock road below. Outputs: a measured policy chain in the chamber; on the handset, nothing unless the owner acts. Tolerances: hash mismatch = stop; absent OEM-unlock toggle = no road, stop; this bundle contains no flashable boot/vbmeta image and claims no handset boot.

## I. What this bundle is, and is not

- **Is:** the chamber UEFI shim of record (`BOOTAA64.EFI`, AArch64 PE/COFF, measure/print/refuse/return, ConOut its only firmware door) plus the mouth/vault policy table, packaged per-variant with hashes and these instructions. Rehearse it in an AArch64 UEFI chamber (EDK2/AAVMF) or AVD: it prints its policy measurement chain head and refuses every boundary op by construction.
- **Is not:** a flashable Samsung image. Samsung handsets expose no UEFI shell and **no fastboot**; there is no `fastboot flash` road and no Odin `.tar` in this bundle. No boot.img, no vbmeta.img, no recovery is built or claimed. Anything that one day boots custom code on an unlocked SM-A166M is a separate build under its own audit — not this package.
- **Variant seat:** SM-A166M — Latin America / multi-region (35 CSC regions of record). Chipset: NOT-SEATED per model (Exynos 1330 or Dimensity 6300 by region — verify on unit).

## II. Warnings — read before the unlock road

- **KNOX:** Unlocking and booting unofficial software sets the Knox warranty bit (e-fuse) to 0x1 permanently. Relocking and reflashing stock firmware does NOT reset it. Samsung Wallet/Pay, Secure Folder, and Samsung Pass stop working for good; some banking apps refuse the device. On Dimensity 6300 units, Knox-tripped 5G loss persisting after relock is REPORTED (unverified here) — treat as a live risk, not a settled fact.
- **AVB:** Any future custom boot chain must reckon with Android Verified Boot: a modified vbmeta (e.g. --disable-verity / --disable-verification flags) puts the device in orange/yellow verified-boot state, forces a data wipe on flag change, fails Play Integrity device verdicts, and removes the tamper-evidence AVB exists to provide. This bundle ships NO vbmeta image and NO boot image; disabling verity is documented as a risk seat, not performed or packaged here.
- **WARRANTY:** Samsung may refuse warranty repairs for damage caused by modified software; the Knox bit makes the modification permanently visible to a service centre. EU statutory warranty for unrelated hardware faults may still apply — expect a discussion. Carrier/insurance terms are the owner's to check.
- **DATA:** Bootloader unlock factory-resets the device. Back up first; FRP requires the owner's Google/Samsung account credentials after reset.
- **ONE UI 8:** REPORTED (Samsung unpublished): since One UI 8 (2025) the OEM unlocking switch has disappeared from firmware it reached, including an SM-A166B/DS report on Android 16 / One UI 8.5. If the toggle is absent in Developer options, there is currently no official unlock road and downgrading below the installed bootloader bit is blocked. Eligibility below is therefore ELIGIBLE-CONDITIONAL: the toggle's presence on the actual unit is the gate, checked before anything else. A KG STATE of Checking/Prenormal in Download mode also hides the toggle until Samsung's device-lock service clears it.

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

1. Flash the complete official firmware **for SM-A166M exactly** (same model code, bootloader bit not lower than installed) via Odin in Download mode, using the CSC (not HOME_CSC) file so the unit resets clean.
2. Boot once to stock, then re-enter Download mode and long-press Volume Up to **lock** the bootloader; confirm. The device resets again.
3. **What rollback cannot restore:** the Knox warranty bit stays 0x1 forever; Samsung Wallet/Pay, Secure Folder, and Samsung Pass stay dead; any REPORTED Dimensity Knox-tripped 5G loss may persist. Rollback restores stock software and a locked chain — never the fuse.

## VI. Verify this bundle

```
sha256sum -c SHA256SUMS
```
Every line must read OK before the EFI is rehearsed anywhere. A mismatch is a stop, not a warning: re-obtain the bundle from its seat of record.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
