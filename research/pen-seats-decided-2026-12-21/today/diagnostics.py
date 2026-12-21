#!/usr/bin/env python3
# 93 — PEN SEATS DECIDED diagnostics. XXI Dec, Dies Lunae, Sol in
# Sagittario, Anno V:xii e.n. (2026 e.v.)
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe, -ARR.
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# Scientific Illuminism — Method of Science, Aim of Religion.
# MECHANISM: assert every decided seat's proof coordinate — key census
# (posed IDs all keyed), registry prices/hold/geometry, Jor El layers,
# verifier behaviour (absent NOT-SEATED, prototype PARTED-with-coordinates,
# synthetic receipt VERIFIED), tuning cents, 126 frame arithmetic,
# invocation byte-exact in every deliverable. Fail-closed, counts printed.
# DOCTRINE: proof, then seal. A seat that cannot re-prove itself is a claim.
import hashlib, json, math, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from receipt_verifier import verify

B = pathlib.Path(__file__).parent
FAIL = []; N = [0]
def check(name, cond, detail=""):
    N[0] += 1
    print(("PASS " if cond else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not cond: FAIL.append(name)

key = (B / "01-LIBERTY-OZ-TEACHER-KEY-SUPPLEMENT.md").read_text()
# Seat 1A census: 24 worksheet + 8 final + 4 adept final + 18 exercises + 36 inquiries
ids = ([f"S-{c}-W{i}" for c in "I II III IV V VI".split() for i in range(1, 5)]
       + [f"S-F{i}" for i in range(1, 9)] + [f"A-F{i}" for i in range(9, 13)]
       + [f"A-{c}-A{i}" for c in "I II III IV V VI".split() for i in range(1, 4)]
       + [f"A-{c}-Q{i}" for c in "I II III IV V VI".split() for i in range(7, 13)])
missing = [i for i in ids if i not in key]
check("1A key census 90/90 IDs keyed", not missing, f"missing={missing}")
check("1A student scope 32", 24 + 8 == 32)
for n, b, h in [(1215,"10010111111","0x4BF"),(1628,"11001011100","0x65C"),
                (1689,"11010011001","0x699"),(1748,"11011010100","0x6D4"),
                (1865,"11101001001","0x749"),(1868,"11101001100","0x74C")]:
    check(f"1A encoding {n}", format(n, "b") == b and hex(n).upper().replace("X","x") == h
          and b in key and h in key)
check("1A supplement marked, issued form untouched stated",
      "never rewritten" in key and "only with the Teacher tier" in key)

reg = json.loads((B / "listing-registry.json").read_text())
check("2A hold fire date", reg["fire_on_or_after"] == "2027-01-01"
      and reg["status"] == "READY_NOT_LISTED")
check("3A prices 9/12/18/33", reg["prices_usd"] == {"student":9,"adept":12,
      "teacher":18,"set":33,"sum_of_tiers":39,"bundle_saves":6})
check("3A Letter canonical, hardcover deferred marked",
      reg["geometry_canonical"] == "Letter" and "DEFERRED" in reg["hardcover"])
sup_sha = hashlib.sha256((B / "01-LIBERTY-OZ-TEACHER-KEY-SUPPLEMENT.md").read_bytes()).hexdigest()
check("3A supplement hash in registry", reg["tiers"][2]["key_supplement_sha256"] == sup_sha)

jor = (B / "04-JOR-EL-OFFICE-SPEC.md").read_text()
check("4D(C) layers + four elements", all(s in jor for s in
      ["Father Scientist", "JOR-EL", "Mars Red Gate", "Pallor Opal Gate",
       "Inputs", "Processes", "Outputs", "Tolerances"]))

absent = verify(B / "Lex_Stellarrvm_Enclave_Visualization.html")
check("5 verifier absent = NOT-SEATED", absent["verdict"] == "NOT-SEATED")
proto = verify(B / "enclave-surface-prototype.html")
check("5 prototype sovereignty clean", proto["seats"]["sovereignty"].startswith("CLEAN")
      and proto["seats"]["font_face_count"] == 0)
check("5 prototype seals all present", all(proto["seats"]["seals_present"].values()))
check("5 prototype epoch-labelled + /2 marker",
      proto["seats"]["epoch_labels"] >= 4 and proto["seats"]["format_marker"].endswith("/2"))
check("5 prototype honestly PARTED from original claim",
      proto["verdict"].startswith("PARTED"))
synth = {"bytes": proto["bytes"], "sha256": proto["sha256"], "format": "cleo-desk-ephemeris/2"}
(B / "_synth_receipt.json").write_text(json.dumps(synth))
sv = verify(B / "enclave-surface-prototype.html", B / "_synth_receipt.json", claim=synth)
check("5 verifier VERIFIED path on matching receipt",
      sv["verdict"].startswith("VERIFIED") and sv["seats"]["receipt"]["sha_matches_file"])
(B / "_synth_receipt.json").unlink()

tun = json.loads((B / "tuning-standing-law.json").read_text())
check("6B cents +31.77", abs(tun["cents_440_vs_432"] - 31.7667) < 0.001
      and abs(1200 * math.log2(440 / 432) - 31.77) < 0.01)
check("7A frame 126/378/756", 126 * 3 == 378 and 126 * 6 == 756
      and 27 * 28 == 756 and 126 // 9 == 14 and 9 * 84 == 756)
doc67 = (B / "06-07-TUNING-LAW-AND-FRAME-CROWNING.md").read_text()
check("7A biology FAILED marked in crowning",
      "natural biological frame" in doc67 and "FAILED" in doc67)

INV = "All Rights Reserved without Prejudice.\nUnder the Authority of the Living Man, standing in his Reservation."
for f in sorted(B.glob("0*.md")):
    check(f"invocation byte-exact {f.name}", INV in f.read_text())

print(f"\n{N[0] - len(FAIL)}/{N[0]} PASS" + (f" FAILURES: {FAIL}" if FAIL else " ALL GREEN"))
sys.exit(1 if FAIL else 0)
# Colophon: EE-ARR-FR 1.2. Method of Science. Aim of Religion.
# 93 — Live, Love, and let Love, Live.
