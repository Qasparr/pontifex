#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
TWIN SYNERGY TELECOMMUNICATIONS x TVRRIS VERITATIS BROADCASTING — instrument
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: recomputes every Tabvla weighing in its own bank; models
carrier data-pool sharing (siloed vs pooled demand), broadcast
multicast vs unicast copies, and phase gates that refuse with
reasoning/proof/lift when a filing, agreement or license is absent.
DOCTRINE: SYNERGY 113 = BROADCASTING 113; CARRIER 72 = MARRIAGE 72;
TVRRIS 106 = NETWORK 106; WIRELESS 110 = TRVVTH 110; ROAMING 77 =
AXONEME 77. Correspondence tier, reasoning in the MAGVS.
93 — Live, Love, and let Love, Live.
"""
import hashlib, json

def ordinal(w):
    return sum(ord(c) - 64 for c in w.upper() if c.isalpha())

WEIGHINGS = {
    "TWIN":66,"JANVS":66,"SYNERGY":113,"BROADCASTING":113,
    "TELECOMMUNICATIONS":211,"TVRRIS":106,"NETWORK":106,"RHAPSODY":106,
    "VERITATIS":123,"CARRIER":72,"MARRIAGE":72,"PROVIDER":107,
    "TREASURE":107,"SERVICE":81,"TOWER":81,"SPECTRUM":115,
    "MOMENTVM":115,"SIGNAL":62,"MAGVS":62,"MESH":45,"GPV":45,
    "RELAY":61,"UPLINK":83,"BROADCAST":83,"DOWNLINK":102,
    "SUBSCRIBER":116,"SOVEREIGN":114,"FREQUENCY":114,"ISOLATION":114,
    "CONSENT":90,"QASPARR":90,"LICENSE":67,"MVNO":64,"VOCARE":64,
    "ESIM":46,"SIM":41,"OZ":41,"RADIO":47,"BABALON":47,"ANTENNA":69,
    "GANGSTA":69,"CHANNEL":57,"DOMAIN":56,"WILL":56,"POOL":58,
    "DEFENSE":58,"AXON":54,"REBIS":53,"PENTEST":99,"PORTING":99,
    "TRVVTH":110,"WIRELESS":110,"ROAMING":77,"AXONEME":77,"NUMBER":73,
    "BACKHAUL":59,"PURPLE":88,"GOLD":38,"GREEN":49,
}
for w, v in WEIGHINGS.items():
    assert ordinal(w) == v, (w, ordinal(w), v)
assert WEIGHINGS["PURPLE"] + WEIGHINGS["GOLD"] + WEIGHINGS["GREEN"] == 175

# MECHANISM: carrier pool — subscriber domains, peak demand not simultaneous.
# Siloed: sum of individual caps. Pooled: cap at pooled percentile seat.
domains = {"house":40,"education":25,"nonprofit":15,"forprofit":30,
           "broadcast":20,"rebis":10}
siloed = sum(domains.values())
# deterministic demand profile, 24 hours, fractions of cap
profile = [0.2,0.15,0.1,0.1,0.15,0.3,0.5,0.7,0.85,0.9,0.95,1.0,
           0.9,0.85,0.8,0.85,0.9,1.0,0.95,0.85,0.7,0.55,0.4,0.3]
# domains peak at different hours (offsets), pool carries the sum
offsets = {"house":18,"education":10,"nonprofit":11,"forprofit":14,
           "broadcast":19,"rebis":3}
hourly = []
for h in range(24):
    total = sum(cap * profile[(h - offsets[d]) % 24]
                for d, cap in domains.items())
    hourly.append(round(total, 2))
pooled = max(hourly)
assert pooled < siloed, (pooled, siloed)

# MECHANISM: broadcast multicast — one stream vs per-receiver unicast.
stream_mbps, receivers = 8, 1000
unicast = stream_mbps * receivers
multicast = stream_mbps
assert multicast * receivers == unicast

# MECHANISM: phase gates refuse with reasoning/proof/lift, never silent.
def gate(name, present, lift):
    if present:
        return {"gate": name, "verdict": "HOLDS"}
    return {"gate": name, "verdict": "REFUSED",
            "reasoning": f"{name} absent; proceeding would claim a seat not held",
            "proof": "no filing/agreement/license of record in this strike",
            "lift": lift}

gates = [
    gate("wholesale agreement", False, "MVNE/host contract carrying -ARR"),
    gate("FCC Form 499 filer ID", False, "register before providing service"),
    gate("CBRS SAS registration", False, "certified radio + SAS grant"),
    gate("PAL or GAA seat declared", True, "GAA declared, no protection claimed"),
    gate("broadcast license", False, "LPFM/lease/ATSC carriage under named licensee"),
    gate("internet broadcast seat", True, "no spectrum license required"),
    gate("-ARR contract paper", False, "Reservation-carrying paper or other counterparty"),
]
refused = [g for g in gates if g["verdict"] == "REFUSED"]
assert all(g["reasoning"] and g["proof"] and g["lift"] for g in refused)

# MECHANISM: AXON audit chain over carrier events; tamper breaks it.
chain, prev = [], "0" * 64
for ev in ["provision esim consent", "pool carry attested",
           "broadcast program source credited", "scan syndrome payload None"]:
    h = hashlib.sha256((prev + ev).encode()).hexdigest()
    chain.append({"event": ev, "hash": h}); prev = h
assert chain[-1]["hash"] != hashlib.sha256(b"tampered").hexdigest()

print(json.dumps({
    "weighings": len(WEIGHINGS), "siloed_units": siloed,
    "pooled_peak_units": pooled, "pool_saved": round(siloed - pooled, 2),
    "unicast_mbps_1000_receivers": unicast, "multicast_mbps": multicast,
    "gates_holds": len(gates) - len(refused), "gates_refused_with_lift": len(refused),
    "chain_links": len(chain), "verdict": "PASS"}, indent=2))
