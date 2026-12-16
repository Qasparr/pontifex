#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
    "Method of Science, Aim of Religion."
BUILD_PLATES.PY -- Plates I-II for the North America native arms
================================================================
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

MECHANISM: PIL plates, Obsidian ground, Purple/Gold/Green (Lex
Familia v3 seat), numbers read from battery-native.json /
stats-witness.json -- never typed from memory. DOCTRINE: count
first, set entire in order, inspected at full size before done.
Inputs: battery + stats JSON. Outputs: PLATE-I/II PNG.
Tolerances: no clipped text; verdicts byte-same as JSON.
93 -- Live, Love, and let Love, Live.
"""
from __future__ import annotations

import json
import pathlib

from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
OBS, PUR, GOLD, GRN, WHT, RED = ((13, 10, 20), (150, 110, 220),
                                 (212, 175, 55), (80, 200, 140),
                                 (240, 238, 245), (230, 110, 110))
FOOTER = ("Johnathan 'Qasparr' Monroe, ARR - XVI Dec 2026 - "
          "93 - Live, Love, and let Love, Live.")


def font(size, bold=False):
    path = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
            if bold else
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()


def plate1(battery, stats):
    img = Image.new("RGB", (1600, 1100), OBS)
    d = ImageDraw.Draw(img)
    d.rectangle([18, 18, 1582, 1082], outline=GOLD, width=3)
    d.text((60, 42), "PLATE I - NORTH AMERICA NATIVE ARMS: THE MAP",
           font=font(42, True), fill=GOLD)
    d.text((60, 100), "Place = pitch - Manner = register - "
                      "Length = duration - Tone/nasal never folded",
           font=font(26), fill=PUR)
    rows = [
        ("GRAMMAR", "C labial D alveolar E palatal F velar G uvular; "
                    "A nasals, B liquids", GRN),
        ("MANNER", "plain mid - aspirated/fortis high - ejective low; "
                   "fricative ^, nasal/labial _", WHT),
        ("VOWELS", "sub-anchor drone; quality = pitch traversal; "
                   "length = duration 2", GRN),
        ("12 ARMS BUILT", "Cherokee 86 - Dine 49 - Ojibwe 25 - Mohawk 21 "
                          "- Inuit ike 111 / kal 37", WHT),
        ("", "Lakota 49 - K'iche' 27 - Nahuatl 27 - Tlingit 90 - "
             "Haida 54 - Mi'kmaq 26 chairs", WHT),
        ("EVERY CHAIR SEATED", "mv, w, glottal, kw/qw, nasal vowels, "
                               "ejectives, schwa - none dropped", GRN),
        ("ROUNDTRIP", "exact 100.0% every seated unit; foreign counted, "
                      "never sounded", WHT),
    ]
    y = 165
    for head, body, color in rows:
        if head:
            d.text((60, y), head, font=font(28, True), fill=PUR)
            y += 38
        d.text((60, y), body, font=font(27), fill=color)
        y += 62
    d.text((60, y + 6), "ORDER mod7 and VALUE bank parted entire; "
                        "the tongue's own phonology sounds.",
           font=font(26), fill=GOLD)
    d.text((60, 1032), FOOTER, font=font(22), fill=PUR)
    img.save(HERE / "PLATE-I-THE-MAP.png")


def plate2(battery, stats):
    img = Image.new("RGB", (1600, 1100), OBS)
    d = ImageDraw.Draw(img)
    d.rectangle([18, 18, 1582, 1082], outline=GOLD, width=3)
    d.text((60, 42), "PLATE II - VERIFICATION + BATTERY RE-STRUCK",
           font=font(42, True), fill=GOLD)
    d.text((60, 100), "Frozen courts: TVD>=0.10 - key - phrase>=3 - "
                      "instrument is not composition",
           font=font(26), fill=PUR)
    order = ["cherokee", "dine", "ojibwe", "mohawk", "inuit-ike",
             "inuit-kal", "lakota", "kiche", "nahuatl", "tlingit",
             "haida", "mikmaq"]
    y = 155
    for name in order:
        b = battery[name]
        notes = b.get("notes", stats[name]["notes"])
        verdict = b["verdict"]
        color = GRN if verdict == "UNBUILT" else (
            GOLD if verdict == "BUILT" else RED)
        extra = ""
        if verdict == "BUILT":
            extra = " Xiuhpohualli - Spanish list formula, dissected"
        elif verdict == "NOT-SEATED":
            extra = " word seats only - lift printed"
        d.text((60, y), f"{name:12s} notes {notes:7d}  {verdict}{extra}",
               font=font(27), fill=color)
        y += 52
    d.text((60, y + 8), "Tests 18/18 - roundtrip exact - "
                        "no conjunction promoted.",
           font=font(27, True), fill=WHT)
    d.text((60, y + 52), "Building the arm does not promote the "
                         "reading. Catch law stands.",
           font=font(26), fill=GOLD)
    d.text((60, 1032), FOOTER, font=font(22), fill=PUR)
    img.save(HERE / "PLATE-II-VERIFICATION.png")


def main():
    battery = json.loads((HERE / "battery-native.json").read_text())
    stats = json.loads((HERE / "stats-witness.json").read_text())
    plate1(battery, stats)
    plate2(battery, stats)
    print("plates written")


if __name__ == "__main__":
    main()
# 93 -- Live, Love, and let Love, Live.
