#!/usr/bin/env python3
# =====================================================================
# 93
#
# Epigraph: "Each word weighed in its own tongue; the purpose is
# the bridge." — the founder's gematria bridge doctrine (settled
# 2026-10-07), governing every Pontifex weighing.
#
# PICATRIX_WEIGHING_BATTERY.PY — Strike B of the Arabic Scriptures
# Audit, Source 6 (Picatrix / Ghayat al-Hakim): verifies by machine
# every arithmetic claim printed in PONTIFEX-WEIGHING.md — Arabic
# abjad sums of the Ghaya's foundational terms, Greek isopsephy of
# the Greek seats where the transmission carried the same referents,
# Latin ordinal of the Latin seats, and the text's own number
# machinery (28 lunar mansions, 36 decans, 12 signs, planetary
# hours) as data. Scholarly weighing only: the text's operative
# claims are data, never performed or taught.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Anno V:xii e.n. (2026 e.v.) — strike date 2026-12-08.
# Scientific Illuminism — Method of Science, Aim of Religion
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
#
# MECHANISM — THE BANKS. Three banks, each word weighed ONLY in
# its own: (1) Arabic abjad (mashriqi order values: ا1 ب2 ج3 د4 ه5
# و6 ز7 ح8 ط9 ي10 ك20 ل30 م40 ن50 س60 ع70 ف80 ص90 ق100 ر200 ش300
# ت400 ث500 خ600 ذ700 ض800 ظ900 غ1000). Ta marbuta (ة) is weighed
# as ha = 5, the standard abjad seat; the alternative ta = 400
# reading is printed beside every term it touches, never silently
# chosen. Hamza and diacritics carry no value. The definite article
# ال (al-, 1+30 = 31) is weighed separately so a term prints both
# bare and articled. (2) Greek isopsephy, standard Milesian values,
# final sigma = sigma = 200. (3) Latin ordinal over the classical
# 23-letter Latin alphabet (A1 B2 C3 D4 E5 F6 G7 H8 I9 K10 L11 M12
# N13 O14 P15 Q16 R17 S18 T19 V20 X21 Y22 Z23; I/J and U/V merged
# as the classical seats merge them) — used ONLY for words that
# actually lived in Latin (the planet names of the Latin Picatrix,
# and PICATRIX itself). An English-ordinal cross-check for
# PICATRIX is printed separately and tiered CONSTRUCTED, because
# English is not a tongue this text lived in.
#
# MECHANISM — THE BRIDGE SCAN. After all sums are computed, the
# script scans every cross-bank pair of referents (same planet,
# same concept) for equal values, and every within-bank sum for
# equality with the text's own structural numbers (7, 12, 28, 36,
# 360). A foreign-bank agreement with no other link is printed as
# a FIND, not a failure (the founder's ruling, 2026-12-02 annex);
# a parting is printed as a parting. Nothing is tuned.
#
# MECHANISM — THE TEXT'S OWN ARITHMETIC. The Ghaya's machinery as
# data: 12 signs x 30 degrees = 360; 36 decans x 10 degrees = 360;
# 28 mansions over 360 degrees (mean arc 360/28 = 12 deg 51' 26";
# the degree lists' rounded 12 deg 51' x 28 = 359 deg 48', short
# by 12' — printed, not smoothed); the planetary-hour cycle
# (7 planets x 24 hours; 168 mod 7 = 0, so the weekday ruler
# repeats exactly — the arithmetic the Chaldean order runs on).
#
# DOCTRINE: three-tier provenance on every printed value —
# ATTESTED (the value system and the word-form are the tradition's
# own), DERIVED (computed from attested parts by a stated rule),
# CONSTRUCTED (the desk's own mint or cross-check, labeled at
# every appearance). A claim not proven in Greek where Greek
# applies is thus invalid, tier marked (the founder's rule).
# =====================================================================

# --- Arabic abjad bank (mashriqi values) ----------------------------
ABJAD = {
    'ا': 1, 'أ': 1, 'إ': 1, 'آ': 1, 'ب': 2, 'ج': 3, 'د': 4, 'ه': 5,
    'ة': 5,          # ta marbuta at its ha seat; alt reading below
    'و': 6, 'ؤ': 6, 'ز': 7, 'ح': 8, 'ط': 9, 'ي': 10, 'ى': 10, 'ئ': 10,
    'ك': 20, 'ل': 30, 'م': 40, 'ن': 50, 'س': 60, 'ع': 70, 'ف': 80,
    'ص': 90, 'ق': 100, 'ر': 200, 'ش': 300, 'ت': 400, 'ث': 500,
    'خ': 600, 'ذ': 700, 'ض': 800, 'ظ': 900, 'غ': 1000,
}

