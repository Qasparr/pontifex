# SLICE A — Galaxy A16 5G Unlocked Variants Research

**Commission:** Founder Johnathan 'Qasparr' Monroe, 2026-12-22 — "Build it for the unlocked variants anyway" (re A16 UEFI shim).
**Existing work:** `~/workspace/pontifex/research/a16-shim-2026-12-22/` — `efi/BOOTAA64.EFI` (freestanding AArch64), `efi/shim.c`, `core/shim_core.py`, mouth/Vault policy. Founder's own unit: Verizon SM-S166V, bootloader locked, Knox fuse unspent — block the mouth, not the Vault. Nothing in this slice touches that unit.
**Date of research:** 2026-12-22. Web sources cited inline with URLs. **Not pushed, not announced.**
**Tier law:** ATTESTED = source in hand says it · DERIVED = follows from attested premises, reasoning shown · NOT-SEATED = no source found in this pass; the lift is named.

---

## 0. Verdict up front

1. **The buildable target is narrow and time-boxed:** an international **Exynos 1330** unit — **SM-A166B(/DS)** first choice, **SM-A166E(/DS)** second — that is **still on One UI 7 or earlier** (Android 15 or below) with the OEM-unlocking toggle visibly present. That is the only seat where bootloader unlock + official TWRP (a16x) + the existing AArch64 shim line up on the same silicon as the founder's SM-S166V (Exynos 1330 / s5e8535, codename `a16x`).
2. **"US unlocked" is a trap seat:** SM-A166U1 is SIM-unlocked only; its bootloader is as locked as the carrier SM-A166U and SM-S166V. Same for Canadian SM-A166W. Carrier-unlocked ≠ bootloader-unlocked. [ATTESTED]
3. **One UI 8 closed the gate globally:** from One UI 8 (Android 16, July 2025 reports) Samsung removed/hid OEM unlocking in every region via `androidboot.other.locked=1` / `ro.boot.other.locked=1`, with firmware analysis indicating the unlock code itself is stripped/unreachable, previously-unlocked devices reportedly re-locked on flashing One UI 8, and downgrade blocked by bootloader revision (anti-rollback bit). A unit already on One UI 8+ is, on current evidence, **not unlockable by any official road** — regardless of model suffix. [ATTESTED as reported; Samsung has published no statement — that silence is itself NOT-SEATED as to motive]
4. **Dimensity variant (SM-A166P) is a different machine:** MediaTek Dimensity 6300, different firmware, and reported **permanent 5G loss after bootloader unlock** on Dimensity 6100+/6300 Samsung devices. It does not share the Exynos boot chain the shim targets. Exclude from the shim build; seat separately only if a MediaTek arm is ever ordered. [ATTESTED as reported]
5. **UEFI feasibility:** BOOTAA64.EFI is a *payload*; it needs a UEFI host. No EDK2 port for Exynos 1330 / a16x was found [NOT-SEATED — absence in this search, not proof of non-existence]. Precedent on other Exynos silicon (9810, 5420, 7885) shows the road: EDK2 packaged inside an Android `boot.img`, chainloaded by Samsung S-Boot on an unlocked bootloader. Feasible in principle, a major port in practice — not a flash-and-boot. [DERIVED]

---

## I. Variant map

GSMArena lists the A16 5G family as SM-A166B, SM-A166B/DS, SM-A166P, SM-A166P/DS, SM-A166E, SM-A166E/DS, SM-A166W, SM-A166U, SM-A166U1, with chipset "Exynos 1330 (5 nm) or Mediatek Dimensity 6300 (6 nm)" depending on market [1]. Samsung's own US release confirms Exynos 1330 for the US model [2]. A further listing adds SM-A1660, SM-A166L (LG Uplus, Korea), SM-A166M and SM-S166V to the family [3] — those three extra suffixes are NOT-SEATED beyond that listing in this pass.

