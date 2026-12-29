#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
TRITONAL HARMONIC OMNISCIENT — TESTS (fail-closed)
XXVIII day of December, Dies Lunae, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: asserts court counts, tabvla banks, originals byte-identical
to uploads, corrected/twelve plate presence and sizes, MD seats.
DOCTRINE: a test that cannot fail proves nothing.
93 — Live, Love, and let Love, Live.
"""
import hashlib, os, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
import court
from PIL import Image

def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()

def main():
    counts, total = court.verify()
    assert total == {"VERIFIED":42,"DESCRIBED":29,"PARTED":20,"NOT-SEATED":10,"FAILS":23}, total
    assert sum(total.values()) == 124
    assert court.TABVLA["KERBEROS"] == 93 and court.TABVLA["AMN"] == 28
    assert court.ABRA_HEBREW == 418
    orig = sorted(os.listdir(os.path.join(HERE, "plates", "originals")))
    corr = sorted(os.listdir(os.path.join(HERE, "plates", "corrected")))
    assert len(orig) == 10 and len(corr) == 10, (orig, corr)
    uploads = os.path.expanduser("~/workspace/user/files")
    pairs = [("Meta_AI_982298265_1945013466941992_5989598381425507313_n_20261227_181702_0_aodn.webp", orig[0]),
             ("Meta_AI_982030309_1825158491885002_1502978708565731670_n_20261228_203025_9_ev7y.webp", orig[-1])]
    for up, seated in pairs:
        assert sha(os.path.join(uploads, up)) == sha(os.path.join(HERE, "plates", "originals", seated)), seated
    twelve = [f for f in os.listdir(os.path.join(HERE, "plates", "twelve")) if "CONTACT" not in f]
    assert len(twelve) == 12
    for f in twelve:
        assert Image.open(os.path.join(HERE, "plates", "twelve", f)).size == (1600, 2000), f
    md = open(os.path.join(HERE, "MAGVS-TEACHERS-REVISION.md")).read()
    for seat in ["KAOS 46", "KERBEROS 93", "KRONOS 92", "NOX 53", "PAX 41", "AMN 28",
                 "124 seats", "Flagpole of Claim and Coinage", "Table of Authorities",
                 "93 — Live, Love, and let Love, Live.", "Haromonic"]:
        assert seat in md, seat
    assert os.path.getsize(os.path.join(HERE, "MAGVS-TEACHERS-REVISION.pdf")) > 100000
    print("ALL TESTS PASS — 124 seats V42 D29 P20 NS10 F23; originals byte-identical; twelve 1600x2000")

if __name__ == "__main__":
    main()
# 93 — Live, Love, and let Love, Live.
