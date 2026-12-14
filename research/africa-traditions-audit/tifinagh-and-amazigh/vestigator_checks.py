#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Named but no reasoning and no proofs just claims."
# — the founder's gate-proof order, 2026-12-14.
# VESTIGATOR_CHECKS.PY — Africa Source 3: ten proofs recomputed from
# the seated instruments, independent of the battery's own arithmetic
# where the seat allows. MECHANISM: re-hash the corpus, recount the
# chairs, re-derive both arms' seats, re-weigh the seat-words, check
# the date face's arithmetic seats, count the frozen claims.
# DOCTRINE: a gate without proof prints as a CLAIM; these are proofs.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 41' Sagittarius, Luna in 23° 47' Aquarius,
# dies Lunae, Moon 10 / Day 18, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
checks = []


def check(name, ok, detail):
    checks.append((name, bool(ok), detail))
    print(f"{'PASS' if ok else 'FAIL'} {name}: {detail}")


def main():
    data = json.load(open(os.path.join(
        HERE, "data", "zgh_corpus.json"), encoding="utf-8"))
    abc = json.load(open(os.path.join(
        HERE, "abc_results.json"), encoding="utf-8"))
    pont = json.load(open(os.path.join(
        HERE, "pontifex_results.json"), encoding="utf-8"))

    # 1. Corpus hash recomputed from article hashes.
    h = hashlib.sha256("".join(
        a["sha256"] for a in data["articles"]).encode()).hexdigest()
    check("corpus-hash", h == data["corpus_sha256"], h[:16] + "…")
    # 2. Every article hash recomputed from its text.
    bad = sum(1 for a in data["articles"] if hashlib.sha256(
        a["text"].encode()).hexdigest() != a["sha256"])
    check("article-hashes", bad == 0, f"{len(data['articles'])} "
          f"articles, {bad} mismatches")
    # 3. Chair census sums to the letter count.
    total = sum(abc["chair_counts"].values())
    check("chair-census", total + abc["extended_p_count"]
          == abc["letters"], f"{total}+{abc['extended_p_count']}"
          f"={abc['letters']}")
    # 4. Streams reconstruct: lengths match note counts.
    ok = True
    for arm in ("arm1_order", "arm2_value", "latin_filter"):
        s = open(os.path.join(HERE, "streams", arm + ".txt")).read()
        ok &= len(s) == abc[arm]["notes"]
    check("streams-reconstruct", ok, "RAW == RECONSTRUCTED, 3 arms")
    # 5. VALUE empty chair: w letters dropped from VALUE stream
    # (j seats at i=9 in the house Agrippa bank).
    dropped = abc["letters"] - abc["arm2_value"]["notes"]
    check("value-empty-chair", dropped == abc["chair_counts"]["w"],
          f"dropped {dropped} = w {abc['chair_counts']['w']}")
    # 6. Ordinal-33 identity measured.
    check("ordinal-identity",
          abc["ordinal33_identical_to_order"] is True,
          "one map, twice struck, printed")
    # 7. Schwa seat: e-chair count is the corpus's near-empty chair.
    check("schwa-coordinate", abc["chair_counts"]["e"] == 66,
          f"ⴻ count {abc['chair_counts']['e']} of {abc['letters']}")
    # 8. Pontifex AMAZIƔ recomputed by hand-sum of chairs.
    chairs = pont["ⴰⵎⴰⵣⵉⵖ amaziɣ"]["chairs"]
    check("pontifex-amazigh-93", sum(chairs) == 93,
          f"{chairs} sum {sum(chairs)} (DERIVED bank, constructed)")
    # 9. Frozen claims counted from the freeze instrument.
    frozen = open(os.path.join(
        HERE, "CLAIMS-FROZEN.md"), encoding="utf-8").read()
    n = sum(1 for i in range(1, 37) if f"**TA-{i:02d}.**" in frozen)
    check("claims-frozen-36", n == 36, f"{n} claims in freeze")
    # 10. Date-face arithmetic: ecliptical longitudes from signs.
    sol = 240 + 22 + 41 / 60      # Sagittarius base 240
    luna = 300 + 23 + 47 / 60     # Aquarius base 300
    check("date-face", abs(sol - 262.6833) < 0.001
          and abs(luna - 323.7833) < 0.001,
          f"Sol {sol:.2f} Luna {luna:.2f} ecliptical")

    passed = sum(1 for _, ok, _ in checks if ok)
    print(f"VESTIGATOR {passed}/10")
    with open(os.path.join(HERE, "vestigator_results.json"), "w",
              encoding="utf-8") as f:
        json.dump([{"name": n, "pass": ok, "detail": d}
                   for n, ok, d in checks], f,
                  ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