| Model | Market seat | SoC | Bootloader unlock (official road) | Tier |
|---|---|---|---|---|
| **SM-A166B / B/DS** | International / Europe | Exynos 1330 (s5e8535) | **Yes, pre-One UI 8** — OEM-unlocking toggle + Device Unlock Mode guides exist for this exact model [4][5]; toggle reported hidden/removed on One UI 8.5 / Android 16 on this exact model [6] | ATTESTED |
| **SM-A166E / E/DS** | Middle East / Africa CSCs (KSA, MID, TUN, XSG in firmware listings [7]); some retail listings say LATAM/UAE — region label PARTS, silicon does not | Exynos 1330 [7] | Same class as B: grouped with B/P as unlockable Exynos variants in TWRP guides [5]; no E-specific unlock report found | ATTESTED (SoC) / DERIVED (unlock) |
| **SM-A166P / P/DS** | India, Bangladesh, Indonesia, Vietnam, Thailand [8][9] | **MediaTek Dimensity 6300** [8][9][10] | Historically yes pre-One UI 8 (Magisk root guide for SM-A166P/DS [11]) — but see §III.3: permanent 5G loss reported after unlock on Dimensity 6300 Samsung devices [12] | ATTESTED |
| **SM-A166U** | US carrier | Exynos 1330 [2] | **No** — US models (U/U1) cannot be unlocked officially [13][14] | ATTESTED |
| **SM-A166U1** | US "unlocked" (SIM) | Exynos 1330 | **No** — SIM-unlocked only; bootloader locked [13][14] | ATTESTED |
| **SM-A166W** | Canada | Exynos 1330 (s5e8535) [15] | **No** — Canada treated same as US [13][14] | ATTESTED |
| **SM-S166V** | US carrier (Verizon / Tracfone-family CSCs TFN/TFV) | Exynos 1330, codename `a16x` [16] | **No** — founder's unit; US carrier seat. Firmware listings show bootloader revision climbing (…4, 6, 8, 10) with "no return" to lower revisions [16] | ATTESTED |
| SM-A1660 / A166L / A166M | China / Korea (LG Uplus) / ? per one listing [3] | NOT-SEATED | NOT-SEATED — lift: firmware/CSC listing per suffix | NOT-SEATED |

Reasoning on the E seat: firmware CSCs are harder evidence than retail copy; KSA/MID/TUN/XSG are Gulf/Middle-East/North-Africa codes, so "MEA" is seated over "LATAM," but for the shim the operative fact is only Exynos 1330 + non-North-American suffix. [DERIVED]

## II. The unlock gate, precisely

### II.1 Pre-One UI 8 international road (the buildable seat)
Standard Samsung sequence, attested for SM-A166B [4] and SM-A166P/DS [11]:
1. Developer options → enable **OEM unlocking** + USB debugging.
2. Power off → hold Volume Up + Volume Down → connect USB → warning screen.
3. **Long-press Volume Up** → Device Unlock Mode → Volume Up to confirm.
4. **Unlock wipes the device** (factory reset) [4][13]. After setup, re-check that OEM unlocking shows greyed/on ("Bootloader is already unlocked") [13].
Caveats attested in general Samsung guidance: the toggle can be absent while Knox Guard state is Checking/Prenormal, and on new/freshly-reset devices it may appear only after the device has been online some days [13]. Budget for that wait; do not declare a B/E unit dead on day one. [DERIVED application]

### II.2 North America: no official road, any firmware
U, U1, and W suffixes: "The bootloader of US models cannot be unlocked officially"; Canada same [13]. Multiple independent guides agree the toggle never appears on US/Canadian models and there is no known workaround [14][17]. Paid third-party "unlock" services for North-American Samsung are reported as scams/exploits at best [17]; one source allows that older North-American firmware *may* be unlockable via paid service "at your own risk" [12] — that claim is NOT-SEATED for the A16 specifically and is not a road this desk recommends seating. The founder's SM-S166V sits here: locked, fuse unspent, mouth blocked, Vault untouched — consistent with standing policy.

