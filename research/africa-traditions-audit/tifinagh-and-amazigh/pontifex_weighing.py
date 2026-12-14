#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — house gematria doctrine, 2026-10-07.
# PONTIFEX_WEIGHING.PY — Africa Source 3 seat-words in each tongue's
# own bank. MECHANISM: Latin ordinal + Agrippa for the Latin dress
# (ATTESTED banks); IRCAM-order ordinal for the Tifinagh dress
# (DERIVED bank — order attested, value-use the desk's construction,
# reasoning printed); Greek isopsephy for the Greek form that
# genuinely exists (βάρβαροι); Hebrew fallback where no bank stands.
# DOCTRINE: a shared number across two honest banks is a bridge; a
# constructed convergence is a hypothesis, never doctrine.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22° 41' Sagittarius, Luna in 23° 47' Aquarius,
# dies Lunae, Moon 10 / Day 18, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism — Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
AGRIPPA = dict(zip("abcdefghiklmnopqrstuxyz",
                   [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40,
                    50, 60, 70, 80, 90, 100, 200, 300, 400, 500]))
# IRCAM order chairs by transliteration (DERIVED bank).
IRCAM = ["a", "b", "g", "gʷ", "d", "ḍ", "e", "f", "k", "kʷ", "h",
         "ḥ", "ɛ", "x", "q", "i", "j", "l", "m", "n", "u", "r",
         "ṛ", "ɣ", "s", "ṣ", "c", "t", "ṭ", "w", "y", "z", "ẓ"]
IRCAM_VAL = {t: i + 1 for i, t in enumerate(IRCAM)}
GREEK = {"α": 1, "β": 2, "γ": 3, "δ": 4, "ε": 5, "ζ": 7, "η": 8,
         "θ": 9, "ι": 10, "κ": 20, "λ": 30, "μ": 40, "ν": 50,
         "ξ": 60, "ο": 70, "π": 80, "ρ": 100, "σ": 200, "ς": 200,
         "τ": 300, "υ": 400, "φ": 500, "χ": 600, "ψ": 700, "ω": 800}
HEBREW = {"א": 1, "ב": 2, "ג": 3, "ד": 4, "ה": 5, "ו": 6, "ז": 7,
          "ח": 8, "ט": 9, "י": 10, "כ": 20, "ל": 30, "מ": 40,
          "נ": 50, "ס": 60, "ע": 70, "פ": 80, "צ": 90, "ק": 100,
          "ר": 200, "ש": 300, "ת": 400}


def latin_ordinal(w):
    return sum(ord(c) - 96 for c in w.lower() if c.isalpha())


def agrippa(w):
    # w/j/v unseated in Agrippa: returned as the empty chair.
    vals = [AGRIPPA.get(c) for c in w.lower() if c.isalpha()]
    if None in vals:
        return None
    return sum(vals)


def ircam_word(chairs):
    return sum(IRCAM_VAL[c] for c in chairs)


def main():
    out = {}
    latin_words = ["TIFINAGH", "AMAZIGH", "TAMAZIGHT", "IMAZIGHEN",
                   "AZUL", "YAZ", "NUMIDIA", "DOUGGA", "THUGGA",
                   "MICIPSA", "MASSINISSA", "TUAREG", "BERBER",
                   "IRCAM", "MAZIGH"]
    for w in latin_words:
        out[w] = {"latin_ordinal": latin_ordinal(w),
                  "agrippa": agrippa(w)}
        print(w, out[w])
    # Tifinagh dress, IRCAM-order ordinal (DERIVED).
    tif = {"ⵜⵉⴼⵉⵏⴰⵖ tifinaɣ": ["t", "i", "f", "i", "n", "a", "ɣ"],
           "ⵜⴼⵏⵗ tfnaɣ (Tuareg dress)": ["t", "f", "n", "ɣ"],
           "ⴰⵎⴰⵣⵉⵖ amaziɣ": ["a", "m", "a", "z", "i", "ɣ"],
           "ⵜⴰⵎⴰⵣⵉⵖⵜ tamaziɣt":
               ["t", "a", "m", "a", "z", "i", "ɣ", "t"],
           "ⵉⵎⴰⵣⵉⵖⵏ imaziɣn": ["i", "m", "a", "z", "i", "ɣ", "n"],
           "ⴰⵣⵓⵍ azul": ["a", "z", "u", "l"],
           "ⵣ yaz": ["z"]}
    for w, chairs in tif.items():
        out[w] = {"ircam_ordinal_derived": ircam_word(chairs),
                  "chairs": [IRCAM_VAL[c] for c in chairs]}
        print(w, out[w])
    # Greek form that genuinely exists; Hebrew fallback seat.
    out["βάρβαροι"] = {"greek_isopsephy":
                       sum(GREEK[c] for c in "βαρβαροι")}
    out["ברבר (Hebrew fallback for barbar)"] = {
        "hebrew_mispar": sum(HEBREW[c] for c in "ברבר")}
    print("βάρβαροι", out["βάρβαροι"])
    print("ברבר", out["ברבר (Hebrew fallback for barbar)"])
    with open(os.path.join(HERE, "pontifex_results.json"), "w",
              encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()

# =====================================================================
# 93 — Live, Love, and let Love, Live.
# =====================================================================