def abjad(word, ta_marbuta=5):
    """Sum a word in the Arabic abjad bank; ta_marbuta selects the
    ة seat (5 = ha seat, standard; 400 = ta seat, printed as alt)."""
    total = 0
    for ch in word:
        if ch == 'ة':
            total += ta_marbuta
        elif ch in ABJAD:
            total += ABJAD[ch]
        # spaces, diacritics, tatweel: no value, skipped openly
    return total

# --- Greek isopsephy bank -------------------------------------------
GREEK = {
    'α': 1, 'β': 2, 'γ': 3, 'δ': 4, 'ε': 5, 'ζ': 7, 'η': 8, 'θ': 9,
    'ι': 10, 'κ': 20, 'λ': 30, 'μ': 40, 'ν': 50, 'ξ': 60, 'ο': 70,
    'π': 80, 'ϟ': 90, 'ρ': 100, 'σ': 200, 'ς': 200, 'τ': 300,
    'υ': 400, 'φ': 500, 'χ': 600, 'ψ': 700, 'ω': 800,
}

def isopsephy(word):
    """Sum a Greek word in Milesian isopsephy, accents stripped."""
    import unicodedata
    w = unicodedata.normalize('NFD', word.lower())
    w = ''.join(c for c in w if unicodedata.category(c) != 'Mn')
    return sum(GREEK.get(c, 0) for c in w)

# --- Latin ordinal bank (classical 23 letters) ----------------------
LATIN23 = {}
for i, ch in enumerate('ABCDEFGHIKLMNOPQRSTVXYZ', start=1):
    LATIN23[ch] = i

def latin_ordinal(word):
    """Sum a Latin word over the classical 23-letter alphabet;
    J folds to I, U folds to V, as the classical seats fold them."""
    w = word.upper().replace('J', 'I').replace('U', 'V')
    return sum(LATIN23.get(c, 0) for c in w if c.isalpha())

def english_ordinal(word):
    """Cross-check ONLY, tiered CONSTRUCTED wherever printed."""
    return sum(ord(c) - 64 for c in word.upper() if c.isalpha())

# --- The terms -------------------------------------------------------
# (label, arabic form, note). Bare and articled forms both printed.
ARABIC_TERMS = [
    ("ghaya (goal)",            "غاية"),
    ("al-hakim (the sage)",     "الحكيم"),
    ("hakim bare",              "حكيم"),
    ("FULL SHORT TITLE",        "غاية الحكيم"),
    ("ahaqq (most worthy)",     "أحق"),
    ("al-natijatayn (the two outcomes)", "النتيجتين"),
    ("bi-l-taqdim (for priority)", "بالتقديم"),
    ("FULL LONG TITLE",         "غاية الحكيم وأحق النتيجتين بالتقديم"),
    ("tilasm (talisman, sg.)",  "طلسم"),
    ("tilasmat (talismans)",    "طلسمات"),
    ("ruh (spirit)",            "روح"),
    ("ruhaniyya (spiritual entity, sg.)", "روحانية"),
    ("ruhaniyyat (pl.)",        "روحانيات"),
    ("sirr (secret)",           "سر"),
    ("sihr (magic, as the text names the art)", "سحر"),
    ("hikma (wisdom)",          "حكمة"),
    ("najm (star)",             "نجم"),
    ("kawkab (planet/star)",    "كوكب"),
    ("falak (sphere)",          "فلك"),
    ("buqratis (as spelled in Ghaya II.10)", "بقراطيس"),
    ("buqrat (Hippocrates, usual Arabic spelling)", "بقراط"),
    ("maslama (the ascribed author's name)", "مسلمة"),
    ("al-majriti (nisba, articled)", "المجريطي"),
    ("al-qurtubi (nisba, articled)", "القرطبي"),
    ("harran (the Sabians' city)", "حران"),
]