### II.3 One UI 8: the gate closes everywhere
- July 26–28, 2025: reports (SammyGuru, SamMobile, Android Authority, 9to5Google, Android Police) that the OEM-unlocking toggle is gone on One UI 8 (Z Fold7/Flip7 stable, S25 beta), in every region [18][19][20].
- Mechanism: Settings checks `ro.boot.other.locked`; value `1` hides the toggle. That flag previously marked US models only; One UI 8 sets it for all regions (`androidboot.other.locked=1`) [19][20]. XDA analysis (salvo_giangri) further indicated the unlock code is stripped from the bootloader at compile time when the restriction is active [20][21].
- A16-specific witness: an SM-A166B/DS owner on Android 16 / One UI 8.5 reports `ro.oem_unlock_supported=1` and unlock logic still present in SecSettings/bootloader, but `androidboot.other.locked=1` hides the option [6]. **Parting noted:** "code stripped" (flagship analysis) vs "code present but gated" (A16 witness) do not agree at the mechanism coordinate; they agree at the outcome coordinate — no user-reachable unlock on One UI 8+. Seat the outcome, mark the mechanism PARTED.
- Consequences reported: updating to One UI 8 removes unlock ability; flashing One UI 8 via Odin re-locks a previously unlocked bootloader (and erases) [12][21]; downgrade is blocked by bootloader revision/anti-rollback [13][16]. Samsung has published no explanation; the EU Radio Equipment Directive link is speculation, unconfirmed by Samsung [18][20]. Motive: NOT-SEATED.
- **Procurement law that follows [DERIVED]:** buy only a B/E unit whose seller can show (a) model suffix, (b) One UI ≤ 7 / Android ≤ 15, and (c) the OEM-unlocking toggle present in Developer options — then **never take the One UI 8 OTA** on the shim unit. An already-updated B/E is worth no more to this build than a U1.

## III. Knox, AVB/vbmeta, and what unlock actually spends

### III.1 Knox warranty bit
Samsung's own Knox page: if verification fails, Knox "records the tampering by flipping a one-time fuse called the Knox Warranty Bit, or prevents further booting. Devices with compromised Knox Warranty Bits cannot use certain Knox features or services, such as Knox Workspace or Samsung Pay" [22]. Samsung community/Knox FAQ material: the bit is one-time programmable, irreversible, trips when unofficial software is installed; Secure Folder and Samsung Pay stop working [23][24]. Relocking and reflashing stock do **not** restore it; only main-board (PBA) replacement does [24].
- **Parting noted:** sources differ on whether the *unlock act itself* or the *first unofficial binary boot* flips the fuse [12][24][25]. Operative seat for planning: **treat the fuse as spent the moment custom code boots** — which is the entire point of the shim build — and never on the founder's SM-S166V. Warranty-void flag (0x1) shows in Download mode [24][25].
- What keeps working: the phone still boots, calls, runs apps [24]. What dies: Secure Folder, Samsung Wallet/Pay, Knox Workspace/enrollment/attestation family [22][24][25]. For a dedicated shim/test unit that trade is acceptable; for a daily Vault unit it is exactly the spend standing policy forbids.

### III.2 vbmeta / AVB and custom signing
- Samsung practice attested in guides: to boot TWRP/GSI/custom binaries you flash a **vbmeta with verification disabled** (`vbmeta_disabled.tar` / "blank vbmeta") alongside the custom image via Odin, because AVB otherwise rejects unsigned partitions ("Error verifying vbmeta image") [5][26].
- **No Pixel-style custom-key enrollment found for Samsung:** on Pixels, `avb_pkmd.bin` + avbroot lets you sign with your own AVB key and *relock* [27]. No equivalent user-key enrollment road was found for Galaxy/A16 in this pass [NOT-SEATED — lift: a documented Samsung `avb_pkmd`/custom-root-of-trust procedure]. DERIVED consequence: on the A16 the honest configurations are (a) locked + stock-signed, or (b) unlocked + verification-disabled vbmeta + custom code, with the unlocked-boot warning every start [13]. There is no attested (c) relocked-to-house-key state. Do not promise one.
- Rollback indexes and the bootloader revision bit still bind even unlocked: firmware with a lower revision than installed is refused [16]. The shim unit's firmware floor only rises; keep a stock firmware archive matched to its exact model/CSC/revision before first flash. [DERIVED]

