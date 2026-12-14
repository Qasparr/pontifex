#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# PONTIFEX_WEIGHING.PY — Africa Source 1 seat-words.
# MECHANISM: Coptic words in Milesian bank (ATTESTED letter-
# numerals; Demotic-derived letters unseated, printed); Egyptian
# words in transliteration consonant count only (no value bank —
# NOT-SEATED, never invented); Greek isopsephy bridge for cognate
# seats where a Greek form is attested (DERIVED bridge).
# DOCTRINE: reasoning rides with every assignment; tiers printed.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.) — Scientific Illuminism
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
VALUE = dict(zip("ⲁⲃⲅⲇⲉⲍⲏⲑⲓⲕⲗⲙⲛⲝⲟⲡⲣⲥⲧⲩⲫⲭⲯⲱ",
                 [1,2,3,4,5,7,8,9,10,20,30,40,50,60,70,80,100,
                  200,300,400,500,600,700,800]))
# (word, gloss, reasoning)
COPTIC = [
    ("ⲛⲟⲩⲧⲉ", "god", "Sahidic noute; heir of Egyptian nṯr"),
    ("ⲱⲛϩ", "life", "ōnh; ϩ unseated in VALUE, printed"),
    ("ⲙⲟⲩ", "death", "mou; heir of mwt"),
    ("ⲣⲱⲙⲉ", "man, human", "rōme; heir of rmt"),
    ("ⲧⲡⲉ", "heaven, sky", "tpe; heir of pt"),
    ("ⲕⲁϩ", "earth, land", "kah; ϩ unseated, printed"),
    ("ⲟⲩⲟⲉⲓⲛ", "light", "ouoein, Thomas's key word"),
    ("ϣⲁϫⲉ", "word, speech", "šaje; both Demotic letters unseated"),
    ("ⲙⲁⲁⲧ", "truth (Ma'at reflex seat)", "printed as seat, not etymology claim"),
    ("ⲃⲁⲗ", "eye", "bal; heir of irt seat"),
    ("ⲛⲟⲩⲃ", "gold", "noub; heir of nbw"),
    ("ⲥⲟⲛ", "brother", "son; heir of sn"),
]
EGYPTIAN = [  # transliteration, gloss — consonant skeleton only
    ("mꜣꜥt", "Ma'at: truth, order"), ("nṯr", "god"),
    ("ꜥnḫ", "life (ankh)"), ("prt m hrw", "coming forth by day"),
    ("ib", "heart"), ("rꜥ", "Ra, sun"), ("wsir", "Osiris"),
    ("ḥr", "Horus"), ("stẖ", "Seth"), ("ḏḥwty", "Thoth"),
]


def weigh(word):
    parts = [(c, VALUE.get(c)) for c in word]
    total = sum(v for _, v in parts if v)
    unseated = [c for c, v in parts if v is None]
    return parts, total, unseated


def main():
    rows = []
    for w, gloss, why in COPTIC:
        parts, total, unseated = weigh(w)
        rows.append({"word": w, "gloss": gloss, "reasoning": why,
                     "parts": parts, "total": total,
                     "unseated": unseated, "tier": "ATTESTED bank"})
        print(w, gloss, parts, "=", total, "unseated:", unseated)
    for t, gloss in EGYPTIAN:
        skeleton = [c for c in t if c != " "]
        rows.append({"transliteration": t, "gloss": gloss,
                     "consonants": len(skeleton),
                     "value": "NOT-SEATED — no letter-value bank",
                     "tier": "ATTESTED skeleton"})
        print(t, gloss, "consonants:", len(skeleton), "VALUE NOT-SEATED")
    json.dump(rows, open(os.path.join(HERE, "pontifex_results.json"), "w"),
              ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
