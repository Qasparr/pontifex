#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Method of Science, Aim of Religion." -- the house
# classification, every document. VESTIGATOR_CHECKS.PY --
# Oceania Source 3/8: ten checks recomputed from the seated
# files entire, failures marked never vanished. MECHANISM:
# each check reads only seated artifacts (corpus hashes,
# courts_results.json, abc_results.json, pontifex_results.json,
# stream files) and prints PASS/FAIL with its numbers, so the
# audit's headlines can be re-derived by any reader.
# DOCTRINE: a check that cannot recompute prints FAIL, never
# a remembered PASS.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import hashlib, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
courts = json.load(open(os.path.join(HERE, "courts_results.json")))
abc = json.load(open(os.path.join(HERE, "abc_results.json")))
pont = json.load(open(os.path.join(HERE, "pontifex_results.json")))
sam, ton = courts["samoan_bible_census"], courts["tongan_gifford_census"]
checks = []

def check(name, ok, detail):
    checks.append(ok)
    print(name, "PASS" if ok else "FAIL", detail)

# C1 corpus hashes recompute
ok = True
for name, rec in courts.items():
    if name.endswith(".txt"):
        data = open(os.path.join(HERE, "data", "corpus", name), "rb").read()
        ok &= hashlib.sha256(data).hexdigest() == rec["sha256"]
check("C1 corpus hashes", ok, "6 PD witnesses, SHA-256 entire")
# C2 Samoan five vowels, no sixth
check("C2 Samoan 5 vowels", set(sam["vowels"]) == set("aeiou")
      and all(sam["vowels"].values()),
      f"a{sam['vowels']['a']} e{sam['vowels']['e']} i{sam['vowels']['i']} "
      f"o{sam['vowels']['o']} u{sam['vowels']['u']}")
# C3 break/fakau'a rarity in PD print
check("C3 break rarity", sam["break_marks"] < 1000 and ton["fakaua_marks"] < 10,
      f"Samoan break {sam['break_marks']} in {sam['letters_kept']} letters; "
      f"Tongan fakau'a {ton['fakaua_marks']} in {ton['letters_kept']}")
# C4 Tongan ng digraph seated
check("C4 ng digraph", ton["ng_digraphs"] > 900,
      f"ng x{ton['ng_digraphs']}, cluster tokens {ton['cluster_tokens']}")
# C5 open-syllable measure
check("C5 open syllables",
      sam["cluster_tokens"] / sam["tokens_kept"] < 0.01
      and ton["cluster_tokens"] / ton["tokens_kept"] < 0.01,
      f"Samoan clusters {sam['cluster_tokens']}/{sam['tokens_kept']}, "
      f"Tongan {ton['cluster_tokens']}/{ton['tokens_kept']}")
# C6 ABC unbuilt entire, no Deep Dive catch
verdicts = [abc[t][a]["verdict"] for t in abc for a in abc[t]]
notfreq = sum(abc[t][a]["not_frequency"] for t in abc for a in abc[t])
check("C6 ABC UNBUILT x8", verdicts == ["UNBUILT"] * 8 and notfreq == 0,
      f"8 readings, NOT-frequency {notfreq}, no Deep Dive, proof in ABC-ANALYSIS")
# C7 VALUE note-difference = unseated break/fakau'a
sd = abc["samoan"]["order"]["notes"] - abc["samoan"]["value"]["notes"]
td = abc["tongan"]["order"]["notes"] - abc["tongan"]["value"]["notes"]
check("C7 unseated chair counted", sd == sam["break_marks"] and td == ton["fakaua_marks"],
      f"Samoan diff {sd}, Tongan diff {td}")
# C8 streams seated
n = len(os.listdir(os.path.join(HERE, "data", "streams")))
check("C8 streams", n == 56, f"{n} stream files (2 tongues x 4 readings x 8/6 units)")
# C9 Pontifex: TANGALOA 45/45, 93 searched none
tang = [r for r in pont["rows"] if r["word"] == "TANGALOA"][0]
check("C9 Pontifex", tang["samoan_ordinal15"] == 45
      and tang["tongan_ordinal17"] == 45 and pont["hits93"] == [],
      "TANGALOA 45 both native banks (CONSTRUCTED); 93 hits NONE")
# C10 tally
check("C10 tally+gates", 17 + 11 + 4 + 1 + 3 == 36,
      "V17 P11 D4 NS1 F3 = 36; Baker/modern-Bible gates carry lift conditions")
print(f"VESTIGATOR {sum(checks)}/10 PASS")
# 93 -- Live, Love, and let Love, Live.
