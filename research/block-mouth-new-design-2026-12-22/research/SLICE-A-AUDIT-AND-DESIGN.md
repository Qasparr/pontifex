# BLOCK THE MOUTH, NOT THE VAULT — UPDATED TO THE NEW DESIGN
## Slice A: Audit + Design Spec (audit and design only; no device act)

A Scientific Illuminist treatment of the mouth-block method re-seated in the
963-codons × 990-seats frame, firmware-fashion, for the Galaxy A16 5G.

**Enterprise • Educational • Research & Development**
**Method of Science, Aim of Religion**

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)

XXII day of December, Dies Martis, Sol in Capricorno, Anno V:xii e.n. (2026 e.v.)

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

**Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved and
coined under the authority of the Living Man.**

---

## 0. What this slice is, and what it is not

**Inputs.** (1) Standing device doctrine of 2026-11-15/16: on the founder's
Galaxy A16 5G, **SM-S166V (Verizon), Exynos 1330 (s5e8535 / a16x)**, consumer
Samsung surfaces are frozen/disabled, permissions revoked, background data
cut; KeyMint/Keystore, Gatekeeper/Weaver, TEE, radio, and storage/display
HALs are untouched; rooting the founder unit is ruled out; the Knox fuse
stays unspent. (2) The new design of 2026-12-22: 963 codons × 990 seats
(66 branches × 15 registers, 27 gates, Crown Stops, stations 311 SAY /
611 SEE / 911 FEEL); firmware-fashion drivers (allowlist policy, seated
register file, hash-chained measurement log, boundary refusals by
construction); the redesigned Flashtool (seat-manifest in the 990 frame,
gate order deny-list first, SM-S166V refused, dry-run triple lock, 86/86);
A16 shim bundles only for SM-A166B/E/M; Roadrunner VPN/sandbox/VoIP
(WireGuard 10.93.0.0/24). (3) The prior work directories named in §I,
read before writing.

**Processes.** Audit every prior mouth-block seat actually found on disk
(no invented seats; a seat with no path is a CLAIM, not a finding); then
specify the updated method as a seat-manifest design in the 990 frame;
state the gate-order law for applying a mouth-block plan; attach
reasoning + proof + lift to every gate (founder law, 2026-12-14); print
the NOT-SEATED seats honestly.

**Outputs.** This one file. No code in this slice, no push, no
announcement, no edit to any other slice's files, no device act of any
kind.

**Tolerances.** Exact where arithmetic is claimed (990 = 66 × 15;
963 + 27 = 990; seat mod 3 = station). Fail-closed where identity or
tier is claimed (unknown ≠ pass; unknown package ≠ mouth; unknown op ≠
permitted). Design-tier mappings are labelled constructed/design and
carry their reasoning inline; they are never printed as attested fact
about the phone. Presence of any package on the founder's unit is
UNPROVEN until a founder-run audit proves it — this spec inherits that
law entire from `mouth_plan.py`.

**The one-sentence design.** The mouth-block stops being a shell script
with a manifest beside it and becomes a *seated register file with an
allowlist policy*: every mouth surface occupies a numbered seat in the
990 frame with a tier, a station, a BLOCK/UNDO pair minted together, and
a hash-chained measurement entry; every Vault surface occupies no action
seat at all and is refused by construction before any manifest is read;
the plan terminates at Crown Stop S-990 whether it arms or refuses; and
execution, if it ever happens, is the founder's hand through a transport
he supplies — the desk designs, measures, and refuses, and never flips a
setting on his phone.

---

## I. Audit of every prior mouth-block seat found

Method: the five commissioned directories were listed and read
(`flashtool-redesign-2026-12-22/`, `codons963-seats990-2026-12-22/`,
`a16-shim-2026-12-22/`, `a16-unbuilt-2026-12-21/`,
`roadrunner-vpn-sandbox-voip-2026-12-22/`), and `~/workspace/pontifex`
was grepped for `mouth[_ -]?(block|plan)` / `block the mouth`
(excluding `.venv` and `__pycache__`). Corpus hits (Crowley texts, 777
logs, scripture corpora, etc.) where "mouth" is ordinary English are
not mouth-block seats and are excluded by that reasoning, printed here
so the exclusion is auditable. **16 seats inventoried: 9 core
mouth-block seats (§I.1–I.9) and 7 adjacent new-design seats the update
must compose with (§I.10–I.16).** Status vocabulary: BUILT (exists and
was verified in its own strike), SPEC (design/spec instrument, not a
device capability), UNBUILT (named, not built), NOT-SEATED (no evidence
seats it; lift printed).

### I.1 The mouth-block manifest — BUILT
`~/workspace/samsungknoxxxedtf-out/toolbox/mouth-block/packages.tsv`
(60 lines; audited 2026-12-21 at sha256 `a8243adc…`, 4,591 bytes).
25 rows: **default 9 / review 6 / never 10**. Columns
`package | tier | action | note`; tiers default/review/never; actions
disable-user/audit-only/never. This is the single source of truth every
later seat reads rather than copies — `mouth_plan.py` loads it by path,
the arsenal validator ran against the real file (25/25, never-violations
0, HOLDS). Reasoning it survives into the new design unchanged as data:
the manifest is Samsung's published package identities for the surfaces,
amended from audit evidence, never from habit; presence on a unit is
proven by inventory, not by this file.

### I.2 The mouth-block script — BUILT (dry-run default; apply founder-hand)
`~/workspace/samsungknoxxxedtf-out/toolbox/mouth-block/mouth-block.sh`
(175 lines). Emits BLOCK (`pm disable-user --user 0 <pkg>`) / UNDO
(`pm enable <pkg>`) pairs; `--dry-run` is the default and only prints;
`--apply` disables packages actually present and writes a dated state
log; `--undo` enables exactly what the log records. Self-guard: a
never-tier package in a disable row aborts before touching adb.
Doctrine printed in its header: "THE DESK NEVER RUNS THIS." Status
BUILT as a kit; its *application on the unit* is DEVICE-GATED /
NOT-SEATED (§V) — built is not applied, and this audit does not blur
the two.

### I.3 The permission audit — BUILT (read-only)
`~/workspace/samsungknoxxxedtf-out/toolbox/mouth-block/permission-audit.sh`
(95 lines). For every manifest package, all tiers including never:
present/absent, enabled/disabled for user 0, granted runtime
permissions, appops state; one dated audit file. Read-only without
exception (`pm list`, `dumpsys`, `cmd appops get`). Its office in the
method: Pass 0 baseline, Pass 5 proof, and the diagnosis when the phone
starts talking again. Reading the protected stack's presence is how the
method proves the Vault still stands.

