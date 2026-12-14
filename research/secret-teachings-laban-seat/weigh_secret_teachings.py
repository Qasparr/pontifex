#!/usr/bin/env python3
# 93
# THE SECRET TEACHINGS / LABAN SEAT — WEIGHING INSTRUMENT
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Scientific Illuminism — Method of Science, Aim of Religion
# 2026-12-14 e.v.
#
# MECHANISM
#   Imports the house weighing banks (tools/ptk/weigh.py) rather than
#   re-implementing them: a second implementation would be a second
#   instrument, and two instruments that disagree teach nothing about
#   the word. Latin-script terms are weighed ordinal (A=1..Z=26) and
#   Agrippa; Hebrew terms mispar hechrechi. Accents are folded only
#   where the seat prints that folding as a coordinate (MAÇON).
#
# DOCTRINE
#   Each word in its own tongue; the bridge is the purpose; tiers ride
#   with every value in the seat document, never in this arithmetic.
#   The script computes; it does not promote.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from ptk.weigh import agrippa, hebrew, latin  # noqa: E402

LATIN_TERMS = [
    "KABBALIST", "CABALISTIQUE", "TABLE CABALISTIQUE", "MASON", "MACON",
    "STONE", "STONES", "PIERRE", "PIEDRA", "NUMBER", "PRINCIPLES",
    "NUMBER PRINCIPLES", "WORDS", "CABALISTA", "PALABRAS", "LABAN",
    "RENE LABAN",
]
HEBREW_TERMS = ["קבלה", "מקובל", "אבן", "מספר", "מילה", "מילים", "בונה"]

results = {
    "latin_script": {
        term: {"ordinal": latin(term), "agrippa": agrippa(term)}
        for term in LATIN_TERMS
    },
    "hebrew_mispar_hechrechi": {term: hebrew(term) for term in HEBREW_TERMS},
    "checks": {
        "KABBALIST_ordinal_is_77": latin("KABBALIST") == 77,
        "NUMBER_equals_STONE_ordinal": latin("NUMBER") == latin("STONE") == 73,
        "PIEDRA_equals_EVEN_53": latin("PIEDRA") == hebrew("אבן") == 53,
        "STONES_ordinal_is_92_not_93": latin("STONES") == 92,
    },
}

out = Path(__file__).with_name("weighing-results.json")
out.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(results, ensure_ascii=False, indent=2))
assert all(results["checks"].values()), "a printed check failed its recomputation"

# 93 — Live, Love, and let Love, Live.
