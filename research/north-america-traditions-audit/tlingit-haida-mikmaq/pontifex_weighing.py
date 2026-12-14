#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# PONTIFEX_WEIGHING.PY — North America Source 8. MECHANISM: seat-words
# weighed in ordinal-of-own-order (Mi'kmaq ORDER-18 attested chairs;
# Tlingit/Haida letter-order DERIVED, printed), Agrippa-on-tongue
# DERIVED (unseated chairs print UNSEATED, never zero-filled), and
# English ordinal-26 bridge. 93 seat checked honestly, tier-printed.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
from thm_corpus import MK_ORDER, HA_LETTERS, AGRIPPA, fold

# Tlingit letter order seat (DERIVED): popular-orthography letters in
# dictionary order as printed in the apparatus; digraphs weighed as
# their letters here, boundary printed in PONTIFEX-WEIGHING.md.
TL_ORDER = list("achdeéfghijklnstuwxy'.")
MK_ORD = {c: i + 1 for i, c in enumerate(MK_ORDER)}
HA_ORD = {c: i + 1 for i, c in enumerate(HA_LETTERS)}
TL_ORD = {c: i + 1 for i, c in enumerate(TL_ORDER)}

def weigh(word, bank):
    w = fold(word).replace("á", "a").replace("é", "e").replace("í", "i")
    w = w.replace("ó", "o").replace("ú", "u")
    chars = [c for c in w if c.isalpha() or c in "'.ɨ"]
    ordinal = (sum(bank[c] for c in chars)
               if chars and all(c in bank for c in chars) else None)
    agrippa = (sum(AGRIPPA[c] for c in chars)
               if chars and all(AGRIPPA.get(c) for c in chars) else None)
    eng = sum(ord(c) - 96 for c in w if "a" <= c <= "z")
    return ordinal, agrippa, eng, chars

WORDS = {
 "tlingit": (TL_ORD, ["LINGIT", "TLINGIT", "YEIL", "CHAAK", "GOOCH",
             "AT.OOW", "NAAXEIN", "TINAA", "HAA", "AAN", "XAAY",
             "KEET", "XUTS", "CHAAK'", "YEIL'"]),
 "haida": (HA_ORD, ["HAIDA", "XAAD", "KIL", "XUUYA", "TSAAK",
           "GYAA'AANG", "HAIDA GWAII", "HLGAA GILDA", "SKIDEGATE",
           "MASSET", "KAIGANI"]),
 "mikmaq": (MK_ORD, ["MIKMAQ", "MI'KMAQ", "MI'KMAWI'SIMK",
           "KOMQWEJWI'KASIKL", "GOMGWEJUI'GASIT", "MSIT", "NJJINEN",
           "WI'KATIKN", "LNU", "MAWIO'MI", "KESPEK", "UNAMA'KIK",
           "SIPEKNE'KATIK", "PIKTAQ", "AQAM", "NE'WT", "TA'PU",
           "SI'ST", "NEW", "NA'N"]),
}

if __name__ == "__main__":
    for tongue, (bank, words) in WORDS.items():
        print("==", tongue)
        for w in words:
            o, a, e, ch = weigh(w, bank)
            print(f"{w:22s} ordinal={o} agrippa={a} english26={e} {ch}")
    print("93 check:")
    hits = []
    for tongue, (bank, words) in WORDS.items():
        for w in words:
            o, a, e, _ = weigh(w, bank)
            if 93 in (o, a, e): hits.append((tongue, w, o, a, e))
    print(" 93 HITS", hits if hits else "none — seat empty, printed")
# 93 — Live, Love, and let Love, Live.