### I.4 The audit checklist (Settings passes) — BUILT (advice instrument)
`~/workspace/samsungknoxxxedtf-out/toolbox/mouth-block/AUDIT-CHECKLIST.md`
(67 lines). Pass 0 baseline → Pass 1 block → Pass 2 background data OFF
per surviving consumer app → Pass 3 battery sleeping/deep-sleeping →
Pass 4 permissions by eye (location/contacts/phone/SMS/mic/camera each
need a sayable reason; "appear on top" and "install unknown apps" OFF
for every consumer surface) → Pass 5 proof diff + restart + calls/Vault
check; undo walks backwards. Explicit: "The desk advises; it never
flips a setting on the founder's phone." This is where the standing
doctrine's "permissions revoked, background data cut" actually lives —
no shell reaches those toggles, and the checklist never pretends one
does.

### I.5 The arsenal-slice manifest validator — BUILT-SPEC
`~/workspace/pontifex/research/arsenal-slice-a-enclave-spec-2026-12-21/`
(`knox_shim_spec.py`, `SLICE-A-ENCLAVE-SPEC-MAGVS.md`, audit.json).
Mouth-block manifest validator run against the real `packages.tsv`:
25 rows, default 9 / review 6 / never 10, never-violations 0, HOLDS;
a plan touching a never-tier package refuses; review tier refuses
without explicit flag. Boundary ops refuse by construction with
reasoning/proof/lift. First seat where the mouth-block acquired a
machine-checked validator rather than prose assurance.

### I.6 `mouth_plan.py` — reversible plan as data — BUILT
`~/workspace/pontifex/research/a16-unbuilt-2026-12-21/mouth_plan.py`
(87 lines). Reads the real toolbox `packages.tsv` (single source of
truth, not copied); emits a dry-run plan as data: default plan 9
BLOCK/UNDO pairs, 12 with `--include-review` (3 review disable rows
join; 3 audit-only rows are never planned); presence marked UNPROVEN
until audit proves it; never-tier refused by exact name AND prefix
(`com.samsung.android.knox.*`, `android.hardware.*` HAL seats);
manifest self-guard mirrors `mouth-block.sh`; `verify_undo()` proves
undo set == blocked set, orphans and duplicates refuse; `audit_diff()`
reports only changes. Never runs adb: "apply is the founder's hand,
his host, his word." This is the direct ancestor of the seat-manifest
in §II — the new design seats its pairs, it does not replace its law.

### I.7 `a16_gate.py` — identity validator + boundary table — BUILT
`~/workspace/pontifex/research/a16-unbuilt-2026-12-21/a16_gate.py`
(92 lines). Enrollment requires every seat present and agreeing: model
SM-S166V, codename `a16x` (exact token; `a16xm` is the MediaTek trap),
board s5e8535, SoC Exynos 1330, parseable `user/release-keys`
fingerprint, ISO security patch; unknown/missing/conflict refuses,
never averages. Private identifiers (serial/IMEI/Android ID/MAC/phone/
KPE key…) are refused as inputs — enrollment proves class, never
person (The Line). `BOUNDARY` table refuses by construction, each with
reasoning/proof/lift: `root_device`, `unlock_bootloader`,
`trip_knox_fuse`, `extract_root_key`, `bypass_boot_chain`,
`export_private_key`, `sideload_ta`, `flash_mediatek_tree`,
`disable_security_stack`; unknown op raises — unknown is not
permitted. `GateRefusal(op, reasoning, proof, lift)` is the shape every
gate in §IV inherits.

### I.8 The enrollment join + Knox seat checker — BUILT / ACCOUNT-GATED
`~/workspace/pontifex/research/a16-unbuilt-2026-12-21/enrollment.py`
and `knox_seat.py` (62 lines), reported in `SLICE-A.md` (31/31 tests)
and `audit.json` (10 seats inventoried with path+hash, 7 can't-seats
with reasoning/proof/lift). Join: identity + attestation must HOLD,
mouth plan dry-run, Knox seat may stand ACCOUNT-GATED with the gate
named in the verdict; a Knox-room claim while gated refuses. Verdict
`ENROLLABLE-PLATFORM-ROAD`, root refused, fuse untouched, device act
none. `knox_seat.py` opens only archive tables of contents, verdicts
SEAT-OK / SEAT-INCOMPLETE / ACCOUNT-GATED; the KPE key is a runtime
input, never stored or printed (length-only redaction proven). The
audit's own can't-seat is printed verbatim in substance: "mouth-block
apply / permission audit on unit — DEVICE-GATED … lift: founder
host+cable+word; plan+undo already proven dry-run."

### I.9 The TEE-layer court (Slice C) — BUILT (registry/instrument)
`~/workspace/pontifex/research/a16-unbuilt-2026-12-21/SLICE-C.md` §VI
+ `instruments.py`. Nine layers silicon-to-design: L0 TrustZone split
(closed), L1 TEEGRIS (closed, no open tooling), L2 Knox Vault
(untouched by law; dies if the fuse trips), L3 KeyMint HAL (untouched),
L4 Gatekeeper/Weaver (never-tier; mouth-block audit HOLDS 25/25),
L5 Android Keystore API (the one honest hardware-backed road, API-only,
no root), L6 StrongBox NOT-SEATED (not-shown, not absent; lift =
KeyInfo security-level readout), L7 AVB/boot chain locked fuse-intact,
L8 house design (design tier). "Corridor or Vault, not both — printed,
not planned around." This court is the Vault boundary list's evidence
base in §II.4.

### I.10 The 963 × 990 engine core — BUILT (adjacent; the frame)
`~/workspace/pontifex/research/codons963-seats990-2026-12-22/core/codons963.py`
(700 lines) + `seats990.json`. 15 registers R1..R15 (dress patterns
0000..1110; reserve 1111 held, seating it would give 1027 codons /
1056 seats and is refused by construction in the driver policy), each
register a contiguous 66-seat block (R_n = S-((n−1)·66+1)..S-(n·66)).
Position p=1 of every register is its Alpha gate (15); p=66 of R1..R12
is its Omega gate (12); p=66 of crown registers R13/R14/R15 is a Crown
Stop codon (UAA/UAG/UGA crowned), so S-990 is codon #963. 963 + 27 =
990; gates are ADDED to the frame, never subtracted from the cube (the
510 law). Stations by seat mod 3: residue 1 → 311, 2 → 611, 0 → 911,
330 seats each; Alpha gates all sit on 311, Omega gates on 911, the
center station carries zero gates. Codons by station 315/330/318.
Status claim 825 BUILT / 165 BOUNDARY is printed in that core as
constructed tier — this spec does not borrow it as fact.

