#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
93
SIX-FILES FINAL STRIKE — PROOF BATTERY
XXIX day of December, Dies Martis, Sol in Capricorn, Anno V:xii e.n. (2026 e.v.)
Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Scientific Illuminism — Method of Science, Aim of Religion
All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.
EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
SPDX: LicenseRef-EE-ARR-FR-1.2
MECHANISM: every finding of the final strike recomputed from the six
uploaded files themselves; a fail prints, never hides.
DOCTRINE: proof enough is tests plus tower audit; judgment stays his pen.
93 — Live, Love, and let Love, Live.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from instruments import *

UP = os.path.expanduser("~/workspace/user/files")
passed = []
def check(name, cond):
    assert cond, name; passed.append(name); print("PASS", name)

# Tritonal html empty stub NOT-SEATED
stub = open(os.path.join(UP, "Tritonal-Enclave-MAGVS_SEALED.zip_1_3ypv.html")).read()
check("tritonal html empty stub NOT-SEATED (39 bytes, no body content)",
      len(stub) == 39 and "<body></body>" in stub)

# Blocked plates 22x12=264, ordinal exact, collision 145, operator gloss
html = open(os.path.join(UP, "blocked_x5f_plates_3_9lr9.html")).read()
rows, seats, coll = parse_blocked_plates(html)
check("blocked plates 22 cards", len(rows) == 22)
check("blocked plates 264 tongue seats (22x12)", seats == 264 == 22*12)
check("blocked counts ordinal-exact all 22",
      all(r["count"] == r["ordinal"] for r in rows))
check("collision 145 Hansel and Gretel = Wonder Woman",
      coll.get(145) == ["Hansel and Gretel", "Wonder Woman"])
check("operator gloss on every plate", all(r["operator"] for r in rows))

# Scalar 64-bit exact density, no checksum, rank1, panel<=3
check("density 1+3*21=64 exact, no checksum seat", DENSITY == 64)
v = Vector(1, (Scalar(432, 255), Scalar(611, 180), Scalar(864, 90)))
check("vector64 round-trip", Vector.decode64(v.encode64()) == v)
check("bijection endpoints", Vector.decode64(0).anchor == 0
      and Vector.decode64(2**64-1).slots[0].seed13 == 8191)
check("rank-one exact panels 0-3", all(rank_one_exact(p) for p in range(4)))
check("panel<=3 fits seed13, panel4 corner 9842 exceeds",
      [panel_fits(p) for p in range(5)] == [True]*4 + [False]
      and max(max(r) for r in panel_seed_matrix(4)) == 9842)
check("intensity 255/180/90 printed, saturation holds",
      [Scalar(1, i).scale_intensity(2).intensity8 for i in (255, 180, 90)]
      == [255, 255, 180])

# Enn8192 arithmetic holds, tone-1 now printed
check("Enn 8192=2^12x2, 4096=3x1331+103, 64KiB",
      ENN["folds"]*2 == 8192 and ENN["remainder"] == 103
      and ENN["table_bytes"] == 65536)
tc = enn_tone_counts()
check("Enn tone counts sum 8192, tone-1 seat printed = 683",
      sum(tc.values()) == 8192 and tc[1] == 683 and tc[2] == 1707 and tc[9] == 1706)

# BLEATS unbuilt honestly, acceptance loophole, governor probes
check("BLEATS loophole: governor clear + unbuilt seats => NO seal (counted)",
      bleats_acceptance(False, {"BP-01": True, "BP-08": False})["seal"] is False)
check("BLEATS governor defect blocks even when built",
      bleats_acceptance(True, {"BP-01": True})["seal"] is False)
check("governor probes seated BP-06/08/09/10", len(GOVERNOR_PROBES) == 4)

# Unified 13-bit register synergy, type-tag hazard
try:
    Reg13(Reg13Kind.SEED, 432).require(Reg13Kind.INDEX); hazard = False
except TypeError:
    hazard = True
check("13-bit type-tag hazard guard fires seed!=index", hazard)
check("13-bit same-kind read passes",
      Reg13(Reg13Kind.INDEX, 432).require(Reg13Kind.INDEX) == 432)

# Weighings, REBIS seat
check("TABVLA 58 MAGVS 62 REBIS 53 JANVS 66 CONVOKE 85 BLEATS 59",
      [ordinal(w) for w in ["TABVLA","MAGVS","REBIS","JANVS","CONVOKE","BLEATS"]]
      == [58, 62, 53, 66, 85, 59])
print(f"\n{len(passed)}/{len(passed)} proof seats pass")
# 93 — Live, Love, and let Love, Live.
