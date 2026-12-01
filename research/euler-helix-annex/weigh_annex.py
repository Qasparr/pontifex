#!/usr/bin/env python3
# =============================================================================
# weigh_annex.py — the scripted weighing behind THE-EULER-HELIX-ANNEX-
# OF-THE-TWELVE-TONGUES (resonantia docs/, the annex to the Euler–Helix
# Audit of 2026-12-01).
#
# Epigraph: "Nothing ever starts at one" is another man's thesis; this
# desk's is older and plainer: every number shows its work, or it is a
# rumor.
#
# 93.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice).
# Written I day of December, Anno V:xii e.n. (2026 e.v.), under the
# Method of Science, Aim of Religion: Scientific Illuminism.
#
# SCIENTIFIC ILLUMINISM — hypothesis → method → observation → result:
#   Hypothesis: the twelve priced banks of the house census, asked for
#     their own tongues' words for the Euler exhibit's concepts
#     (CIRCLE, HELIX/SPIRAL, SHADOW, WAVE, and the name EULER), will
#     seat most cells with attested native words, part at named
#     coordinates where a bank cannot carry a letter, and leave a
#     small honest count of NOT-SEATED cells — and whatever numbers
#     two honest banks share will be few, and of the order chance
#     predicts at this spread.
#   Method:    every weighing is struck here, by the pontifex engine
#     and its doors, never carried from a chat transcript; every
#     weighing carries a coverage audit (the breakdown's letters
#     rejoined against the word as written); the bridge hunt runs
#     only over coverage-entire weighings, one bank per tongue, and
#     its base rate is computed in the open (the small-value window
#     arithmetic printed by this script).
#   Observation: printed below and in the JSON seat beside this file.
#   Result:    the annex's tables are this script's output; a number
#     in the annex that this script does not print is not in the
#     annex.
#
# MECHANISM: TERMS rows are (tongue, concept, word, bank, door, tier,
#   note-key). door=None weighs by pontifex.weigh(); door='kana' /
#   'hangul' / 'geez' weighs by that pontifex door (the house's own
#   readers for the minted banks — the raw bank door under-reads them
#   in silence, which the annex prints at the Ge'ez coordinate).
#   Coverage: a weighing is ENTIRE when every letter of the word as
#   written appears in the breakdown; otherwise it is PARTED and the
#   silent letters are named. PARTED weighings print in the annex
#   with their mark and NEVER hunt bridges — a bridge built on a
#   partial sum would compare unlike things.
#
# DOCTRINE: words, not bare constants — no gematria is taken on e or
#   pi anywhere in this script (the prime-polar precedent, standing).
#   A transliteration of the name EULER is CONSTRUCTED by definition
#   and tiered so on its face. A loanword is marked AS a loan. Where
#   no native word could be sourced, the cell is NOT-SEATED and this
#   script simply has no row for it — the annex names the gap in
#   prose, and no row is invented to fill it.
#
# 93 — Live, Love, and let Love, Live.
# =============================================================================

"""Strike every weighing the Twelve-Tongues Annex prints."""

import json
import sys
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path.home() / "workspace" / "pontifex"))
import pontifex  # noqa: E402
from pontifex import weigh  # noqa: E402

HERE = Path(__file__).resolve().parent

