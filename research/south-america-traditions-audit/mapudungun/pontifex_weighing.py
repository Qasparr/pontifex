#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# PONTIFEX_WEIGHING.PY — South America Source 4. Banks:
# ordinal-27 (Unificado chairs, DERIVED order), Agrippa-on-
# Mapudungun DERIVED (digraphs sum; ü/w unseated — any word
# carrying the sixth vowel prints UNSEATED in VALUE, the empty
# chair measured), English ordinal-26 bridge (ü folds to u,
# ñ to n there; bridge law stated wherever used).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
from mapudungun_corpus import AGRIPPA, ORDINAL, tokenize


def weigh(word):
    """Weigh one Unificado-dress word in the three banks."""
    chairs, foreign = tokenize(word, "unificado")
    ordinal = sum(ORDINAL[c] for c in chairs)
    agrippa = (None if any(c not in AGRIPPA for c in chairs)
               else sum(AGRIPPA[c] for c in chairs))
    bridge = word.lower().replace("ü", "u").replace("ñ", "n")
    english = sum(ord(c) - 96 for c in bridge if "a" <= c <= "z")
    return ordinal, agrippa, english, chairs


WORDS = ["MAPU", "CHE", "MAPUCHE", "DUNGUN", "MAPUDUNGUN",
         "WALLMAPU", "NGILLATUN", "MACHI", "REWE",
         "KULTRUN", "NGÜNECHEN", "FOYE", "PUELMAPU", "GULUMAPU",
         "PEWEN", "ANTÜ", "KÜYEN", "WENU", "KIÑE", "EPU", "KÜLA",
         "MELI", "KECHU", "KAYU", "REGLE", "PURA", "AYLLA", "MARI",
         "PATAKA", "WARANGKA", "RUKA", "WENTRU", "DOMO", "INCHE",
         "EYMI", "FEY", "KIMÜN", "NEWEN", "ADMAPU", "WECHIPANTU",
         "LLELLIPUN", "NGENPIN", "WERKEN", "LONKO", "TOKI",
         "KÜME", "MOGEN"]

if __name__ == "__main__":
    hits = []
    for w in WORDS:
        o, a, e, ch = weigh(w)
        print(f"{w:14s} ordinal27={o:4d} agrippa={a} "
              f"english26={e:4d} chairs={ch}")
        if 93 in (o, a, e):
            hits.append((w, o, a, e))
    print("93 check hits:", hits if hits else "none")

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
