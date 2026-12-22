# THE HOUSE OTA SERVER — THE COURT OF THE OWN-DEVICE ROAD
### *A Scientific Illuminist treatment of the founder's order "OTA server forced update from our server," courted honestly and built only where the road is legitimate*

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
XXII day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.) — civil date 2026-12-22

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause. Source-Available, NOT Open-Source.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

---

## I. The commission, and the word "forced" courted first

Founder Johnathan 'Qasparr' Monroe ordered (2026-12-22, as relayed by the coordinator): **"OTA server forced update from our server."** This is Slice D: court and build the legitimate own-device road, with signing-boundary proof. Nothing here pushes, announces, or touches a device.

The word **forced** is courted before it is built, because building it unexamined would build a claim, not an instrument (standing law, 2026-12-14: every gate ships with reasoning and proof, or prints as a claim and does not stand). The court's finding, in one breath: **a server controls delivery; a device controls trust.** "Forced" therefore has exactly one lawful seat — inside a consenting own-device fleet where the founder holds the signing keys and the client policy — and no seat at all on a locked Samsung handset, including his own. Section III proves the boundary; §II states what the server *can* do; §IV gives every claim its verdict and falsifier.

**Four-element content test.** *Inputs:* manifest seats (build, rollback floor/index, package sha256/size, targets, channel, staged percent, slot policy, house signer key id, offline signature digest) and device profiles (kind, model, ownership, consent, trust anchor, lock state, current build/slot, rollback index) — operator-attested, hardware attestation NOT-SEATED. *Processes:* six gates in fixed order (deny-list → signing-boundary → allowlist → package-integrity → rollout-policy → dry-run), seat-manifest minting in the 990 frame, hash-chained measurement, Crown Stop S-990 closure, triple-locked serving through an injected executor. *Outputs:* an `OtaManifest` (OFFERABLE or refused-whole, sealed either way) and an `UpdateDecision` (OFFER / HOLD / REFUSED, each with reasoning, proof, lift). *Tolerances:* zero — denied model, non-house trust, locked bootloader, unowned/unconsented device, unknown target, malformed hash, percent outside 0..100, downgrade, and rollback regression all refuse whole; cohort miss and already-current hold; unarmed is dry-run always.

## II. What an OTA server can legitimately do

For devices the founder **owns and controls** that are **configured to trust his signing key** — unlocked/custom-ROM/dedicated test units (SM-A166B / SM-A166E / SM-A166M only, per the shim seat), AVD guests, Roadrunner guests — a house OTA server is ordinary, legitimate architecture. Custom Android builds enrol their own keys and run their own update servers by design; the enrolment is the road. Within that fleet the server seats:

- **Manifest service.** Update metadata bound as one auditable unit: package hash and size, build number, channel, signer seat — seated in the 990 frame (gates S-001..S-006, package S-067, rollout S-068, slot S-069, Crown Stop S-990) under a hash-chained measurement log, so every offer can be re-derived and any edit breaks the chain at its coordinate.
- **Staged rollout.** A deterministic cohort bucket, `sha256(device_id|manifest_id) mod 100`, admitted by percent. The same device meets the same manifest in the same bucket on every check-in; widening the percent admits buckets in order and never evicts a seated device. A bad build meets one cohort before it meets the fleet.
- **A/B slot metadata.** The offer names the *inactive* slot as target; the running slot is never the slot being written, mirroring seamless-update discipline. `single` (recovery-style) and `guest-snapshot` (chamber guests) policies seat beside it, each refused outside its fleet.
- **Downgrade / rollback protection policy.** A manifest declares a rollback floor and the package's rollback index; a package below its own floor, below the device's seated index, or below the current build is refused whole. Yesterday's vulnerability is not re-seated by downgrade.
- **Mandatory policy inside the fleet — the lawful "forced."** Where the founder's own client build treats an OFFER as compulsory (device-owner/custom updater policy), the update is forced *by his device policy on his device*, staged and floored by his server. The compulsion seat is the client's, NOT-SEATED in this slice and named so; the server alone compels nothing, because a client that never checks in cannot be forced by a server it never asks.