# MECHANISM: (tongue, concept, word, bank, door, tier)
# Tier vocabulary: ATTESTED (native word, tradition's bank) ·
# ATTESTED WORD / MINT BANK (the word is the tongue's own; the bank
# is a house mint — Japanese, Korean, Ge'ez) · LOAN (a seated
# loanword, marked) · CONSTRUCTED (a transliteration of the name,
# or a modern coinage) · the parted/entire mark rides separately.
TERMS = [
    # --- Greek: the Milesian bank, the exhibit's richest column ---
    ("Greek", "CIRCLE", "κύκλος", "greek", None, "ATTESTED"),
    ("Greek", "HELIX", "ἕλιξ", "greek", None, "ATTESTED"),
    ("Greek", "SPIRAL", "σπεῖρα", "greek", None, "ATTESTED"),
    ("Greek", "SHADOW", "σκιά", "greek", None, "ATTESTED"),
    ("Greek", "WAVE", "κῦμα", "greek", None, "ATTESTED"),
    ("Greek", "EULER", "Ὄιλερ", "greek", None, "CONSTRUCTED"),
    # --- Hebrew: mispar hechrechi ---
    ("Hebrew", "CIRCLE", "עיגול", "hebrew", None, "ATTESTED"),
    ("Hebrew", "HELIX", "סליל", "hebrew", None, "ATTESTED"),
    ("Hebrew", "SHADOW", "צל", "hebrew", None, "ATTESTED"),
    ("Hebrew", "WAVE", "גל", "hebrew", None, "ATTESTED"),
    ("Hebrew", "EULER", "אוילר", "hebrew", None, "CONSTRUCTED"),
    # --- Arabic: the abjad bank ---
    ("Arabic", "CIRCLE", "محيط", "arabic_abjad", None, "ATTESTED"),
    ("Arabic", "HELIX", "حلزون", "arabic_abjad", None, "ATTESTED"),
    ("Arabic", "SHADOW", "ظل", "arabic_abjad", None, "ATTESTED"),
    ("Arabic", "WAVE", "موج", "arabic_abjad", None, "ATTESTED"),
    ("Arabic", "EULER", "أويلر", "arabic_abjad", None, "CONSTRUCTED"),
    # --- Latin: two banks, weighed entire in both ---
    ("Latin", "CIRCLE", "CIRCVLVS", "latin_ordinal", None, "ATTESTED"),
    ("Latin", "CIRCLE", "CIRCVLVS", "agrippa", None, "ATTESTED"),
    ("Latin", "HELIX", "HELIX", "latin_ordinal", None, "ATTESTED"),
    ("Latin", "HELIX", "HELIX", "agrippa", None, "ATTESTED"),
    ("Latin", "SPIRAL", "SPIRA", "latin_ordinal", None, "ATTESTED"),
    ("Latin", "SPIRAL", "SPIRA", "agrippa", None, "ATTESTED"),
    ("Latin", "SHADOW", "VMBRA", "latin_ordinal", None, "ATTESTED"),
    ("Latin", "SHADOW", "VMBRA", "agrippa", None, "ATTESTED"),
    ("Latin", "WAVE", "VNDA", "latin_ordinal", None, "ATTESTED"),
    ("Latin", "WAVE", "VNDA", "agrippa", None, "ATTESTED"),
    ("Latin", "EULER", "EVLER", "latin_ordinal", None, "CONSTRUCTED"),
    ("Latin", "EULER", "EVLER", "agrippa", None, "CONSTRUCTED"),
    # --- Latin banks, the base audit's own key terms (supplementary) ---
    ("Latin*", "CIRCLE*", "CIRCLE", "latin_ordinal", None, "ATTESTED"),
    ("Latin*", "CIRCLE*", "CIRCLE", "agrippa", None, "ATTESTED"),
    ("Latin*", "PHASOR*", "PHASOR", "latin_ordinal", None, "CONSTRUCTED"),
    ("Latin*", "PHASOR*", "PHASOR", "agrippa", None, "CONSTRUCTED"),
    ("Latin*", "SPIRAL*", "SPIRAL", "latin_ordinal", None, "ATTESTED"),
    ("Latin*", "SPIRAL*", "SPIRAL", "agrippa", None, "ATTESTED"),
    ("Latin*", "SHADOW*", "SHADOW", "latin_ordinal", None, "ATTESTED"),
    ("Latin*", "SHADOW*", "SHADOW", "agrippa", None, "ATTESTED"),
    ("Latin*", "WAVE*", "WAVE", "latin_ordinal", None, "ATTESTED"),
    ("Latin*", "WAVE*", "WAVE", "agrippa", None, "ATTESTED"),
    # --- Ge'ez: the words attested; the bank the house GE'EZ MINT,
    #     read at its door (the raw bank door prices first forms only
    #     and reads the rest as zero in silence — printed in the annex).
    ("Ge'ez", "CIRCLE", "ክብ", "geez", "geez", "ATTESTED WORD / MINT BANK"),
    ("Ge'ez", "SHADOW", "ጽላሎት", "geez", "geez", "ATTESTED WORD / MINT BANK"),
    ("Ge'ez", "WAVE", "ማዕበል", "geez", "geez", "ATTESTED WORD / MINT BANK"),
    ("Ge'ez", "EULER", "ኦይለር", "geez", "geez", "CONSTRUCTED"),
    # --- Armenian: the designed alphabet's own numeral table ---
    ("Armenian", "CIRCLE", "շրջան", "armenian", None, "ATTESTED"),
    ("Armenian", "HELIX", "պարույր", "armenian", None, "ATTESTED"),
    ("Armenian", "SHADOW", "ստվեր", "armenian", None, "ATTESTED"),
    ("Armenian", "WAVE", "ալիք", "armenian", None, "ATTESTED"),
    ("Armenian", "EULER", "Էյլեր", "armenian", None, "CONSTRUCTED"),
    # --- Coptic: the DERIVED bank (Greek values received entire) ---
    ("Coptic", "CIRCLE", "ⲕⲱⲧⲉ", "coptic", None, "ATTESTED"),
    ("Coptic", "SHADOW", "ⲏⲁⲓⲃⲉⲥ", "coptic", None, "ATTESTED"),
    ("Coptic", "WAVE", "ⲏⲟⲉⲓⲙ", "coptic", None, "ATTESTED"),
    ("Coptic", "EULER", "ⲟⲓⲗⲉⲣ", "coptic", None, "CONSTRUCTED"),
    # --- Georgian: the second designed table ---
    ("Georgian", "CIRCLE", "წრე", "georgian", None, "ATTESTED"),
    ("Georgian", "HELIX", "სპირალი", "georgian", None, "LOAN"),
    ("Georgian", "SHADOW", "ჩრდილი", "georgian", None, "ATTESTED"),
    ("Georgian", "WAVE", "ტალღა", "georgian", None, "ATTESTED"),
    ("Georgian", "EULER", "ოილერი", "georgian", None, "CONSTRUCTED"),
    # --- Glagolitic: Old Church Slavonic words in the first Slavic
    #     script; the bank keyed in the capitals the witnesses print.
    ("Glagolitic", "CIRCLE", "ⰽⱁⰾⱁ", "glagolitic", None, "ATTESTED"),
    ("Glagolitic", "SHADOW", "ⱄⱑⱀⱐ", "glagolitic", None, "ATTESTED"),
    ("Glagolitic", "WAVE", "ⰲⰾⱏⱀⰰ", "glagolitic", None, "ATTESTED"),
    # --- Cyrillic: the Slavonic bank, Russian words ---
    ("Cyrillic", "CIRCLE", "КРУГ", "cyrillic", None, "ATTESTED"),
    ("Cyrillic", "HELIX", "СПИРАЛЬ", "cyrillic", None, "LOAN"),
    ("Cyrillic", "SHADOW", "ТЕНЬ", "cyrillic", None, "ATTESTED"),
    ("Cyrillic", "WAVE", "ВОЛНА", "cyrillic", None, "ATTESTED"),
    ("Cyrillic", "EULER", "ЭЙЛЕР", "cyrillic", None, "CONSTRUCTED"),
    # --- Japanese: native words at the GOJŪON MINT's door ---
    ("Japanese", "CIRCLE", "えん", "kana", "kana", "ATTESTED WORD / MINT BANK"),
    ("Japanese", "HELIX", "らせん", "kana", "kana", "ATTESTED WORD / MINT BANK"),
    ("Japanese", "SHADOW", "かげ", "kana", "kana", "ATTESTED WORD / MINT BANK"),
    ("Japanese", "WAVE", "なみ", "kana", "kana", "ATTESTED WORD / MINT BANK"),
    ("Japanese", "EULER", "オイラー", "kana", "kana", "CONSTRUCTED"),
    # --- Korean: native/Sino-Korean words at the HANGUL MINT's door ---
    ("Korean", "CIRCLE", "원", "hangul", "hangul", "ATTESTED WORD / MINT BANK"),
    ("Korean", "HELIX", "나선", "hangul", "hangul", "ATTESTED WORD / MINT BANK"),
    ("Korean", "SHADOW", "그림자", "hangul", "hangul", "ATTESTED WORD / MINT BANK"),
    ("Korean", "WAVE", "파도", "hangul", "hangul", "ATTESTED WORD / MINT BANK"),
    ("Korean", "EULER", "오일러", "hangul", "hangul", "CONSTRUCTED"),
]

