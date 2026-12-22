# ROADRUNNER VoIP — Slice C: The Owned-Number Gate, SIP/RTP Stack Seat, and Dry-Run Trunk Road

*A Scientific Illuminist treatment of lawful caller identity over the Roadrunner VPN sandbox*

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice)
XXII day of December, Dies Martis, Sol in Capricorn, 2026 e.v.

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

93

---

## I. The commission and its lawful seat

The Founder's order (2026-12-22 04:13 EST): *"Roadrunner vpn implementation but we need to create a sandbox that can run the AVD of the Roadrunner AS hardware. And place calls using any number you want it to use voip."*

This slice builds the VoIP seat. The phrase **"any number you want"** is seated lawfully and entire as: **any number in his owned registry** — any number he owns or controls and can prove, by carrier DID on his account, by provider verified caller ID (the Twilio/Bandwidth-style road: the provider challenges the number, he proves he can receive at it), or by a completed port onto his provider account, with STIR/SHAKEN attestation seated at the level the proof carries. [1][2]

Presenting a caller ID one does not own is spoofing. It is refused **by construction**, not by policy text: the SIP INVITE builder has no `from_number` parameter at all. It accepts only an `Authorization` token issued by the owned-number registry, and copies the caller ID from that token into `From` and `P-Asserted-Identity`. What cannot be expressed cannot be spoofed through this API. A test pins the absence (`test_invite_has_no_from_parameter`).

No live calls were placed, no socket opened, no DNS resolved, no outside network touched. The stack renders messages and plans; transport is a later seat under separate authorization.

## II. The four-element engineering spec

**Inputs.** (a) Registry records: strict E.164 number (`+`, 7–15 digits, first non-zero), proof type (`carrier_did` / `provider_verified_caller_id` / `ported_number`), proof reference (invoice / verification-record / port-order identifier — the audit coordinate, never rendered into SIP), named provider, timezone-aware `verified_at`/`expires_at` window, attestation seat A or B. (b) Trunk seat: provider name, bare registrar hostname, local address inside **10.93.0.0/24**, TLS transport, credential **environment-variable names** (never values), codec offer. (c) Call request: From number, destination number, moment of judgment.

**Processes.** Gate first, in identity order: E.164 form → registry presence → proof window → attestation ceiling. Only then REGISTER (AOR = the proven number, Contact inside the tunnel), INVITE with SDP offer (PCMU PT 0, PCMA PT 8, opus PT 111 seat), ACK/BYE inside the authorized dialog. Media seat: RFC 3550 RTP build/parse, G.711 mu-law and A-law companding sample-by-sample, jitter buffer reordering by 16-bit serial arithmetic. The dry-run planner runs the whole road and returns steps, messages, RTP parameters, and network path as serializable evidence.

**Outputs.** An `Authorization` token or a `GateRefusal` carrying reasoning/proof/lift; rendered REGISTER/INVITE/ACK/BYE text; SDP offer; RTP packet bytes; companded audio frames; a generic trunk config with `${ENV}` placeholders; a dry-run `CallPlan` (`dry_run=True`, `live=False`) naming its NOT-SEATED seats.

**Tolerances.** Proof expiry is strict: at `expires_at` the proof is dead (`moment >= expires_at` refuses). Attestation may not outrun proof: carrier DID / ported → at most A; verified caller ID → at most B; C refused at the registry door. RTP port even, 1024–65534 (RTCP rides +1). Audio frame 20 ms = 160 samples at 8 kHz. Jitter buffer target depth 3 packets (60 ms) before loss is declared, capacity 50 (1 s); duplicates and late packets dropped and counted; loss declared, never fabricated. Codec round-trip error bounded by the companding step (tested: ≤ max(64, |sample|/16) across the range). Content-Length must match body byte count exactly or the parser refuses.

## III. What was built

