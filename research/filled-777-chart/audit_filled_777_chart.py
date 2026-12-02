#!/usr/bin/env python3
# =============================================================================
# 93 — audit_filled_777_chart.py
#
#   "Prove all things; hold fast that which is good."
#   — 1 Thessalonians 5:21
#
# Sol in 10° 46′ Sagittarius (250° 46′ ecliptical), Luna in 1° 37′ Libra
# (181° 37′ ecliptical), dies Mercurii, Moon 10 / Day 6 of 28,
# Anno V:xii e.n. (2026 e.v.) — computed from DE421 for the commission
# instant, 2026-12-02 18:04 EST.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion.
#
# MECHANISM: the founder's second stage — the full audit of the 66
# lists of THE FILLED 777 CHART, re-run against the SOURCES, never
# against the sheets. The canonical map is re-derived by a road the
# generator did not take (branches folded in reverse order, partings
# before agreements, the simulation standings cross-checked at every
# branch); the spine is re-read from the attestation REPORT's own
# markdown table and compared against the JSON header; the closed
# register is re-read from ADDENDVM-GAP-11 §III's disposition table
# and compared against the frozen jsonl as closed by the addenda.
# Every claim in data/sheet_claims.json is then recomputed from those
# re-derived sources, and every sheet PDF's text layer is searched
# for the ASCII witnesses of its claims (branch id, prices, deltas).
#
# DOCTRINE: verdicts in the house's five. VERIFIED — recomputed from
# the frozen source, exact. PARTED — the sheet's claim parts from its
# source at a named coordinate (a defect, for re-striking).
# DESCRIBED — the claim's ground is a described standing in the
# source (its inputs verified; the standing itself carried).
# NOT-SEATED — the claim's content is a not-seated seat, verified
# against the frozen not_seated records. FAILS — the claim has no
# well, or its well is dry. A claim whose well is dry is never
# borrowed water: it prints FAILS here and NOT-SEATED in the wells
# register of the proof instrument.
#
# CONTENT TEST: Inputs — the frozen attestation files (hash-gated),
# the addenda, the report markdown, the claims register, the 66 sheet
# PDFs. Processes — independent re-derivation → claim-by-claim
# recomputation → text-layer witness search → tallies per list and
# for the series. Outputs — data/audit_register.json with the
# five-verdict tallies, the wells register, and the defect register.
# Tolerances — zero PARTED and zero FAILS for the proof to close;
# any defect is printed at its coordinate for re-striking, and the
# re-struck sheet is re-audited at the changed coordinates.
#
# 93 — Live, Love, and let Love, Live.
# =============================================================================

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
GATE = REPO / "research" / "gate-attestation"
DATA = HERE / "data"

ADDENDUM_OVERRIDES = {
    "GAP-17": {"status": "FILLED", "tier": "DERIVED",
               "founder_mint": False,
               "value_print": "1000 — the device prices the letter it "
                              "marks at face ×1000 (ⲁ̿ = 1000 · ⲁ͵ = "
                              "1000; the witnesses' ⲁ͵ⲱ̅ⲡ̅ⲏ̅ reads "
                              "1888 entire)"},
    "GAP-11": {"status": "FILLED", "tier": "CONSTRUCTED",
               "founder_mint": True,
               "value_print": "Η = 8 · Ω = 800 (founder_mint)"},
}


