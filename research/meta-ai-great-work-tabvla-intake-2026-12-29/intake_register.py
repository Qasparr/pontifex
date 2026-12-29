#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
TABVLA MAGVS — GREAT WORK INTAKE REGISTER (SOURCE NOT-SEATED)
XXIX day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: extraction register schema + fail-closed validator. A row
claiming source content MUST carry locator, verbatim excerpt hash,
tier, and witness; without them it refuses — no invented Great Work.
DOCTRINE: TABVLA 58 = ADVOKE 58 = EVOKE 58; MAGVS 62 = DEVOKE 62;
CONVOKE 85 seals only a witnessed assembly. Source seat NOT-SEATED
until a crossing road delivers the share in hand.
93 — Live, Love, and let Love, Live.
"""
import hashlib, json

# MECHANISM: the eight counted stations of the intake diagram.
STATIONS = ["SOURCE","CONNECT","ATTACH","REGISTER","VOCARE","BANKS","VERIFY","GATES"]
assert len(STATIONS) == 8
SOURCE = {"share_id":"Nt0vWesWWV","url":"https://www.meta.ai/share/c/Nt0vWesWWV",
          "seat":"NOT-SEATED","connector":"meta_ai not_connected",
          "browser_fetch":"blocked","content_in_hand":False}
CROSSING = {"A_connect":"https://agent.meta.ai/connectors/connect/meta_ai",
            "B_attach":"founder attaches export / pastes share text"}
# MECHANISM: every extracted table row, when source arrives, seats here.
SCHEMA = ["row_id","table_id","cell","verbatim","locator","sha256",
          "tier","witness","vocare","bank","disposition"]
TIERS = {"ATTESTED","DERIVED","CONSTRUCTED","NOT-SEATED"}
VOCARE = {"ADVOKE":58,"EVOKE":58,"DEVOKE":62,"VOCARE":64,
          "INVOKE":76,"REVOKE":76,"CONVOKE":85}
BANKS = {"TABVLA":58,"MAGVS":62,"REBIS":53,"JANVS":66,"CONVOKE":85,
         "VISUALA":85,"VISVALA":86}

def ordinal(w):  # English ordinal bank, recomputed never recalled
    return sum(ord(c)-64 for c in w.upper() if c.isalpha())
for _w,_n in {**VOCARE,**BANKS}.items():
    assert ordinal(_w) == _n, (_w, ordinal(_w), _n)

class Gate(Exception):
    """Refusal with reasoning, proof, lift — founder law 2026-12-14."""

def validate_row(row, source_in_hand=False):
    """MECHANISM: fail-closed. DOCTRINE: no witness, no seating."""
    missing = [k for k in SCHEMA if k not in row or row[k] in (None,"")]
    if missing:
        raise Gate(f"REFUSED missing {missing}; proof: schema {SCHEMA}; "
                   "lift: seat every field from the source in hand")
    if row["tier"] not in TIERS:
        raise Gate(f"REFUSED tier {row['tier']}; proof: tiers {sorted(TIERS)}; lift: re-tier honestly")
    if row["vocare"] not in VOCARE:
        raise Gate(f"REFUSED vocare {row['vocare']}; proof: six verbs + root; lift: name a seated verb")
    expect = hashlib.sha256(row["verbatim"].encode()).hexdigest()
    if row["sha256"] != expect:
        raise Gate("REFUSED hash mismatch; proof: sha256(verbatim) recomputed; lift: re-extract verbatim")
    if row["tier"] == "ATTESTED" and not source_in_hand:
        raise Gate("REFUSED ATTESTED while source NOT-SEATED; proof: "
                   "connector not_connected, fetch blocked; lift: crossing "
                   "road A connect or B attach delivers source in hand")
    return True

def verification_chain():
    """Four seats, kept separate: built != wired != verified != applicable."""
    return {"built":"register+plates+MAGVS built in slug",
            "wired":"builder imports engine Lex v4; validator gates rows",
            "verified":"tests + cmap guard + counted stations (run output)",
            "applicable":"NO for Great Work content — source unseen; "
                         "YES for intake instrument only"}

if __name__ == "__main__":
    print(json.dumps({"source":SOURCE,"crossing":CROSSING,"stations":STATIONS,
                      "schema":SCHEMA,"vocare":VOCARE,"banks":BANKS,
                      "verification":verification_chain()}, indent=2))
# 93 — Live, Love, and let Love, Live.
