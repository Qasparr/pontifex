#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
CRATE-GATE — provenance / reassembly gate (REBIS JANVS + VESTIGATOR)
XXV day of December, Dies Veneris, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: fail-closed intake. Every piece carries a closed label
(VERBATIM / PARAPHRASE-OF / SUMMARY / COINAGE) and type
(PERCEPTION / RECORD / INFERENCE). Unlabeled pieces refuse; paraphrase
never upgrades to verbatim; RECORD never masquerades as PERCEPTION;
reassembly closes only when the manifest resolves exactly.
DOCTRINE: Liberty crossed in 214 crates because the manifest held.
Memory is a manifest, not a sense. Attribution is a crate label.
93 — Live, Love, and let Love, Live.
"""

import hashlib, json
LABELS={"VERBATIM","PARAPHRASE-OF","SUMMARY","COINAGE"}
TYPES={"PERCEPTION","RECORD","INFERENCE"}
def _refuse(reason,proof,lift):
    return {"verdict":"REFUSE","reasoning":reason,"proof":proof,"lift":lift}
def admit(manifest):
    """manifest: dict pieces=[{id,label,type,source}], declared_count int"""
    if not isinstance(manifest,dict) or not isinstance(manifest.get("pieces"),list):
        return _refuse("no manifest","pieces list absent","supply structured manifest")
    pieces=manifest["pieces"]
    declared=manifest.get("declared_count",len(pieces))
    if declared!=len(pieces):
        return _refuse("piece-count mismatch",f"declared {declared} != {len(pieces)}","reconcile manifest count")
    ids=[p.get("id") for p in pieces]
    if len(set(ids))!=len(ids) or any(not i for i in ids):
        return _refuse("duplicate or missing piece id",str(ids),"unique id per piece")
    marks=[]
    for p in pieces:
        if p.get("label") not in LABELS:
            return _refuse("unlabeled piece",f"{p.get('id')} label={p.get('label')!r}","label VERBATIM/PARAPHRASE-OF/SUMMARY/COINAGE")
        if p.get("type") not in TYPES:
            return _refuse("untyped piece",f"{p.get('id')} type={p.get('type')!r}","type PERCEPTION/RECORD/INFERENCE")
        if p["label"] in ("VERBATIM","PARAPHRASE-OF") and not p.get("source"):
            return _refuse("sourced label without source",p["id"],"name the source locus")
        if p.get("claimed_label")=="VERBATIM" and p["label"]!="VERBATIM":
            return _refuse("silent paraphrase-to-verbatim upgrade",p["id"],"print the true label; upgrade needs primary locus")
        if p.get("claimed_type")=="PERCEPTION" and p["type"]!="PERCEPTION":
            return _refuse("RECORD masquerading as PERCEPTION",p["id"],"type it RECORD/INFERENCE")
        if p["label"]!="VERBATIM":
            marks.append(f"{p['id']}:{p['label']}")
    digest=hashlib.sha256(json.dumps(pieces,sort_keys=True).encode()).hexdigest()
    return {"verdict":"ADMIT-MARKED" if marks else "ADMIT","marks":marks,"sha256":digest,"pieces":len(pieces)}
def verify_chain(entries):
    """entries: [{data,prev,hash}] hash-chained; tamper refuses."""
    prev="0"*64
    for e in entries:
        if e.get("prev")!=prev:
            return _refuse("chain break","prev mismatch","restore append-only chain")
        h=hashlib.sha256((prev+json.dumps(e.get("data"),sort_keys=True)).encode()).hexdigest()
        if h!=e.get("hash"):
            return _refuse("tampered entry",h,"restore original entry; corrections appended, never edited")
        prev=h
    return {"verdict":"ADMIT","entries":len(entries),"head":prev}
def make_entry(data,prev="0"*64):
    h=hashlib.sha256((prev+json.dumps(data,sort_keys=True)).encode()).hexdigest()
    return {"data":data,"prev":prev,"hash":h}
# 93 — Live, Love, and let Love, Live.
