#!/usr/bin/env python3
# =====================================================================
# ATTESTATION RECORD — verifier-side record validator (spec seat)
# "Do what thou wilt shall be the whole of the Law."
# XXI day of December, Dies Lunae, Sol in Sagittario, Anno V:xii e.n.
# (2026 e.v.)  93
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism: Method of Science, Aim of Religion.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
# Rights Reserved, Without Prejudice. Right of claim hereby reserved
# and coined under the authority of the Living Man.
# =====================================================================
# MECHANISM: validates the SHAPE and honesty of an attestation record
# before any verifier trusts it: challenge binding (record challenge
# must equal the verifier-issued challenge, hex, >=16 bytes), security
# level read-not-assumed, verified-boot state, key algorithm seat.
# A16-specific honesty: this unit has NO StrongBox (keystore-client
# design) — a StrongBox claim for SM-S166V parts as false; software
# level claiming hardware parts; private-key material in a record
# refuses outright. This validates records; it does NOT verify a
# certificate chain — that verdict belongs to the verifier/Samsung
# Attestation Server, never to this module's say-so.
# DOCTRINE: read attestation, never forge it. ATTESTATION=144 ordinal
# (12^2, DERIVED); KEYSTORE=118; TEEGRIS=83.
# 93 — Live, Love, and let Love, Live.
# =====================================================================
import re, hashlib, json
from a16_gate import GateRefusal

LEVELS={"software","tee","strongbox"}; BOOT={"verified","self_signed","unverified","failed"}
FORBIDDEN={"private_key","privatekey","key_material","seed","kpe_key","license_key"}

def validate_record(rec, issued_challenge_hex):
    bad=FORBIDDEN & {k.lower() for k in rec}
    if bad: raise GateRefusal("attestation",f"forbidden field(s) {sorted(bad)} in record",
        "private keys never leave the TEE; license keys never stored/printed","resubmit public record only")
    ch=str(rec.get("challenge","")).lower()
    if not re.fullmatch(r"[0-9a-f]{32,}",ch) or len(ch)%2:
        raise GateRefusal("attestation","challenge not >=16-byte hex","challenge-binding spec","verifier issues fresh challenge")
    if ch!=str(issued_challenge_hex).lower():
        raise GateRefusal("attestation","challenge mismatch — replay or wrong session","challenge seated at mint (PqvtpmKeystoreClient design)","fresh challenge, fresh mint")
    level=str(rec.get("security_level","")).lower()
    if level not in LEVELS: raise GateRefusal("attestation",f"security_level {level!r} unknown — read, never assumed","keystore-client law","report the level the device returns")
    if rec.get("model")=="SM-S166V" and level=="strongbox":
        raise GateRefusal("attestation","StrongBox claimed for SM-S166V, which has none","keystore-client: StrongBox not requested — this unit has none","correct the record; TEE is the honest seat")
    if level=="software" and rec.get("hardware_backed"):
        raise GateRefusal("attestation","software level claiming hardware_backed","stand-in honesty law (bench records name themselves)","label the stand-in a stand-in")
    boot=str(rec.get("verified_boot_state","")).lower()
    if boot not in BOOT: raise GateRefusal("attestation",f"verified_boot_state {boot!r} unknown","record spec","read from attestation extension")
    if boot in ("unverified","failed"):
        raise GateRefusal("attestation",f"verified boot {boot} — Vault road does not enroll","AVB trust seat; dev state marked, never spoofed","stock verified build, or mark dev seat openly")
    if str(rec.get("key_algorithm","")).upper() not in ("EC","RSA","ED25519"):
        raise GateRefusal("attestation","key_algorithm seat missing/unknown","record spec (EC P-256 is the client seat)","report minted algorithm")
    digest=hashlib.sha256(json.dumps(rec,sort_keys=True).encode()).hexdigest()
    return {"verdict":"RECORD-HOLDS","security_level":level,"verified_boot_state":boot,
            "record_sha256":digest,"chain_verdict":"NOT-SEATED here — verifier/Samsung server seat",
            "hardware_claim": level in ("tee","strongbox")}