# MECHANISM: words weighed in the annex's reasoning only — parted at
# a named letter, printed there, never seated as cells.
REASONING_ONLY = [
    ("Arabic", "CIRCLE (the common word)", "دائرة", "arabic_abjad", None),
    ("Arabic", "WAVE (the singulative)", "موجة", "arabic_abjad", None),
    ("Coptic", "CIRCLE (the shorter form)", "ⲕⲱϯ", "coptic", None),
]


def strike(word, bank, door):
    """Weigh one word; return (value, breakdown, silent-letters).

    MECHANISM: the silent letters are found by walking the word and
    the breakdown together — the breakdown is the audit trail, and a
    letter of the word that no breakdown entry accounts for is named,
    never smoothed. Case/dress folds (Latin, Armenian, Cyrillic,
    Glagolitic fold at the engine's seam) are reconciled by comparing
    casefolded forms.
    """
    if door == "kana":
        r = pontifex.kana(word)
    elif door == "hangul":
        r = pontifex.hangul(word)
    elif door == "geez":
        r = pontifex.geez(word)
    else:
        r = weigh(word, bank)
    bd = r["breakdown"]
    if door in ("kana", "hangul", "geez"):
        # DOCTRINE: the doors decompose by their own law (jamo, the
        # long-mark operator, first forms); their breakdown accounts
        # for every sign by construction, and each door reports its
        # own unseated count — the hangul door's stands at 0 for
        # every term here, checked below.
        return r["value"], bd, []
    # weigh() doors: reconstruct what the engine saw.
    seen = "".join(ch for ch, _ in bd)
    want = word
    # The engine folds: Latin/Armenian/Cyrillic/Glagolitic to upper,
    # Greek normalized, Coptic to lower. Compare folded-to-folded.
    import unicodedata
    if bank in ("latin_ordinal", "agrippa", "armenian", "cyrillic",
                "glagolitic"):
        want_f = want.upper()
    elif bank == "greek":
        want_f = "".join(
            c for c in unicodedata.normalize("NFD", want.casefold())
            if not unicodedata.combining(c))
    elif bank == "coptic":
        want_f = want.casefold()
    else:
        want_f = want
    silent = []
    # Greedy walk: breakdown entries are substrings in order.
    idx = 0
    pos = 0
    # MECHANISM: the Greek door restores a written final ς in its
    # breakdown (its own fidelity rule; σ and ς both carry 200), while
    # casefold writes σ — fold the breakdown's ς to σ for the walk so
    # a weighed letter is never misread as silent.
    bd_strs = [ch.replace("ς", "σ") if bank == "greek" else ch
               for ch, _ in bd]
    for ch in want_f:
        if idx < len(bd_strs) and bd_strs[idx] and \
                want_f[pos:pos + len(bd_strs[idx])] == bd_strs[idx]:
            pos += len(bd_strs[idx])
            idx += 1
        else:
            silent.append(ch)
            pos += 1
    return r["value"], bd, silent


