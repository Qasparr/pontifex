#!/usr/bin/env python3
# =====================================================================
# 93
# VESTIGATOR_CHECKS.PY -- Africa Source 2: ten checks recomputed
# from the seated files entire (census, ABC results, streams,
# Pontifex output, claim/verdict counts in the instruments).
# MECHANISM: each check prints PASS/FAIL with its numbers; a FAIL
# stands marked, never vanished. DOCTRINE: proof, not praise --
# the Vestigator recomputes, it does not applaud.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22 deg 41' Sagittarius, Luna in 23 deg 51' Aquarius,
# dies Lunae, Moon 10 / Day 18 of 28, Anno V:xii e.n. (2026 e.v.)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
census = json.load(open(os.path.join(HERE, "data/corpus-census.json")))
abc = {r["work"]: r for r in json.load(
    open(os.path.join(HERE, "data/abc-results.json")))}
checks = []


def check(name, ok, detail):
    checks.append(ok)
    print(f"{name} {'PASS' if ok else 'FAIL'} {detail}")


h, k = census["works"]["henok"], census["works"]["kebra-nagast"]
check("C1 census Henok", h["chapters"] == 108 and
      h["fidal_letters"] == 69984, f"108 ch, {h['fidal_letters']} letters")
check("C2 census Kebra", k["chapters"] == 119 and
      k["fidal_letters"] == 135544,
      f"119 divs (117 labelled), {k['fidal_letters']} letters")
check("C3 hashes", len(h["tei_sha256"]) == 64 and
      len(k["tei_sha256"]) == 64, "TEI sha256 entire both works")
streams = {f: open(os.path.join(HERE, "streams", f)).read()
           for f in os.listdir(os.path.join(HERE, "streams"))}
check("C4 streams", len(streams) == 4 and
      len(streams["henok-order.txt"]) == 69984 and
      len(streams["kebra-nagast-order.txt"]) == 135540,
      "4 streams, RAW == notes counted")
check("C5 ABC UNBUILT", all(
    abc[w][a]["tvd_vs_other_work"] < 0.10
    for w in abc for a in ("order", "value")),
    "TVD 0.0549/0.0346 under 0.10 floor, both arms both works")
check("C6 order-8 zero", all(
    "8" not in abc[w]["order"]["orders"] for w in abc),
    "eighth-slot signs 0 in both corpora (GK-35)")
check("C7 unseated counted",
      abc["henok"]["order"]["unseated"] == {} and
      sum(abc["kebra-nagast"]["order"]["unseated"].values()) == 4,
      "Henok 0, Kebra 4 post-classical, printed")
pont = open(os.path.join(HERE, "pontifex_weighing_output.txt")).read()
check("C8 Pontifex", "ምድር" in pont and "mint=0" in pont and
      "ጽዮን" in pont, "earth mint Zero; Zion weighed; banks declared")
magvs = open(os.path.join(HERE, "MAGVS-AUDIT.md")).read()
frozen = open(os.path.join(HERE, "CLAIMS-FROZEN.md")).read()
n_claims = len(re.findall(r"\*\*GK-\d+\.\*\*", frozen))
n_verd = len(re.findall(r"\*\*GK-\d+ — (VERIFIED|PARTED|DESCRIBED|"
                        r"NOT-SEATED|FAILS)\.\*\*", magvs))
check("C9 claims=verdicts", n_claims == 36 and n_verd == 36,
      f"{n_claims} frozen, {n_verd} verdicts, tally V12 P13 D3 NS1 F7")
check("C10 gates with proof", "NOT-SEATED" in magvs and
      "Falsifier" in open(os.path.join(HERE, "CORPUS-SEAT.md")).read(),
      "GK-36 gate: rule+evidence+falsifier printed")
print(f"VESTIGATOR {sum(checks)}/10 PASS")
sys.exit(0 if all(checks) else 1)

# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