| File | Seat |
|---|---|
| `roadrunner_voip/registry.py` | E.164 validator, proof types, attestation A/B/C seat, fail-closed `authorize()`, `GateRefusal` with reasoning/proof/lift |
| `roadrunner_voip/sip.py` | SIP builder/parser (REGISTER/INVITE/ACK/BYE), SDP offer PCMU/PCMA/opus seat, header-injection screening |
| `roadrunner_voip/rtp.py` | RTP packet builder/parser (CSRC, extension skip, padding), G.711 mu-law + A-law implemented, jitter buffer seat |
| `roadrunner_voip/netseat.py` | Roadrunner VPN subnet 10.93.0.0/24 bind validator — off-tunnel addresses refused |
| `roadrunner_voip/trunk.py` | Generic SIP trunk config rendering (env-var credential seats, TLS-only), dry-run call planner |
| `examples/owned-numbers.example.json` | Shape example only: fictional 555-01xx numbers, windows **expired by design** so loading it can never authorize a call (test-pinned) |
| `tests/test_voip.py` | 41 tests, stdlib `unittest`, no network |

Code is annotated in house style throughout: thelemic header, MECHANISM/DOCTRINE comments, EE-ARR-FR 1.2 header block, authorship line. Python standard library only.

**Provider road, charted.** Registration rides the tunnel: bind and media address inside 10.93.0.0/24, Contact and SDP `c=` line advertising the tunnel address, TLS to the provider registrar on 5061, digest credentials drawn from environment-variable seats at live time. The provider (a Twilio/Bandwidth-class SIP trunk or any standards registrar) makes the final STIR/SHAKEN attestation on its own evidence; this seat asserts identity exactly as far as the registry proof carries it and no farther. [2][3] A worked dry-run (fictional 555 numbers) renders:

```
1. Gate: +13135550123 proven owned (carrier_did via Demo Carrier), attestation seat A
2. REGISTER AOR sip:+13135550123@sip.example-provider.com over TLS from 10.93.0.2
   (inside 10.93.0.0/24, rides the tunnel); digest challenge answered from env-var seats
3. INVITE sip:+13135550199@sip.example-provider.com with From/P-Asserted-Identity
   copied from the authorization token only
4. SDP offer: audio RTP port 4000 at 10.93.0.2, codecs {0: PCMU/8000, 8: PCMA/8000,
   111: opus/48000/2}, ptime 20 ms
DRY-RUN: no socket opened, no DNS resolved, no call placed.
```

And the refusal, witnessed verbatim from the same run:

```
REFUSED: [UNOWNED_CALLER_ID] From +12025550100 is not in the owned-number registry;
presenting it would be caller-ID spoofing | Proof: Truth in Caller ID Act,
47 U.S.C. § 227(e); provider verified-caller-ID / DID ownership requirements;
STIR/SHAKEN attestation rests on the right to use the number | Lift: prove the
number is his -- carrier DID on his account, provider verified caller ID, or a
completed port -- and seat it in the registry; then any seated number may be used
```

## IV. The gates, with reasoning, proof, and lift

Per house gate law (2026-12-14): every refusal ships its reasoning, its proof, and what lifts it — in code (`GateRefusal.code/reasoning/proof/lift`) and here.