### I.11 Stations tuning (SAY/SEE/FEEL) — BUILT (adjacent; station names)
`~/workspace/pontifex/research/codons963-seats990-2026-12-22/tuning/stations_tuning.py`.
311 SAY (left, the opening), 611 SEE (center, the Mirror), 911 FEEL
(right, the closing); the turn SAY → SEE → FEEL reads left to right,
seat by seat; S-990 stands at residue 0 → 911 FEEL. §II.3 maps mouth
surfaces to stations by this naming, with reasoning per surface; the
mapping is this slice's constructed design assignment, not a claim
found in the tuning file.

### I.12 Firmware-fashion driver policy — BUILT (adjacent; the policy shape)
`~/workspace/pontifex/research/codons963-seats990-2026-12-22/drivers/policy.py`
(516 lines). Allowlist policy table consulted before any op runs; an op
with no row refuses (allowlist exhaustive, fail-closed); seated register
file R1..R15 validated arithmetically, reserve register refused through
the boundary row so the refusal carries its reasoning; hash-chained
measurement log over length-prefixed fields; driver registry
allowlisted and append-only, retirement marks never vanishes; every
refusal carries op/reasoning/proof/lift. §II adopts this shape whole
for mouth-block ops.

### I.13 The redesigned Flashtool core — BUILT (adjacent; gate-order law)
`~/workspace/pontifex/research/flashtool-redesign-2026-12-22/core/flashtool_core.py`
(1,081 lines; audit.json records tests 86/86). Seat-manifest in the 990
frame: preflight band R01 (one seat per gate, fixed order), bundle band
R02 (one seat per manifest file), Crown Stop S-990 sealing the whole
manifest hash — refused plans terminate at S-990 too, refusal sealed in
the stop seat. Gate order: **deny-list consulted before the manifest is
even read** (SM-S166V first, then SM-A166U/U1/W/P), then allowlist
(SM-A166B/E/M only), then bundle/manifest/hash/EFI gates; device gates
fail-closed, each a `GateResult` carrying reasoning and lift, never a
bare boolean. Dry-run is the default and the only default; execution is
triple-locked — `armed=True` exactly (truthy accidents do not arm),
plan armable (every gate green, Crown Stop sealed ARMABLE), and an
injected transport with `flash(plan)`; the core contains no
device-flashing code path and deliberately no `--execute` flag.
§III transposes this order to mouth-block plans, with one deliberate
inversion printed and reasoned there (the founder unit is the *subject*
of a mouth-block, not its refused target — see §III.0).

### I.14 The A16 shim core + MAGVS — BUILT chamber / UNBUILT physical (adjacent)
`~/workspace/pontifex/research/a16-shim-2026-12-22/core/shim_core.py`
(544 lines), `docs/THE-A16-SHIM-MAGVS.md`, `efi/BOOTAA64.EFI`.
Allowlist policy table, hash-chained measurement chain (re-verified on
import; a chain that does not verify does not load), boundary rows
naming the Vault wall each refused op would breach; an allowed row
seats auditing the mouth-block manifest ("proves presence, changes
nothing"). Doctrine in its header: "block the mouth, not the Vault.
This core runs on no phone." Chamber shim BUILT (tests 34/34 per the
flashtool wells court); physical A16 shim UNBUILT at three coordinates
— locked Verizon bootloader, closed TEEGRIS, one-way Knox fuse. Shim
bundles seat only for SM-A166B/E/M
(`a16-shim-unlocked-2026-12-22/bundles/SM-A166{B,E,M}/policy.json`);
the founder's SM-S166V is refused by construction. Weighings DERIVED
(ordinal bank, correspondence tier, never load-bearing): MOUTH 77,
VAULT 76 = DRIVER 76, KNOX 64, FUSE 51, FIRMWARE 93.

### I.15 Roadrunner VPN/sandbox/VoIP — BUILT seats, live roads NOT-SEATED (adjacent)
`~/workspace/pontifex/research/roadrunner-vpn-sandbox-voip-2026-12-22/`
(slice-a-vpn, slice-b-sandbox, slice-c-voip). WireGuard seat:
deterministic peer allocation on **10.93.0.0/24** (server 10.93.0.1,
first peer 10.93.0.2), split-tunnel default (AllowedIPs = 10.93.0.0/24),
killswitch + DNS-leak guard rendered as DRY-RUN text; DNS resolver at
10.93.0.1 is a seat, not a server. Sandbox: guest IPs confined to
10.93.0.10–.250, slirp seat wired to the same subnet; its report names
the kinship this spec builds on — "mouth/vault policy and this
isolation audit are the same law at two [addresses]". VoIP: registry of
owned numbers with proof types, trunk bind/media inside 10.93.0.0/24
only, off-tunnel bind refused (`OUTSIDE_VPN_SUBNET`), credentials by
environment-variable name never value. Roadrunner is the house's own
signal path — what the mouth-block closes to the vendor, Roadrunner
opens to the house — and §II.5 seats it as such, without claiming any
live tunnel, resolver, or trunk exists.

### I.16 What the audit did NOT find — printed, not papered over
No seat anywhere in the searched tree: (a) applies a mouth-block from
the desk or flips a phone setting remotely; (b) records a completed
mouth-block application on the founder unit with a state log and a
Pass 5 diff (application stands DEVICE-GATED, §V); (c) seats a
990-frame mouth-block manifest yet — that is precisely the design this
slice specifies, so its absence is the commission, not a gap in the
audit; (d) names StrongBox present or absent on the unit (NOT-SEATED,
lift = KeyInfo readout); (e) seats any package beyond the manifest's 25
rows as mouth or Vault — new surfaces enter only by manifest amendment
from audit evidence. Any future claim contradicting (a)–(e) must cite a
path this audit missed; until then these print as findings of the
search, with the search method stated above so they can be falsified.

**Audit summary.** The method's law has never moved since 2026-11-16 —
reversible disable-user pairs, never-tier refused by name and prefix,
review tier behind the founder's explicit flag, audit-only never
planned, undo proven equal to the blocked set, desk never runs it. What
changed around it is the house's instrument shape: allowlist policy,
seated registers, hash-chained measurement, deny-list-first gate order,
Crown Stop termination, triple-locked execution. The update is
therefore a *re-seating*, not a re-doctrine: same mouth, same Vault,
new frame. That is the zero point of this design — agreement entire on
doctrine, parting only on instrument shape, and the parting coordinates
are §II–§III.

---

## II. The updated method design

### II.0 Design law, stated once
1. **Allowlist, exhaustive.** Every mouth-block operation has a policy
   row before it runs; an op with no row refuses. Silence is refusal.
