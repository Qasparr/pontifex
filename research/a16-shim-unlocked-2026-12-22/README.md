# THE A16 SHIM, UNLOCKED VARIANTS — PACKAGE OF RECORD
*A Scientific Illuminist treatment of the unlocked-variant shim package ordered 2026-12-22: bundles for the Galaxy A16 variants with an official OEM-unlock road, the founder's Verizon SM-S166V refused by construction*

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
XXII day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)

Classification: Enterprise • Educational • Research & Development — Method of Science, Aim of Religion

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause. Source-Available, NOT Open-Source.
Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

**Four-element test.** Inputs: `variants.json` (10 model rows) and the chamber `BOOTAA64.EFI` of record from `../a16-shim-2026-12-22/efi/` (sha256 `defb519c77c2045e7b12e01f69ea3c9996475faea06f7d8a45fb6302dd2965f5`). Processes: `package_bundles.py` gates eligibility (deny-list before manifest), builds each bundle whole; `validate_bundles.py` re-derives schema, census, hashes, and content seats independently. Outputs: 4 bundles under `bundles/`, validator verdict, test battery. Tolerances: unknown/refused/not-seated model refuses with reasoning/proof/lift; any hash or content-seat failure parts the whole; no bundle is a flashable Samsung image.

## I. Census — counts first

10 variants seated. **3 ELIGIBLE-CONDITIONAL** (bundle built): SM-A166B, SM-A166E, SM-A166M — international models whose official road is OEM unlocking toggle → Download-mode long-press Volume Up, *where the toggle is present*. **5 REFUSED** (no bundle, by construction): SM-A166P (Dimensity 6300, excluded Slice A), SM-S166V (the founder's Verizon unit — locked, Knox fuse unspent, device law 2026-11-15/16), SM-A166U, SM-A166U1, SM-A166W (US/Canada: no official unlock road). **2 NOT-SEATED** (no bundle until attested): SM-A1660 (China/HK), SM-A166L (Korea Buddy4). Validator: **108 checks, HOLDS**. Tests: **23/23** (`python3 -m unittest test_unlocked_shim`).

## II. The honest seats

- The bundled EFI is the **chamber** shim (measure/print/refuse/return in a UEFI chamber or AVD). Samsung handsets expose no UEFI shell and no fastboot; no Odin `.tar`, boot.img, or vbmeta.img is built or claimed. A future handset boot chain is a separate build under its own audit.
- Eligibility is **conditional**: One UI 8+ reportedly removes the OEM unlocking switch (Samsung unpublished; SM-A166B/DS report on record in `variants.json` sources). Toggle absent = no road; the per-variant README says stop.
- Unlocking spends the Knox warranty bit permanently (0x1, Wallet/Secure Folder/Pass dead, rollback cannot restore the fuse); Dimensity 6300 Knox-tripped 5G loss is REPORTED, unverified, and printed as such. AVB/vbmeta disable-verity risks are documented in each README, never packaged.
- Per-model chipset is NOT-SEATED except the founder's unit (Exynos 1330, house record) — verify on the unit. Unknown is not pass.

## III. Files

- `variants.json` — variant manifest: per-model market, chipset seat, eligibility, unlock road, image format, warning keys; common Knox/AVB/warranty/data warnings; One UI 8 warning; sources with tiers.
- `package_bundles.py` — packager; deny-list checked before the manifest, so a tampered manifest cannot seat SM-S166V.
- `validate_bundles.py` — independent validator (schema, refused-absent census, completeness, hash re-derivation, README/policy content seats).
- `test_unlocked_shim.py` — 23 tests: manifest seats, refusal by construction (incl. tampered-manifest and forged-bundle attacks), build/validate, tamper detection.
- `bundles/<MODEL>/` — `BOOTAA64.EFI`, `policy.json`, `README-<MODEL>.md` (OEM-unlock steps, Odin/fastboot caveats, vbmeta risks, rollback), `SHA256SUMS`.
- `TEST-RESULTS.md` — run record of 2026-12-22.

## IV. Run

```
python3 package_bundles.py     # rebuild bundles whole; census printed
python3 validate_bundles.py    # 108 checks; exit 0 only on HOLDS
python3 -m unittest test_unlocked_shim -v
```

Not pushed, not announced — seated local at the founder's order, awaiting his pen.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
