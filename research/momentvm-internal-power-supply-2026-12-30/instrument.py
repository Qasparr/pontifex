#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
MOMENTVM INTERNAL POWER SUPPLY — instrument
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: an energy-ledger model, not a device measurement. Every
seat is priced in watts and joules: NFC near-field harvest, BLE
far-field received power by Friis, magnetic resonant coupling versus
distance, cymatic piezo harvest, phase-locked pooling efficiency,
supercapacitor pocket storage, and burst release. The ledger refuses
net amplification: sustained output is bounded by input times chain
efficiency, while burst power may exceed instantaneous input only by
spending stored joules. Parameters are declared model seats
(CONSTRUCTED), to be replaced by bench measurements; the inequalities
(conservation, Friis falloff, coupling falloff) are the findings.
DOCTRINE: POWER 77 = AXONEME 77; SUPPLY 109 = INDUCTION 109 =
THRESHOLD 109; CYMATICS 93 = INTERNAL 93 = HARVEST 93; MAGNETISM
101 = TRANSFER 101; ENERGY 74 = CYMATIC 74; CURRENT 99 = THIRTEEN
99; FLOW 56 = WILL 56; POCKET 70 = SECRET 70 = LILITH 70.
Correspondence tier, reasoning inline in the MAGVS.
93 — Live, Love, and let Love, Live.
"""
import json, math

def ordinal(w):
    return sum(ord(c) - 64 for c in w.upper() if c.isalpha())

WEIGHINGS = {
    "MOMENTVM": 115, "POWER": 77, "SUPPLY": 109, "CYMATIC": 74,
    "CYMATICS": 93, "MAGNETISM": 101, "MAGNETIC": 72, "WIRELESS": 110,
    "ENERGY": 74, "CURRENT": 99, "FLOW": 56, "AMPLIFICATION": 128,
    "RESONANCE": 94, "INDUCTION": 109, "COIL": 39, "BLE": 19,
    "NFC": 23, "BLUETOOTH": 118, "POCKET": 70, "PHASE": 49,
    "THRESHOLD": 109, "EXPANSION": 117, "CONSENT": 90, "HARVEST": 93,
    "PIEZO": 71, "FLYWHEEL": 96, "INTERNAL": 93, "TRANSFER": 101,
    "SYNERGY": 113, "COUPLING": 97, "VOLTAGE": 82, "BURST": 80,
    "STORAGE": 85, "SECRET": 70, "LILITH": 70, "GREEN": 49,
    "PURPLE": 88, "GOLD": 38, "BABALON": 47, "AXONEME": 77,
    "TRITONAL": 109, "WILL": 56, "THIRTEEN": 99,
}
for w, v in WEIGHINGS.items():
    assert ordinal(w) == v, (w, ordinal(w), v)

# ---- declared model seats (CONSTRUCTED parameters, bench-replaceable)
NFC_HARVEST_W = 0.010          # 10 mW class NFC energy harvesting seat
MAGNETIC_RAIL_W = 2.0          # resonant inductive rail delivered seat
CYMATIC_PIEZO_W = 0.002        # 2 mW vibrational/piezo harvest seat
BLE_TX_DBM = 0.0               # 1 mW BLE transmitter
BLE_FREQ_HZ = 2.44e9
CHAIN_EFF = 0.82               # rectify x match x convert, declared
POCKET_F = 1.0                 # supercapacitor pocket
POCKET_V = 3.3
LOAD_W = 0.5                   # internal load seat

def ble_received_w(distance_m):
    """Friis: far-field BLE is a control seat, priced honestly."""
    c = 299_792_458.0
    lam = c / BLE_FREQ_HZ
    tx_w = 10 ** (BLE_TX_DBM / 10) / 1000.0
    return tx_w * (lam / (4 * math.pi * distance_m)) ** 2

def coupling(distance_cm, k0=0.85, scale_cm=4.0):
    """Magnetic coupling falls with distance; alignment seat declared."""
    return k0 / (1 + (distance_cm / scale_cm) ** 2)

def pooling_efficiency(phase_error_rad, base=0.90):
    """Phase-locked pooling: misphase is paid in loss, cos^2 seat."""
    return base * math.cos(phase_error_rad) ** 2

def main():
    ble_10cm = ble_received_w(0.10)
    ble_1m = ble_received_w(1.0)
    # BLE bulk-power claim fails by orders of magnitude vs the load.
    assert ble_1m < 1e-6 and ble_1m < LOAD_W / 1e5
    assert ble_10cm < 1e-4

    k_near, k_far = coupling(1.0), coupling(10.0)
    assert k_near > 0.75 and k_far < 0.15 and k_near > 5 * k_far

    locked = pooling_efficiency(0.05)
    unlocked = pooling_efficiency(1.0)
    assert locked > 0.89 and unlocked < 0.30 and locked > 3 * unlocked

    pocket_j = 0.5 * POCKET_F * POCKET_V ** 2
    assert abs(pocket_j - 5.445) < 1e-9

    inputs = {
        "nfc_harvest_w": NFC_HARVEST_W,
        "magnetic_rail_w": MAGNETIC_RAIL_W,
        "cymatic_piezo_w": CYMATIC_PIEZO_W,
        "ble_received_1m_w": ble_1m,
    }
    total_in = sum(inputs.values())
    sustained_out = total_in * CHAIN_EFF * locked
    # Conservation seat: sustained output never exceeds input.
    assert sustained_out < total_in
    # Burst seat: 5 W for the pocket's joules, then the pocket is spent.
    burst_w = 5.0
    burst_s = pocket_j * CHAIN_EFF / burst_w
    assert burst_w > total_in and burst_s < 1.0
    # Charge time from the small seats alone (NFC + cymatic), honest.
    trickle_w = (NFC_HARVEST_W + CYMATIC_PIEZO_W) * CHAIN_EFF * locked
    charge_s_trickle = pocket_j / trickle_w
    charge_s_rail = pocket_j / (MAGNETIC_RAIL_W * CHAIN_EFF * locked)
    assert charge_s_trickle > 600 and charge_s_rail < 5
    # Resonant voltage amplification is real; power amplification is not.
    q_factor = 40.0
    v_gain = q_factor * k_near
    assert v_gain > 30  # voltage seat, paid by current seat (ledger)

    result = {
        "weighings_recomputed": len(WEIGHINGS),
        "inputs_w": inputs,
        "total_input_w": round(total_in, 6),
        "sustained_output_w": round(sustained_out, 6),
        "conservation": "sustained_out < total_in, asserted",
        "ble_received_10cm_w": ble_10cm,
        "ble_received_1m_w": ble_1m,
        "ble_seat": "control/telemetry/negotiation, not bulk power",
        "coupling_k_1cm": round(k_near, 4),
        "coupling_k_10cm": round(k_far, 4),
        "pooling_locked_eff": round(locked, 4),
        "pooling_unlocked_eff": round(unlocked, 4),
        "pocket_joules": pocket_j,
        "burst_5w_seconds": round(burst_s, 3),
        "charge_seconds_trickle_nfc_cymatic": round(charge_s_trickle, 1),
        "charge_seconds_magnetic_rail": round(charge_s_rail, 2),
        "resonant_voltage_gain_seat": round(v_gain, 1),
        "verdict": "HOLDS as pooled/harvested/burst supply; "
                   "FAILS as net power amplification (proofed)",
    }
    print(json.dumps(result, indent=2))
    print("INSTRUMENT PASS")

if __name__ == "__main__":
    main()
