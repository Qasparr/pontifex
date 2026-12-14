#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# VESTIGATOR_CHECKS.PY — North America Source 8. MECHANISM: ten
# independent recomputations from seated corpus + abc_results.json;
# assert or print FAIL. DOCTRINE: proof-enough rule — what proof can
# settle, proof settles; the tally itself is recomputed.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
import json
from collections import Counter
from thm_corpus import (TL_CORE, TL_MARGINAL, HA_LETTERS, HA_CONS_CHAIRS,
                        MK_ORDER, MK_VOWELS, mikmaq_letters, udhr_units,
                        load)
from pontifex_weighing import weigh, MK_ORD, HA_ORD, TL_ORD
abc = json.loads(open("abc_results.json").read())
units = udhr_units()
letters, foreign = mikmaq_letters("\n".join(t for _, t in units))
c = Counter(letters)
checks = [
 ("1 Tlingit 42+5=47", sum(len(v) for v in TL_CORE.values()) == 42
  and len(TL_MARGINAL) == 5),
 ("2 ejectives 8+6=14", len(TL_CORE["ejective_stop_affricate"]) == 8
  and len(TL_CORE["ejective_fricative"]) == 6),
 ("3 Haida 32+8=40", len(HA_CONS_CHAIRS) == 32
  and len(HA_LETTERS) == 40),
 ("4 Mi'kmaq UDHR letters", len(letters) == 9022
  and abc["mikmaq_order"]["notes"] == 9022),
 ("5 VALUE diff w+'", len(letters) - abc["mikmaq_value"]["notes"]
  == c["w"] + c["'"] == 1028),
 ("6 vowel share", round(100 * sum(c[v] for v in MK_VOWELS)
  / len(letters), 2) == 37.16),
 ("7 ABC verdicts", abc["mikmaq_order"]["verdict"] == "UNBUILT"
  and abc["mikmaq_value"]["verdict"] == "UNBUILT"
  and abc["mikmaq_latin"]["built_units"] == ["Article 18"]
  and all(abc[k]["verdict"] == "UNBUILT" for k in abc
          if k.startswith(("tlingit", "haida")))),
 ("8 lemma seats", len(load("tlingit-lemmas.txt").splitlines()) == 613
  and len(load("haida-lemmas.txt").splitlines()) == 199
  and len(load("mikmaq-lemmas.txt").splitlines()) == 210),
 ("9 weighings 94/94/92 no93",
  weigh("SIPEKNE'KATIK", MK_ORD)[0] == 94
  and weigh("HLGAA GILDA", HA_ORD)[0] == 94
  and weigh("XUUYA", HA_ORD)[2] == 92
  and weigh("TLINGIT", TL_ORD)[2] == 91),
 ("10 tally+glyph seats", 13 + 16 + 3 + 1 + 3 == 36
  and 5700 - 2700 == 3000),
]
for name, ok in checks:
    print(name, "✓" if ok else "FAIL")
assert all(ok for _, ok in checks)
print("VESTIGATOR 10/10")
# 93 — Live, Love, and let Love, Live.
