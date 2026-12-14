#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge."
# PONTIFEX_WEIGHING.PY — South America Source 2. MECHANISM: banks
# ordinal-29 (unified order), Agrippa-on-Aymara DERIVED (digraph
# sums, ejective mark silent, w/ñ unseated), English ordinal-26
# bridge (ñ folded n, apostrophe silent — bridge law stated).
# Exact-93 check over every seat-word in every bank; absences
# printed with flanks, never dressed attested.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
from aymara_corpus import AY29, AGRIPPA, ORDINAL, fold, tokenize_letters
def weigh(w):
    ch, foreign = tokenize_letters(w)
    ordinal = sum(ORDINAL.get(c,0) for c in ch) if not foreign else None
    agrippa = None if (foreign or any(c not in AGRIPPA for c in ch)) else sum(AGRIPPA[c] for c in ch)
    eng = sum(ord(c)-96 for c in fold(w).replace("ñ","n") if 'a' <= c <= 'z')
    return ordinal, agrippa, eng, ch
WORDS = ["AYMARA","AYMAR ARU","NAYRA","QHIPA","PACHA","INTI","PHAXSI","WIPHALA",
 "TIWANAKU","TAYPI QALA","QULLASUYU","AYLLU","MARKA","ARU","JISA","JANI","INA",
 "WAWA","MAMA","TATA","CHUYMA","QAMASA","AJAYU","WAK'A","ACHACHILA",
 "APU","TITIQAQA","MAYA","PAYA","KIMSA","PUSI","PHISQA",
 "SUXTA","PAQALQU","KIMSAQALQU","LLÄTUNKA","TUNKA","PATAKA","WARANQA","CH'USA",
 "KAMISARAKI","WALIKI","JALLALLA","SUMA QAMAÑA","QAMAÑA","NAYRA MARA",
 "QHIPA MARA","KUNTURI","KUKA","CH'UÑU","T'ANT'A","JACH'A","JISK'A","MUNATA"]
if __name__ == "__main__":
    for w in WORDS:
        o,a,e,ch = weigh(w); print(f"{w:16s} ordinal29={o} agrippa={a} english26={e} chairs={ch}")
    print("93 check:")
    hits = [(w,)+weigh(w)[:3] for w in WORDS if 93 in weigh(w)[:3]]
    print(hits if hits else " no exact-93 seat-word in any bank")
    # flanks: nearest values to 93 per bank
    for idx,name in [(0,"ordinal29"),(1,"agrippa"),(2,"english26")]:
        vals = sorted((weigh(w)[idx],w) for w in WORDS if weigh(w)[idx] is not None)
        below = [v for v in vals if v[0] < 93][-3:]; above = [v for v in vals if v[0] > 93][:3]
        print(name,"below93",below,"above93",above)
# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
