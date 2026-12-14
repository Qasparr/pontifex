#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "each word weighed in its own tongue; the purpose
# is the bridge" -- house gematria bridge doctrine, 2026-10-07.
# PONTIFEX_WEIGHING.PY -- Oceania Source 3/8 seat-words weighed
# in four banks, tiers printed. MECHANISM: Samoan ordinal-15
# (Pratt vowels-first order + break at 15), Tongan ordinal-17
# (Churchward order, ng one letter at 10, fakau'a at 17),
# English ordinal (native for the English dress TABU), and
# Agrippa-on-the-tongue (ATTESTED for Latin, DERIVED here;
# the break/fakau'a has no Agrippa seat and prints UNSEATED,
# never zero-filled). DOCTRINE: no attested Samoan or Tongan
# letter-value bank stands in the house record; every
# convergence is CONSTRUCTED tier, a hypothesis at the
# coordinate, and the 93 question is answered honestly --
# searched, not assumed.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
AGRIPPA = dict(a=1, b=2, c=3, d=4, e=5, f=6, g=7, h=8, i=9, j=9,
               k=10, l=20, m=30, n=40, o=50, p=60, q=70, r=80,
               s=90, t=100, u=200, v=200, x=300, y=400, z=500)
SAM = list("aeioufglmnpstv") + ["'"]
TON = ["a", "e", "f", "h", "i", "k", "l", "m", "n", "ng",
       "o", "p", "s", "t", "u", "v", "'"]

WORDS = ["ALOFA", "OFA", "MANA", "TAPU", "TABU", "FA'ASAMOA",
         "TAGALOA", "TANGALOA", "MAUI", "VA", "MATAI", "TULAFALE",
         "TUITONGA", "PULOTU", "AHOEITU", "PALOLO", "SAMOA",
         "TONGA", "GAGANA", "LEA", "FALE", "VAKA", "MOANA",
         "MASINA", "LAGI", "LANGI", "FAKAU'A", "KOMALILIU"]

def tokenize(word, order):
    w, out, i = word.lower(), [], 0
    while i < len(w):
        if "ng" in order and w.startswith("ng", i):
            out.append("ng"); i += 2
        elif w[i] in order:
            out.append(w[i]); i += 1
        else:
            out.append(None); i += 1  # unseated letter, printed
    return out

def weigh(word):
    sam_toks = tokenize(word, SAM)
    ton_toks = tokenize(word, TON)
    sam = (sum(SAM.index(t) + 1 for t in sam_toks)
           if None not in sam_toks else "UNSEATED")
    ton = (sum(TON.index(t) + 1 for t in ton_toks)
           if None not in ton_toks else "UNSEATED")
    eng = sum(ord(c) - 96 for c in word.lower() if c.isalpha())
    agr = ("UNSEATED" if "'" in word else
           sum(AGRIPPA[c] for c in word.lower() if c in AGRIPPA))
    return {"word": word, "samoan_ordinal15": sam,
            "tongan_ordinal17": ton, "english_ordinal": eng,
            "agrippa_derived": agr}

def main():
    rows = [weigh(w) for w in WORDS]
    for r in rows:
        print(r["word"], "SAM", r["samoan_ordinal15"],
              "TON", r["tongan_ordinal17"],
              "ENG", r["english_ordinal"], "AGR", r["agrippa_derived"])
    hits93 = [r["word"] for r in rows
              if 93 in (r["samoan_ordinal15"], r["tongan_ordinal17"],
                        r["english_ordinal"], r["agrippa_derived"])]
    print("93 hits:", hits93 if hits93 else "NONE -- searched, not assumed")
    json.dump({"rows": rows, "hits93": hits93},
              open(os.path.join(HERE, "pontifex_results.json"), "w"), indent=1)

if __name__ == "__main__":
    main()
# 93 -- Live, Love, and let Love, Live.