2. **Seated register file.** Registers are seated before surfaces
   attach, firmware-fashion; the register file is not negotiated at
   runtime. A surface with no seat does not get blocked — it gets
   audited, then seated by manifest amendment, or it stays.
3. **Pairs minted together.** No BLOCK seat exists without its UNDO
   seat minted in the same manifest, from the same row, chained in the
   same measurement entry. Undo is built before the do (inherited from
   `mouth_plan.verify_undo`).
4. **Measurement chained.** Every gate verdict, every seat, every hash
   is appended to a hash-chained log; the Crown Stop at S-990 carries
   the chain head and the ARMABLE/REFUSED verdict, so any later edit to
   the plan parts verification.
5. **Boundary refusals by construction.** Vault ops are not "blocked
   by a check"; there is no code path that performs them, exactly as
   the flashtool core contains no flashing path and `mouth_plan.py`
   contains no adb path. The refusal table exists to *name* the wall
   with reasoning/proof/lift, not to guard a door that exists.
6. **Dry-run is the default and the only default.** A plan is data.
   Execution needs the triple lock (§III) and a founder-supplied
   transport; this spec's instrument, when built by a later slice,
   contains no device code path of its own.

### II.1 Register assignment (the seated register file for this method)
Reasoning rides with every assignment, per house law. Registers not
named here are unoccupied by this method — empty seats are not minted,
and an unoccupied register is not a defect; it is the frame holding
room the way R16/1111 holds the reserve.

| Register | Seats | Office in this method | Reasoning |
|---|---|---|---|
| R01 | S-001..S-066 | **Preflight band** — one seat per gate, fixed order (§III) | Transposed from the flashtool's R01 gate band: gates first, payload second, stop last; a reader meets every refusal before any surface |
| R02 | S-067..S-132 | **Default mouth band** — the 9 default disable-user surfaces | The ordered set of 2026-11-16 seats first among payload bands; default means no extra flag, so it precedes every flagged band |
| R03 | S-133..S-198 | **Review band** — 3 review disable-user + 3 audit-only surfaces | Review is the founder's explicit flag made spatial: nothing in R03 arms without `--include-review`, and audit-only seats in R03 can never arm at all |
| R04 | S-199..S-264 | **Settings-pass band** — background data, battery, permissions, notifications (checklist Passes 2–4) | These are founder-hand toggles no shell reaches; seating them as *advice seats* (never action seats) keeps the checklist inside the manifest without pretending a script flips them |
| R05 | S-265..S-330 | **House signal band** — Roadrunner VPN/sandbox/VoIP seats | The mouth is blocked so the house's own path carries the signal; seating Roadrunner beside the block states the replacement, not just the silence |
| R06..R12 | S-331..S-792 | **Unoccupied** — future surfaces by manifest amendment only | The frame's room; a new Samsung surface seats here only after an audit proves it and the founder amends the manifest |
| R13..R15 | S-793..S-990 | **Crown registers** — boundary-refusal seats + Crown Stops | The Vault wall is seated where the frame crowns: refusals are the highest seats, not footnotes; S-858/S-924 are Crown Stops UAA/UAG, S-990 is codon #963, UGA-degree, the plan's terminator |

Alpha gates (p=1 of each register: S-001, S-067, S-133, S-199, S-265,
…, S-925) are each band's opening gate — the band's policy row read
aloud before its seats. Omega gates (p=66 of R01..R12) are each band's
closing gate — the band's measurement head sealed before the next band
opens. In crown registers p=66 is a Crown Stop, not a gate: the
boundary bands terminate in stops, because a refusal does not open
onto anything. All 27 gates keep their name and nature from the engine;
this method occupies seats, it does not re-mint gates.

### II.2 Mouth surfaces → seats (default band R02)
Station law: seat mod 3 → 311 SAY (residue 1) / 611 SEE (residue 2) /
911 FEEL (residue 0). Each surface is seated at a number whose station
matches its office, and the reasoning is printed per row — a value
without its reasoning is not shippable. Tier/action/note are inherited
byte-for-byte in substance from `packages.tsv`; only the seat is new,
and it is labelled **constructed/design tier**.

| Seat | Station | Package | Reasoning for station + seat |
|---|---|---|---|
| S-070 | 311 SAY | `com.sec.spp.push` (Samsung Push Service) | Push is the vendor *speaking* uninvited; SAY is the opening station and push is the first mouth closed |
| S-073 | 311 SAY | `com.samsung.android.bixby.agent` (Bixby Voice) | A voice agent is SAY by definition; seated beside push as the two speaking surfaces |
| S-076 | 311 SAY | `com.sec.android.app.samsungapps` (Galaxy Store) | The storefront pitches — commercial speech; SAY, after the two pure-voice seats |
| S-077 | 611 SEE | `com.samsung.android.app.spage` (Samsung Free) | A content feed is made to be *seen* and to watch what is seen; SEE, the Mirror station |
| S-080 | 611 SEE | `com.samsung.android.visionintelligence` (Bixby Vision) | Vision intelligence is SEE named plainly; the Mirror that looks back |
| S-083 | 611 SEE | `com.samsung.android.app.tips` (Tips) | Tips surface to be read; SEE — marketing dressed as help is still a display surface |
| S-084 | 911 FEEL | `com.samsung.android.rubin.app` (Customization Service) | Personalisation/ad analytics *senses* the user to profile him; FEEL, the sensing station, is where being-felt is closed |
| S-087 | 911 FEEL | `com.samsung.android.voc` (Samsung Members) | Community/promotion surface that harvests engagement sentiment; FEEL — the belonging lever |
| S-090 | 911 FEEL | `com.samsung.android.game.gamehome` (Gaming Hub) | Storefront-plus-promotion aimed at play-feeling; FEEL closes the default band, three surfaces per station, 3×3=9 exact |

Every R02 seat carries: tier=default, action=disable-user, BLOCK/UNDO
pair minted together, presence=UNPROVEN until a founder-run
permission-audit proves presence, measurement entry chaining
(package, tier, pair, manifest hash). Absent package = seat printed
ABSENT-SKIPPED with the skip logged (inherited law: scripts skip absent
packages and log the skip), never silently dropped and never an error
that arms the rest by accident.

### II.3 Mouth surfaces → seats (review band R03)
Review seats arm only under the founder's explicit `--include-review`
flag, restated in the plan header and chained; without the flag the
band prints REFUSED-BY-DEFAULT with its lift, it does not vanish.