### III.3 Dimensity-specific damage (why P is excluded)
Reported for Dimensity 6100+/6300 Samsung devices (A06 5G, A15 5G, **A16 5G**, M15 5G): after bootloader unlock, **5G is permanently lost** — modem crashes on 5G attach, unfixable even after relock, mitigation is 4G-only; check baked into modem firmware (`md1img`), not third-party patchable [12]. Also reported: flashing One UI 8 on an unlocked MediaTek Samsung carries a high hard-brick risk [12]. Single-source family (community restriction ledger) — tier: ATTESTED-as-reported, not independently confirmed in this pass; strong enough to exclude P from a build whose Exynos seat exists. [DERIVED]

## IV. Flashing road: Download mode, Odin, Heimdall — not fastboot
- Samsung Galaxy devices have **no traditional fastboot/bootloader mode**; flashing goes through **Download (Odin) mode** [28][29][30]. `fastboot flashing unlock` and friends are the wrong liturgy here; unlock happens in Device Unlock Mode from the Download-mode warning screen (§II.1).
- **Odin** (Windows) is the standard tool; **Heimdall** is the open-source reverse-engineered equivalent for Linux/macOS, flashing by partition name against the device PIT [28][30]. For this desk's Linux seat, Heimdall (maintained fork) is the road; verify PIT/partition names from the actual unit before writing anything. [DERIVED]
- Images travel as `.tar` (often `.tar.md5`) in Odin slots (AP/BL/CP/CSC/USERDATA); TWRP guides for a16x put TWRP in AP and `vbmeta_disabled.tar` in USERDATA, Auto Reboot **off**, then boot straight to recovery before stock recovery restores itself [5].
- `fastbootd` (userspace fastboot in recovery, for dynamic partitions) exists on some newer Samsung/custom-recovery setups, but no A16-specific fastbootd attestation was found in this pass — NOT-SEATED; plan GSI/super work through TWRP/Odin, not fastbootd. [DERIVED]

## V. Custom recovery and GSI status
- **TWRP: official listing exists** — TeamWin's Samsung index lists "Samsung Galaxy A16 5G (Exynos) (a16x)" [31]. That is the Exynos seat only; no Dimensity A16 TWRP listing was seen. A community guide (Sep 2026) walks TWRP + disabled vbmeta + multidisabler/Magisk on SM-A166B/E/P Exynos, Android 14/15, "tested & working on bootloader-unlocked units" [5] — note its P inclusion conflicts with §I (P is Dimensity); treat that guide's model list as sloppy at the P coordinate, sound at B/E. Dynamic partitions on a16x are flagged: old partition-name assumptions do not carry [32].
- **Magisk root:** attested guides for B (unlock) and P/DS (Magisk-patched AP) [4][11]; international variants described as having a "flexible bootloader" vs locked US carrier variants [11].
- **GSI:** Google requires a bootloader-unlocked, Treble-compliant device launched with Android 9+ [33]. No A16 **5G** (a16x) GSI install report was found in this pass [NOT-SEATED — lift: a TrebleDroid/phh report naming a16x]. The one Samsung A16 GSI report found is the **A16 4G (SM-A165F, Helio G99)** — different SoC, and it reports severe post-unlock telephony breakage [34]; it does not transfer to a16x and must not be cited as if it does. Samsung GSI generally requires the TWRP/Odin road (repack `super.img` or flash via recovery), not fastboot [34][35]. DERIVED: GSI on unlocked a16x is plausible (Treble + TWRP + disabled vbmeta) but unproven; it is a test to run on the shim unit, not a premise to build on.

