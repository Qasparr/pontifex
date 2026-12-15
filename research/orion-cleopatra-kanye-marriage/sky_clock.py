# 93
# "Method of Science, Aim of Religion."
# XV day of December, Dies Martis, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# Scientific Illuminism — Enterprise, Educational, Research & Development
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
"""SKY_CLOCK — Module 01: external time anchor, hash-signed audit entries.

DOCTRINE: chain MEASURE -> SIGN -> VERIFY. The external anchor is a
supplied timestamp plus a Thelemic face supplied AS INPUT DATA with
provenance. Stdlib code must NOT fake DE421: a face computed here by
low_precision_solar_longitude() is labeled LOW-PRECISION, never DE421.
A supplied DE421 face keeps its provenance string byte-exact.
MECHANISM: SHA-256 over canonical JSON; each entry chains prev_hash.
Tampering with any field breaks VERIFY at that coordinate.
"""
import hashlib
import json
import math
from dataclasses import dataclass, field
from datetime import datetime, timezone

GENESIS = "0" * 64


@dataclass
class ThelemicFace:
    """Input data, not computed authority. provenance names its source,
    e.g. 'DE421 via doctrine_date.py' or 'LOW-PRECISION stdlib approx'."""
    sol_longitude_deg: float
    provenance: str
    dies: str = ""
    anno: str = ""


def low_precision_solar_longitude(dt):
    """MECHANISM: NOAA-style low-precision apparent solar longitude.
    Accuracy ~0.01-0.05 deg class. DOCTRINE: this is NOT DE421 and is
    never printed as DE421 (Inquiry I-11)."""
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    jd = dt.timestamp() / 86400.0 + 2440587.5
    n = jd - 2451545.0
    mean_long = (280.460 + 0.9856474 * n) % 360.0
    anomaly = math.radians((357.528 + 0.9856003 * n) % 360.0)
    lam = mean_long + 1.915 * math.sin(anomaly) + 0.020 * math.sin(2 * anomaly)
    return lam % 360.0


def low_precision_face(dt):
    return ThelemicFace(
        sol_longitude_deg=round(low_precision_solar_longitude(dt), 4),
        provenance="LOW-PRECISION stdlib approximation — NOT DE421",
    )


@dataclass
class AuditEntry:
    measure: str
    timestamp_iso: str          # external anchor, supplied
    face: ThelemicFace
    prev_hash: str = GENESIS
    signature: str = field(default="")

    def canonical(self):
        return json.dumps({
            "measure": self.measure,
            "timestamp_iso": self.timestamp_iso,
            "sol_longitude_deg": self.face.sol_longitude_deg,
            "provenance": self.face.provenance,
            "dies": self.face.dies,
            "anno": self.face.anno,
            "prev_hash": self.prev_hash,
        }, sort_keys=True, separators=(",", ":"))

    def sign(self):
        """SIGN: hash of canonical measure chained to prev_hash."""
        self.signature = hashlib.sha256(self.canonical().encode("utf-8")).hexdigest()
        return self.signature

    def verify(self):
        """VERIFY: recompute; equality or the chain parts here."""
        expect = hashlib.sha256(self.canonical().encode("utf-8")).hexdigest()
        return bool(self.signature) and expect == self.signature


class SkyClockLog:
    """MECHANISM: append-only chain; verify_chain returns (ok, index)."""

    def __init__(self):
        self.entries = []

    def measure(self, text, timestamp_iso, face):
        prev = self.entries[-1].signature if self.entries else GENESIS
        entry = AuditEntry(text, timestamp_iso, face, prev_hash=prev)
        entry.sign()
        self.entries.append(entry)
        return entry

    def verify_chain(self):
        prev = GENESIS
        for i, e in enumerate(self.entries):
            if e.prev_hash != prev or not e.verify():
                return (False, i)
            prev = e.signature
        return (True, len(self.entries))


# Full Inquiries: I-01, I-04, I-11, I-12, I-14 (see inquiries.py)
# 93 — Live, Love, and let Love, Live.