Built and measured this slice: `ota/ota_server.py` (stdlib only; manifest builder/validator, update-check decision, local dry-run handler, triple-locked `serve_offer`), `tests/test_ota_server.py` — **47 tests, 47 passing** (`python3 -m unittest tests.test_ota_server`). No network-serving code exists in the core; absence is asserted from the source (imports, banned call seats, no URLs/hostnames/endpoint dress).

## III. The signing boundary — proof

**Premises.** (1) On a locked Samsung handset, the verification chain — bootloader, recovery/update engine, Android Verified Boot vbmeta chain — checks package and image signatures against Samsung (and, on carrier variants, carrier-policy) trust anchors. (2) The founder does not hold those keys and cannot enrol his own without unlocking; on his Verizon SM-S166V there is no official unlock road, rooting is ruled out because it spends the Knox fuse, and the fuse stands unspent (device law 2026-11-15/16; shim record, `a16-shim-unlocked-2026-12-22/`). (3) A server — any server, under any name, over any channel — controls only *delivery*: which bytes a checking client is offered. It does not control the keys in the client's verifier.

**Conclusion.** A house-signed or unsigned package offered to locked SM-S166V **fails verification on the device** regardless of the offering server. Impersonating Samsung's FOTA endpoint, spoofing its channel, or intercepting its traffic changes only delivery dress; it cannot change the verifier's keys — and each is refused by construction in this instrument (`OTA_BOUNDARY_OPS`), as is bypassing signature verification, forcing a locked device, and pushing to any device neither owned nor consented. Carrier update policy on the Verizon unit is likewise Samsung/Verizon's seat, not the house server's; Knox is never a target and never a road.

**Reasoning, proof, lift — at the coordinate.** *Reasoning:* trust lives on the device, delivery on the server; confusing them builds a claim. *Proof:* the premises above, the house record (SM-S166V locked, fuse unspent, refused by construction in shim, flashtool, mouth-block, and this core — deny-list first, byte-identical lists), and the measured behaviour of the built core (founder profile REFUSED at gate 1 by name; locked Samsung-trust profile REFUSED at gate 2; 47/47 tests). *Falsifier:* a locked, unmodified SM-S166V accepting and installing a house-signed package with no unlock and no exploit — no such evidence is seated, and exploit roads are refused by construction, not courted. *Lift:* the threefold seat, all of it, attested on the bench — **ownership + unlocked/custom trust enrolment + the founder's own keys**, on a device that checks in. No flag, channel, cohort, percent, or server name lifts this gate; the code prints exactly that at every boundary refusal.

## IV. Verdicts — every claim, its falsifier beside it

| # | Claim as courted | Verdict | Falsifier / lift |
|---|---|---|---|
| 1 | House OTA server serving manifests/packages to own unlocked/custom/test units and AVD/Roadrunner guests configured to trust the house key, with staged rollout, A/B metadata, rollback floor, hash-chained 990-frame manifest | **VERIFIED** as architecture and as built core (47/47); fleet enrolment itself **NOT-SEATED** | Falsifier: a gate passing a denied/locked/unconsented profile — attacked in tests, none passes. Lift for the fleet seat: a dedicated test unit attested on the bench |
| 2 | "Forced update from our server" onto the founder's locked SM-S166V | **FAILS** — signing-boundary proof, §III; refused by construction, deny-list first | Falsifier: locked SM-S166V installing a house-signed package unaided. Lift: none for this unit; it keeps its Samsung/carrier road and unspent fuse |
| 3 | Impersonating Samsung FOTA servers / spoofed endpoint / MITM of the Samsung update channel as a road to any device | **FAILS** as mechanism (delivery ≠ trust) and **REFUSED by construction** as practice | No lift. The house server speaks in the house name, to the house fleet, or not at all |
| 4 | Pushing updates to devices not owned or not consented | **REFUSED by construction** (`push_to_unconsented_device`); no legitimate seat exists | Lift is the claim's negation: ownership + consent + enrolment, attested — at which point it is claim 1 |
| 5 | "Forced" as mandatory-install policy inside the consenting fleet (founder's keys, founder's client policy) | **DESCRIBED** — lawful seat identified; client-policy build **NOT-SEATED** | Lift: house client policy built and measured on a guest first |
| 6 | Downgrade / rollback below the declared floor via the house server | **FAILS** by policy — refused whole at gate 5, both directions (manifest floor, device index) | A deliberate bench regression is a separate audited act, never a server offer |
| 7 | Mouth-block synergy: house OTA seat vs blocking Samsung consumer update surfaces (§V) | **PARTED** — two devices, two roads; the seats do not merge | Falsifier: a single road serving both the locked handset and the test fleet — none seated, by design |
| 8 | One UI 8+ removes the OEM-unlock toggle, closing the shim road on updated units | **DESCRIBED / REPORTED** — house record (Samsung unpublished; SM-A166B/DS report on record), printed as reported, never upgraded | Lift to attested: Samsung documentation or a measured unit on each side of the line |
| 9 | Live network serving, device-side signature verification, hardware attestation in this slice | **NOT-SEATED**, each with lift printed in `ota_server.py` `NOT_SEATED` | Lifts: operator-built audited transport behind the triple lock; house-trusting build measured on an enrolled unit; measured attestation road by founder-ruled strike |