## VI. UEFI / EDK2 feasibility on Exynos 1330
- **What BOOTAA64.EFI needs:** a UEFI firmware host (Boot Services, GOP/simple framebuffer, block I/O) — or a chainloader that provides them. Stock S-Boot is not a UEFI host for arbitrary `.EFI` payloads; no attestation otherwise was found. [DERIVED from the boot-chain sources below]
- **The proven Exynos road:** EDK2 packaged as an Android `boot.img` (kernel slot), loaded by S-Boot on an unlocked bootloader:
  - Exynos 9810 (Galaxy S9+, SM-G965F): EDK2-based UEFI (Platform + Silicon packages, boot shim, lineage from Mu-Silicium / edk2-msm / edk2-exynos), UEFI image flashed to BOOT, validated on that one device [36].
  - Exynos 5420 (Galaxy Tab S 10.5 LTE, SM-T805Y): standalone ARM32 EDK2, verified on real silicon, boots from S-Boot via a boot shim, UEFI Shell + ACPI/SMBIOS [37].
  - Exynos 7885: an EDK2 port exists in the edk2-exynos lineage [38].
- **For Exynos 1330 / s5e8535 / a16x specifically:** no EDK2 port found [NOT-SEATED — lift: a repo/release naming s5e8535 or a16x]. The port work that follows from precedent [DERIVED]: memory map + MMU, GIC/timer, simple-framebuffer from S-Boot's display handoff, UFS (dw-mmc/UFS host) block driver, DWC3 USB, PMIC/watchdog/reset, keypad/touch input, ACPI or DT story for the payload OS. That is a firmware project measured in weeks-to-months of bring-up on real hardware, with hard-brick risk managed by keeping Download mode + stock firmware as the recovery floor (S-Boot itself is never overwritten — the EDK2 lives in BOOT, exactly as the 9810/5420 precedents do [36][37]).
- **Staging that respects the evidence [DERIVED]:**
  1. Stage 0 (done): freestanding BOOTAA64.EFI + shim core, host-tested.
  2. Stage 1: acquire B/E Exynos unit on One UI ≤ 7, verify toggle, unlock, TWRP, disabled vbmeta; prove custom `boot.img` chainload with a trivial payload (framebuffer text) — this spends that unit's Knox fuse, by design, and only that unit's.
  3. Stage 2: minimal EDK2 platform package for s5e8535 (shell + GOP + block I/O on microSD/UFS) sufficient to launch BOOTAA64.EFI from an ESP.
  4. Stage 3: drivers as needed (USB, touch, ACPI). Each stage gated on the previous one's proof on silicon.
- **Mouth/Vault policy carries over unchanged:** the shim unit is a mouth-side test bench; the founder's SM-S166V Vault unit is never unlocked, never flashed, fuse unspent.

## VII. Honest seats — summary

**ATTESTED**
- Variant family + two-SoC split (Exynos 1330 / Dimensity 6300) [1]; US Exynos [2]; P = Dimensity, India/SE-Asia [8][9][10]; B unlockable pre-One UI 8 [4]; U/U1/W not unlockable [13][14]; One UI 8 removes/hides unlock globally, July 2025 [18][19][20], incl. A16 B/DS witness [6]; Knox fuse one-time/irreversible, kills Secure Folder/Pay/Workspace [22][23][24]; disabled-vbmeta requirement for custom binaries [5][26]; no fastboot, Download/Odin/Heimdall [28][29][30]; official TWRP listing for a16x Exynos [31]; EDK2-on-Exynos precedent via boot.img chainload [36][37].

**DERIVED (reasoning shown in-line)**
- B first / E second as shim target; procurement law (suffix + One UI ≤ 7 + toggle visible; refuse One UI 8 OTA); E = Exynos MEA seat; fuse treated as spent at first custom boot; no relock-to-house-key configuration; Heimdall as desk road; GSI plausible-but-unproven on a16x; EDK2 staging plan.