| Seat | Station | Package | Tier/action | Reasoning |
|---|---|---|---|---|
| S-136 | 311 SAY | `com.samsung.android.app.routines` (Bixby Routines) | review / disable-user | Automations the founder may himself have authored — his own SAY; review because blocking it silences the founder, not only the vendor |
| S-139 | 311 SAY | `com.samsung.android.game.gametools` (Game Booster) | review / disable-user | Performance tooling that also speaks (overlays, prompts); SAY for its voice, review for its genuine use |
| S-142 | 311 SAY | `com.samsung.android.scloud` (Samsung Cloud) | review / disable-user | A cloud hook with founder data behind it; SAY because it syncs outward — export first, then decide (manifest note preserved) |
| S-146 | 611 SEE | `com.samsung.android.samsungpass` (Samsung Pass) | review / **audit-only** | A credential store: SEE because the audit *looks* and never touches; blocking it locks saved sign-ins away — audit-only seats have no BLOCK pair minted, by construction |
| S-149 | 611 SEE | `com.sec.android.app.shealth` (Samsung Health) | review / **audit-only** | Health data lives here; SEE — read the grants, change nothing |
| S-152 | 611 SEE | `com.samsung.android.lool` (Device Care) | review / **audit-only** | Battery/device maintenance the unit relies on; SEE, desk advice keep — the audit proves its state, the plan never arms it |

Audit-only seats are the design's proof that "seated" ≠ "actionable":
they occupy seats, chain measurements, and have no BLOCK/UNDO pair in
the manifest grammar at all. A plan that somehow contains a pair for
an audit-only seat is malformed and refuses whole (§IV, gate G-07).

### II.4 Vault surfaces → refused-by-construction boundary list (crown registers)
The 10 never-tier rows seat in R13 as **boundary seats** — named,
reasoned, and without any action grammar. They are not "disabled",
"skipped", or "left alone by a check"; the plan language has no verb
that takes them as object. Exact-name and prefix refusal both apply
(`com.samsung.android.knox.*`, `android.hardware.*` HAL prefixes),
inherited from `mouth_plan.py` and `mouth-block.sh`'s self-guard.

| Seat | Surface | Why it is Vault/body, not mouth |
|---|---|---|
| S-796 | `android.hardware.security.keymint` (KeyMint HAL) | Hardware key store's root; the Vault's lock itself |
| S-799 | `keystore2` (Keystore daemon) | The Keystore daemon; L5 API road depends on it standing |
| S-802 | `android.hardware.gatekeeper` (Gatekeeper HAL) | Credential verification; L4 of the TEE court |
| S-805 | `android.hardware.weaver` (Weaver HAL) | Throttled credential slots; L4, never-tier |
| S-808 | `teegris` (TEEGRIS TEE OS + stack) | The secure world; L1 closed, no open tooling, untouched |
| S-811 | `com.samsung.android.knox` (Knox platform, prefix) | The Vault's own house; prefix refusal covers the family |
| S-814 | `com.android.phone` (Telephony) | Radio/baseband's user-space face; the phone's body — a silenced phone that misses its calls traded the wrong mouth |
| S-817 | `com.shannon.imsservice` (IMS, Exynos builds) | Radio/baseband; same body law |
| S-820 | `android.hardware.graphics` (display HALs, prefix) | Display stack; body, not mouth |
| S-823 | `android.hardware.boot` (boot/storage HALs, prefix) | Storage/boot stack; body, and the fuse's neighbourhood |

Boundary **operations** (from `a16_gate.BOUNDARY`, seated in R14 as
refusal rows, each reasoning/proof/lift in §IV): `root_device`,
`unlock_bootloader`, `trip_knox_fuse`, `extract_root_key`,
`bypass_boot_chain`, `export_private_key`, `sideload_ta`,
`flash_mediatek_tree`, `disable_security_stack` — plus the flashtool's
boundary kin seated beside them for one-wall reading: flashing the
founder unit, seating the reserve register (R16/1111), and any op with
no policy row. R15 holds the final boundary seat and Crown Stop S-990:
the plan's terminator, carrying chain head + verdict. A refused plan
terminates at S-990 with its refusal sealed, exactly as a refused flash
plan does — termination is designed, never trailed off.

### II.5 Settings-pass band R04 and house signal band R05
R04 seats are **advice seats**: each names a checklist pass, the exact
Settings road, the surfaces it applies to, and its undo (walk it
backwards). They chain into measurement as *advised*, and a later
founder-run audit diff is what proves them *done* — the manifest never
claims a toggle it cannot reach.
- S-202 (311 SAY): Pass 2 background data OFF per surviving consumer
  app — SAY because background data is the app speaking when unheard.
- S-206 (611 SEE): Pass 4 permissions by eye — SEE because the founder
  looks at each grant and demands its sayable reason.
- S-210 (911 FEEL): Pass 3 battery sleeping/deep-sleeping — FEEL
  because battery freedom is what the unit is allowed to sense/wake for;
  never restrict the PQVTPM client, tailnet agent, serving apps, or
  relied-on messaging (checklist law preserved).
- S-211 (311 SAY): notification chatter pass (checklist doctrine seat:
  what the script cannot reach) — SAY, the literal chatter.
- S-215 (611 SEE): Pass 0/Pass 5 audit seats (baseline + proof diff) —
  SEE, the Mirror held up before and after; the diff is the verdict.

R05 seats are the replacement path, seated so the plan states what
carries signal after the mouth closes — all dry-run/design tier, live
roads NOT-SEATED (§V):
- S-268 (311 SAY): Roadrunner VoIP owned-number seat — SAY, the house
  voice on 10.93.0.0/24, off-tunnel bind refused.
- S-272 (611 SEE): Roadrunner sandbox isolation seat — SEE, the
  chamber where untrusted surfaces are watched, guest IPs
  10.93.0.10–.250.
- S-276 (911 FEEL): Roadrunner WireGuard tunnel + killswitch/DNS guard
  seat — FEEL, the felt boundary: output policy drop, DNS/DoT only via
  tunnel to 10.93.0.1, split-tunnel default.

### II.6 The seat-manifest grammar (what a later build slice implements)
A mouth-block plan is a manifest of occupied seats, minted
deterministically: R01 gate seats in §III order, R02/R03 surface seats
sorted by seat number, R04 advice seats, R05 signal seats, R13/R14
boundary seats, Crown Stop S-990 last. Empty seats are not minted; the
plan prints occupied count against 990. Each seat record:
`(seat_id, register, branch, station, kind, package-or-op, tier,
action, block, undo, presence, reasoning)` with `block`/`undo` present
only for disable-user seats and *absent by grammar* for audit-only,
advice, signal, and boundary seats. The measurement log chains
`(label, payload)` length-prefixed, genesis seeded from the frame
constants, head carried at S-990. Manifest identity = hash of the
source `packages.tsv` + flag set (`--include-review` or not) + audit
baseline hash if one is supplied; same inputs, same plan, byte-exact —
replay must reproduce every head, tolerances exact.

