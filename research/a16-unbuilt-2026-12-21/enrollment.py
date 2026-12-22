#!/usr/bin/env python3
# =====================================================================
# ENROLLMENT — the join: identity + mouth plan + attestation + seat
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
# MECHANISM: one fail-closed verdict over the four seats. Identity
# and attestation-record must HOLD; mouth plan is dry-run data (apply
# is founder's hand); Knox seat may be ACCOUNT-GATED without parting
# the platform road — the gate is named in the verdict, never hidden,
# and Knox-room claims refuse while gated. Unknown seat = parted.
# DOCTRINE: block the mouth, not the Vault; no root; fuse untouched.
# 93 — Live, Love, and let Love, Live.
# =====================================================================
from a16_gate import validate_identity, GateRefusal
from mouth_plan import load_manifest, make_plan
from attestation_record import validate_record
from knox_seat import check_seat

def enroll(identity, attestation, issued_challenge_hex, seat_dir,
           present=None, include_review=False, claim_knox_room=False):
    ident=validate_identity(identity)                       # raises on parting
    att=validate_record({**attestation,"model":identity.get("model")}, issued_challenge_hex)
    plan=make_plan(load_manifest(), present=present, include_review=include_review)
    seat=check_seat(seat_dir)
    if claim_knox_room and seat["verdict"]!="SEAT-OK":
        raise GateRefusal("enroll","Knox-room claim while seat is "+seat["verdict"],
            "no stubbed Samsung classes; gate printed, never circumvented",
            "founder's Samsung account + seated JAR (knox_seat.DOOR)")
    return {"verdict":"ENROLLABLE-PLATFORM-ROAD","identity":ident,"attestation":att,
            "mouth_plan":{"mode":plan["mode"],"count":plan["count"],"apply":plan["apply"]},
            "knox_seat":seat["verdict"],"root":"refused","knox_fuse":"untouched",
            "device_act":"none — verdict only; every device act is the founder's hand"}
