#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
CORPORA_NATIVE.PY -- seated lawful corpora of the North America leg
===================================================================
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
XVI day of December, Dies Mercurii, Sol in Sagittarius,
Anno V:xii e.n. (2026 e.v.)
Classification: Enterprise - Educational - Research & Development
Method of Science, Aim of Religion
Flagpole of Claim and Coinage: Johnathan 'Qasparr' Monroe, ARR, All
Rights Reserved, Without Prejudice. Right of claim hereby reserved
and coined under the authority of the Living Man.
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 -- Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

MECHANISM: unit loaders byte-faithful to the audit seats -- same
units the ORDER/VALUE batteries courted, so the native battery is
the same court re-struck, never a friendlier corpus. DOCTRINE:
seated lawful corpora only (PD / CC BY-SA / openly posted UDHR);
restricted gates never crossed; no corpus fetched, none invented.
Ojibwe/Mohawk seat word lists only -- printed as such, battery
NOT-SEATED there (see battery_native.py).
Inputs: ../north-america-traditions-audit/ data seats.
Processes: read, split exactly as audit batteries split.
Outputs: {tongue: [(unit_label, text), ...]}.
Tolerances: missing seat = hard error naming the path.
93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
LEG = HERE.parent / "north-america-traditions-audit"

# Word seats of record (haudenosaunee-anishinaabe build_audit.py).
OJIBWE_WORDS = ["anishinaabe", "aagim", "agim", "emikwaan", "inini",
                "niin", "midewiwin", "doodem", "miigwech", "boozhoo",
                "aanii", "wiigwaasabak"]
MOHAWK_WORDS = ["kanienkeha", "haudenosaunee", "skennen", "kariwiio",
                "kasastensera", "guswenta", "onondaga", "seneca"]


def _read(path):
    if not path.exists():
        raise FileNotFoundError(f"seated corpus missing: {path}")
    return path.read_text(encoding="utf-8", errors="ignore")


def _witness(src, manifest_rel):
    """Manifest witness units (dine/lakota/nahuatl pattern)."""
    base = LEG / src
    man = json.loads(_read(base / manifest_rel))
    units = []
    for entry in man.get("units") or man.get("articles"):
        rel = entry["file"]
        path = base / rel
        if not path.exists():  # manifest paths vary by source seat
            path = base / pathlib.Path(manifest_rel).parent / rel
        units.append((entry["title"], _read(path)))
    return units


def cherokee_units():
    """14 sequential equal chunks of the 1860 NT syllable stream.

    Reasoning printed in audit: book headings are not a clean unit
    seat; sequential chunks print their arbitrariness.
    """
    text = _read(LEG / "cherokee-syllabary/data/CHRCNT-1860.txt")
    syl = [c for c in text if 0x13A0 <= ord(c) <= 0x13FD]
    n = len(syl)
    return [(f"NT-chunk-{i + 1:02d}",
             "".join(syl[i * n // 14:(i + 1) * n // 14]))
            for i in range(14)]


def inuit_units():
    """ike-1..8 + kal-1..8 word chunks, audit units() seat entire."""
    out = []
    for label, rel in [("ike", "inuit-yupik/data/corpus/udhr_ike.txt"),
                       ("kal", "inuit-yupik/data/corpus/udhr_kal.txt")]:
        text = _read(LEG / rel).split("-----", 1)[1]
        words = text.split()
        for i in range(8):
            out.append((f"{label}-{i + 1}",
                        " ".join(words[i * len(words) // 8:
                                       (i + 1) * len(words) // 8])))
    return out


def kiche_units():
    """12 sequential chunks of Spence 1908 body (English dress)."""
    txt = _read(LEG / "maya-popol-vuh/data/corpus/"
                      "spence-popol-vuh-1908.txt")
    body = txt.split("*** START OF THE PROJECT GUTENBERG EBOOK")[1] \
              .split("*** END OF")[0]
    return [(f"spence-{i + 1:02d}",
             body[i * len(body) // 12:(i + 1) * len(body) // 12])
            for i in range(12)]


def mikmaq_units():
    """UDHR article units >=150 native letters, audit seat entire."""
    body = _read(LEG / "tlingit-haida-mikmaq/data/corpus/"
                       "mikmaq-udhr.txt")
    parts = re.split(r"\n(?=(?:Article|Preamble)\b)", body)
    units = []
    for part in parts:
        head = part.strip().splitlines()[0][:40] if part.strip() \
            else "?"
        letters = [c for c in part.lower()
                   if c in "aeiɨjklmnopqstuwy'"]
        if len(letters) >= 150:
            units.append((head, part))
    return units


def lemma_units(name):
    """Lemma titles in 10 interleaved chunks, audit seat entire."""
    words = _read(LEG / f"tlingit-haida-mikmaq/data/corpus/"
                        f"{name}-lemmas.txt").splitlines()
    chunks = [words[i::10] for i in range(10)]
    return [(f"{name}-chunk{i + 1}", "\n".join(chunk))
            for i, chunk in enumerate(chunks)]


def all_units():
    """{tongue: [(label, text)]} for every battery-seated tongue.

    Ojibwe/Mohawk absent by design: word seats only, composition
    court NOT-SEATED with proof/lift in battery_native.py.
    """
    inuit = inuit_units()
    return {
        "cherokee": cherokee_units(),
        "dine": _witness("dine-navajo",
                         "data/corpus/nv-witness/manifest.json"),
        "inuit-ike": [u for u in inuit if u[0].startswith("ike")],
        "inuit-kal": [u for u in inuit if u[0].startswith("kal")],
        "lakota": _witness("lakota",
                           "data/corpus/lkt-witness/manifest.json"),
        "kiche": kiche_units(),
        "nahuatl": _witness("nahuatl",
                            "data/corpus/nah-witness/manifest.json"),
        "tlingit": lemma_units("tlingit"),
        "haida": lemma_units("haida"),
        "mikmaq": mikmaq_units(),
    }
# 93 -- Live, Love, and let Love, Live.
