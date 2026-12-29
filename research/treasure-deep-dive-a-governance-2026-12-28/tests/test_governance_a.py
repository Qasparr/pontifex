#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93 — Tests: Treasure Deep Dive A, governance/access (Cluster A).
XXVIII day of December, Dies Lunae, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: each test is a falsifier with a seat; counts printed by the court.
DOCTRINE: a FAIL here is a finding, never softened to pass.
93 — Live, Love, and let Love, Live.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from governance_a import (AuditChain, AuditMailbox, KEYRINGS, SplitHorizonDNS,
                          adversarial_edge_audit, capability_matrix, dns_court,
                          escalation_attempts, guest_isolated, keyring_allows,
                          ordinal, reachable, tamper_court, ROUTES)

def test_tabvla_exact():
    assert ordinal("MASTER") == ordinal("SPLIT") == 76
    assert ordinal("HOUSE") == ordinal("ROOT") == 68
    assert ordinal("CHAMBER") == ordinal("ACCESS") == 50
    assert ordinal("CAPABILITY") == ordinal("TRUST") == ordinal("CLUSTER") == 98
    assert ordinal("GOVERNOR") == 114 and ordinal("KERBEROS") == 93
    assert ordinal("KEYRING") == 89 and ordinal("VESTIGATOR") == 136

def test_matrix_exhaustive():
    m = capability_matrix()
    assert (m["cells"], m["allowed"], m["denied"]) == (24, 8, 16)

def test_master_not_superset_literal_fails():
    # The literal "MASTER holds all" claim FAILS by construction: disjoint rings.
    assert not KEYRINGS["USER"] <= KEYRINGS["MASTER"]
    assert not KEYRINGS["GUEST"] <= KEYRINGS["MASTER"]

def test_escalation_all_denied():
    attempts, denied = escalation_attempts()
    assert attempts == denied == 18

def test_guest_expiry_boundary_fail_closed():
    assert keyring_allows("GUEST", "avf_guest_chamber", now=199, expires=200)
    assert not keyring_allows("GUEST", "avf_guest_chamber", now=200, expires=200)
    assert not keyring_allows("GUEST", "avf_guest_chamber", now=1)  # no expiry

def test_guest_isolated_and_reachable_set():
    assert guest_isolated()
    assert reachable("guest", ROUTES) == {"guest", "avf_guest_chamber"}

def test_adversarial_leaks_all_caught():
    planted, caught = adversarial_edge_audit()
    assert (planted, caught) == (7, 7)

def test_mailbox_write_only():
    box = AuditMailbox()
    assert box.deposit("GUEST", "hello", now=1, expires=2)
    assert not box.deposit("GUEST", "late", now=3, expires=2)
    assert box.drain("GUEST") is None and box.drain("USER") is None
    assert box.drain("MASTER") == ["hello"]

def test_dns_split_and_typed_outcomes():
    got = dns_court()
    assert got[0] == ("OK", "10.0.0.2") and got[1] == ("OK", "10.0.1.2")
    assert got[0][1] != got[1][1]                      # split proven
    assert got[2] == ("NXDOMAIN", None)
    assert got[3] == got[4] == ("REFUSED", None)       # no existence oracle
    assert got[5] == ("REFUSED", None)

def test_dns_guest_zone_refused_and_queries_audited():
    chain = AuditChain(); dns = SplitHorizonDNS(audit=chain)
    dns.add("USER", "a.house", "10.0.1.9")
    try:
        dns.add("GUEST", "a.house", "10.0.2.9"); assert False
    except ValueError:
        pass
    dns.query("USER", "a.house"); dns.query("GUEST", "a.house")
    assert len(chain.rows) == 2 and chain.verify()

def test_audit_tamper_court():
    t = tamper_court()
    assert t["honest_verify"] is True
    for attack in ("edit_event", "delete_middle", "reorder",
                   "forge_sig", "break_prev"):
        assert t[attack] is False, attack              # caught
    assert t["truncate_tail"] is True                  # literal FAIL seat:
    # tail truncation verifies clean without an external checkpoint.
    assert t["truncate_vs_checkpoint"] is False        # repair holds
    assert t["honest_vs_checkpoint"] is True

def test_audit_wrong_key_fails():
    chain = AuditChain(key=b"house"); chain.append({"x": 1})
    assert AuditChain(key=b"other").verify(chain.rows) is False
