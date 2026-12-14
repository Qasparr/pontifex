#!/usr/bin/env python3
# =====================================================================
# 93
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." -- house gematria doctrine, 2026-10-07.
#
# PONTIFEX_WEIGHING.PY -- Oceania Source 6, Aboriginal Australian.
# MECHANISM: recomputes every number the audit prints -- section
# arithmetic, language-count seats, dating seats -- and weighs
# published terms only in three DERIVED banks: Grey-23 ordinal
# (Grey's chairs counted), Agrippa-on-Grey (NG summed, W
# unseated), English ordinal-26 bridge. No attested Aboriginal
# letter-value bank stands in the house record; none is dressed
# attested. Restricted terms are not weighed; only terms already
# published for general readers ride here.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# XIV day of December, Dies Lunae, Sol in Sagittarius,
# Anno V:xii e.n. (2026 e.v.)
# Scientific Illuminism -- Method of Science, Aim of Religion
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# =====================================================================

from aboriginal_corpus import AGRIPPA, GREY23, NG, ORDINAL, fold

TERMS = [
    # published general-reader terms, each with its seat printed
    "TJUKURRPA", "JUKURRPA", "ALTYERRE", "SONGLINE", "DREAMING",
    "BOOMERANG", "WARLPIRI", "PITJANTJATJARA", "ARRERNTE",
    "YOLNGU", "KAMILAROI", "BOOLA", "GOODJAL", "WARRING",
    "NGALLEE", "KALLA", "YOONGAR", "MEERRA", "WOMMERA",
    "CORROBOREE", "KANGAROO", "WALLABY", "DINGO", "KOALA",
]


def grey_ordinal(word):
    f = fold(word)
    return sum(ORDINAL[c] for c in f) if f else None


def agrippa(word):
    f = fold(word)
    if any(c not in AGRIPPA for c in f):
        return None  # W unseated, printed never patched
    return sum(AGRIPPA[c] for c in f)


def bridge(word):
    return sum(ord(c) - 64 for c in word if c.isalpha())


def main():
    print("ARITHMETIC COURTS")
    print(f"  sections: moieties 2, sections 2x2={2*2}, "
          f"subsections 4x2={4*2}, gendered skin names 8x2={8*2}")
    print(f"  Pama-Nyungan share: 7/8 = {7/8:.3f} of continent; "
          f"~90% seat parts by {0.90-7/8:.3f}")
    print(f"  language count seats: 250 floor, 363 ceiling, "
          f"width {363-250}; dialects 600-700")
    print(f"  rock art seats: in-situ firm 17300, Gwion ~12000, "
          f"Nawarla fragment ~28000 (range 15600-45600), "
          f"estimated ceiling ~40000")
    print(f"  occupation seats: 65000 +/- 6000 claimed, "
          f"50000 widely accepted floor")
    print(f"  boomerang seats: Wyrie ~10000 BC, Oblazowa "
          f"~40000 BP, gap ~{40000-12000} years on BP scale")
    print(f"  Grey numerals: 1 gain/kain/gyne, 2 goodjal, "
          f"3 warring/ngarril, beyond boola (many)")
    print("\nWEIGHINGS (Grey-23 ordinal / Agrippa-on-Grey / "
          "English bridge; all DERIVED)")
    hits93 = []
    for t in TERMS:
        g, a, b = grey_ordinal(t), agrippa(t), bridge(t)
        print(f"  {t}: {g} / "
              f"{a if a is not None else 'UNSEATED'} / {b}")
        for bank, v in (("grey", g), ("agrippa", a),
                        ("bridge", b)):
            if v == 93:
                hits93.append((t, bank))
    tail = hits93 if hits93 else "none; 93 unseated at this seat"
    print(f"\n93 COURT: {len(hits93)} hits in "
          f"{len(TERMS)} published terms x 3 banks -- {tail}")
    # convergences, constructed tier, computed not asserted
    from collections import defaultdict
    for name, fn in (("grey", grey_ordinal), ("bridge", bridge)):
        seen = defaultdict(list)
        for t in TERMS:
            v = fn(t)
            if v is not None:
                seen[v].append(t)
        conv = {v: ts for v, ts in seen.items() if len(ts) > 1}
        print(f"  convergences {name}: {conv if conv else 'none'}")


if __name__ == "__main__":
    main()

# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
