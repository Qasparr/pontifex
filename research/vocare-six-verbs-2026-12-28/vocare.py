#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
VOCARE — THE SIX VERBS, SEATED VERBATIM, WIRED INTO CLUSTER C
XXVIII day of December, Dies Lunae, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

MECHANISM: the founder's six vocare definitions (dictated 2026-12-28
23:42 EST) seated byte-exact below, then implemented as a fail-closed
state machine wrapped around Cluster C's Calling
(Invoke->Provoke->Envoke under the Kerberos binding guard,
treasure-deep-dive-c-rite-estate-2026-12-28/cluster_c.py). The six
verbs are the calling's outer law: ADVOKE seats witnesses beside,
INVOKE calls authority upon the matter on proof, EVOKE calls forth a
measurable (deterministic, hashed) response, REVOKE calls back the
grant without destroying the record, DEVOKE removes a voice from its
seat, CONVOKE calls the assembly together to witness and seal.
DOCTRINE: definitions are the founder's, verbatim, never paraphrased
in the seating; every gate refuses fail-closed with reasoning, proof,
and lift at its coordinate; a sealed convocation and a revoked grant
are terminal — seat a new calling, never rewrite the record.
WELLS: Latin vocare, to call (advoco/invoco/revoco/evoco/convoco/
provoco attested compounds; ADVOKE/DEVOKE as English verbs and
ENVOKE are constructed seats under the Flagpole — printed, not
hidden); Law — convocation and revocation of grants; Scripture —
"prove all things" (1 Thess 5:21), witness by two or three
(Deut 19:15); I Ching 13, Fellowship with Men; TARO the Hierophant,
authority invoked with proof; hip-hop oral maxim — call and response,
the measurable effect answering the stimulus.
93 — Live, Love, and let Love, Live.
"""
import hashlib, hmac, importlib.util, os

# ------------------------------------------------ founder seating, verbatim
# Dictated 2026-12-28 23:42 EST. Byte-exact; the desk adds nothing here.
FOUNDER_VERBATIM = """ADVOKE(witness)             = call a voice to stand beside
INVOKE(authority, proof)    = call authority upon the matter
REVOKE(grant)               = call back permission
DEVOKE(principal)           = remove voice from its seat
EVOKE(stimulus) -> response = call forth measurable effect
CONVOKE(assembly)           = call together to witness and seal."""

VERBS = ["ADVOKE", "INVOKE", "REVOKE", "DEVOKE", "EVOKE", "CONVOKE"]
SIGNATURES = {
    "ADVOKE": ("witness", "call a voice to stand beside"),
    "INVOKE": ("authority, proof", "call authority upon the matter"),
    "REVOKE": ("grant", "call back permission"),
    "DEVOKE": ("principal", "remove voice from its seat"),
    "EVOKE": ("stimulus -> response", "call forth measurable effect"),
    "CONVOKE": ("assembly", "call together to witness and seal"),
}

def ordinal(word):
    """MECHANISM: English ordinal bank A=1..Z=26; V=22 inscriptional."""
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())

# Reasoning inline with every weighing (777 law):
# ADVOKE 58 = EVOKE 58 — the voice called to stand beside weighs the
#   same as the effect called forth: witness and response, one weight.
# INVOKE 76 = REVOKE 76 — authority called upon the matter weighs the
#   same as permission called back: the grant and its recall, one
#   weight, neither heavier (Cluster C: INVOKE = REVOKE = MASTER 76).
# DEVOKE 62 — removing a voice from its seat sits between the 58 pair
#   and the 76 pair; the unseating is lighter than the invoking.
# CONVOKE 85 — the heaviest of the six: assembly + witness + seal
#   together outweigh any single calling, as the seal should.
# VOCARE 64 — the root, to call; AMERICAN 64 keeps its company.
# PROVOKE 102 / ENVOKE 72 — Cluster C's inner verbs, seated earlier
#   from the plate; ENVOKE 72 = GUEST 72 (the embodied guest seat).
TABVLA = {w: ordinal(w) for w in VERBS +
          ["VOCARE", "PROVOKE", "ENVOKE", "KERBEROS", "MASTER", "GUEST"]}
assert TABVLA == {"ADVOKE": 58, "INVOKE": 76, "REVOKE": 76, "DEVOKE": 62,
                  "EVOKE": 58, "CONVOKE": 85, "VOCARE": 64,
                  "PROVOKE": 102, "ENVOKE": 72, "KERBEROS": 93,
                  "MASTER": 76, "GUEST": 72}
assert sum(TABVLA[v] for v in VERBS) == 415  # six-verb total, counted

# --------------------------------------- Cluster C Calling, imported whole
_C = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                  "treasure-deep-dive-c-rite-estate-2026-12-28",
                  "cluster_c.py")
_spec = importlib.util.spec_from_file_location("cluster_c", _C)
cluster_c = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(cluster_c)

class Vocare:
    """MECHANISM: six-verb outer law around Cluster C's Calling.
    Seats: voices (advoked witnesses), authority+proof (invoked),
    grant (revocable), responses (evoked, measured by hash+count),
    seal (convoked, terminal). Kerberos guard inherited: every verb
    presents the binding seated at construction; a false binding
    cannot pass any gate. Record is append-only; revoke and devoke
    mark dispositions, never vanish them.
    DOCTRINE: INVOKE without proof is a claim, not a calling — refused
    with its lift (present proof). CONVOKE seals only an assembly that
    includes every seated voice — a witness left outside the seal
    refuses the seal. DEVOKE cannot remove the invoked authority;
    that road is REVOKE(grant), printed at the gate."""
    def __init__(self, binding, invoked_exact):
        self._binding = binding
        self.calling = cluster_c.Calling(binding, invoked_exact)
        self.voices = []        # advoked witnesses, in seating order
        self.devoked = []       # removed voices, marked never vanished
        self.authority = None
        self.grant = None
        self.responses = []     # evoked measurable effects
        self.sealed = None      # convocation seal hash, terminal
        self.record = []
        self.refusals = []

    def _refuse(self, verb, why, lift):
        self.refusals.append(f"{verb}: {why} | lift: {lift}")
        return False

    def _guard(self, verb, binding):
        if self.sealed:
            return self._refuse(verb, "convocation sealed; record closed",
                                "seat a new calling")
        if self.calling.revoked:
            return self._refuse(verb, "grant revoked; calling released",
                                "seat a new Invoke")
        if not hmac.compare_digest(str(binding), str(self._binding)):
            return self._refuse(verb, "KERBEROS: false binding cannot pass",
                                "present the seated binding")
        return True

    def advoke(self, witness, binding):
        """ADVOKE(witness) = call a voice to stand beside."""
        if not self._guard("ADVOKE", binding): return False
        if not witness:
            return self._refuse("ADVOKE", "no witness named",
                                "name the voice to stand beside")
        if witness in self.voices:
            return self._refuse("ADVOKE", f"{witness} already seated beside",
                                "advoke a voice not yet seated")
        self.voices.append(witness)
        self.record.append(("ADVOKE", witness))
        return True

    def invoke(self, authority, proof, binding):
        """INVOKE(authority, proof) = call authority upon the matter.
        Wires Cluster C stage 1: presence seated, non opus sed
        praesentia. Proof is mandatory — authority without proof is a
        claim, and a claim does not pass the gate."""
        if not self._guard("INVOKE", binding): return False
        if not authority:
            return self._refuse("INVOKE", "no authority named",
                                "name the authority called upon the matter")
        if not proof:
            return self._refuse("INVOKE", "authority without proof",
                                "present proof with the authority")
        if not self.calling.advance("INVOKE", binding, presence=True):
            return self._refuse("INVOKE", self.calling.refusals[-1],
                                "follow Cluster C order")
        self.authority, self.grant = authority, f"grant:{authority}"
        self.record.append(("INVOKE", authority))
        return True

    def provoke(self, binding, shadow=None, harm=False):
        """Cluster C inner verb, passthrough: non ira sed revelatio."""
        if not self._guard("PROVOKE", binding): return False
        ok = self.calling.advance("PROVOKE", binding, shadow=shadow, harm=harm)
        if ok: self.record.append(("PROVOKE", shadow))
        return ok

    def envoke(self, embodied, binding):
        """Cluster C inner verb, passthrough: non verbum sed opus."""
        if not self._guard("ENVOKE", binding): return False
        ok = self.calling.advance("ENVOKE", binding, embodied=embodied)
        if ok: self.record.append(("ENVOKE", "embodied exact"))
        return ok

    def evoke(self, stimulus, binding):
        """EVOKE(stimulus) -> response = call forth measurable effect.
        The response is measured, not asserted: sha256 of the stimulus
        plus its ordinal weight — same stimulus, same response, every
        run (deterministic; falsifiable by recomputation)."""
        if not self._guard("EVOKE", binding): return None
        if self.authority is None:
            self._refuse("EVOKE", "no authority invoked upon the matter",
                         "INVOKE(authority, proof) first")
            return None
        if not stimulus:
            self._refuse("EVOKE", "no stimulus presented",
                         "present the stimulus")
            return None
        response = {"stimulus": stimulus,
                    "measure": hashlib.sha256(stimulus.encode()).hexdigest(),
                    "weight": sum(ordinal(w) for w in stimulus.split())}
        self.responses.append(response)
        self.record.append(("EVOKE", stimulus))
        return response

    def devoke(self, principal, binding):
        """DEVOKE(principal) = remove voice from its seat. The voice
        leaves the seat; its record stands, marked. The invoked
        authority is not devokable — permission is called back by
        REVOKE(grant), a different road, named at the gate."""
        if not self._guard("DEVOKE", binding): return False
        if principal == self.authority:
            return self._refuse("DEVOKE", "authority is not a seated voice",
                                "REVOKE(grant) calls back permission")
        if principal not in self.voices:
            return self._refuse("DEVOKE", f"{principal} holds no seat",
                                "devoke a seated voice")
        self.voices.remove(principal); self.devoked.append(principal)
        self.record.append(("DEVOKE", principal))
        return True

    def revoke(self, grant, binding):
        """REVOKE(grant) = call back permission. Only the seated grant
        can be called back; Cluster C's arc releases, never destroys —
        voices, responses, and record all stand after revocation."""
        if not self._guard("REVOKE", binding): return False
        if self.grant is None or grant != self.grant:
            return self._refuse("REVOKE", "grant presented is not the seated grant",
                                "present the grant seated at INVOKE")
        if not self.calling.revoke(binding):
            return self._refuse("REVOKE", self.calling.refusals[-1],
                                "present the seated binding")
        self.record.append(("REVOKE", grant))
        return True

    def convoke(self, assembly, binding):
        """CONVOKE(assembly) = call together to witness and seal.
        The assembly must include every seated voice — no witness is
        sealed outside. The seal hashes the whole record; after it,
        every verb refuses: the record is closed, not editable."""
        if not self._guard("CONVOKE", binding): return None
        missing = [v for v in self.voices if v not in assembly]
        if missing:
            self._refuse("CONVOKE", f"seated voices outside assembly: {missing}",
                         "call together every seated voice")
            return None
        if not assembly:
            self._refuse("CONVOKE", "empty assembly witnesses nothing",
                         "name the assembly")
            return None
        self.record.append(("CONVOKE", ",".join(assembly)))
        self.sealed = hashlib.sha256(
            repr(self.record).encode()).hexdigest()
        return self.sealed

if __name__ == "__main__":
    print(FOUNDER_VERBATIM)
    print("TABVLA", TABVLA)
    v = Vocare("kerberos-binding", "the exact matter")
    print(v.advoke("Witness One", "kerberos-binding"),
          v.invoke("Authority", "proof-of-standing", "kerberos-binding"),
          v.evoke("call", "kerberos-binding")["weight"],
          bool(v.convoke(["Witness One", "Authority"], "kerberos-binding")))
# 93 — Live, Love, and let Love, Live.