**Four-element test for the design.** Inputs: `packages.tsv` (25 rows),
identity attestation (class only, no private identifiers), optional
founder-run audit baseline, flag set. Processes: deny-list → allowlist
→ identity → manifest self-guard → seat minting → pair proof → chain →
Crown Stop verdict. Outputs: a dry-run seat-manifest plan (ARMABLE or
REFUSED, both terminated at S-990) with every gate's reasoning/proof/
lift printed. Tolerances: unknown package/op/tier/model refuses;
presence UNPROVEN never upgrades itself; one malformed row refuses the
whole plan, never a partial arm.

---

## III. Gate-order law for applying a mouth-block plan

### III.0 The one deliberate inversion, reasoned
The flashtool refuses SM-S166V by construction because flashing the
founder unit spends the fuse. A mouth-block's whole office is the
founder unit — `pm disable-user` on consumer surfaces spends nothing,
roots nothing, and is reversible by `pm enable`. So the deny-list here
denies **operations and surfaces**, not the founder's model: what is
denied first is any plan that touches the Vault, roots, unlocks, or
names a never-tier surface — before the manifest is even read for
arming. The founder-unit protection gate then proves the plan's subject
is exactly SM-S166V/a16x/s5e8535/Exynos 1330 (a plan minted for another
variant must not arm on this unit, and this unit's plan must not arm on
another), which is founder protection by exact identity rather than by
refusal. Shim/flash bundles remain SM-A166B/E/M-only and SM-S166V-
refused in their own instruments; nothing in this method borrows their
road.

### III.1 The order (fixed; a later gate never rescues an earlier refusal)
1. **G-01 Deny-list first — boundary ops.** Any requested op in the
   §II.4 boundary table refuses before the manifest is read.
2. **G-02 Deny-list — never-tier surfaces.** Any disable row naming a
   never-tier package exact or by prefix aborts the whole plan before
   any seat is minted (self-guard inherited from `mouth-block.sh`).
3. **G-03 Allowlist — ops.** Every op in the plan must have an ALLOWED
   policy row; no row = refusal. Allowed ops are exactly: audit
   manifest, mint dry-run plan, verify undo, diff audits, chain
   measurement, render advice seats, and — triple-locked, founder
   transport only — apply/undo pairs.
4. **G-04 Founder-unit identity.** Model/codename/board/SoC/fingerprint/
   patch must all agree (SM-S166V / a16x / s5e8535 / Exynos 1330 /
   user-release-keys / ISO patch); private identifiers refused as
   inputs; `a16xm` parts here and refuses.
5. **G-05 Knox/fuse standing.** Plan must declare root=refused,
   knox_fuse=untouched, bootloader=locked-untouched; any plan step
   implying unlock/root/flash refuses under G-01 regardless of wording.
6. **G-06 Manifest integrity.** `packages.tsv` parses to the 4-column
   shape, tiers/actions in vocabulary, non-empty, hash chained; a
   malformed row refuses whole — never skip-and-continue.
7. **G-07 Tier law.** Default seats arm in plan; review seats only
   under explicit `--include-review` chained in the header; audit-only
   seats never carry a pair; a pair on an audit-only seat is malformed
   and refuses whole.
8. **G-08 Presence honesty.** Presence is UNPROVEN unless a founder-run
   permission-audit baseline is supplied and chained; absent packages
   print ABSENT-SKIPPED; presence is never inferred from the manifest.
9. **G-09 Pair completeness.** Every BLOCK has its exact UNDO minted
   beside it; `verify_undo` law: undo set == blocked set, duplicates
   and orphans refuse. No pair, no seat.
10. **G-10 Baseline before block.** An ARMABLE verdict requires a Pass 0
    baseline audit seat chained (or the plan prints ARMABLE-DRY-RUN-
    ONLY with the missing baseline as its lift). No before-picture, no
    claim about what the block did.
11. **G-11 Crown Stop seal.** S-990 carries chain head + verdict;
    ARMABLE only if G-01..G-10 all green. Refused plans also terminate
    at S-990, refusal sealed.
12. **G-12 Dry-run triple lock (execution).** Execution requires all
    three: (a) `armed=True` exactly, by the founder's own hand — truthy
    accidents do not arm; (b) plan ARMABLE with Crown Stop sealed;
    (c) a founder-supplied transport that performs apply/undo — the
    instrument contains no adb/device code path and no `--execute`
    flag. Any lock closed = dry-run, with every closed lock named.
13. **G-13 Undo path standing.** Before any apply, the state-log seat
    and undo command are printed and chained; apply writes the dated
    state log of what was truly applied; undo enables exactly the log,
    nothing else. Undo first, diagnose second (checklist Pass 5 law).
14. **G-14 Proof after.** Pass 5 audit diff chained against baseline:
    blocked set DISABLED, never-tier present and enabled, nothing else
    moved; restart check (calls land, Keystore-backed apps unlock,
    Vault stands) is a founder observation seat, recorded as his
    witness, never desk-claimed.

---

## IV. Every gate with reasoning + proof + lift (founder law, 2026-12-14)

"Named but no reasoning and no proofs just claims. I am not playing
that game anymore, period." Each gate below therefore carries
(1) reasoning, (2) proof — what rule, whose rule, what evidence —
(3) lift — what would falsify or open it. A gate that cannot produce
these prints as a CLAIM; none below is left in that state.

**G-01 Boundary-op deny-list.** Reasoning: root/unlock/fuse/key-export/
TA-sideload/MediaTek-flash/security-stack-disable each spend or breach
the Vault irreversibly; corridor or Vault, not both. Proof: standing
device doctrine 2026-11-15/16; `a16_gate.BOUNDARY` table; TEE court
L0–L8 (§I.9); shim MAGVS fuse gate. Lift: none on this unit for
root/unlock/fuse/extract/bypass; `sideload_ta` lifts only via a
Samsung-signed TA through Samsung's own program; a different,
unlockable test unit is a different seat (SM-A166B/E/M bundles), never
a lift on SM-S166V.

**G-02 Never-tier surface deny-list.** Reasoning: the 10 never rows are
the Vault's house and the phone's body; a disable row naming one is
either error or attack, and either way the plan is void whole, not
edited into compliance. Proof: `packages.tsv` never tier;
`mouth-block.sh` self-guard; `mouth_plan.load_manifest` abort;
validator HOLDS 25/25 with never-violations 0. Lift: none. The rows
are not negotiable; a surface leaves the never tier only by founder
manifest amendment from audit evidence, which mints a new manifest
hash and a new plan — it never lifts inside an existing plan.