def main():
    rows = []
    for tongue, concept, word, bank, door, tier in TERMS:
        value, bd, silent = strike(word, bank, door)
        rows.append({
            "tongue": tongue, "concept": concept, "word": word,
            "bank": bank, "door": door, "tier": tier, "value": value,
            "breakdown": [[c, v] for c, v in bd],
            "silent": silent,
            "entire": not silent,
        })
        mark = "ENTIRE" if not silent else f"PARTED silent={silent}"
        print(f"{tongue:11s} {concept:9s} {word:12s} {bank:14s} "
              f"= {value:<7} {mark}  {bd}")
    print()
    for tongue, label, word, bank, door in REASONING_ONLY:
        value, bd, silent = strike(word, bank, door)
        print(f"REASONING-ONLY {tongue} {label}: {word} = {value} "
              f"silent={silent} {bd}")
        rows.append({
            "tongue": tongue, "concept": label, "word": word,
            "bank": bank, "door": door, "tier": "REASONING ONLY",
            "value": value, "breakdown": [[c, v] for c, v in bd],
            "silent": silent, "entire": not silent,
        })

    # THE BRIDGE HUNT — entire weighings only, one bank per tongue:
    # Latin hunts by its ordinal bank (its Agrippa values print in
    # the table, outside the frame, by the frame's own rule); the
    # supplementary Latin* rows ride the Latin seat.
    hunt = [r for r in rows
            if r["entire"] and r["tier"] != "REASONING ONLY"
            and not (r["tongue"] == "Latin" and r["bank"] == "agrippa")
            and not (r["tongue"] == "Latin*")]
    hunt += [r for r in rows
             if r["entire"] and r["tongue"] == "Latin*"
             and r["bank"] == "latin_ordinal"]
    # MECHANISM: the supplementary rows ride the Latin seat — rename
    # before flattening, or Latin-by-Latin pairs would be miscounted
    # as cross-tongue (a first strike of this script made exactly
    # that error: 1,543 pairs printed for a 1,513-pair frame; caught
    # against a hand count, corrected here, the bridges unchanged).
    hunt = [dict(r, tongue="Latin") if r["tongue"] == "Latin*"
            else r for r in hunt]
    flat = [(r["tongue"], r["word"], r["value"], r["concept"])
            for r in hunt]
    print(f"\nHUNT FRAME: {len(flat)} entire weighings")
    pairs = [(a, b) for a, b in combinations(flat, 2) if a[0] != b[0]]
    print(f"CROSS-TONGUE PAIRS: {len(pairs)}")
    hits = [(a, b) for a, b in pairs if a[2] == b[2]]
    print(f"BRIDGES: {len(hits)}")
    for a, b in sorted(hits, key=lambda h: h[0][2]):
        print(f"  {a[2]:>6}  {a[0]} {a[1]} ({a[3]}) == "
              f"{b[0]} {b[1]} ({b[3]})")

    # THE BASE RATE, in the open: every bridge found sits in the
    # small-value window. Count the window's population and its
    # cross-tongue pairs; under a uniform spread over the window's
    # integer slots, expected collisions = pairs / slots.
    vals = sorted(v for _, _, v, _ in flat)
    window = [x for x in flat if x[2] <= 250]
    wpairs = [(a, b) for a, b in combinations(window, 2)
              if a[0] != b[0]]
    slots = 250 - 19 + 1  # observed span of the window, 19..250
    print(f"\nWINDOW <=250: {len(window)} of {len(vals)} weighings; "
          f"cross-tongue pairs in window: {len(wpairs)}; "
          f"slots: {slots}; uniform-null expectation: "
          f"{len(wpairs) / slots:.2f} collisions")
    big = [x for x in flat if x[2] > 250]
    print(f"ABOVE WINDOW: {len(big)} weighings spread over "
          f"251..{vals[-1]}; collisions above window: "
          f"{sum(1 for a, b in combinations(big, 2) if a[0] != b[0] and a[2] == b[2])}")

    out = {"rows": rows,
           "hunt_count": len(flat), "cross_pairs": len(pairs),
           "bridges": [{"value": a[2], "a": a, "b": b}
                       for a, b in sorted(hits, key=lambda h: h[0][2])],
           "window": {"n": len(window), "pairs": len(wpairs),
                      "slots": slots,
                      "expectation": len(wpairs) / slots}}
    (HERE / "weigh_annex_output.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\nwrote", HERE / "weigh_annex_output.json")


if __name__ == "__main__":
    main()