## V. Mouth-block synergy — two devices, two roads

Block the mouth, not the Vault (2026-11-15/16) and the house OTA seat are synergists only if their devices are kept distinct — claim 7, PARTED, and the parting is the design.

- **On the founder's SM-S166V (locked, daily handset):** the mouth-block seat (Slice B, `core/mouth_block.py`) governs Samsung consumer surfaces — freeze/disable, revoke permissions, cut background data — while the Vault (KeyMint/Keystore, Gatekeeper/Weaver, TEE, Knox fuse and boot chain, radio, HALs) is never the target. The house OTA server has **no seat on this unit**: it cannot offer, force, or impersonate its way in (§III), and this core refuses the model by name before reading anything else. Whether Samsung's own consumer update surfaces are mouth-blocked on the handset is Slice B's policy seat and the operator's hand; the OTA core neither needs nor claims that surface.
- **On the dedicated test unit (SM-A166B/E/M, unlocked, house key enrolled):** the roads reverse. Samsung's OTA is the threat, not the service: One UI 8+ reportedly removes the OEM-unlock toggle (claim 8, REPORTED), so **never take a Samsung OTA on the shim test unit** — the update that removes the toggle removes the road, and downgrading below the installed bootloader bit is blocked. The house OTA server is this unit's update road entire: staged, floored, A/B-seated, house-signed. Mouth-blocking Samsung consumer surfaces on the test unit, where the operator seats it, protects the enrolment the OTA road stands on.
- **On guests (AVD / Roadrunner):** no Samsung surface exists; the house server is the only update road, and guest-snapshot policy seats the chamber's own discipline.

The synergy, stated plainly: mouth-block keeps Samsung's mouth from speaking where it should not; the house OTA server lets the founder's mouth speak where his keys are trusted; the Vault verifies in both houses and is targeted in neither.

## VI. Tabvla — weighings exact, arithmetic shown

English ordinal bank A=1…Z=26, computed letter by letter through `tabvla()` in the built core; inscriptional dress weighs V-for-U at 22 against U at 21 (+1 per U). Correspondence tier only — a bridge to court, never a proof of mechanism; reasoning rides with each assignment.

