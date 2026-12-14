#!/usr/bin/env python3
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is the bridge."
# PONTIFEX_WEIGHING.PY — North America Source 4. MECHANISM: three banks —
# ordinal-36 (alphabet order counted, digraph/ejective one chair), Agrippa
# Latin on Diné letters (DERIVED; digraphs summed, ł=20 beside l, glottal
# unseated), English ordinal-26 bridge (diacritics folded, ł->l, ' dropped,
# stated wherever used). DOCTRINE: no attested Diné letter-value bank
# stands in the house record; nothing DERIVED is dressed ATTESTED; the 93
# seat is reported exactly as it falls, empty or filled.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
from dine_corpus import CHAIRS, AGRIPPA, ORDINAL, tokenize, fold_char
WORDS = ["DINÉ","NAVAJO","DINÉ BIZAD","DINÉ BIZAAD","NAABEEHÓ","HÓZHÓ",
         "HÓZHǪ́Ǫ́JÍ","K'É","HATAALII","ASDZĄ́Ą́ NÁDLEEHÉ","KINYAA'ÁANII",
         "HONÁGHÁAHNII","TÓDÍCH'ÍI'NII","HASHTŁ'ISHNII","TSÉYI'","HOOGHAN",
         "YÁ'ÁT'ÉÉH","AHÉHEE'","SHIMÁ","SHIZHÉ'É","TÓ","DIBÉ","ŁÍÍ'",
         "NAADĄ́Ą́'","CH'IL","DZIŁ","SHASH","GAD","KÉ","WOL-LA-CHEE"]
def weigh(word):
    chairs, foreign, _ = tokenize(word)
    ordinal = sum(ORDINAL[c] for c in chairs)
    value = None if any(c not in AGRIPPA for c in chairs) else sum(AGRIPPA[c] for c in chairs)
    eng = 0
    for ch in word.lower():
        f = fold_char(ch).replace("ł","l")
        if len(f)==1 and "a"<=f<="z": eng += ord(f)-96
    return chairs, ordinal, value, eng
for w in WORDS:
    chairs, o, v, e = weigh(w)
    print(f"{w}: chairs={chairs} ordinal36={o} agrippa={'UNSEATED' if v is None else v} english26={e}")
print("93 hits:", [w for w in WORDS if 93 in weigh(w)[1:]])
# vowel-course arithmetic courts
print("vowel chairs: 4 qualities x2 length x2 nasal =", 4*2*2,
      "phonemic (tone apart); x2 tone =", 4*2*2*2,
      "tone-bearing; long-vowel tone contours 4 (high/low/rising/falling)")
print("consonant graphemes:", len(CHAIRS)-4, "of", len(CHAIRS), "chairs entire")