**NOT-SEATED (lift named)**
- SM-A1660/A166L/A166M seats (lift: per-suffix firmware/CSC listing).
- Samsung's motive for One UI 8 unlock removal; EU-directive link (lift: Samsung statement).
- Mechanism parting: unlock code stripped vs present-but-gated on A16 (lift: A16 bootloader binary analysis).
- Paid-service unlock for North-American A16 (lift: A16-specific verified report) — not recommended regardless.
- Samsung custom AVB key enrollment / relock with house key (lift: documented procedure).
- A16 5G GSI install report; a16x fastbootd (lift: named-device report).
- EDK2 port for Exynos 1330/s5e8535/a16x (lift: repo/release naming the silicon).
- Dimensity 5G-loss claim independently confirmed (currently single ledger source [12]).

## VIII. Sources

[1] GSMArena, Galaxy A16 5G specs — https://www.gsmarena.com/samsung_galaxy_a16_5g-13346.php
[2] Samsung Newsroom US, A16 5G availability (Exynos 1330) — https://news.samsung.com/us/samsung-galaxy-a16-5g-galaxy-fit3-now-available-in-us/
[3] TechTested device listing (extra suffixes) — https://www.techtested.net/devices/samsung-galaxy-a16-5g
[4] AndroidBiits, unlock bootloader SM-A166B — https://androidbiits.com/unlock-bootloader-samsung-galaxy-a16-sm-a166b/
[5] MpyUnlock forum, TWRP on A16 5G Exynos B/E/P — https://mpyunlock.com/resources/how-to-install-twrp-recovery-on-samsung-galaxy-a16-5g-exynos-sm-a166b-sm-a166e-sm-a166p.616/
[6] Samsung Community, SM-A166B/DS One UI 8.5 OEM-unlocking witness — https://community.samsung.com/uk/conversations/other-galaxy-s-series/why-is-samsung-blocking-oem-unlocking-despite-the-feature-still/eu_15296527
[7] SFirmware, SM-A166E (Exynos 1330; CSCs KSA/MID/TUN/XSG) — https://sfirmware.com/samsung-sm-a166e/
[8] Droid-Developers, SM-A166P firmware (Dimensity 6300; BKD/INS/XID/XXV/THL) — https://droid-developers.com/firmware/samsung/galaxy-a16-5g-sm-a166p/
[9] SamMobile, A16 5G MediaTek chip in India (SM-A166P/DS) — https://www.sammobile.com/news/galaxy-a16-5g-mediatek-chip-india/
[10] Notebookcheck, A16 5G Dimensity 6300 India vs Exynos Europe — https://www.notebookcheck.net/Samsung-unveils-Galaxy-A16-5G-smartphone-with-Dimensity-6300-processor-in-India.903372.0.html
[11] AndroidInfotech, root A16 5G SM-A166P/DS Magisk — https://www.androidinfotech.com/root-samsung-galaxy-a16-5g-android-14/
[12] Fortress64, bootloader-unlock restrictions ledger (One UI 8, Dimensity 5G loss, MTK brick) — http://fortress64.github.io/research/vendor-restrictions/
[13] FirmwareIndex, Samsung bootloader unlock guide (U/U1/W no; One UI 8 note; KG prenormal) — https://firmwareindex.com/guides/samsung-bootloader-unlock/
[14] TheCustomROM, de-Google Samsung 2026 (US/Canada locked; One UI 8; Download mode) — https://thecustomrom.com/guides/de-google-samsung-2026
[15] PhoneDB, SM-A166W (Canada, Exynos 1330 s5e8535) — https://phonedb.net/index.php?m=device&id=24688&c=samsung_sm-a166w_galaxy_a16_5g_2024_standard_edition_td-lte_ca_128gb__samsung_a166
[16] SamFrew, SM-S166V firmware (Exynos 1330, a16x, bootloader revisions) — https://samfrew.com/download/Galaxy__A16__5G__/kc9r/TFN/S166VUDS4CYL1/S166VTFN4CYL1
[17] ComInsurer, OEM unlock missing (US carrier models) — https://cominsurer.com/why-is-the-oem-unlock-option-not-showing-on-samsung/
[18] Droid-Developers, OEM unlocking missing / One UI 8–9 explained — https://droid-developers.com/samsung-oem-unlocking-missing/
[19] Gadgets360, One UI 8 removes OEM unlocking (2025-07-28) — https://www.gadgets360.com/mobiles/news/one-ui-8-bootloader-oem-unlocking-disabled-galaxy-z-flip-samsung-report-8963760/amp
[20] Android Central, One UI 8 bootloader unlock (`androidboot.other.locked=1`) — https://www.androidcentral.com/apps-software/samsungs-one-ui-8-update-is-about-to-tick-off-the-custom-rom-crowd
[21] FlashouseLab, OEM unlocking removed from firmware — https://flashouselab.net/en/2026/11/samsung-oem-unlocking-gone-android-16
[22] Samsung Business, Knox security / warranty fuse — https://www.samsung.com/us/business/solutions/samsung-knox/?cid=com-btb-sky-dis-us-blg-na-1023-200-na-na-na&attributioncampaignid=701Hp000000nysKIAQ
[23] Samsung Community, answering questions about Knox — https://community.samsung.com/in/conversations/galaxy-m/Answering-your-questions-about-Knox/r2_5180236?commentId=r2_5181049
[24] SamUpdater, Knox warranty bit explained — https://samupdater.com/samsung-knox-explained/
[25] CPU Academy, Knox 0x1 before you flash — https://cpu.academy/samsung-knox-warranty-bit-0x1-what-it-means-before-you-flash/
[26] TheDroidWin, blank vbmeta for Samsung — https://thedroidwin.com/how-to-download-and-flash-blank-vbmeta-samsung/
[27] XDA, avbroot custom AVB keys relock (Pixel 8 Pro — contrast seat) — https://xdaforums.com/t/lock-bootloader-on-custom-roms-with-your-own-avb-keys-avbroot-pixel-8-pro.4812136/#post-90852803
[28] TheCustomDroid, Samsung Download (Odin) mode; no fastboot; Heimdall — https://www.thecustomdroid.com/samsung-galaxy-download-odin-mode-guide/
[29] ADBKit, Samsung Download mode — https://adbkit.com/blog/samsung-download-mode
[30] Heimdall documentation mirror — https://moritz.ddns.berlin/kiwix/content/wiki.nura.eco_en_all_maxi_2026-10/Heimdall
[31] TeamWin, Samsung device index (Galaxy A16 5G Exynos a16x) — https://twrp.me/Devices/Samsung/
[32] EZToolset, TWRP via Odin supported models (a16x dynamic partitions) — https://eztoolset.com/download-and-install-twrp-on-any-samsung-device-via-odin-check-support-first/
[33] Android Developers, Android 16 GSI release notes (unlocked + Treble requirement) — https://developer.android.com/about/versions/16/gsi-release-notes
[34] TrebleDroid wiki, Galaxy A16 **4G** SM-A165F Helio G99 GSI report (non-transferable seat) — https://github-wiki-see.page/m/TrebleDroid/treble_experimentations/wiki/Samsung-Galaxy-A16-4G-(MediaTek-Helio-G99)
[35] DroidWin, install GSI with/without TWRP (Samsung road differs) — https://droidwin.com/how-to-download-install-android-16-gsi-with-without-twrp/
[36] ntdevlabs/exynos9810-woa, EDK2 UEFI Galaxy S9+ Exynos 9810 — http://github.com:443/ntdevlabs/exynos9810-woa
[37] XDA, edk2-chagalllte Exynos 5420 standalone EDK2 — https://xdaforums.com/t/uefi-edk2-chagalllte-standalone-arm32-edk2-for-samsung-galaxy-tab-s-10-5-lte-sm-t805y.4811677/#post-90850759
[38] sonic011gamer/edk2-exynos lineage (incl. Exynos 7885 port) — https://relatedrepos.com/gh/sonic011gamer/edk2-exynos

---

*Slice A only: variants and gates. No build, flash, push, or announcement performed. Founder's SM-S166V untouched; Knox fuse unspent.*
