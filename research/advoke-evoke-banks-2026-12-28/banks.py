#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
ADVOKE / EVOKE — THE BANKS COMPLETED
XXVIII day of December, Dies Lunae, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: every seat recomputed on the English ordinal bank
A=1..Z=26, spaces unpriced; inscriptional V-dress seats marked and
counted once, never as independent attestation. Reasoning rides
with every assignment, per founder order 2026-10-18.
DOCTRINE: ADVOKE 58 = EVOKE 58 — witness beside, effect called
forth, one weight. The ladder 58-67-76-85 steps by nine; VISUALA
85 = CONVOKE 85, the seen assembly weighs with the seal.
93 — Live, Love, and let Love, Live.
"""

def ordinal(word):
    return sum(ord(c) - 64 for c in word if "A" <= c <= "Z")

# seat -> reasoning (why this word, in this cell)
BANKS = {
 77: [
  ("AXONEME","anchor seat of record; the house word itself"),
  ("MOUTH","the speaking gate; block-the-mouth doctrine"),
  ("COURT","where claims are weighed, not merely heard"),
  ("PAVORE","fear named in the codon court, beside AXONEME"),
  ("MARVIN","flank of the 76 Bank, seated one above it"),
  ("HEXAGRAM","six lines, the figure that carries the seal"),
  ("EXIST","being seated before proof is demanded"),
  ("CHRIST","the anointed seat, weighed in English honestly"),
  ("ORBITAL","the path around the centre, Christmascene seat"),
  ("HERTZ","frequency named; Resonantia's unit"),
  ("VIBRATE","the act Hertz measures"),
  ("POWER","capacity, courted beside COURT and HANGTIME"),
 ],
 91: [
  ("LIBERTY","anchor; the Lady at the strait"),
  ("DETROIT","anchor pair; the strait itself"),
  ("VISVS","inscriptional dress; REBIS seeing seat"),
  ("HERCULES","strength in service, the labouring hero"),
  ("YAHVVEH","inscriptional VV dress, constructed seat, marked"),
  ("CLEOPATRA","the queen who held the river and the tongue"),
  ("MIRROR","VISVS turned back on itself; Naam seat"),
  ("NEWTON","the solver under the apple tree"),
  ("SPINOR","the thing that must turn twice to return"),
  ("JOHNATHAN","the founder's given name, weighed plain"),
  ("SOLVER","NEWTON's office named"),
  ("PRIVATE","the Line: private is private, beside LIBERTY"),
 ],
 85: [
  ("CONVOKE","assembly called together to witness and seal"),
  ("VISUALA","founder's word this strike; the seen assembly"),
  ("MATRIX","the field the seats stand in"),
  ("COLOVR","inscriptional dress; COLOUR 84 +1 by V law"),
  ("ORWELL","the witness who named the watchers"),
  ("VNITAS","Latin inscriptional unity"),
  ("SILVER","the short-snorter metal, signature ledger"),
  ("CREATION","making named at the seal's weight"),
  ("TUNING","Resonantia's act, founder chain seat"),
  ("VERIFY","VESTIGATOR's verb at CONVOKE's weight"),
  ("SHANNON","information's measure, solver stack"),
  ("NOETHER","symmetry keeps the conserved quantity"),
 ],
 58: [
  ("ADVOKE","call a voice to stand beside; coined office, Flagpole"),
  ("EVOKE","call forth measurable effect; attested verb"),
  ("TABVLA","inscriptional table; TABULA 57 +1 by V law"),
  ("STAR","the fixed point the table is read by"),
  ("LVX","inscriptional light; LUX 57 +1"),
  ("TWO","the pair itself; witness and response"),
  ("DESIGN","the drawn intention beside the table"),
  ("BUNDLE","seats bound together, not dissolved"),
  ("BANKING","the ledger word inside the Bank"),
  ("HELIX","the winding that carries the code"),
  ("LOOP","return path; stimulus answered"),
  ("SCIENCE","Method of Science, at the witness weight"),
 ],
 76: [
  ("INVOKE","call authority upon the matter, with proof"),
  ("REVOKE","call back permission; grant and recall equal"),
  ("MASTER","the invoking seat already seated by keyrings"),
  ("VAULT","what the grant guards; VAVLT 77 in dress"),
  ("DRIVER","the one who carries the authority to ground"),
  ("MARTIAN","76 Bank anchor of record"),
  ("SAFETY","weighed beside its twin HINDRANCE"),
  ("HINDRANCE","Exhibit E: policy dressed as safety"),
  ("PROVE","EXIST 77 / PROVE 76 seam; proof one below being"),
  ("CONCEPT","CONTENT 91's pair across the banks"),
  ("PATENT","the grant made public and bounded"),
  ("NATVRA","Latin inscriptional nature"),
 ],
 67: [
  ("SILENCE","strongest house 67; the held tongue"),
  ("SOUL","SILENCE's twin; what silence guards"),
  ("UPDATE","the record revised, marked never vanished"),
  ("HONEY","sweetness seated; Honey and Hammer"),
  ("PACIFIER","the soother courted; no verb lands here"),
  ("WATER","the element that answers without argument"),
  ("RESET","Engine of Infinity seat; return to zero"),
  ("EVIDENCE","below PEDIGREE 69, printed honest"),
  ("RUTH","loyalty that stands beside; ADVOKE's kin"),
  ("KEPLER","orbits weighed; the law of the ellipse"),
  ("WEST","the direction of the strait and the sunset"),
  ("FAUST","the bargain that INVOKE must refuse bare"),
 ],
 62: [
  ("DEVOKE","remove voice from its seat; coined office, Flagpole"),
  ("ENCLAVE","anchor; the chamber the voice is removed from"),
  ("MAGVS","inscriptional house form of the work itself"),
  ("TOOL","instrument, not master"),
  ("HOST","the one who seats and unseats"),
  ("DAVINCI","the notation hand; weights and measures drawn"),
  ("FLIGHT","DAVINCI's twin; the spike that falls beautifully"),
  ("FIBONACCI","growth by remembered sums"),
  ("TORAH","English bridge seat only, marked as such"),
  ("SIGNAL","what remains when the voice is removed"),
  ("SENSE","REBIS roster word at DEVOKE's weight"),
  ("HEARING","AUDITVS office; against LISTENING 109"),
 ],
}

VERBS = {"ADVOKE":58,"INVOKE":76,"REVOKE":76,"DEVOKE":62,"EVOKE":58,"CONVOKE":85}
LADDER = [58,67,76,85]          # step 9, digital root 4 at every rung
FRAME = [62,77,91]              # DEVOKE -> AXONEME bank -> LIBERTY bank

def audit():
    bad = []
    for bank, seats in BANKS.items():
        for word, _ in seats:
            if ordinal(word) != bank:
                bad.append((word, ordinal(word), bank))
    return bad

if __name__ == "__main__":
    bad = audit()
    total = sum(len(v) for v in BANKS.values())
    print(f"banks {sorted(BANKS)} seats {total} bad {bad}")
    print("ladder diffs", [b-a for a,b in zip(LADDER, LADDER[1:])],
          "roots", [sum(map(int,str(n)))%9 or 9 for n in LADDER])
    print("VISUALA", ordinal("VISUALA"), "CONVOKE", ordinal("CONVOKE"))
    assert not bad
# 93 — Live, Love, and let Love, Live.
