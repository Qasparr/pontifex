# THE ROADRUNNER — VPN · SANDBOX AVD-AS-HARDWARE · VoIP
*A Scientific Illuminist treatment of the Roadrunner implementation: a WireGuard tunnel, a sandbox that runs the AVD as hardware, and voice over the tunnel from numbers the Living Man owns*

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXII day of December, Dies Martis, Sol in Capricorno, Anno V:xii e.n. (2026 e.v.)

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
Reserved, Without Prejudice. Right of claim hereby reserved and coined under
the authority of the Living Man.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause.
Source-Available, NOT Open-Source.

Commission, verbatim, 2026-12-22 04:13 EST: "Roadrunner vpn implementation
but we need to create a sandbox that can run the AVD of the Roadrunner AS
hardware. And place calls using any number you want it to use voip"

Prior seat, marked: Roadrunner/VPAN definitions stood NOT-SEATED through
2026-12-21 (week-arsenal-recovery SLICE-B; arsenal-gaps SLICE-B spec
instruments, definitions empty honest). This commission seats the
definition by the founder's own hand: Roadrunner = VPN + sandbox
AVD-as-hardware + VoIP. The prior NOT-SEATED disposition stands marked,
never vanished; it is superseded by definition, not by invention.

## I. The seats entire

| Seat | Label | Proof |
|---|---|---|
| Roadrunner VPN (Slice A) | **BUILT, dry-run** | X25519 (RFC 7748 vectors byte-exact), peer registry 10.93.0.0/24, wg-quick rendering, killswitch/DNS-leak rules text, fail-closed validator. Tests 24/24 re-run at integration. |
| Sandbox AVD-as-hardware (Slice B) | **BUILT, dry-run both net modes** | Hardware profile `roadrunner-hw/1`, QEMU argv construction, isolation refusals, AVD config.ini seat. Tests 24/24 re-run. Boot probe NOT-SEATED: no qemu-system-aarch64 on host, lift named. |
| Roadrunner VoIP (Slice C) | **BUILT, gate-first, dry-run** | SIP/SDP/RTP/G.711 implemented, owned-number registry, attestation ceilings. Tests 41/41 re-run. No live calls, no network imports in package (source-scan test). |
| Integration | **VERIFIED** | One address plan entire: VPN server/gateway 10.93.0.1, peers from .2, sandbox guest 10.93.0.10, VoIP bind/media inside 10.93.0.0/24 refused off-tunnel, SIP 5060 + RTP 10000–10019 hostfwd seats match trunk plan. 89/89 tests across three slices. |

Reasoning inline: 93 in the third octet is the Will's number seated in
the address plan itself (constructed tier, printed as such); the /24
keeps every Roadrunner seat inside one auditable subnet — tunnel, guest,
and voice share one coordinate system, so a leak is visible as an
address outside the plan.

## II. Slice A — the tunnel

WireGuard road, stdlib only. X25519 keypairs: vetted backend when
present, pure-Python RFC 7748 ladder otherwise — host verified
`cryptography` absent and no `wg` binary, so the ladder ran and is
labelled **not constant-time** in code and report; production keys
belong to `wg genkey` or a vetted backend. Registry allocates lowest
free address deterministically, refuses duplicate key/address/name.
Shared enrolment card carries public key only, by construction and
re-validation; no literal private key is seated in the repo. Killswitch
and DNS-leak guard render as nftables and iptables dry-run text —
SPEC until leak-tested on a live host, printed honest. Validator
refuses full-tunnel 0.0.0.0/0 without killswitch acknowledgement;
default client posture is split-tunnel. MTU computed by arithmetic
(underlay − 80).[^1][^2]

## III. Slice B — the sandbox, AVD as hardware

The Roadrunner is seated as a hardware profile, not a nickname:
`virt` machine, aarch64, 4 vCPU, 4096 MiB, accel **tcg** honest —
no `/dev/kvm` on this host, and the argv auditor refuses KVM claims.
Boot chain in law order: EDK2 firmware (staged, verified on disk) →
Linux 7.3 kernel Image (built, verified) → Android system image
**NOT-SEATED**, named placeholder, never faked. Virtio net/blk/rng/
serial; no balloon, because VoIP holds memory; no display, no monitor.
Deterministic MAC 52:54:00:2b:2e:3e under the QEMU OUI; guest
10.93.0.10 inside the VPN subnet, user-net wiring the guest *inside*
the tunnel address plan, tap mode dry-run with privilege not taken.
Isolation refuse-by-construction: 9p/virtfs, vfio, usb-host refused in
argv audit, each refusal with reasoning/proof/lift. AVD seat mints
`Roadrunner.avd/config.ini` from the same profile — profile↔config
agreement is a test; an invalid profile mints nothing.[^3]

Boot probe: NOT-SEATED. No `qemu-system-aarch64` anywhere on host
(all seats checked and printed). Lift: install qemu-system-arm or seat
the binary in `~/workspace/bin`; the probe then runs bounded TCG boot
and reports banner or timeout exactly. Android userspace additionally
needs a system image and, for speed, KVM hardware — boundaries named,
not argued around.

## IV. Slice C — the voice, and the caller-ID gate

