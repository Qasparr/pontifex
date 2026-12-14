#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# PONTIFEX_WEIGHING.PY — North America Source 7 (Inuit-Yupik & Unangan).
# MECHANISM: 93 weighing sweep, English ordinal native bank; empty seat printed empty.
# DOCTRINE: counts recomputed from seated open text; NOT-SEATED over
# invention; every assignment carries its reasoning inline.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause

WORDS="INUKTITUT QANIUJAAQPAIT QALIUJAAQPAIT KALAALLISUT YUPIK UNANGAN UNANGAM TUNUU INUIT INUPIAQ APUT QANA PIQSIRPOQ QIMUQSUQ NANUQ IGLOO KAYAK ANGUQAQ".split()
for w in WORDS:
    vals=[ord(c)-64 for c in w]
    print(w,"+".join(map(str,vals)),"=",sum(vals))
print("93 seat:",[w for w in WORDS if sum(ord(c)-64 for c in w)==93] or "EMPTY")
