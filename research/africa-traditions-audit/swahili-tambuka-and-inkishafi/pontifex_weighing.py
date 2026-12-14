#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose
# is the bridge." -- house gematria doctrine, 2026-10-07.
# PONTIFEX_WEIGHING.PY -- Africa Source 7 seat-words weighed in
# ordinal-24 and Agrippa-on-Swahili (both DERIVED as a Swahili
# bank; Agrippa ATTESTED for Latin), Arabic loans beside their
# own tongue's abjad bank where the loan is the honest seat.
# MECHANISM: CH one letter in ordinal, C+H summed in Agrippa,
# W unseated in Agrippa and printed as such, never zero-filled.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22 deg 41' Sagittarius, Luna in 23 deg 51' Aquarius,
# dies Lunae, Moon 10 / Day 18, Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# =====================================================================
ORDER24 = ["a", "b", "ch", "d", "e", "f", "g", "h", "i", "j",
           "k", "l", "m", "n", "o", "p", "r", "s", "t", "u",
           "v", "w", "y", "z"]
AGRIPPA = dict(a=1, b=2, c=3, d=4, e=5, f=6, g=7, h=8, i=9, j=9,
               k=10, l=20, m=30, n=40, o=50, p=60, r=80, s=90,
               t=100, u=200, v=200, y=400, z=500)
AGRIPPA["ch"] = AGRIPPA["c"] + AGRIPPA["h"]  # digraph-sum law

def toks(word):
    word, out, i = word.lower(), [], 0
    while i < len(word):
        if word.startswith("ch", i):
            out.append("ch"); i += 2
        elif word[i] in ORDER24:
            out.append(word[i]); i += 1
        else:
            i += 1
    return out

def weigh(word):
    t = toks(word)
    ordinal = sum(ORDER24.index(x) + 1 for x in t)
    agrippa = (sum(AGRIPPA[x] for x in t)
               if all(x in AGRIPPA for x in t) else None)
    return ordinal, agrippa

# DOCTRINE: seat-words chosen at the claims' own coordinates --
# the titles, the heart, the world, death, the coast-name --
# reasoning inline in PONTIFEX-WEIGHING.md beside each value.
WORDS = ["TAMBUKA", "INKISHAFI", "MOYO", "DUNIA", "ULIMWENGU",
         "MAUTI", "KIAMU", "KIUNGUJA", "PATE", "HERAKALI",
         "UTENZI", "KISARAMBE", "AJAMI", "KISWAHILI", "KITABU",
         "VITABU", "WANGU", "BAHARI", "JIFA", "TOBA"]
for w in WORDS:
    o, a = weigh(w)
    print(f"{w:12s} ordinal-24 {o:4d}   Agrippa "
          f"{a if a is not None else 'UNSEATED (w)'}")
# Arabic bank beside the loan seats (abjad, ATTESTED for Arabic):
# inkishaf انكشاف, kitab كتاب, dunia دنيا -- printed as bridge
# coordinates, constructed tier where the spelling is the desk's.
ABJAD = {"ا": 1, "ن": 50, "ك": 20, "ش": 300, "ف": 80, "ت": 400,
         "ب": 2, "د": 4, "ي": 10}
for name, ar in (("inkishaf", "انكشاف"), ("kitab", "كتاب"),
                 ("dunia", "دنيا")):
    print(f"{name:12s} abjad {sum(ABJAD[c] for c in ar):4d}  {ar}")
# 93 -- Live, Love, and let Love, Live.
