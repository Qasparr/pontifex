#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
ENTERPRISE POOL SHARING OVER DOMAIN — AXON / MALI TENSOR / REBIS
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: a shared pool (pages, tensor buffers, sensor queues) is
allocated across enterprise domains under per-domain quota, consent
and isolation. Cross-domain traffic is syndrome + manifest only,
payload stays home (AXON SCAN 0). CARRY +1 requires consent and
attestation. COOL -1 seals generations. A small tensor contraction
stands in the Mali GPV seat chamber-side; it proves the operator,
never a Mali runtime. Sensor seats are registered present/absent
honestly: handset IMU/light/proximity/mic/camera seats exist as
hardware classes; literal smell/taste transducers do not.
DOCTRINE: ENTERPRISE 129; POOL 58 = DEFENSE 58 = TABVLA 58;
SHARING 76 = INVOKE 76; DOMAIN 56 = WILL 56; TENSOR 91 = MAESTRO;
SENSOR 90 = CONSENT 90 = QASPARR 90; COMPUTE 93; ISOLATION 114.
93 — Live, Love, and let Love, Live.
"""
import hashlib, json

def ordinal(w):
    return sum(ord(c) - 64 for c in w.upper() if c.isalpha())

WEIGHINGS = {
    "ENTERPRISE": 129, "POOL": 58, "SHARING": 76, "DOMAIN": 56,
    "AXON": 54, "MALI": 35, "TENSOR": 91, "SENSOR": 90, "REBIS": 53,
    "GPV": 45, "EXYNOS": 102, "SILICON": 81, "HARDWARE": 78,
    "DEVICE": 48, "FILESYSTEM": 133, "SHARED": 55, "MEMORY": 89,
    "COMPUTE": 93, "CONSENT": 90, "DEFENSE": 58, "PENTEST": 99,
    "SYNDROME": 113, "PAYLOAD": 74, "QUOTA": 74, "ISOLATION": 114,
    "TENANT": 74, "VIRTUAL": 103, "KERNEL": 65, "PURPLE": 88,
    "GOLD": 38, "GREEN": 49, "MAESTRO": 91, "QASPARR": 90,
    "TABVLA": 58, "WILL": 56, "INVOKE": 76, "SOVEREIGN": 114,
}
for w, v in WEIGHINGS.items():
    assert ordinal(w) == v, (w, ordinal(w), v)
assert WEIGHINGS["POOL"] == WEIGHINGS["DEFENSE"] == WEIGHINGS["TABVLA"]
assert WEIGHINGS["TENSOR"] == WEIGHINGS["MAESTRO"]
assert WEIGHINGS["SENSOR"] == WEIGHINGS["CONSENT"] == WEIGHINGS["QASPARR"]
assert WEIGHINGS["PAYLOAD"] == WEIGHINGS["QUOTA"] == WEIGHINGS["TENANT"]
assert WEIGHINGS["ISOLATION"] == WEIGHINGS["SOVEREIGN"]
assert WEIGHINGS["PURPLE"] + WEIGHINGS["GOLD"] + WEIGHINGS["GREEN"] == 175

class Refusal(Exception):
    """Gate with reasoning, proof and lift — never a bare claim."""
    def __init__(self, seat, reasoning, proof, lift):
        super().__init__(seat)
        self.seat, self.reasoning, self.proof, self.lift = seat, reasoning, proof, lift

class Pool:
    """MECHANISM: one pool, many domains. Quota per domain, syndrome
    crosses, payload never does. Hash-chained audit of every grant."""
    def __init__(self, total_units):
        self.total = total_units
        self.free = total_units
        self.domains = {}   # name -> {quota, used, consent}
        self.chain = []
        self.prev = "0" * 64
    def _log(self, event):
        h = hashlib.sha256((self.prev + json.dumps(event, sort_keys=True)).encode()).hexdigest()
        self.chain.append({"event": event, "hash": h}); self.prev = h
        return h
    def register(self, domain, quota, consent):
        assert domain not in self.domains
        self.domains[domain] = {"quota": quota, "used": 0, "consent": consent}
        self._log({"op": "register", "domain": domain, "quota": quota})
    def allocate(self, domain, units, kind):
        d = self.domains[domain]
        if not d["consent"]:
            raise Refusal("consent", "CARRY without consent is taking",
                          f"{domain} consent=False", "founder/domain consent seated")
        if d["used"] + units > d["quota"]:
            raise Refusal("quota", "domain quota is the enterprise fence",
                          f"{domain} {d['used']}+{units}>{d['quota']}",
                          "raise quota by pen or free units")
        if units > self.free:
            raise Refusal("pool", "pool exhaustion must backpressure, not overcommit silently",
                          f"free={self.free} asked={units}", "free, preempt by policy, or grow pool")
        d["used"] += units; self.free -= units
        self._log({"op": "alloc", "domain": domain, "units": units, "kind": kind})
        return {"domain": domain, "units": units, "kind": kind, "payload": "HOME"}
    def syndrome(self, domain):
        """SCAN 0: usage syndrome crosses domains, payload never."""
        d = self.domains[domain]
        return {"domain": domain, "used": d["used"], "quota": d["quota"],
                "payload": None}
    def carry(self, src, dst, units, consent, attested):
        if not (consent and attested):
            raise Refusal("carry", "cross-domain CARRY needs consent + attestation",
                          f"consent={consent} attested={attested}",
                          "seat both, then carry syndrome-sized manifest")
        # only quota moves; payload stays in src domain by construction
        self.domains[src]["used"] -= units; self.domains[dst]["used"] += units
        self._log({"op": "carry", "src": src, "dst": dst, "units": units})
        return {"moved": units, "payload_crossed": False}
    def verify_chain(self):
        prev = "0" * 64
        for row in self.chain:
            h = hashlib.sha256((prev + json.dumps(row["event"], sort_keys=True)).encode()).hexdigest()
            if h != row["hash"]:
                return False
            prev = h
        return True

# --- court run ---
pool = Pool(1024)
for name, quota in [("NONPROFIT", 256), ("EDUCATION", 384),
                    ("FORPROFIT", 256), ("REBIS-SENSE", 128)]:
    pool.register(name, quota, consent=True)
pool.register("UNCONSENTED", 64, consent=False)
a = pool.allocate("EDUCATION", 200, "tensor-buffer")     # Mali GPV seat buffers
b = pool.allocate("REBIS-SENSE", 96, "sensor-queue")    # REBIS stream queues
c = pool.allocate("FORPROFIT", 128, "page-pool")
assert pool.free == 1024 - 424
syn = pool.syndrome("EDUCATION"); assert syn["payload"] is None
refusals = []
for fn in [lambda: pool.allocate("UNCONSENTED", 1, "x"),
           lambda: pool.allocate("REBIS-SENSE", 64, "x"),      # quota fence
           lambda: pool.carry("EDUCATION", "FORPROFIT", 8, False, True)]:
    try:
        fn(); refusals.append(None)
    except Refusal as r:
        refusals.append((r.seat, bool(r.reasoning and r.proof and r.lift)))
assert all(r and r[1] for r in refusals), refusals
moved = pool.carry("EDUCATION", "REBIS-SENSE", 32, True, True)
assert moved["payload_crossed"] is False
assert pool.verify_chain()
pool.chain[1]["event"]["units"] = 999
assert not pool.verify_chain(), "tamper must break chain"

# tensor seat: contraction chamber-side, operator proof only
def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]
sensor_frame = [[1, 2], [3, 4]]          # REBIS sense frame
tensor_w = [[5, 6], [7, 8]]              # Mali-seat weights
out = matmul(sensor_frame, tensor_w)
assert out == [[19, 22], [43, 50]], out

# sensor seats honest registry
SENSORS = {"imu": "PRESENT-CLASS", "light": "PRESENT-CLASS",
           "proximity": "PRESENT-CLASS", "mic": "GATED-CONSENT",
           "camera": "GATED-CONSENT", "smell": "ABSENT-TRANSDUCER",
           "taste": "ABSENT-TRANSDUCER", "touch": "PRESENT-CLASS"}
assert SENSORS["smell"].startswith("ABSENT")

# pooling efficiency: shared pool vs partitioned silos, same demand
demand = {"NONPROFIT": 100, "EDUCATION": 380, "FORPROFIT": 100, "REBIS-SENSE": 120}
silo = sum(max(d, 256) for d in demand.values())   # each silo sized to peak floor
shared = sum(demand.values())
assert shared < silo, (shared, silo)

print(json.dumps({
    "verdict": "PASS", "weighings": len(WEIGHINGS),
    "pool_free_after_alloc": 1024 - 424, "refusals": refusals,
    "syndrome_payload": None, "carry_payload_crossed": False,
    "tensor_out": out, "sensors": SENSORS,
    "shared_units": shared, "silo_units": silo,
    "saved_units": silo - shared,
}, indent=2))