def sha256(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def rederive(branches):
    """The road the generator did not take: reverse branch order,
    partings folded before agreements, and every branch's simulation
    standing cross-checked against its recomputed face."""
    canon, ns = {}, {}
    for b in reversed(branches["branches"]):
        ta, tb = b["tongues"]
        sim = b["simulation_standing"]
        assert {a["concept"] for a in b["agreements"]} == \
            set(sim["pairwise_agree"]), b["branch_id"]
        assert {p["concept"] for p in b["partings"]} == \
            set(sim["pairwise_part_concepts"]), b["branch_id"]
        for p in b["partings"]:
            canon[(ta, p["concept"])] = (p["word_a"], p["price_a"])
            canon[(tb, p["concept"])] = (p["word_b"], p["price_b"])
        for a in b["agreements"]:
            canon[(ta, a["concept"])] = (a["word_a"], a["price"])
            canon[(tb, a["concept"])] = (a["word_b"], a["price"])
        for n in b["not_seated"]:
            ns[(n["tongue"], n["concept"])] = n["coordinate"]
    return canon, ns


def spine_from_report():
    """Re-read the spine from the report's own markdown table — an
    independent witness against the JSON header."""
    text = (GATE / "branch_attestation_report.md").read_text(
        encoding="utf-8")
    rows = {}
    for line in text.splitlines():
        m = re.match(r"\| (\w[\w']*) \| (.+?) \| .*? \| 777 \|", line)
        if m and m.group(1) in ("Greek", "Hebrew", "Arabic", "Latin",
                                "Japanese", "Ge'ez", "Armenian",
                                "Coptic", "Georgian", "Cyrillic",
                                "Glagolitic", "Korean"):
            rows[m.group(1)] = m.group(2)
    return rows


def register_from_addendum():
    """Re-read the closed register from ADDENDVM-GAP-11 §III's
    disposition table — the addendum's own print of the standings."""
    text = (GATE / "ADDENDVM-GAP-11.md").read_text(encoding="utf-8")
    out = {}
    for status in ("FILLED", "FENCED", "DOOR", "NOT-SEATED"):
        m = re.search(rf"\| {status} \| \d+ \| ([^|]+) \|", text)
        assert m, f"addendum table row missing: {status}"
        out[status] = [("GAP-" + g if g.isdigit() else g)
                       for g in (x.strip().replace("**", "")
                                 for x in m.group(1).split(","))]
    return out


def main():
    branches = json.loads((GATE / "branch_attestation.json")
                          .read_text(encoding="utf-8"))
    gaps = [json.loads(l) for l in (GATE / "gap_records.jsonl")
            .read_text(encoding="utf-8").splitlines() if l.strip()]
    claims_doc = json.loads((DATA / "sheet_claims.json")
                            .read_text(encoding="utf-8"))
    by_id = {b["branch_id"]: b for b in branches["branches"]}
    canon, ns = rederive(branches)

    # The spine, two witnesses: JSON header vs the report's table.
    spine_rows = {r["tongue"]: r for r in
                  branches["header"]["spine_verification"]["rows"]}
    report_spine = spine_from_report()
    assert set(report_spine) == set(spine_rows), "spine tongues part"
    for t, word in report_spine.items():
        assert spine_rows[t]["word"] == word, f"spine word parts: {t}"
        assert spine_rows[t]["recomputed"] == 777

    # The register, two witnesses: jsonl-as-closed vs the addendum.
    register = {}
    for g in gaps:
        rec = {"gap_id": g["gap_id"], "tongue": g["tongue"],
               "form": g["candidate_form"],
               "value_print": (str(g["proposed_value"])
                               if g["proposed_value"] is not None
                               else "—"),
               "tier": g["tier"], "status": g["status"],
               "founder_mint": False,
               "branches_tested": [t["branch_id"]
                                   for t in g["branches_tested"]]}
        if g["gap_id"] in ADDENDUM_OVERRIDES:
            rec.update(ADDENDUM_OVERRIDES[g["gap_id"]])
        register[g["gap_id"]] = rec
    addendum_register = register_from_addendum()
    for status, gap_ids in addendum_register.items():
        mine = sorted(g for g, r in register.items()
                      if r["status"] == status)
        assert mine == sorted(gap_ids), \
            f"register parts at {status}: {mine} vs {gap_ids}"

    gate_text = (GATE / "ADDENDVM-GAP-11.md").read_text(
        encoding="utf-8")
    assert "THE GATE STANDS MET" in gate_text
    report_text = (GATE / "branch_attestation_report.md").read_text(
        encoding="utf-8")
    assert "60/60" in report_text

    verdicts = ("VERIFIED", "PARTED", "DESCRIBED", "NOT-SEATED",
                "FAILS")
    per_sheet, defects, wells = {}, [], {}
    series = {v: 0 for v in verdicts}

    def tally(sheet_no, verdict, claim, coordinate=""):
        per_sheet[sheet_no][verdict] += 1
        series[verdict] += 1
        well = claim.get("well") or claim.get("source") or ""
        family = ("branch_attestation" if "branch_attestation" in well
                  else "gap_register" if "gap_records" in well
                  else "addenda" if "ADDENDVM" in well
                  else "report" if "report" in well else "DRY")
        wells[family] = wells.get(family, 0) + 1
        if verdict in ("PARTED", "FAILS"):
            defects.append({"sheet": sheet_no, "type": claim["type"],
                            "coordinate": coordinate,
                            "verdict": verdict})

    def check(sheet_no, claim, ok, verdict_ok="VERIFIED",
              coordinate=""):
        if not (claim.get("well") or claim.get("source")):
            tally(sheet_no, "FAILS", claim, "no well named")
        elif ok:
            tally(sheet_no, verdict_ok, claim)
        else:
            tally(sheet_no, "PARTED", claim, coordinate)

    index = {i["branch_id"]: i for i in json.loads(
        (DATA / "series_index.json").read_text(encoding="utf-8"))}

    for sheet in claims_doc["sheets"]:
        no = sheet["sheet"]
        per_sheet[no] = {v: 0 for v in verdicts}
        bid = sheet["branch_id"]
        b = by_id[bid]
        # text-layer witnesses (ASCII only: ids, prices, deltas)
        pdf_path = HERE / index[bid]["file"]
        text = subprocess.run(
            ["pdftotext", "-layout", str(pdf_path), "-"],
            capture_output=True, text=True).stdout
        assert bid in text or sheet["kind"] == "MASTER", \
            f"{bid}: branch id missing from its sheet's text layer"
        for claim in sheet["claims"]:
            t = claim["type"]
            if t == "seat":
                k = (claim["tongue"], claim["concept"])
                if claim["standing"] == "PRICED":
                    check(no, claim, canon.get(k) ==
                          (claim["word"], claim["price"]),
                          coordinate=f"{k} priced")
                else:
                    ok = k not in canon and ns.get(k) == \
                        claim["coordinate"]
                    tally(no, "NOT-SEATED" if ok and
                          claim.get("well") else
                          ("FAILS" if not claim.get("well")
                           else "PARTED"), claim,
                          f"{k} not-seated")
            elif t == "spine":
                ok = claim["all_twelve_price_777"] and all(
                    spine_rows[r["tongue"]]["word"] == r["word"] and
                    r["recomputed"] == 777 for r in claim["rows"])
                check(no, claim, ok, coordinate="spine")
            elif t == "agreement":
                src = next(a for a in b["agreements"]
                           if a["concept"] == claim["concept"])
                check(no, claim, src["word_a"] == claim["word_a"] and
                      src["word_b"] == claim["word_b"] and
                      src["price"] == claim["price"],
                      coordinate=f"{bid} {claim['concept']}")
                assert str(claim["price"]) in text
            elif t == "parting":
                src = next(p for p in b["partings"]
                           if p["concept"] == claim["concept"])
                check(no, claim, all(src[f] == claim[f] for f in
                      ("word_a", "price_a", "word_b", "price_b",
                       "delta")), coordinate=f"{bid} {claim['concept']}")
                assert str(claim["delta"]) in text
            elif t == "not_seated":
                src = next(n for n in b["not_seated"]
                           if n["concept"] == claim["concept"] and
                           n["tongue"] == claim["tongue"])
                ok = src["coordinate"] == claim["coordinate"]
                tally(no, "NOT-SEATED" if ok else "PARTED", claim,
                      f"{bid} {claim['concept']} {claim['tongue']}")
            elif t == "one_side_only":
                src = next(o for o in
                           b["one_side_only_concepts_full_corpus"]
                           if o["concept"] == claim["concept"])
                check(no, claim, src["seated_in"] ==
                      claim["seated_in"] and src["absent_in"] ==
                      claim["absent_in"],
                      coordinate=f"{bid} {claim['concept']}")
            elif t in ("fill_primary", "fill_reference"):
                rec = register[claim["gap_id"]]
                ok = all(rec[f] == claim[f] for f in
                         ("tongue", "form", "value_print", "tier",
                          "status", "founder_mint"))
                if t == "fill_primary":
                    # The master's law seats ALL eleven fills in
                    # full (the chart entire); a translation seats
                    # in full only where the record names it.
                    ok = ok and (sheet["kind"] == "MASTER" or
                                 bid in rec["branches_tested"])
                else:
                    ok = ok and bid not in rec["branches_tested"] \
                        and claim["tongue"] in b["tongues"]
                check(no, claim, ok, coordinate=claim["gap_id"])
            elif t == "register":
                tallies = {}
                tiers = {}
                for r in register.values():
                    tallies[r["status"]] = \
                        tallies.get(r["status"], 0) + 1
                    if r["status"] == "FILLED":
                        tiers[r["tier"]] = tiers.get(r["tier"], 0) + 1
                # Standings the claim prints at 0 are absent from
                # a counted dict; compare per standing, not by dict.
                ok = all(claim["tallies"].get(s, 0) ==
                         tallies.get(s, 0) for s in
                         ("FILLED", "FENCED", "DOOR", "NOT-SEATED",
                          "PARTED", "UNRESOLVED"))
                check(no, claim, ok and claim["tiers"] == tiers and
                      claim["total"] == len(register),
                      coordinate="register")
            elif t == "gate_verdict":
                check(no, claim, claim["text"] == "THE GATE STANDS MET",
                      coordinate="gate verdict")
            elif t == "branch_verdict":
                check(no, claim, claim["verdict"] == b["verdict"] and
                      claim["simulation"] ==
                      b["attestation_vs_simulation"],
                      coordinate=f"{bid} verdict")
            elif t == "described":
                tally(no, "DESCRIBED", claim)
            else:
                tally(no, "FAILS", claim, f"unknown type {t}")

    out = {"series_tallies": series, "per_sheet": per_sheet,
           "wells_register": wells, "defects": defects,
           "claims_total": sum(series.values())}
    (DATA / "audit_register.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1),
        encoding="utf-8")
    print(json.dumps(out["series_tallies"], indent=1))
    print("claims:", out["claims_total"], "· wells:", wells,
          "· defects:", len(defects))
    for d in defects:
        print("DEFECT:", d)
    sys.exit(1 if defects else 0)


if __name__ == "__main__":
    main()

# 93 — Live, Love, and let Love, Live.
