#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93

PLATE XIII TWELVE TONGUES — tests
XXIV day of December, Dies Iovis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2

MECHANISM: Counts and guards, independently of the builder's own
asserts — 12 plates + contact sheet present at sealed size and hash,
medallion labels exactly 1-12 + anchor 13 with no duplicates, every
tongue string settable in its Lex v4 face or the Serif fallback
(cmap guard), Slice B title/seal/faces labels byte-for-byte.
DOCTRINE: a count that cannot fail is a claim, not a proof; these
fail loud.
"""
import hashlib
import json
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import build_plates as bp  # noqa: E402

# Slice B table, byte-for-byte (title, seal, faces) per tongue I-XII
SLICE_B = [
    ("Ἡ Κβαντικὴ Πρωταρχικὴ Ῥίζα", "Ἡ Σφραγὶς τῆς Μονομαχίας",
     "Δώδεκα Πρόσωπα + Ἄγκυρα"),
    ("שורש ראשוני קוונטי", "חותם הדו־קרב", "שנים־עשר פנים + עוגן"),
    ("الجذر الأولي الكمّي", "ختم المبارزة", "اثنا عشر وجهًا + مرساة"),
    ("QVANTVM RADIX PRIMA", "SIGILLVM DVELLI", "DVODECIM FACIES + ANCORA"),
    ("量子の原始根", "決闘の封印", "十二の顔 ＋ 錨"),
    ("양자의 원시근", "결투의 인장", "열두 얼굴 ＋ 닻"),
    ("QVANTVM Prime Root", "Seal of the Duel", "Twelve Faces + Anchor"),
    ("Raíz prima cuántica", "Sello del duelo", "Doce rostros + ancla"),
    ("Racine première quantique", "Sceau du duel", "Douze visages + ancre"),
    ("Quanten-Primwurzel", "Siegel des Duells", "Zwölf Gesichter + Anker"),
    ("Квантовый первообразный корень", "Печать дуэли",
     "Двенадцать лиц + якорь"),
    ("量子素根", "决斗之印", "十二面 ＋ 锚"),
]
ROSTER = ["Greek", "Hebrew", "Arabic", "Latin", "Japanese", "Korean",
          "English", "Spanish", "French", "German", "Russian", "Mandarin"]


def main():
    manifest = json.load(open(os.path.join(HERE, "SEAL-MANIFEST.json")))
    assert [t["tongue"] for t in manifest["tongues"]] == ROSTER
    assert len(manifest["tongues"]) == 12
    for entry in manifest["tongues"]:
        path = os.path.join(HERE, entry["file"])
        assert os.path.exists(path), path
        assert Image.open(path).size == (1600, 2000), entry["file"]
        sha = hashlib.sha256(open(path, "rb").read()).hexdigest()
        assert sha == entry["sha256"], entry["file"]
        # 12 perimeter + centre anchor, exact, no duplicates
        assert entry["medallions"] == list(range(1, 14))
        assert len(set(entry["medallions"])) == 13
    sheet = manifest["contact_sheet"]
    assert sheet["grid"] == "3x4"
    spath = os.path.join(HERE, sheet["file"])
    assert Image.open(spath).size == tuple(sheet["size"]) == (2000, 3420)
    assert hashlib.sha256(open(spath, "rb").read()).hexdigest() \
        == sheet["sha256"]
    assert manifest["cmap_guard"]["missing"] == 0
    assert manifest["cmap_guard"]["chars_checked"] > 10000

    # Slice B labels byte-for-byte + cmap guard over all tongue strings
    serif = bp.cmap(bp.SERIF)
    checked = 0
    for t, (title, seal, faces) in zip(bp.TONGUES, SLICE_B):
        assert (t["title"], t["seal"], t["faces"]) == (title, seal, faces), \
            t["name"]
        cm = bp.cmap(t["face"])
        strings = [t["title"], t["seal"], t["faces"], t["defn"], t["prop"],
                   t["proof"], t["qed"], t["alpha"], t["beta"], t["gamma"],
                   t["written"], t["compact"], t["as_eleven"], t["eleven"],
                   t["four"], t["native"]] + t["def_lines"] \
            + t["prop_lines"] + t["triune"]
        for s in strings:
            for ch in s:
                if ch == " ":
                    continue
                checked += 1
                assert ord(ch) in cm or ord(ch) in serif, \
                    (t["name"], ch, hex(ord(ch)))
    # arithmetic seats
    assert 5 + 8 == 13 and 12 + 1 == 13
    # source original preserved
    src = os.path.join(HERE, "source/thumbnail-122137739313288089.jpg")
    assert hashlib.sha256(open(src, "rb").read()).hexdigest() == \
        "68878cfb1f0e45504d1151d71011eae33611201e57e4d3def0199157213a7985"
    print(f"ALL PASS: 12 plates + contact sheet, medallions 1-13 exact "
          f"x12, cmap guard {checked} tongue chars settable, "
          f"Slice B labels byte-for-byte, source preserved")


if __name__ == "__main__":
    main()

# 93 — Live, Love, and let Love, Live.