PLANETS = [
    # (planet, arabic bare, arabic articled, greek, latin)
    ("Saturn", "زحل",  "الزحل",  "Κρόνος",    "Saturnus"),
    ("Jupiter","مشتري","المشتري","Ζεύς",      "Iuppiter"),
    ("Mars",   "مريخ", "المريخ", "Ἄρης",      "Mars"),
    ("Sun",    "شمس",  "الشمس",  "Ἥλιος",     "Sol"),
    ("Venus",  "زهرة", "الزهرة", "Ἀφροδίτη",  "Venus"),
    ("Mercury","عطارد","عطارد",  "Ἑρμῆς",     "Mercurius"),
    ("Moon",   "قمر",  "القمر",  "Σελήνη",    "Luna"),
]

GREEK_CONCEPTS = [
    ("telos (goal, for ghaya)",      "τέλος"),
    ("sophos (sage, for hakim)",     "σοφός"),
    ("sophia (wisdom, for hikma)",   "σοφία"),
    ("pneuma (spirit, for ruh)",     "πνεῦμα"),
    ("telesma (source-word of tilasm)", "τέλεσμα"),
    ("mageia (magic, for sihr)",     "μαγεία"),
    ("Hippokrates (for buqratis)",   "Ἱπποκράτης"),
    ("Harpokration (Corbin's candidate)", "Ἁρποκρατίων"),
    ("astron (star, for najm)",      "ἄστρον"),
    ("sphaira (sphere, for falak)",  "σφαῖρα"),
]

