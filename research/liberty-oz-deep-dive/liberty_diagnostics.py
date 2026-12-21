#!/usr/bin/env python3
# 93 — LIBERTY OZ edition diagnostics. Method of Science, Aim of Religion.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe, -ARR,
# All Rights Reserved without Prejudice. Under the Authority of the Living
# Man, standing in his Reservation.
# MECHANISM: re-derive page counts (pdfinfo), byte hashes (sha256) and
# whitespace-normalized text hashes (pdftotext -layout) for the three tiers
# plus the two duplicate renderings, then assert the tier deltas and the
# sound-root arithmetic seated in edition_registry.json. Any drift between
# the PDFs on disk and the registry fails loud — MEASURE, SIGN, VERIFY.
# DOCTRINE: a registry that cannot re-prove itself is a claim, not a finding.
import hashlib, json, math, pathlib, re, subprocess, sys

ROOT = pathlib.Path.home() / "workspace/pontifex/research/liberty-oz-deep-dive"
REG = json.loads((ROOT / "edition_registry.json").read_text())
FAIL = []

def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not cond:
        FAIL.append(name)

def pdf_pages(path):
    out = subprocess.run(["pdfinfo", str(path)], capture_output=True, text=True).stdout
    return int(re.search(r"^Pages:\s+(\d+)", out, re.M).group(1))

def pdf_text(path):
    return subprocess.run(["pdftotext", "-layout", str(path), "-"],
                          capture_output=True, text=True).stdout

def norm_hash(text):
    return hashlib.sha256(re.sub(r"\s+", " ", text).strip().encode()).hexdigest()

tiers = {}
for ed in REG["editions"]:
    p = pathlib.Path(ed["file"].replace("~/", str(pathlib.Path.home()) + "/"))
    tiers[ed["tier"]] = ed
    check(f"{ed['tier']} exists", p.exists(), str(p))
    if not p.exists():
        continue
    check(f"{ed['tier']} pages", pdf_pages(p) == ed["pages"], f"{pdf_pages(p)} vs {ed['pages']}")
    check(f"{ed['tier']} bytes", p.stat().st_size == ed["bytes"])
    check(f"{ed['tier']} sha256",
          hashlib.sha256(p.read_bytes()).hexdigest() == ed["sha256"])
    t = pdf_text(p)
    check(f"{ed['tier']} normalized-text hash",
          norm_hash(t).startswith(ed["normalized_text_sha256_prefix16"]))
    check(f"{ed['tier']} no price printed", "$" not in t)
    check(f"{ed['tier']} 2027 copyright footer", "Copyright 2027" in t)
    ed["_text"] = t

for dup in REG["duplicates"]:
    p = pathlib.Path(dup["file"].replace("~/", str(pathlib.Path.home()) + "/"))
    named = tiers[dup["of_tier"]]
    check(f"dup {dup['of_tier']} pages", pdf_pages(p) == dup["pages"])
    check(f"dup {dup['of_tier']} text-identical to named",
          norm_hash(pdf_text(p)) == norm_hash(named["_text"]))
    check(f"dup {dup['of_tier']} bytes differ (Letter vs A4)",
          hashlib.sha256(p.read_bytes()).hexdigest() != named["sha256"])

# Tier deltas: the architecture in numbers.
check("pages 20<31<38", [tiers[t]["pages"] for t in ("teacher", "student", "adept")] == [20, 31, 38])
check("adept-student = +7pp", tiers["adept"]["pages"] - tiers["student"]["pages"] == 7)
check("student-teacher = +11pp", tiers["student"]["pages"] - tiers["teacher"]["pages"] == 11)
check("teacher holds key Q&A x6", tiers["teacher"]["_text"].count("Teacher key held") == 6)
check("student keys withheld", "KEYS WITHHELD" in tiers["student"]["_text"]
      and "Answer key present in this edition" in tiers["student"]["_text"])
check("adept keys withheld", "KEYS WITHHELD" in tiers["adept"]["_text"])
check("adept A-exercises 18 (A1/A2/A3 x6)",
      all(tiers["adept"]["_text"].count(f"A{i}.") == 6 for i in (1, 2, 3)))
check("student inquiries 7-12 marked Adept work x6",
      tiers["student"]["_text"].count("Inquiries 7 to 12 are Adept Gold work") == 6)
check("adept final Q12 present, student absent",
      "12. Complete MEASURE" in tiers["adept"]["_text"]
      and "12. Complete MEASURE" not in tiers["student"]["_text"])

# Sound-root / number court, recomputed.
check("31^3=29791", 31**3 == 29791)
check("77^3=456533", 77**3 == 456533)
check("1331=11^3", 11**3 == 1331)
check("13,22,31 AP diff 9, sum 66", 22-13 == 31-22 == 9 and 13+22+31 == 66)
check("C(12,2)=66", math.comb(12, 2) == 66)
check("LIBERTY ordinal=91", sum(ord(c)-64 for c in "LIBERTY") == 91)
check("432 vs 440 = -31.77 cents", abs(1200*math.log2(432/440) + 31.77) < 0.01)
check("48k Nyquist 24k, 432 not integer divisor", 48000//2 == 24000 and 48000 % 432 != 0)
check("1331Hz above 432Hz (floor is numeric seat)", 1331 > 432)

print(f"\n{'ALL GREEN' if not FAIL else 'FAILURES: ' + ', '.join(FAIL)}")
sys.exit(1 if FAIL else 0)
# 93 — Live, Love, and let Love, Live.
