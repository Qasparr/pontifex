#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
AXON AVF VM WORKING CONCEPT — instrument
XXX day of December, Dies Mercurii, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
MECHANISM: imports the seated persona-v v0.30.0 axon_avf module and
runs the VM working concept end to end: guest boots in a separated
process, impulse threshold, hysteresis, COOL snapshot, SCAN
syndrome payload-free, CARRY rollback consent gate + attested
dry-run, definition mapping seats, excluded handset refusal.
DOCTRINE: CONCEPT 76 = MAPPING 76; TRISTATE 112 = SNAPSHOT 112;
AXON 54 = VOICE 54; BTRUFD 71 = HANDSHAKE 71; VIRTIO 93.
Correspondence tier. VIRTUAL entire: no cell, no mount, no pVM
claimed on this host; lifts named in the MAGVS.
93 — Live, Love, and let Love, Live.
"""
import json, os, sys

sys.path.insert(0, os.path.expanduser("~/workspace/persona-v"))
from persona_v.axon_avf import (AVF_DEFINITION_MAPPING, WEIGHINGS,
                                firmware_simulation_report,
                                axon_avf_definition,
                                axon_avf_report)
from persona_v.rebis import RebisRefusal

assert WEIGHINGS["CONCEPT"] == WEIGHINGS["MAPPING"] == 76
assert WEIGHINGS["TRISTATE"] == WEIGHINGS["SNAPSHOT"] == 112
assert WEIGHINGS["AXON"] == WEIGHINGS["VOICE"] == 54
assert WEIGHINGS["VIRTIO"] == 93
assert len(AVF_DEFINITION_MAPPING) == 7
assert any("NOT-SEATED" in m["standing"]
           for m in AVF_DEFINITION_MAPPING)

rep = axon_avf_report()
assert rep["boot"]["payload"] == "axon-avf-guest"
assert rep["impulse_hold_centre"]["seat"] == 0
assert rep["impulse_seats_carry"]["seat"] == 1
assert rep["impulse_seats_carry"]["transmission"] > 0.9
assert rep["snapshot_cool"]["generation"] == 1
assert rep["scan_syndrome"]["payload"] is None
assert rep["scan_syndrome"]["chain_ok"]
assert rep["weak_drive_hysteresis"]["seat"] == 1
assert rep["rollback_without_consent"]["refused"]
assert rep["rollback_without_consent"]["lift"]
assert rep["rollback_dry_run"]["executed"] is False
assert rep["status"]["chain"]["ok"]
assert rep["definition"]["vsock"]["ports"]["AXON-TRISTATE"] == 9354

try:
    axon_avf_definition(device="SM-S166V")
    raise AssertionError("excluded handset must refuse")
except RebisRefusal:
    pass

fw = firmware_simulation_report()
assert fw["weighings"]["FIRMWARE"] == fw["weighings"]["VIRTIO"] == 93
assert fw["weighings"]["DRIVER"] == fw["weighings"]["CONCEPT"] == 76
assert "THRESHOLD_CROSSED" in fw["irq"]["irq_latched"]
assert fw["scan_syndrome"]["payload"] is None

print(json.dumps({
    "instrument": "PASS",
    "weighings": len(WEIGHINGS),
    "mapping_seats": len(AVF_DEFINITION_MAPPING),
    "hold_centre_seat": rep["impulse_hold_centre"]["seat"],
    "carry_seat": rep["impulse_seats_carry"]["seat"],
    "transmission": rep["impulse_seats_carry"]["transmission"],
    "generation": rep["snapshot_cool"]["generation"],
    "scan_payload": rep["scan_syndrome"]["payload"],
    "hysteresis_seat": rep["weak_drive_hysteresis"]["seat"],
    "rollback_executed": rep["rollback_dry_run"]["executed"],
    "chain_ok": rep["status"]["chain"]["ok"],
    "transport": rep["transport"],
}, indent=2))