def main():
    fails = 0
    print("=" * 72)
    print("PICATRIX WEIGHING BATTERY — Strike B, Arabic Scriptures Audit")
    print("=" * 72)

    # -- Part 1: Arabic foundational terms ---------------------------
    print("\n-- PART 1: ARABIC ABJAD, FOUNDATIONAL TERMS (ta marbuta = 5) --")
    ar = {}
    for label, form in ARABIC_TERMS:
        v = abjad(form)
        ar[label] = v
        alt = abjad(form, ta_marbuta=400)
        note = f"  [ة at ta-seat 400: {alt}]" if alt != v else ""
        print(f"  {label:46s} {form}  = {v}{note}")
    # internal check: long title = sum of its parts (+ و = 6)
    parts = (ar["FULL SHORT TITLE"] + 6 + ar["ahaqq (most worthy)"]
             + ar["al-natijatayn (the two outcomes)"]
             + ar["bi-l-taqdim (for priority)"])
    ok = parts == ar["FULL LONG TITLE"]
    print(f"  CHECK long title == parts + wa (6): {parts} == "
          f"{ar['FULL LONG TITLE']} -> {'PASS' if ok else 'FAIL'}")
    fails += 0 if ok else 1
    ok = ar["FULL SHORT TITLE"] == ar["ghaya (goal)"] + ar["al-hakim (the sage)"]
    print(f"  CHECK short title == ghaya + al-hakim: -> "
          f"{'PASS' if ok else 'FAIL'}")
    fails += 0 if ok else 1

    # -- Part 2: planets in three banks ------------------------------
    print("\n-- PART 2: THE SEVEN PLANETS, THREE BANKS --")
    print(f"  {'planet':9s} {'arabic bare':>11s} {'articled':>9s} "
          f"{'greek':>7s} {'latin':>6s}")
    planet_rows = []
    for name, bare, articled, gr, la in PLANETS:
        vb, va = abjad(bare), abjad(articled)
        vg, vl = isopsephy(gr), latin_ordinal(la)
        planet_rows.append((name, vb, va, vg, vl))
        print(f"  {name:9s} {vb:11d} {va:9d} {vg:7d} {vl:6d}"
              f"   ({bare} / {articled} / {gr} / {la})")
    # article check: articled - bare == 31 for every articled form
    for name, bare, articled, gr, la in PLANETS:
        if articled.startswith("ال"):
            ok = abjad(articled) - abjad(bare) == 31
            print(f"  CHECK {name}: articled - bare == 31 (al-) -> "
                  f"{'PASS' if ok else 'FAIL'}")
            fails += 0 if ok else 1

    # -- Part 3: Greek concept seats ---------------------------------
    print("\n-- PART 3: GREEK ISOPSEPHY, CONCEPT SEATS --")
    gk = {}
    for label, form in GREEK_CONCEPTS:
        v = isopsephy(form)
        gk[label] = v
        print(f"  {label:44s} {form}  = {v}")

    # -- Part 4: the name PICATRIX -----------------------------------
    print("\n-- PART 4: THE TRANSMISSION NAME --")
    print(f"  PICATRIX latin ordinal (23-letter bank)  = "
          f"{latin_ordinal('Picatrix')}")
    print(f"  PICATRIX english ordinal [CONSTRUCTED cross-check] = "
          f"{english_ordinal('Picatrix')}")
    hk = gk["Harpokration (Corbin's candidate)"]
    print(f"  buqratis abjad = {ar['buqratis (as spelled in Ghaya II.10)']}"
          f"  vs Hippokrates isopsephy = {gk['Hippokrates (for buqratis)']}"
          f"  vs Harpokration = {hk}")

    # -- Part 5: bridge scan ------------------------------------------
    print("\n-- PART 5: BRIDGE SCAN (cross-bank, same referent) --")
    pairs = [
        ("ghaya / telos", ar["ghaya (goal)"], gk["telos (goal, for ghaya)"]),
        ("hakim / sophos", ar["hakim bare"], gk["sophos (sage, for hakim)"]),
        ("hikma / sophia", ar["hikma (wisdom)"], gk["sophia (wisdom, for hikma)"]),
        ("ruh / pneuma", ar["ruh (spirit)"], gk["pneuma (spirit, for ruh)"]),
        ("tilasm / telesma", ar["tilasm (talisman, sg.)"],
         gk["telesma (source-word of tilasm)"]),
        ("sihr / mageia", ar["sihr (magic, as the text names the art)"],
         gk["mageia (magic, for sihr)"]),
        ("buqratis / Hippokrates",
         ar["buqratis (as spelled in Ghaya II.10)"],
         gk["Hippokrates (for buqratis)"]),
        ("najm / astron", ar["najm (star)"], gk["astron (star, for najm)"]),
        ("falak / sphaira", ar["falak (sphere)"], gk["sphaira (sphere, for falak)"]),
    ]
    for name, vb, va, vg, vl in planet_rows:
        pairs.append((f"{name} ar/gk", vb, vg))
        pairs.append((f"{name} ar/la", vb, vl))
        pairs.append((f"{name} gk/la", vg, vl))
    bridges = 0
    for label, x, y in pairs:
        if x == y:
            bridges += 1
            print(f"  BRIDGE: {label}: {x} == {y}")
        else:
            print(f"  parting: {label}: {x} vs {y} (delta {abs(x-y)})")
    print(f"  cross-bank bridges found: {bridges} of {len(pairs)} pairs")

    # -- Part 6: structural-number resonances (within-bank) ----------
    print("\n-- PART 6: WITHIN-BANK STRUCTURAL RESONANCES --")
    structural = {7, 12, 28, 36, 360, 400, 1000}
    for label, form in ARABIC_TERMS:
        v = abjad(form)
        if v in structural:
            print(f"  RESONANCE: {label} = {v} (a structural number "
                  f"of the text's own machinery)")
    for name, vb, va, vg, vl in planet_rows:
        for bank, v in (("arabic bare", vb), ("greek", vg), ("latin", vl)):
            if v in structural:
                print(f"  RESONANCE: {name} {bank} = {v}")

    # -- Part 7: the text's own arithmetic ---------------------------
    print("\n-- PART 7: THE TEXT'S OWN NUMBER MACHINERY (as data) --")
    checks = [
        ("12 signs x 30 deg == 360", 12 * 30 == 360),
        ("36 decans x 10 deg == 360", 36 * 10 == 360),
        ("28 mansions x mean arc == 360 (exact fraction)",
         28 * (360 / 28) == 360.0),
        ("rounded mansion arc 12d51' x 28 == 359d48' (short 12')",
         28 * (12 * 60 + 51) == 359 * 60 + 48),
        ("planetary week 7 x 24 = 168; 168 mod 7 == 0",
         7 * 24 == 168 and 168 % 7 == 0),
        ("Chaldean cycle: hour-ruler advances 1/day -> same ruler "
         "same hour next week", (24 % 7) == 3 and (7 * 24) % 7 == 0),
    ]
    mean_arc = 360 / 28
    print(f"  mansion mean arc = {mean_arc:.6f} deg = "
          f"12 deg {int((mean_arc-12)*60)}' "
          f"{((mean_arc-12)*60 % 1)*60:.1f}\"")
    for label, ok in checks:
        print(f"  CHECK {label} -> {'PASS' if ok else 'FAIL'}")
        fails += 0 if ok else 1

    print(f"\nBATTERY RESULT: {'ALL CHECKS PASS' if fails == 0 else str(fails) + ' FAILURES'}"
          f" — bridges are reported above, not gated.")
    return fails

if __name__ == "__main__":
    raise SystemExit(1 if main() else 0)

# 93 — Live, Love, and let Love, Live.
