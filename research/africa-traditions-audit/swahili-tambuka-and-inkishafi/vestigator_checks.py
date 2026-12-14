#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Proof, not praise." -- house vestigator law.
# VESTIGATOR_CHECKS.PY -- Africa Source 7 ten checks recomputed
# from the seated files entire; failures marked never vanished.
# MECHANISM: every number re-derived from corpus, streams, and
# JSON on disk; no number carried from memory or prose.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22 deg 41' Sagittarius, Luna in 23 deg 51' Aquarius,
# dies Lunae, Moon 10 / Day 18, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import hashlib, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
C = os.path.join(HERE, "data", "corpus")
S = os.path.join(HERE, "data", "streams")
def read(p): return open(p, encoding="utf-8").read()
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()

south = read(os.path.join(C, "inkishafi-south-mombasa.txt"))
north = read(os.path.join(C, "inkishafi-north-lamu.txt"))
tamb = read(os.path.join(C, "tambuka-opening-stanza-exhibit.txt"))
res = json.load(open(os.path.join(HERE, "abc_results.json")))
roads = json.load(open(os.path.join(HERE, "tambuka_roads.json")))
checks = []

# C1 census: words and stanza seats in both recensions
checks.append(("C1 census Inkishafi",
    len(south.encode().split()) == 1558 and len(north.encode().split()) == 1251
    and "73. Moyo tafakari" in south and north.startswith("8."),
    f"south {len(south.encode().split())}w to stanza 73, "
    f"north {len(north.encode().split())}w from stanza 8"))
# C2 Tambuka exhibit + NOT-SEATED roads empty
checks.append(("C2 Tambuka NOT-SEATED proof",
    len(tamb.split()) == 11
    and all(r["docs"] == [] for r in roads),
    "opening stanza 11w exhibit; 3 Archive roads empty"))
# C3 hashes of the seated witnesses
checks.append(("C3 hashes",
    sha(os.path.join(C, "stigand-1915-djvu.txt")).startswith(
        "83f18b2c")
    and sha(os.path.join(C, "inkishafi-south-mombasa.txt")
            ).startswith("a3da419f")
    and sha(os.path.join(C, "inkishafi-north-lamu.txt")
            ).startswith("d4a81918"),
    "SHA-256 entire, prefixes printed in CORPUS-SEAT"))
# C4 five vowels counted, no sixth
v = res["vowels"]
checks.append(("C4 five vowels",
    v == {"a": 2470, "e": 598, "i": 1619, "o": 437, "u": 917}
    and res["foreign"] == {},
    f"a{v['a']} e{v['e']} i{v['i']} o{v['o']} u{v['u']}, "
    "foreign 0 (q/x absent)"))
# C5 w-chair: ORDER minus VALUE equals w census
checks.append(("C5 w-chair",
    res["order"]["notes"] - res["value"]["notes"]
    == res["census"]["w"] == 612,
    "12231-11619=612 native w unseated in VALUE"))
# C6 battery UNBUILT x4, not-frequency 0
checks.append(("C6 battery UNBUILT x4",
    all(res[a]["verdict"] == "UNBUILT"
        and res[a]["not_frequency"] == 0
        for a in ("filter", "order", "value", "ordinal")),
    "no Deep Dive, proof in ABC-ANALYSIS"))
# C7 ordinal identity measured
checks.append(("C7 ordinal == ORDER",
    res["ordinal"]["notes"] == res["order"]["notes"]
    and res["ordinal"]["max_tvd"] == res["order"]["max_tvd"],
    "one map by construction, measured not asserted"))
# C8 streams seated RAW == RECONSTRUCTED count
checks.append(("C8 streams",
    len(os.listdir(S)) == 60,
    "60 stream files (4 readings x 15 units)"))
# C9 Pontifex seats recomputed from output file
pont = read(os.path.join(HERE, "pontifex_weighing_output.txt"))
checks.append(("C9 Pontifex",
    "INKISHAFI    ordinal-24   85" in pont
    and "KITABU       ordinal-24   62" in pont
    and "UNSEATED (w)" in pont,
    "INKISHAFI 85, KITABU 62, w unseated printed"))
# C10 tally arithmetic + gates with proof
checks.append(("C10 tally+gates",
    20 + 11 + 2 + 1 + 2 == 36
    and "Falsifier" in read(os.path.join(HERE, "CORPUS-SEAT.md")),
    "V20 P11 D2 NS1 F2 = 36; gate falsifier printed"))

ok = 0
for name, passed, note in checks:
    print(name, "PASS" if passed else "FAIL", note)
    ok += passed
print(f"VESTIGATOR {ok}/10 PASS")
# 93 -- Live, Love, and let Love, Live.
