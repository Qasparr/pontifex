#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# PONTIFEX_WEIGHING.PY — South America Source 1. MECHANISM: three
# banks per word — ordinal-28 (tongue's own order counted),
# Agrippa-on-Quechua DERIVED (ligature-sum ch=28 ll=40; aspiration
# +8; ejective/tilde modifier zero; w UNSEATED), English ordinal-26
# bridge (digraphs split, apostrophe dropped, n-tilde folded to n —
# the bridge's own law, stated wherever used). DOCTRINE: no attested
# Quechua letter-value bank stands in the house record; every value
# here is DERIVED/CONSTRUCTED tier and prints as such; 93 searched
# honest, absences flanked.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
from quechua_corpus import AGRIPPA, ORDINAL, fold, tokenize_letters


def weigh(word):
    """Return (ordinal28, agrippa-or-None, english26, chairs)."""
    chairs, foreign = tokenize_letters(word)
    ordinal = sum(ORDINAL[c] for c in chairs)
    agrippa = (None if any(c not in AGRIPPA for c in chairs)
               else sum(AGRIPPA[c] for c in chairs))
    eng = sum(ord(c) - 96 for c in fold(word).replace("ñ", "n")
              if "a" <= c <= "z")
    return ordinal, agrippa, eng, chairs


WORDS = [
    # seat words: tongue, people, cords, sacred geography
    "QHICHWA", "RUNA", "SIMI", "RUNASIMI", "KHIPU", "KIPU",
    "KHIPUKAMAYUQ", "INKA", "TAWANTINSUYU", "QUSQU", "INTI",
    "PACHAMAMA", "PACHA", "APU", "AYLLU", "AYNI", "MINKA",
    "MITA", "WIRaqucha".upper(), "MAMA", "QUCHA", "KUNTUR",
    "PUMA", "LLAMA", "ALPAKA", "WIKUNA", "KINWA", "KUKA",
    "CHARKI", "KINA", "WANU", "PAMPA", "YUPANA", "TUKAPU",
    "CEQUE", "WAKA", "HUACA", "QULLANA", "YACHAY", "WASI",
    "ÑUQANCHIK", "ÑUQAYKU",
    # numerals entire (QQ-25)
    "CHUSAQ", "HUK", "ISKAY", "KIMSA", "TAWA", "PICHQA",
    "SUQTA", "QANCHIS", "PUSAQ", "ISQUN", "CHUNKA", "PACHAK",
    "WARANQA", "HUNU",
]

if __name__ == "__main__":
    for w in WORDS:
        o, a, e, ch = weigh(w)
        print(f"{w:16s} ordinal28={o:4d} agrippa={a} "
              f"english26={e:4d} chairs={ch}")
    print("93 check, all banks:")
    hits = [(w, weigh(w)) for w in WORDS if 93 in weigh(w)[:3]]
    print(" hits", [(w, v[:3]) for w, v in hits] or "NONE")
    # Flanking seats per bank: nearest below and above 93.
    for bank, idx in [("ordinal28", 0), ("agrippa", 1),
                      ("english26", 2)]:
        vals = sorted((weigh(w)[idx], w) for w in WORDS
                      if weigh(w)[idx] is not None)
        below = [v for v in vals if v[0] < 93][-3:]
        above = [v for v in vals if v[0] > 93][:3]
        print(bank, "below", below, "above", above)

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