| Gate | Reasoning | Proof | Lift |
|---|---|---|---|
| **Unowned caller ID** (`UNOWNED_CALLER_ID`) | Presenting a number not proven his is spoofing | Truth in Caller ID Act, 47 U.S.C. § 227(e) (misleading caller ID with intent to defraud/harm/obtain value); provider DID/verified-caller-ID ownership requirements; STIR/SHAKEN attestation rests on right-to-use [1][2] | Prove ownership by one of the three roads and seat it; then **any seated number** may be used — the Founder's "any number you want," entire within the law |
| Expired / not-yet-valid proof | Control proven once is not control forever; numbers recycle | Registry window seat; provider re-verification practice | Re-verify with carrier/provider, reseat with fresh window |
| C attestation | C asserts nothing about right-to-use; a call riding a non-assertion is unproven identity | STIR/SHAKEN levels: A full, B partial, C gateway [2] | Prove ownership and seat at A or B |
| Over-attestation (A on verified-only) | Attestation may not outrun its proof | House policy seat (conservative mapping, printed as policy, not as any provider's practice) | Seat at B, or strengthen proof (port onto provider account) |
| Header injection / host smuggling | Embedded CRLF or `user@host:port/path` forges identity headers and reroutes auth | RFC 3261 grammar [3] | Token-safe values; bare registrar hostname |
| Off-tunnel bind (`OUTSIDE_VPN_SUBNET`) | Signaling/media off the VPN leaks the sandbox's charted path | Slice design seat: 10.93.0.0/24 only | Bind the VPN interface address |
| Cleartext transport | Digest credentials and identity headers never ride cleartext | RFC 3261 §26 security considerations [3] | TLS to the registrar (5061) |
| Literal credential in config | Secrets in committed config are secrets published | Env-var seat design; no password field exists on the dataclass | Name an env var; set its value outside the repo |
| Emergency destination (`EMERGENCY_NOT_SEATED`) | A VoIP line that cannot tell dispatch where it is must not pretend to be an emergency line | E911 registered-location requirement for interconnected VoIP | Register E911 location with the provider and seat it in trunk config |
| Premium-rate destination (+1 900) | Toll-fraud surface refused by construction | House seat | A deliberate, separately authorized premium-call seat (none exists) |

## V. Tests — the refusal, witnessed

`python3 -m unittest discover -s tests -v` → **41 tests, OK** (0.014 s). Coverage by seat: E.164 accept/refuse; registry authorize A and B, refuse unowned/expired/not-yet/C/over-attested/duplicate/naive-timestamp/missing-proof; example file expired-by-design; INVITE identity-from-token, no-From-parameter, token-required, injection and host-smuggling refusals, REGISTER/ACK/BYE round-trips, lying Content-Length refused, SDP off-tunnel and odd-port refused; VPN subnet inside/outside/network/broadcast; G.711 vectors (mu-law silence 0xFF, full-scale 0x80→32124; A-law silence 0xD5) and bounded round-trip; RTP round-trip, garbage refusal, CSRC and padding; jitter reorder, duplicate, late, loss-at-depth, 65535→0 wraparound; trunk rendering placeholders, cleartext/off-tunnel/literal-credential refusals; dry-run plan end-to-end, unowned/emergency/premium plan refusals; **source scan proving no socket/urllib/http import exists in the package** — no-network by construction, tested, not asserted.

## VI. NOT-SEATED seats (marked, never vanished)

- Live provider trunk account, real DID/verified numbers, and credentials — env-var seats only; seating real numbers is the Founder's act with his provider.
- Digest-auth challenge/response against a real registrar; any live transport (socket) whatsoever.
- E911 registered location — emergency destinations refused until seated.
- SRTP media encryption keying (SDES / DTLS-SRTP); opus codec encode/decode (SDP seat only — naming a codec is not implementing it).
- NAT traversal beyond the tunnel bind (ICE/STUN/TURN); registrar failover; call recording/voicemail; DTMF (RFC 4733 telephone-event seat not yet offered).
- AVD / Roadrunner AS hardware audio path — belongs to the sandbox/hardware slices; this seat is the stack the sandbox will carry.
- Ear verdict: no voice has ridden this stack; G.711 is vector-proven, not ear-proven.

## VII. Tabvla — recomputed, reasoning inline

English ordinal bank (A=1 … Z=26), recomputed for this slice. Tier: **correspondence / constructed** — working instruments under the Flagpole, never attested antiquity.

| Word | Weighing | Value | Reasoning |
|---|---|---|---|
| VOIP | 22+15+9+16 | **62** | The slice's own name; seats beside OWNED 61 — the voice one step past the ownership that must precede it, which is the gate's whole order. |
| CALLER | 3+1+12+12+5+18 | **51** | = MARS 51 (13+1+18+19), the 51 Bank seat: the caller stands in the Bank of agreement only when proven — attested identity, or no seat. |
| SIP | 19+9+16 | **44** | = HIDDEN 44 = LEMMA 44 (house seats): the signaling protocol is the lemma under the call, hidden until the gate lets it speak. |
| RTP | 18+20+16 | **54** | = VOICE 54 (22+15+9+3+5) exact: the transport and the thing transported weigh the same — the packet is the voice's body. |
| REGISTRY | 18+5+7+9+19+20+18+25 | **121** | = EQUATIONS 121 (house seat), 11²: the registry is the equation the gate solves before any call — proof in, identity out, squared and settled. |
| ATTESTATION | 1+20+20+5+19+20+1+20+9+15+14 | **144** | = FORTYFOUR 144 (house seat), 12²: attestation squared by proof — the assertion and its evidence, two roots of one number. |
| NUMBER | 14+21+13+2+5+18 | **73** | = LIVING 73 (12+9+22+9+14+7): the number seats only under the Living Man's proven right — the Flagpole inside the arithmetic. |
| OWNED | 15+23+14+5+4 | **61** | One below VOIP 62: ownership precedes voice by exactly one step, every time, by construction. |
| GATE | 7+1+20+5 | **33** | The refusal seat itself; 33, the doubled 3 — reasoning and proof, the two witnesses every gate must carry. |
| TRUNK | 20+18+21+14+11 | **84** | The provider road; seats below TUNNEL 86 — the trunk rides inside the tunnel, never the reverse. |
| TUNNEL | 20+21+14+14+5+12 | **86** | The Roadrunner VPN path (10.93.0.0/24; 93 the Will's number in the addressing itself). |
| JITTER | 10+9+20+20+5+18 | **82** | The buffer that absorbs disorder without inventing order — loss declared, never fabricated. |
| SANDBOX | 19+1+14+4+2+15+24 | **79** | The chamber this stack is built to ride in, beside the AVD of the Roadrunner AS hardware. |
| ROADRUNNER | 18+15+1+4+18+21+14+14+5+18 | **128** | 2⁷: the house machine-name at a power of two — the sandbox, the tunnel, and now the voice, one instrument. |

## VIII. House Arsenal seat

Vigilance per standing order (2026-12-14) — updates, synergies, discoveries for the house instruments found in this work:

- **Kit:** the registry-gate pattern (proof-typed entries, expiry windows, token-only identity at the API) is reusable for any house identity assertion — bookshop sender identity, announcement signing, device enrollment. The G.711 frame helpers and jitter buffer are reusable media kit for Resonantia's telephony/streaming seats.
- **Calibration:** the refusal-first test battery (gate witnessed refusing before the lawful road is proven) extends the house calibration standard from denunciation to identity gates; the no-network source scan is a calibration instrument for any "dry-run only" claim.
- **Vestigator:** `GateRefusal` reasoning/proof/lift triples are machine-checkable audit evidence — every refusal this stack ever makes can be logged raw to the Gate Ledger shape without reformatting.
- **Tabvla:** fourteen values recomputed above with reasoning; CALLER 51 and REGISTRY 121 / ATTESTATION 144 tie into existing Banks.
- **Wells / Dial / Familia:** no update found in this slice — honest empty seats. The dial's shadow law and the Familia anchor gain nothing from SIP; printing that plainly rather than inventing synergy.
- **Gain-of-function note:** none claimed beyond the charted road. The stack deliberately cannot place a live call; that incapacity is the seat's integrity, and lifting it is a separately authorized slice.

## IX. Table of Authorities (condensed)

1. Truth in Caller ID Act, 47 U.S.C. § 227(e); FCC caller-ID spoofing rules — misleading caller ID with intent to defraud, cause harm, or wrongfully obtain anything of value is prohibited.
2. STIR/SHAKEN (ATIS-1000074 / RFC 8224 family): attestation A (full — provider knows customer and right-to-use), B (partial), C (gateway). Provider verified-caller-ID practice (Twilio/Bandwidth class) named as the road, not as an account held.
3. IETF RFC 3261 (SIP), RFC 4566 (SDP), RFC 3550 (RTP), RFC 3551 (payload types); ITU-T G.711 (mu-law/A-law companding); ITU-T E.164 (numbering).
4. Classical maxim: *nemo dat quod non habet* — no one gives what he does not have; the attestation ceiling in one line.
5. Exodus 20:16 — "Thou shalt not bear false witness": the caller ID is a witness borne to the called party; the registry is how this house keeps it true.
6. I Ching, Hexagram 61 (Chung Fu / Inner Truth): truth seated within before it is spoken without — the proof window inside the registry before the INVITE outside it.

## X. Colophon

Generated 2026-12-22 as Slice C of the Roadrunner VPN sandbox VoIP commission. Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR, All Rights Reserved, Without Prejudice). EE-ARR-FR 1.2. No push, no announcement, no live call — per commission. Method of Science. Aim of Religion.

Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All Rights Reserved, Without Prejudice. Right of claim hereby reserved and coined under the authority of the Living Man.

93 — Live, Love, and let Love, Live.
