#!/usr/bin/env python3
"""93 — $$QASH SPEC, gated. XXI Dec 2026 e.v.
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe (Greek, -ARR).
All Rights Reserved without Prejudice. Under the Authority of the Living Man,
standing in his Reservation. EE-ARR-FR 1.2. Scientific Illuminism.

MECHANISM: a testnet-only, in-memory double-entry accounting MODEL whose
every value-moving op refuses unless ALL gates stand: licensed-professional
seat, founder ruling, testnet flag, seated supply cap. Real value refuses
unconditionally. DOCTRINE: pen seat S08 DECIDED open-not-doctrine under his
token law (pen-seats-decided 2026-12-21); $0 token-revenue doctrine — no
house revenue from any token, service income is prices in ordinary money
(2026-11-08); licensed professionals before real value. This file issues
nothing, lists nothing, promises no par redemption to anyone: par is an
accounting identity inside the model (reserves == outstanding), audited,
not an offer. QASH 45 = QIRA 45 exact joint of record (sphinx-cluster).
"""
import json
from knox_shim_spec import GateRefusal, ordinal

WEIGHINGS = {w: ordinal(w) for w in ("QASH","QIRA","TOKEN","RESERVE","PAR")}
# QASH=QIRA 45; reasoning: joint of record, correspondence tier.

class QashSpec:
    def __init__(self, licensed_professional_seated=False, founder_ruling=False,
                 testnet=False, supply_cap=None, real_value=False):
        self.gates = {"licensed_professional_seated": licensed_professional_seated,
                      "founder_ruling": founder_ruling, "testnet": testnet,
                      "supply_cap_seated": supply_cap is not None}
        self.supply_cap, self.real_value = supply_cap, real_value
        self.balances, self.reserves, self.outstanding = {}, 0, 0
        self.house_revenue = 0  # $0 doctrine: invariant, asserted in audit
        self.journal = []
    def _gate(self, op):
        if self.real_value:
            raise GateRefusal(op, "real value is unconditionally gated in this spec",
                              "licensed professionals before real value; S08 open-not-doctrine",
                              "licensed-professional seat + founder ruling + a NEW instrument "
                              "built for real value — this model never lifts to it")
        shut = [g for g, v in self.gates.items() if not v]
        if shut:
            raise GateRefusal(op, f"gates shut: {shut}",
                              "S08 + $0 token-revenue doctrine (2026-11-08)",
                              "seat every named gate; testnet first, always")
    def mint(self, account, amount):
        self._gate("mint")
        if amount <= 0: raise GateRefusal("mint", "amount must be positive", "arithmetic", "positive amount")
        if self.outstanding + amount > self.supply_cap:
            raise GateRefusal("mint", f"supply cap {self.supply_cap} would break",
                              "cap is a seated seat, not a suggestion", "founder re-seats cap")
        # Par identity: every unit minted is reserve-backed 1:1 inside the model.
        self.reserves += amount; self.outstanding += amount
        self.balances[account] = self.balances.get(account, 0) + amount
        self.journal.append(("mint", account, amount)); return self.audit()
    def transfer(self, src, dst, amount):
        self._gate("transfer")
        if amount <= 0 or self.balances.get(src, 0) < amount:
            raise GateRefusal("transfer", "insufficient balance or non-positive amount",
                              f"{src} holds {self.balances.get(src,0)}", "funded testnet account")
        self.balances[src] -= amount
        self.balances[dst] = self.balances.get(dst, 0) + amount
        self.journal.append(("transfer", src, dst, amount)); return self.audit()
    def redeem(self, account, amount):
        self._gate("redeem")
        if amount <= 0 or self.balances.get(account, 0) < amount:
            raise GateRefusal("redeem", "insufficient balance or non-positive amount",
                              f"{account} holds {self.balances.get(account,0)}", "funded testnet account")
        self.balances[account] -= amount
        self.reserves -= amount; self.outstanding -= amount
        self.journal.append(("redeem", account, amount)); return self.audit()
    def audit(self):
        ok = (self.reserves == self.outstanding
              and sum(self.balances.values()) == self.outstanding
              and self.house_revenue == 0 and self.reserves >= 0)
        return {"reserves": self.reserves, "outstanding": self.outstanding,
                "balances_sum": sum(self.balances.values()),
                "house_revenue": self.house_revenue,
                "par_identity_holds": self.reserves == self.outstanding,
                "verdict": "HOLDS" if ok else "PARTS",
                "label": "SPEC+BOUNDARY — testnet model only, nothing issued"}

if __name__ == "__main__":
    print(json.dumps({"weighings": WEIGHINGS, "default_gates": QashSpec().gates}, indent=1))
# Method of Science. Aim of Religion. 93 — Live, Love, and let Love, Live.