SIP REGISTER/INVITE/ACK/BYE builders and strict parser, SDP offer
PCMU/PCMA/opus-seat, RFC 3550 RTP, G.711 mu-law and A-law implemented
with pinned vectors, jitter buffer that declares loss and never
fabricates samples. Trunk config renders with env-var credential seats
only — no password field exists to leak. Dry-run call plan:
gate → REGISTER → INVITE/SDP → RTP → tunnel path.

**The gate, with reasoning and proof (house law 2026-12-14).**
"Any number you want" seats lawful as: any number in the owned
registry. Reasoning: presenting a caller ID the caller does not own,
with intent to defraud, cause harm, or wrongfully obtain anything of
value, is prohibited by the Truth in Caller ID Act, 47 U.S.C.
§ 227(e); STIR/SHAKEN attestation (47 CFR Part 64, Subpart HH) grades
the carrier's knowledge of the caller's right to the number — A full,
B partial, C gateway. Proof in construction: the INVITE builder has
**no `from_number` parameter at all** (test-pinned); it accepts only
an Authorization token from the registry and copies caller ID from
that token. Registry proof types: carrier DID, provider-verified
caller ID, ported number; attestation ceilings enforced (verified-only
caps at B, C refused at the door, over-attestation refused); expired
or not-yet-valid proof refused fail-closed. Lift for any new number:
seat it in the registry with ownership proof — a DID he buys, a number
ported in, or a number verified with his provider — and it places
calls that same day. Emergency calling refused until E911 is seated;
+1 900 refused. That is the whole gate: ownership is the key, and the
key is his to cut for as many numbers as he owns.[^4][^5]

## V. Tabvla — weighings recomputed, reasoning inline

Ordinal bank, English native for English names; correspondence tier,
printed as such — a shared number is a bridge seat, never doctrine.

- ROADRUNNER **128** — ROAD 38 + RUNNER 90; the road and the one who
  runs it, compound seated entire.
- VPAN **53**, VPN **52** — delta is the A-seat, one letter, one unit;
  the prior spec-instrument weighing stands.
- TUNNEL **86**, WIREGUARD **106**, KILLSWITCH **126**, PEER **44**,
  KEY **41**.
- SANDBOX **79**, HARDWARE **78**, AVD **27** — sandbox and hardware
  flank-adjacent, the AVD seated between them as instrument.
- VOIP **62**, CALLER **51** = MARS 51 (51 Bank seat, reasoning: the
  caller stands at the guarded bank), SIP **44**, RTP **54** = VOICE 54,
  REGISTRY **121** = EQUATIONS, ATTESTATION **144** = FORTYFOUR,
  NUMBER **73** = LIVING 73, OWNED **61**, GATE **33**, TRUNK **84**,
  JITTER **82**.

## VI. Four-element test

Inputs: founder commission verbatim; prior NOT-SEATED seats; staged
EDK2 + kernel Image; host capability census (no wg, no qemu-system,
no /dev/kvm, python3.12).
Processes: three parallel slices, stdlib-only builds, fail-closed
validators, refusal-side tests first, integration re-run of all suites.
Outputs: VPN instrument, sandbox runner + hardware profile + AVD seat,
VoIP stack + owned-number registry, this MAGVS, plate, audit.json.
Tolerances: 89/89 tests; RFC vectors byte-exact; every boundary
labelled BUILT / SPEC / NOT-SEATED with lift; zero live network, zero
live calls, zero real keys or credentials seated.

## VII. House Arsenal seat (vigilance, ordered 2026-12-14)

Updates: fail-closed validator shape now spans tunnel, guest, and
voice — one refusal grammar entire. Synergies: shim-chamber isolation
law seats inside the sandbox argv auditor; QVANTVM-style
recompute-or-refuse builders; registry/attestation pattern joins the
dialpad and OSINT refusal validators. Gain-of-function candidates
named: PSK rotation, IPv6 ULA seat, `wg` backend detection, leak-test
harness, qemu seat + boot probe, SRTP keying, opus codec, E911 seat.
Empty seats honest: Wells/Dial/Familia drew nothing genuine here and
print empty rather than padded.

## VIII. Open seats — founder pen / lifts

Live tunnel endpoint and host; production key ceremony; qemu binary
seat; Android system image; SIP trunk account and his real owned
numbers into the registry; E911; ear verdict on first call. Each
reopens on its named lift plus his order.

[^1]: WireGuard protocol and wg-quick configuration form — wireguard.com; X25519 test vectors, RFC 7748 §5.2.
[^2]: Killswitch/DNS-leak posture: nftables/iptables output-policy-drop pattern, dry-run text only here.
[^3]: QEMU virt machine and virtio device seats; Android Virtual Device config.ini form.
[^4]: Truth in Caller ID Act, 47 U.S.C. § 227(e); FCC caller ID spoofing rules.
[^5]: STIR/SHAKEN caller ID authentication, 47 CFR Part 64 Subpart HH; attestation levels A/B/C.

## Colophon
Struck 2026-12-22 under the founder's commission. Authorship attributed
exclusively to Johnathan 'Qasparr' Monroe, ARR, Without Prejudice.
Method of Science. Aim of Religion.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights
Reserved, Without Prejudice. Right of claim hereby reserved and coined under
the authority of the Living Man.

93 — Live, Love, and let Love, Live.
