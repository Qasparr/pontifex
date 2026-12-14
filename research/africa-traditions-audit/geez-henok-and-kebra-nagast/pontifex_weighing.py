#!/usr/bin/env python3
# =====================================================================
# 93
# PONTIFEX_WEIGHING.PY -- Africa Source 2 seat-words weighed in
# Ge'ez's own banks, each declared (seam rule S1): HALEHAME (the
# debtera witness, first-form x order, folk x6 standing) and GEEZ
# (the house mint, CONSTRUCTED 2026, order 6 = Zero), plus the
# first-form reading both share at column 1. MECHANISM: import the
# house tables entire; weigh corpus-attested spellings only, with
# corpus counts beside each word (reasoning inline in
# PONTIFEX-WEIGHING.md). DOCTRINE: a weighing is a bridge-reading,
# never antiquity; the mint prints CONSTRUCTED wherever it prints.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 22 deg 41' Sagittarius, Luna in 23 deg 51' Aquarius,
# dies Lunae, Moon 10 / Day 18 of 28, Anno V:xii e.n. (2026 e.v.)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
# =====================================================================
import os, sys
sys.path.insert(0, os.path.expanduser("~/workspace/pontifex"))
from pontifex.tables import HALEHAME, HALEHAME_FIRST, GEEZ

WORDS = [  # (word, gloss, corpus count seat)
    ("ሄኖክ", "Henok", "Henok x29"),
    ("ትጉሃን", "the Wakeful Ones (Watchers)", "Henok x7"),
    ("ሰላም", "peace", "Henok x22 / Kebra x6"),
    ("ሰማይ", "heaven", "Henok x113"),
    ("ምድር", "earth", "Henok x176"),
    ("ክብረ", "glory (of)", "Kebra x21"),
    ("ነገሥት", "kings", "Kebra x10 / Henok x10"),
    ("ጽዮን", "Zion", "Kebra x101"),
    ("ታቦተ", "ark (of)", "Kebra x68"),
    ("ንጉሥ", "king", "Kebra x166"),
    ("ሰሎሞን", "Solomon", "Kebra x102"),
    ("ኢትዮጵያ", "Ethiopia", "Kebra x103"),
    ("እግዚአብሔር", "God (Henok spelling)", "Henok x12"),
    ("እግዚኣብሔር", "God (Kebra spelling)", "Kebra x481"),
]

for w, gloss, cnt in WORDS:
    def weigh(bank):
        return sum(bank.get(c, 0) for c in w), \
            [c for c in w if c not in bank]
    h, hm = weigh(HALEHAME)
    g, gm = weigh(GEEZ)
    f, _ = weigh(HALEHAME_FIRST)
    print(f"{w} {gloss} [{cnt}] halehame={h} mint={g} "
          f"first-form={f} unseated={hm or gm or '-'}")

# =====================================================================
# 93 -- Live, Love, and let Love, Live.
# =====================================================================