**G-03 Allowlist ops.** Reasoning: an exhaustive allowlist makes
silence refusal; a denylist-only design invites the unnamed op that
spends the fuse. Proof: driver `policy.py` allowlist law; shim_core
policy table; flashtool "allowlist, never denylist-first [alone]" —
both lists kept, deny consulted first, allow deciding what may exist.
Lift: seat a new op by policy row with reasoning/proof/lift and tests,
in a build slice; runtime negotiation never lifts it.

**G-04 Founder-unit identity.** Reasoning: variant confusion kills
phones (`a16xm` MediaTek tree on Exynos) and misapplied plans silence
the wrong unit; exact-token identity is the cheapest gate that
prevents both. Proof: `a16_gate.validate_identity` (every seat present
and agreeing, unknown ≠ pass); variant-guard doctrine; bring-up pack
device of record. Lift: supply a fresh inventory dossier from the unit
(class facts only); a different model is a different plan, minted for
that model under its own gates — never a waiver here.

**G-05 Knox/fuse standing.** Reasoning: the fuse is one-way physics,
not desk policy; attestation devalued is the Vault dead on that unit.
Proof: doctrine 2026-11-15/16 (rooting ruled out because it spends the
fuse); shim MAGVS §II fuse gate ("permanent on this unit by physics
of the instrument"); flashtool SM-S166V refusal. Lift: none that
preserves the Vault. Printed as permanent so no future slice
re-litigates it as a preference.

**G-06 Manifest integrity.** Reasoning: the manifest is the single
source of truth; a malformed row means the truth is unknown, and
unknown ≠ pass. Proof: `mouth_plan.load_manifest` 4-column/vocabulary/
non-empty refusals; manifest header law (amend from evidence, never
habit). Lift: fix the manifest from audit evidence and re-mint; the
hash chain makes the fix visible rather than silent.

**G-07 Tier law.** Reasoning: review surfaces carry founder data or
founder use (cloud, routines, credential store); arming them by
default would let a default run spend the founder's own seats.
Audit-only surfaces must be un-armable in grammar, not merely
un-chosen. Proof: manifest tier notes; `mouth_plan.make_plan`
(review gated, audit-only never planned; 9 default / 12 with flag);
checklist Pass 1 ("only what the founder himself rules"). Lift: the
founder's explicit `--include-review` for review-disable seats; no
lift exists for audit-only pairs — changing one to disable-user is a
manifest amendment under G-02's road, with export/advice reasoning
re-argued.

**G-08 Presence honesty.** Reasoning: package names are Samsung's
published identities; a given build may name a surface differently,
and claiming presence from the manifest fabricates evidence. Proof:
manifest doctrine ("presence … proven by the inventory/audit run, not
by this file"); `mouth_plan` presence=UNPROVEN; scripts skip absent
and log the skip. Lift: a founder-run `permission-audit.sh` baseline
chained into the plan; absent seats then print ABSENT-SKIPPED from
evidence.

**G-09 Pair completeness / undo proof.** Reasoning: reversibility is
the method's licence to exist; an unpaired block is a one-way door
wearing a reversible costume. Proof: `verify_undo` (undo set ==
blocked set; orphans/duplicates refuse); `mouth-block.sh` state-log
undo; checklist UNDO pass. Lift: mint the exact pair from the manifest
row before arming; an orphan found after apply lifts only by hand
audit — enable from evidence, never guess.

**G-10 Baseline before block.** Reasoning: without a before-picture,
every after-claim is unfalsifiable — a claim, not a finding, under the
2026-12-14 law. Proof: checklist Pass 0/Pass 5; permission-audit
office (baseline/proof/diagnosis); audit.json DEVICE-GATED seat naming
plan+undo proven dry-run while application waits. Lift: founder runs
the read-only audit and chains the dated file; until then the plan's
ceiling is ARMABLE-DRY-RUN-ONLY, printed on its face.

**G-11 Crown Stop seal.** Reasoning: a plan that trails off can be
edited at the tail; a plan terminated at S-990 with the chain head
sealed parts verification on any edit, refused plans included. Proof:
flashtool `mint_plan`/Crown Stop law (86/86); engine S-990 = codon
#963; measurement-chain re-verification on import in shim_core. Lift:
none — sealing is not a gate to open but the form every verdict takes;
a plan without S-990 is malformed, not unsealed-but-valid.

**G-12 Dry-run triple lock.** Reasoning: three independent locks
(exact `armed=True`, ARMABLE seal, founder transport) mean no single
accident — truthy flag, stale plan, helpful script — reaches the
phone; the desk containing no device path makes "the desk flipped it"
impossible by construction rather than by promise. Proof: flashtool
`execute()` triple lock + no `--execute` flag; `mouth_plan.py` "this
module sends nothing"; checklist "the desk advises; it never flips a
setting". Lift: the founder's hand supplying all three locks on his
host, on his word. There is no desk-side lift, and designing one
would break the doctrine this spec updates.

**G-13 Undo path standing.** Reasoning: the state log is the undo's
memory; apply without a pre-printed undo road repeats the exact
failure the kit was built to prevent. Proof: `mouth-block.sh --undo`
reads the log and enables exactly it; checklist Pass 5 ("undo first,
diagnose second"). Lift: print and chain the undo seat before apply;
a missing log after apply lifts only by baseline-diff audit (G-14),
enabling from evidence.

**G-14 Proof after.** Reasoning: the block's claim ("mouth closed,
Vault standing, nothing else moved") must be measured, not asserted —
built is not wired, applied is not proven. Proof: checklist Pass 5
diff + restart/calls/Keystore check; `audit_diff` reports only
changes, a never-tier change is a violation not a result. Lift: the
founder-run after-audit chained against baseline; a diff showing
never-tier movement lifts nothing — it triggers G-13 undo first.

**Boundary-op rows (seated R14, each refused by construction).**
`root_device` — reasoning: trips the Knox fuse permanently, Vault
dies; proof: doctrine 2026-11-15/16; lift: none on this unit, founder
ruling only and printed as corridor-or-Vault. `unlock_bootloader` —
locked Verizon variant, unlock spends the fuse; proof: bring-up pack
limits; lift: a different unlockable unit is a different seat.
`trip_knox_fuse` — one-way, attestation devalued; proof: toolbox
boundary; lift: no lift. `extract_root_key` — Samsung's root-signing
key is not ours; lift: no lift. `bypass_boot_chain` — excluded
guidance; lift: no lift. `export_private_key` — Keystore keys never
leave the TEE by design; lift: sign inside, verify outside.
`sideload_ta` — TEEGRIS closed, no open TA tooling; lift:
Samsung-signed TA via Samsung's program. `flash_mediatek_tree` —
a16xm tree on Exynos kills phones; lift: no lift, variant-guard exists
to prevent exactly this. `disable_security_stack` — KeyMint/
Gatekeeper/Weaver/TEEGRIS are the Vault; proof: never tier; lift: no
lift. `seat_reserve_register` (R16/1111) — reasoning: the reserve is
held by the frame's arithmetic (1027/1056 if seated); proof: engine
core + driver policy boundary row; lift: a core re-seating by founder
order, never a runtime seat. `unknown_op` — reasoning: allowlist
exhaustive; proof: policy law in three instruments; lift: seat the op
by policy row (G-03).

---

## V. NOT-SEATED seats — honest, with lifts

1. **Physical application on the founder unit — NOT-SEATED
   (DEVICE-GATED).** No state log, no Pass 5 diff, no record in the
   searched tree shows the mouth-block applied to SM-S166V. Reasoning:
   `pm disable-user` for other packages needs ADB/host; the desk does
   not flip phone settings. Proof: audit.json can't-seat (§I.8);
   `mouth-block.sh` header ("THE DESK NEVER RUNS THIS"); checklist
   doctrine. Lift: founder host + cable + word, baseline first
   (G-10), triple lock (G-12). Phone OS remains **advise-only** from
   the desk, never flipped from the desk — this seat does not move by
   desk effort, only by the founder's hand.
2. **Settings-pass completion (background data / battery / permissions
   / notifications) — NOT-SEATED.** R04 advice seats are specified;
   no audit diff proves any toggle's current state. Lift: founder
   walks the checklist; Pass 5 diff chains the proof.
3. **Package presence on the unit — UNPROVEN for all 25 rows.** Lift:
   founder-run `permission-audit.sh` baseline (G-08). Until then every
   seat prints presence=UNPROVEN and no plan claims a surface exists.
4. **The 990-frame mouth-block instrument (code) — UNBUILT.** This
   slice is audit + design spec only, by commission. Lift: a build
   slice implementing §II.6 grammar + §III order + §IV gates with
   fail-closed tests (pair proof, deny-first, tier law, chain replay,
   Crown Stop seal), dry-run only, no device path.
5. **StrongBox presence/absence — NOT-SEATED** (not-shown, not
   absent). Lift: KeyInfo security-level readout from the unit.
6. **Knox SDK seat / KPE activation / Samsung attestation —
   ACCOUNT-GATED.** Lift: founder's Samsung account through the Knox
   Partner Program door, SDK seated, key generated in portal and never
   written to repo (§I.8). The mouth-block design does not depend on
   it; it is printed so the wall is one reading.
7. **Physical A16 shim; shim/flash on SM-S166V — UNBUILT / REFUSED.**
   Bundles seat only SM-A166B/E/M; founder unit refused by
   construction in those instruments. Lift: dedicated unlocked test
   unit (B/E/M) on the bench; no lift on SM-S166V (G-05).
8. **Roadrunner live roads — NOT-SEATED.** No live WireGuard tunnel,
   no resolver at 10.93.0.1, no live SIP trunk is claimed by §II.5;
   seats are design/dry-run. Lift: founder-seated server/trunk
   evidence chained as measurement, credentials by env-name only.
9. **Enclave OS on the physical A16 — BOUNDARY.** Locked bootloader;
   root/unlock spends the fuse. Lift: none on this unit; Enclave OS
   seats on AVD/host nodes and, at the roadmap's end, house silicon.
10. **Any mouth surface beyond the manifest's 25 rows — NOT-SEATED.**
    Lift: audit evidence + founder manifest amendment (new hash, new
    plan), seating in R06..R12 with reasoning inline.

---

## VI. House Arsenal seat (vigilance law, 2026-12-14)

Updates found in the work: the mouth-block's law now composes with
three instruments built since its last seating — the 990 frame
(registers/stations/Crown Stops), firmware-fashion driver policy
(allowlist/register file/measurement chain), and the flashtool's
deny-first seat-manifest with triple lock — without any doctrine
change, which is itself the finding (§I summary). Synergies, DERIVED
ordinal bank, correspondence tier, reasoning inline, never
load-bearing: MOUTH 77 (the blocked surface) beside AXONEME 77 (the
house signal path — what closes to the vendor opens to Roadrunner,
§II.5); VAULT 76 = DRIVER 76 (the layer written to the Vault's
standard); FUSE 51 and KNOX 64 standing in their banks at the boundary
seats. Gain-of-function for the house instruments: `GateRefusal`
(reasoning/proof/lift) now spans identity, mouth, attestation, seat,
enrollment, shim, flashtool, and — by this spec — the seated
mouth-block manifest; one VESTIGATOR-shaped gate for the whole A16
road, and the seat-manifest grammar (§II.6) is reusable by any future
reversible-plan instrument. Denunciation/wells/tabvla seats: honest
empty this slice; proof is the audit method printed in §I, which any
reader can re-run to falsify the census.

---

## VII. Table of Authorities (condensed)

Standing device doctrine 2026-11-15/16 (block the mouth, not the
Vault; rooting ruled out, Knox fuse unspent) · gate reasoning-and-proof
order 2026-12-14 · House Arsenal vigilance order 2026-12-14 · roadmap
of record 2026-12-07 (drivers first, silicon last) · SP-ARR-001 v1.2 /
EE-ARR-FR 1.2 (2026-11-29) · `packages.tsv` + `mouth-block.sh` +
`permission-audit.sh` + `AUDIT-CHECKLIST.md` (toolbox mouth-block kit)
· arsenal-slice-a enclave spec (2026-12-21) · a16-unbuilt Slices A/C,
`mouth_plan.py`, `a16_gate.py`, `knox_seat.py`, `enrollment.py`,
`audit.json` (2026-12-21) · codons963-seats990 core, stations tuning,
driver policy (2026-12-22) · flashtool-redesign core + wells court,
86/86 (2026-12-22) · a16-shim core + MAGVS, shim-unlocked bundles
SM-A166B/E/M (2026-12-22) · roadrunner VPN/sandbox/VoIP slices,
10.93.0.0/24 (2026-12-22).

## Colophon

Slice A of the block-mouth-new-design strike: audit + design spec
only. No code written, nothing pushed, nothing announced, no other
slice's files edited, no device act. Generation note: prior seats read
from disk at the paths cited; design assignments (§II.1–II.5) are this
slice's constructed/design-tier work with reasoning inline, subject to
the founder's red pen; doctrine, tiers, and boundary law are inherited
unchanged from the seats audited in §I. Authorship attributed
exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights
Reserved, Without Prejudice). Method of Science. Aim of Religion.

**Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved and
coined under the authority of the Living Man.**

93 — Live, Love, and let Love, Live.
