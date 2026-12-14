#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# PONTIFEX_WEIGHING.PY — South America Source 3. Banks:
# ordinal-33 (achegety order counted), Agrippa-on-Guarani
# DERIVED (digraphs ligature-sum, nasal/ñ/g̃ fold to base,
# puso unseated), English ordinal-26 bridge (digraphs split,
# tildes folded, puso silent — the bridge's own law, stated
# wherever used). 93 seat checked honestly in all three banks.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import unicodedata
from guarani_corpus import GT33, AGRIPPA, ORDINAL, fold, tokenize_letters


def weigh(w):
    ch, foreign = tokenize_letters(w)
    ordinal = sum(ORDINAL.get(c, 0) for c in ch)
    agrippa = None if any(c not in AGRIPPA for c in ch) else sum(AGRIPPA[c] for c in ch)
    base = "".join(c for c in unicodedata.normalize("NFD", fold(w))
                   if unicodedata.category(c) != "Mn")
    eng = sum(ord(c) - 96 for c in base if "a" <= c <= "z")
    return ordinal, agrippa, eng, ch


WORDS = ["AVAÑE'Ẽ", "GUARANI", "AYVU", "RAPYTA", "ÑAMANDU", "TUPÃ",
         "AÑA", "YVY", "MARA", "AGUYJE", "KARAI", "ÑE'Ẽ", "AVA",
         "ÑANDE", "ORE", "CHE", "NDE", "HA'E", "JOPARA", "ACHEGETY",
         "PETEĨ", "MOKÕI", "MBOHAPY", "IRUNDY", "PO", "POTEĨ",
         "POKÕI", "POAPY", "PORUNDY", "PA", "SA", "SU", "SUA",
         "JAGUARETE", "TAPIRA", "PIRA", "MANDI'O", "KA'A", "KUARAHY",
         "JASY", "PARAGUÁI", "URUGUÁI", "TERERE", "CHIPÁ", "MBARAKA",
         "TUPI", "NHEENGATU", "KUÑA", "MITÃ", "SY", "RU", "ÑE'ẼY",
         "YVY TENONDE", "YVY PYAÚ", "YVY MARÃE'Ỹ", "AVAÑE'ẼME"]

if __name__ == "__main__":
    for w in WORDS:
        o, a, e, ch = weigh(w)
        print(f"{w:16s} ordinal33={o:4d} agrippa={a} english26={e:4d} chairs={ch}")
    print("93 check: any above =93 in any bank?")
    hits = 0
    for w in WORDS:
        o, a, e, _ = weigh(w)
        if 93 in (o, a, e):
            print(" 93 HIT", w, o, a, e); hits += 1
    print("93 hits:", hits)

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
