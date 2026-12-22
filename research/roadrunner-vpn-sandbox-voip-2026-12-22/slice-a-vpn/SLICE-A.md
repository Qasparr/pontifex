# ROADRUNNER VPN — SLICE A
## A Scientific Illuminist treatment of the WireGuard seat of Roadrunner

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XXII day of December, Dies Martis, Sol in Capricorn,
Anno V:xii e.n. (2026 e.v.) — Tuesday 2026-12-22, America/Detroit

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved and
coined under the authority of the Living Man.

Founder's defining order, 2026-12-22 04:13 EST, verbatim: "Roadrunner
vpn implementation but we need to create a sandbox that can run the AVD
of the Roadrunner AS hardware. And place calls using any number you
want it to use voip". Roadrunner/VPAN stood NOT-SEATED before this
order; the founder has now seated the definition: **Roadrunner = VPN +
sandbox AVD-as-hardware + VoIP**. This slice builds the VPN seat only.
The AVD-as-hardware and VoIP seats are sibling slices; nothing here
claims them.

---

## I. What was built (BUILT, measured)

`roadrunner_vpn.py` (stdlib-only Python 3.12) and
`test_roadrunner_vpn.py` — **24 tests, 24 passed, 0 failed** (0.092 s,
`python3 -m unittest -v`, run 2026-12-22 on this host):

| Seat | Built | Proof |
|---|---|---|
| X25519 keypairs | `cryptography` backend when present; pure-Python RFC 7748 ladder otherwise (host of record: module absent, so pure-Python ran) | RFC 7748 §5.2 vectors 1, 2, and iterated-1 pass byte-exact; clamp shape; shared-secret agreement; private key redacted in `repr` |
| Peer registry | enrol/remove, deterministic lowest-free allocation on **10.93.0.0/24** (server 10.93.0.1, first peer 10.93.0.2) | allocation, removal-frees-address, duplicate key/address/name refusals |
| Config rendering | wg-quick server + client + public-only shared enrolment card | renders validate clean; server config holds exactly one private key (its own); shared card holds none, by construction and by re-validation |
| Killswitch + DNS-leak guard | nftables and iptables text, output policy drop, DNS/DoT only via tunnel to 10.93.0.1 | policy-drop and port-53/853 guard lines asserted in tests; text labelled DRY-RUN |
| MTU / keepalive seats | MTU computed (underlay − 80 B worst-case WG overhead; 1500 → 1420, PPPoE 1492 → 1412); keepalive default 25 s | arithmetic + refusal tests |
| Fail-closed validator | refuses: 0.0.0.0/0 or ::/0 without killswitch acknowledgement; duplicate public keys; duplicate /32 addresses; private key in a shared config; ≠1 private key in server/client; malformed keys/CIDR/endpoint/DNS/MTU/keepalive | each refusal has a named test; every error carries its reasoning inline |

Default client posture is **split-tunnel** (AllowedIPs = 10.93.0.0/24).
Full tunnel is available only through the explicit `killswitch_ack`
seat. No real private key is seated anywhere in these files — test keys
are RFC 7748 published vectors or minted ephemeral in-process, marked
as such; a grep for a literal `PrivateKey = <base64>` returns nothing.

## II. Boundary labels (SPEC / NOT-SEATED — printed, not hidden)

- **No tunnel was opened.** Host verified 2026-12-22: no `wg`/`wg-quick`
  binary, no `/dev/kvm`, egress proxied. This slice renders and
  validates; it applies nothing. A rendered killswitch is a SPEC until
  a target host applies it and a leak test measures it.
- **Pure-Python X25519 is not constant-time.** It is a teaching and
  config-minting instrument. Production keys belong to `wg genkey` or
  the `cryptography` backend; the module prefers that backend
  automatically when present and prints which backend ran.
- **DNS resolver at 10.93.0.1 is a seat, not a server.** No resolver is
  built in this slice; the address is reserved so the AVD/VoIP slices
  inherit a fixed resolver coordinate.
- **DoH boundary:** DNS-over-HTTPS on port 443 cannot be closed by port
  rules. The killswitch closes 53/853 outside the tunnel; DoH needs
  browser/app resolver policy. Named here so no one mistakes the guard
  for total.
- **Endpoint is a placeholder** (`example.invalid` in tests,
  `<ENDPOINT_IP>` in firewall text, RFC 5737 TEST-NET-3 in test
  fixtures). Seating a real endpoint is the founder's deployment act.
- **IPv6 inside the tunnel: NOT-SEATED.** The validator already refuses
  `::/0` without acknowledgement, but no ULA allocation seat is built.
- **VoIP caller-number seat belongs to the VoIP slice.** Flagged for
  that slice, not decided here: presenting arbitrary caller numbers
  runs into carrier attestation (STIR/SHAKEN) and truth-in-caller-ID
  law; the lawful road (numbers the house owns/controls, or a carrier
  product that permits presentation) must be seated there with proof,
  per house gate law.

## III. Four-element content test

- **Inputs:** peer name + public key (or ephemeral keypair minted
  in-process); optional fixed tunnel address; endpoint host:port;
  AllowedIPs; DNS list; underlay MTU; killswitch acknowledgement flag.
- **Processes:** RFC 7748 X25519 (clamp → ladder → base64); lowest-free
  allocation on 10.93.0.0/24; wg-quick rendering; nftables/iptables
  killswitch rendering; fail-closed validation of every rendered text
  before it is returned.