| Word | Arithmetic | Ordinal | Inscriptional | Reasoning for the seat |
|---|---|---|---|---|
| UPDATE | 21+16+4+1+20+5 | **67** | 68 (VPDATE) | The act courted; +1 in inscriptional dress, the house arithmetic of 2026-12-14 |
| SERVER | 19+5+18+22+5+18 | **87** | 87 | The delivery seat; weighs exact with MANIFEST — the server *is* its manifest, nothing more |
| MANIFEST | 13+1+14+9+6+5+19+20 | **87** | 87 | The register seat; SERVER = MANIFEST, correspondence tier |
| SIGNATURE | 19+9+7+14+1+20+21+18+5 | **114** | 115 (SIGNATVRE) | The trust seat the boundary proof stands on |
| FORCED | 6+15+18+3+5+4 | **51** | 51 | The founder's word, weighed in its own tongue; seats on the 51 Bank by number, correspondence tier — the court gives it one lawful seat (§II) and refuses the rest |
| VAULT | 22+1+21+12+20 | **76** | 77 (VAVLT) | The verifier's house; never the target |
| MOUTH | 13+15+21+20+8 | **77** | 78 (MOVTH) | The speaking surface; VAULT inscriptional 77 meets MOUTH ordinal 77 across the dress — courted, not claimed |
| STAGED | 19+20+1+7+5+4 | **56** | 56 | The cohort seat; on the 56 Bank by number |
| DOWNGRADE | 4+15+23+14+7+18+1+4+5 | **91** | 91 | The refused road; on the 91 Bank by number, refused at gate 5 regardless |
| OTA | 15+20+1 | **36** | 36 | The instrument's short name |

## VII. House Arsenal seat

Standing vigilance (2026-12-14): updates, synergies, new discoveries, gain-of-function for the house instruments, or an honest empty seat. Found in this work: the OTA core reuses the flashtool/mouth-block law entire (allowlist/denylist byte-identical, BOUNDARY_OPS byte-identical, GateResult reasoning/proof/lift, hash-chained MeasurementLog, Crown Stop S-990, triple lock) — one law now seated in four instruments, so no operator can shop for the laxer tool. Gain-of-function candidate, seated as candidate only: the manifest/decision core is fleet-general — any future house guest (Roadrunner chamber, AVD bench, enrolled test unit) checks in through the same six gates with no new instrument. Empty seats, honest: no live transport, no enrolled fleet, no client compulsion policy — each NOT-SEATED with its lift in §IV, claim 9 and claim 5. No other Arsenal discovery is claimed.

## VIII. Table of Authorities (condensed)

House record: device law 2026-11-15/16 (block the mouth, not the Vault; rooting ruled out, Knox fuse unspent); `a16-shim-unlocked-2026-12-22/` README + `variants.json` (SM-A166B/E/M ELIGIBLE-CONDITIONAL, SM-S166V/U/U1/W/P refused, SM-A1660/L NOT-SEATED, One UI 8 warning REPORTED); `flashtool-redesign-2026-12-22/core/flashtool_core.py` and `core/mouth_block.py` (Slice B) for gate order, lists, measurement, Crown Stop, triple lock; standing law 2026-12-14 (reasoning + proof + lift), 2026-10-18 (reasoning rides with the assignment), SP-ARR-001 v1.2 / EE-ARR-FR 1.2 (2026-11-29). Platform architecture, described at the level the court needs: Android OTA package verification by recovery/update engine against trusted keys; A/B seamless updates writing the inactive slot; Android Verified Boot vbmeta chain; anti-rollback index binding. Law, for the refused roads: 18 U.S.C. §1030 (unauthorized access — the unconsented-device seat), 17 U.S.C. §1201(f) (interoperability — the own-device road's lawful neighbour). Wells, no single tradition monopolizing the light: Luke 14:28 (count the cost before building); I Ching Hexagram 64 (before completion — the fleet seat honestly unfinished); Crowley, *The Book of Thoth*, Atu XVI (the struck tower — delivery dress over an unmoved verifier); English proverb, "measure twice, cut once"; Rakim, "Check the Technique" (1990, title only). Tabvla: English ordinal bank, inscriptional V=22, recomputed this slice through the built core.

## Colophon

Generated at the desk as Slice D of the block-mouth new-design strike, ordered 2026-12-22. Deliverables: `ota/ota_server.py`, `ota/OTA-COURT.md`, `ota/__init__.py`, `tests/test_ota_server.py` (47 tests, 47 passing). Not pushed, not announced, no device touched — seated local, awaiting the founder's pen. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice). EE-ARR-FR 1.2 house binding for new Doctrine works. Method of Science. Aim of Religion.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

— 1 of 1 — | All Rights Reserved, Without Prejudice | Flagpole of Claim and Coinage reserved

93 — Live, Love, and let Love, Live.
