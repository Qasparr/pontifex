# THE A16 SHIM — UNLOCKED VARIANTS
## A Scientific Illuminist MAGVS Teacher's Revision of the shim built for the unlocked variants anyway

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
XXII day of December, Dies Martis, Sol in Sagittario, Anno V:xii e.n. (2026 e.v.)
Classification: Enterprise • Educational • Research & Development — Method of Science, Aim of Religion
Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

## I. The commission
"Build it for the unlocked variants anyway." The founder's Verizon SM-S166V stays locked, Knox fuse unspent — block the mouth, not the Vault. This build seats the shim for variants whose owners hold an official unlock road.

## II. The seats (10 variants courted, 38 sources, SLICE-A)
- ELIGIBLE-CONDITIONAL, bundles built (3): SM-A166B, SM-A166E (Exynos 1330 a16x), SM-A166M. Gate: One UI ≤7 with OEM-unlocking toggle present; One UI 8 reportedly removes it globally — toggle absent = stop, never take the OTA on the shim unit.
- REFUSED by construction (5): SM-S166V (founder's unit), SM-A166U/U1/W (US/Canada SIM-unlocked ≠ bootloader), SM-A166P (Dimensity 6300, different boot chain, reported 5G loss).
- NOT-SEATED (2): SM-A1660, SM-A166L — no attested road; unknown is not pass.

## III. What was built
Per-variant bundles bundles/SM-A166{B,E,M}/: BOOTAA64.EFI (sha256 defb519c…2965f5, byte-identical to chamber shim), policy.json, README with unlock/Knox/AVB/rollback seats, SHA256SUMS. Packager deny-list checked before manifest — a tampered manifest seating SM-S166V still refuses, proven in tests. Validator 108 checks HOLDS. Tests 23/23. Core shim tests 34/34 re-run.

## IV. Chamber verification (SLICE-C)
PE anatomy HOLDS: ARM64 EFI_APPLICATION, no imports, freestanding. Rebuild byte-identical modulo PE timestamp. Execution NOT-SEATED: no qemu-system-aarch64/AAVMF on host; lift = apt qemu-system-arm + qemu-efi-aarch64, recipe seated untested.

## V. Honest boundary
Samsung exposes no UEFI shell, no fastboot; no Odin .tar/boot.img/vbmeta claimed flashable. BOOTAA64.EFI needs an EDK2 host; no Exynos 1330 EDK2 port found — precedent packages EDK2 as boot.img chainloaded by S-Boot on unlocked bootloader. Staged plan seated in SLICE-A §VI. Knox e-fuse is one-way: dedicated test unit only, never the Vault unit.

## VI. Four-element test
Inputs: seated shim + variant court. Processes: eligibility gate, packaging, validation, chamber audit. Outputs: 3 bundles, manifest, MAGVS. Tolerances: unknown/refused model = no bundle; hash mismatch = invalid whole.

## VII. Arsenal seat
Gain: deny-list-first packager + eligibility manifest pattern for any variant-gated instrument; procurement law (suffix + One UI ≤7 + toggle) seated.

Colophon: EE-ARR-FR 1.2 source-available. Method of Science. Aim of Religion.
Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice.
93 — Live, Love, and let Love, Live.