- **Outputs:** server config, client config, shared enrolment card
  (public only), killswitch text in two firewall dialects, or a
  `ValidationError` listing every refusal reason. Nothing is written to
  disk, applied to an interface, or sent anywhere by this module.
- **Tolerances:** keys exactly 32 bytes base64; MTU 576–9000 (computed
  seat 1420 on 1500 underlay); keepalive 0–300 s (seat 25); ports
  1–65535 (seat 51820); addresses inside 10.93.0.0/24 excluding
  network/broadcast/server; zero tolerance — not a warning — for
  duplicate keys, duplicate /32s, private material in shared text, and
  unacknowledged full tunnel.

## IV. TABVLA weighings, recomputed

Ordinal bank (A=1 … Z=26), each word in its own tongue (English),
recomputed 2026-12-22 by script, reasoning inline. Correspondence
tier: these weighings seat the vocabulary; they prove nothing about
whether a tunnel carries traffic — the tests in §I do that work.

| Word | Weighing | Sum | Reasoning |
|---|---|---|---|
| ROADRUNNER | 18+15+1+4+18+21+14+14+5+18 | **128** | ROAD 38 + RUNNER 90; the founder's coinage, confirmed against the brief's 128 |
| VPAN | 22+16+1+14 | **53** | the prior NOT-SEATED form, confirmed; VPAN − VPN = 1, the A-seat — the anchor letter is exactly the difference between the old seat and the protocol's name |
| VPN | 22+16+14 | **52** | the protocol class Roadrunner now implements |
| TUNNEL | 20+21+14+14+5+12 | **86** | what WireGuard builds; split by default, full only by signed ack |
| WIREGUARD | 23+9+18+5+7+21+1+18+4 | **106** | the chosen mechanism — one protocol, small surface, cryptokey routing |
| KILLSWITCH | 11+9+12+12+19+23+9+20+3+8 | **126** | two below ROADRUNNER 128: the guard sits just under the thing it guards |
| SANDBOX | 19+1+14+4+2+15+24 | **79** | sibling slice's seat, weighed here for the family table |
| VOIP | 22+15+9+16 | **62** | sibling slice's seat; see the caller-number flag in §II |
| AVD | 1+22+4 | **27** | the hardware-that-is-software seat |
| HARDWARE | 8+1+18+4+23+1+18+5 | **78** | one below SANDBOX 79 — the sandbox stands in for the hardware, adjacent seat |
| PEER | 16+5+5+18 | **44** | registry unit; duplicates refused |
| KEY | 11+5+25 | **41** | X25519 seat; private half never shared |

## V. House Arsenal seat

Per standing order (2026-12-14), every audit carries an Arsenal seat —
updates, synergies, gain-of-function found in the work, or an honest
empty seat. This slice's yield:

- **Vestigator (proof):** the fail-closed validator is a reusable
  instrument — the AVD and VoIP slices should inherit its shape
  (refuse-by-default, every refusal reasoned) for their own configs,
  especially SIP credentials and caller-ID presentation.
- **Calibration:** RFC 7748 vectors seat the X25519 implementation the
  way the denunciation tables seat a tongue — published vectors, byte-
  exact, re-runnable by anyone. Any future backend swap must pass the
  same three vectors before it is called equivalent.
- **Kit:** the shared-enrolment-card pattern (public material only, by
  construction *and* by re-validation) is a general house pattern for
  handing any peer/device its seat without handing it a secret.
- **Dial:** MTU-by-arithmetic (`recommend_mtu`) generalizes — computed
  seats over copied constants, wherever an underlay can change.
- **Familia:** peer naming (`avd-01`, …) gives the AVD slice its
  enrolment vocabulary on the same /24 the VoIP slice will register
  against; one address plan for the whole Roadrunner family.
- **Gain-of-function candidates, NOT built here:** preshared-key
  rotation seat; IPv6 ULA allocation; `wg`-binary backend detection;
  leak-test harness for the day a host can apply the killswitch.
  Named so the next strike starts from a map, not a blank.

## VI. How to run

```sh
cd slice-a-vpn
python3 -m unittest -v     # 24 tests
python3 roadrunner_vpn.py  # redacted dry-run demo; ephemeral keys only
```

No push, no announce was performed for this slice, per orders.

---

### Table of Authorities (condensed)

- RFC 7748, *Elliptic Curves for Security* — X25519 definition, clamping,
  §5.2 test vectors used in §I.
- RFC 1918 — private address space; 10.93.0.0/24 sits inside 10.0.0.0/8.
- RFC 5737 — TEST-NET-3 (203.0.113.0/24), documentation addresses in tests.
- WireGuard protocol (Donenfeld) — cryptokey routing, AllowedIPs
  semantics, wg-quick config form; duplicate-AllowedIP hazard in §I.
- House law: SP-ARR-001 v1.2 / EE-ARR-FR 1.2 (invocation above);
  gate-with-reasoning-and-proof (2026-12-14); Arsenal vigilance
  (2026-12-14); reasoning rides with every assignment (2026-10-18).

Colophon: generated 2026-12-22 as Slice A of the Roadrunner build.
Authorship exclusively Johnathan 'Qasparr' Monroe, ARR, Without
Prejudice. Method of Science. Aim of Religion.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved and
coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
