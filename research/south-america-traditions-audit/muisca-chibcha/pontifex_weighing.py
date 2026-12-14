#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# PONTIFEX_WEIGHING.PY — South America Source 6. MECHANISM: three banks —
# ordinal-19 (colonial grapheme order), Agrippa-on-Muisca DERIVED, English
# ordinal-26 bridge; Greek isopsephy seat stated where a Greek form is
# honestly seatable (none forced). DOCTRINE: 93 sought, never manufactured;
# a miss prints as a miss, tier CONSTRUCTED for any bridge hit.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
from muisca_corpus import CHAIRS, AGRIPPA, ORDINAL, WITNESS, fold
def weigh(w):
    w = fold(w)
    ordinal = sum(ORDINAL.get(c, 0) for c in w)
    agrippa = None if any(c not in AGRIPPA for c in w if c.isalpha()) else sum(AGRIPPA[c] for c in w if c.isalpha())
    eng = sum(ord(c)-96 for c in w if 'a' <= c <= 'z')
    return ordinal, agrippa, eng
WORDS = [w.upper() for w in WITNESS] + ["ELDORADO", "TUMBAGA", "GUETA", "SUE", "CHIA"]
if __name__ == "__main__":
    seen = set()
    for w in WORDS:
        if w in seen: continue
        seen.add(w); o, a, e = weigh(w)
        print(f"{w:16s} ordinal19={o:4d} agrippa={a} english26={e:4d}")
    print("93 check:")
    hits = [(w, weigh(w)) for w in seen if 93 in weigh(w)]
    print(hits if hits else " no 93 in any bank among seated words — printed as miss")
# 93 — Live, Love, and let Love, Live.
