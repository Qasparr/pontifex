#!/usr/bin/env python3
# =====================================================================
# KNOX SEAT — SDK seat checker + license-key redaction validator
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
# MECHANISM: Python mirror of knox-ndk-toolbox/sdk-seat/verify-seat.sh
# semantics — opens only archive TABLES OF CONTENTS (zip namelist),
# asks whether com/samsung/android/knox/EnterpriseDeviceManager is
# inside. Verdicts SEAT-OK / SEAT-INCOMPLETE / ACCOUNT-GATED; the
# gate is a result, not a failure. No stubbed Samsung classes, ever:
# a forged class in a test archive is labelled test data, and this
# checker still only reports presence, never authenticity.
# DOCTRINE: Knox SDK comes through Samsung's own door (Knox Partner
# Program) under Samsung's license, founder's account, founder's key.
# The KPE key is an input at runtime: never stored, never printed —
# redact() proves a log line carries length only.
# 93 — Live, Love, and let Love, Live.
# =====================================================================
import zipfile, re
from pathlib import Path
from a16_gate import GateRefusal

LOAD_BEARING="com/samsung/android/knox/EnterpriseDeviceManager"
DOOR=["Enroll in Knox Partner Program (partner.samsungknox.com)",
      "Knox Developers -> SDK Tools -> SDK Downloads; accept SDK Agreement",
      "Generate KPE license key in portal (never written to repo)",
      "Lay archives under knox-ndk-toolbox/vendor/samsung/ (git-ignored), re-run seat check"]

def check_seat(seat_dir):
    d=Path(seat_dir)
    archives=sorted(p for p in d.glob("*") if p.suffix.lower() in (".jar",".aar")) if d.is_dir() else []
    if not archives:
        return {"verdict":"ACCOUNT-GATED","exit":3,"archives":[],"door":DOOR,
                "reasoning":"seat unfilled; SDK is Samsung's, distributed under its license",
                "proof":"sdk-seat/README.md gate of record","lift":"founder's Samsung account through the printed door"}
    found=[]
    for a in archives:
        try:
            with zipfile.ZipFile(a) as z: names=z.namelist()
        except zipfile.BadZipFile:
            return {"verdict":"SEAT-INCOMPLETE","exit":3,"archives":[a.name],"reasoning":f"{a.name} not a readable archive","proof":"table-of-contents read failed","lift":"re-download through Samsung's door"}
        if any(n.startswith(LOAD_BEARING) for n in names): found.append(a.name)
    if found: return {"verdict":"SEAT-OK","exit":0,"archives":found,"load_bearing":LOAD_BEARING,
                      "note":"presence only — authenticity is Samsung's signature seat, not this checker's"}
    return {"verdict":"SEAT-INCOMPLETE","exit":3,"archives":[a.name for a in archives],
            "reasoning":"archives present, load-bearing class absent","proof":"namelist read","lift":"correct SDK package through Samsung's door"}

def redact_key_line(line, key):
    """Prove a log line does not carry the key; return length-only form."""
    if key and key in line:
        raise GateRefusal("redact","license key present in log line","KnoxLicenseActivator law: length only, never printed","scrub the log; rotate key if it left the device")
    return re.sub(r"(key_len=)\d+",r"\g<1><n>",line)
