#!/usr/bin/env python3
# =====================================================================
# 93 — THE H-INTERLACE OFFSET SWEEP
# A Scientific Illuminist treatment of the founder's construction claim
# of 2026-11-26 (the letter-geometry / RCHO thread, eleventh stroke):
# "H is 2 Us one upright kne inverted but interlaced with each other
# and the H is from the joint or union of them" — run as a NUMERIC
# offset sweep across the H / I / U / J coordinates that same day's
# numerology run established, under the founder's Δ1 OFFSET RULING of
# 2026-11-26: "One short is just the offset and settoff not a failure
# though."
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Method of Science, Aim of Religion
#
# MECHANISM: every weight below is taken from the house engine
# (pontifex weigh()) at run time — no number is carried on trust from
# any document, this script's header included. The frame (tests,
# candidate joints, agreement rule, controls) was fixed BEFORE the
# run and is printed in the companion note ahead of the results; this
# script does not re-frame anything after seeing a number.
#
# DOCTRINE (the falsifiability fence): a fitted offset proves nothing
# — any two values have a difference. An offset AGREES only if the
# displacement the construction requires (o* = 2U - H) is itself a
# SEATED value: a single letter's weight in the same bank, a lawful
# double of a single letter, or a named constant of record
# (Δ1 = 1 · the float height 18 · the poles' sum 44). The positive
# control (VV - X = +20 = XX, the branch-offset register's seated
# offset) must be recognised by that rule, and the negative control
# (2M against H, proposed by no one) must not be.
# =====================================================================

import sys, os

# MECHANISM: the engine lives two doors up (pontifex/pontifex/engine.py);
# add the repo root to the path so `from pontifex.engine import weigh`
# resolves exactly as the house's own batteries resolve it.
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from pontifex.engine import weigh  # noqa: E402

BANKS = ("latin_ordinal", "agrippa")

# MECHANISM: the digital root — the house's standing reduction, printed
# beside every headline figure so a root agreement can never be dressed
# as a value agreement (or the reverse).
def root(n):
    n = abs(int(n))
    while n >= 10:
        n = sum(int(d) for d in str(n))
    return n

def W(word, bank):
    # MECHANISM: weigh() returns a dict; the value rides under 'value'.
    return weigh(word, bank)["value"]

def main():
    out = []
    p = out.append
    p("=" * 72)
    p("THE H-INTERLACE OFFSET SWEEP — FULL RUN OUTPUT")
    p("Construction of record (2026-11-26, eleventh stroke): H is 2 Us,")
    p("one upright one inverted, interlaced; the H is from the joint")
    p("or union of them. Founder's Δ1 ruling (2026-11-26): \"One short")
    p("is just the offset and settoff not a failure though.\"")
    p("=" * 72)

    # -----------------------------------------------------------------
    # CALIBRATION — the house controls, weighed before any seat.
    # MECHANISM: if the controls do not reproduce, nothing below stands.
    # -----------------------------------------------------------------
    p("\nCALIBRATION CONTROLS")
    for word, system, expect in (("ΘΕΛΗΜΑ", "greek", 93),
                                 ("VAPOUR", "latin_ordinal", 93),
                                 ("ΣΦΙΓΞ", "greek", 773)):
        got = W(word, system)
        p("  %-8s %-14s = %-5d expected %-5d %s"
          % (word, system, got, expect, "OK" if got == expect else "FAIL"))

    # -----------------------------------------------------------------
    # THE COORDINATES OF RECORD — re-weighed at the run.
    # -----------------------------------------------------------------
    vals = {}
    p("\nCOORDINATES OF RECORD (re-weighed at the run)")
    for bank in BANKS:
        vals[bank] = {L: W(L, bank) for L in "HIJULVTXM"}
        v = vals[bank]
        p("  %-14s H=%d I=%d J=%d U=%d L=%d V=%d T=%d X=%d M=%d"
          % (bank, v["H"], v["I"], v["J"], v["U"], v["L"], v["V"],
             v["T"], v["X"], v["M"]))

    # Named constants of record against which an offset may be seated:
    # Δ1 = 1 (the founder's ruling's own unit) · 18 (the float height,
    # the poles' difference) · 44 (the poles' sum, VV's ordinal weight).
    NAMED = {1: "Δ1, the ruling's own unit",
             18: "the float height (poles' difference 31-13)",
             44: "the poles' sum 13+31"}

    for bank in BANKS:
        v = vals[bank]
        H, I, J, U = v["H"], v["I"], v["J"], v["U"]
        p("\n" + "-" * 72)
        p("BANK: %s" % bank)
        p("-" * 72)

        # -------------------------------------------------------------
        # T1 — THE DIRECT READING: H ≟ 2U (offset o = 0, no joint).
        # -------------------------------------------------------------
        p("\nT1 DIRECT: 2U = %d ; H = %d ; parting 2U-H = %+d ; roots %d vs %d"
          % (2 * U, H, 2 * U - H, root(2 * U), root(H)))

        # -------------------------------------------------------------
        # T2 — THE JOINT SWEEP: union = 2U - o, over every candidate
        # joint the record seats. Residual = H - (2U - o); the claim
        # agrees at a candidate only if the residual is 0 there.
        # -------------------------------------------------------------
        candidates = [
            ("0 (no joint — the plain sum)", 0),
            ("1 (the Δ1 itself)", 1),
            ("H", H), ("I", I), ("J", J), ("L", v["L"]),
            ("T", v["T"]), ("U", U), ("V", v["V"]),
            ("2J", 2 * J), ("2L", 2 * v["L"]), ("2U (full coincidence)", 2 * U),
        ]
        p("\nT2 JOINT SWEEP: union(o) = 2U - o = %d - o ; target H = %d" % (2 * U, H))
        for name, o in candidates:
            union = 2 * U - o
            p("  o = %-28s %-5d union = %-5d residual H-union = %+d %s"
              % (name, o, union, H - union,
                 "AGREES" if union == H else ""))

        # -------------------------------------------------------------
        # THE REQUIRED OFFSET o* = 2U - H, tested for a seat.
        # MECHANISM: o* exists arithmetically for any pair; the frame's
        # question is whether o* is SEATED — a single letter's weight
        # in this bank, a lawful double of one, or a named constant.
        # -------------------------------------------------------------
        o_star = 2 * U - H
        p("\nREQUIRED OFFSET o* = 2U - H = %d (root %d)" % (o_star, root(o_star)))
        singles = {L: W(L, bank) for L in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"}
        hit_single = [L for L, val in singles.items() if val == o_star]
        hit_double = [L for L, val in singles.items() if 2 * val == o_star]
        p("  o* as a single letter's weight in this bank: %s"
          % (", ".join("%s=%d" % (L, singles[L]) for L in hit_single)
             if hit_single else "NONE"))
        p("  o* as a lawful double of a single letter:   %s"
          % (", ".join("2%s=%d" % (L, 2 * singles[L]) for L in hit_double)
             if hit_double else "NONE"))
        p("  o* as a named constant of record:           %s"
          % (NAMED[o_star] if o_star in NAMED else "NONE"))
        seated = bool(hit_single or hit_double or o_star in NAMED)
        p("  => o* is %s in %s" % ("SEATED" if seated else "UNSEATED", bank))

        # -------------------------------------------------------------
        # T3 — THE JOINT-ALONE READING: "the H is FROM the joint."
        # The joint's own letter-candidates of record: I (the folds
        # register's sole attractor — the crease letter) and J (the
        # lock stroke's letter; U via J parted by one the same day).
        # -------------------------------------------------------------
        p("\nT3 JOINT-ALONE: H = %d ; I = %d (Δ %+d) ; J = %d (Δ %+d)"
          % (H, I, H - I, J, H - J))
        p("  U via J, of record the same day: 2J = %d ; U = %d ; Δ %+d"
          % (2 * J, U, U - 2 * J))

        # -------------------------------------------------------------
        # T4 — H vs I: the interlace's turned pair, offset AND setoff.
        # -------------------------------------------------------------
        p("\nT4 H vs I: H = %d ; I = %d ; Δ = %+d (root H %d, root I %d)"
          % (H, I, H - I, root(H), root(I)))

        # -------------------------------------------------------------
        # CONTROLS, run inside the same machinery.
        # Positive: VV - X must return the seated offset +20 in the
        # ordinal bank (XX, the lawful double) per the branch register.
        # Negative: 2M against H — proposed by no one; its o* must
        # come back unseated or the seating rule manufactures claims.
        # -------------------------------------------------------------
        vv, xx = W("VV", bank), v["X"]
        off_vv = vv - xx
        hit = [L for L, val in singles.items() if val == off_vv]
        hit2 = [L for L, val in singles.items() if 2 * val == off_vv]
        p("\nCONTROL + : VV = %d ; X = %d ; VV-X = %+d ; seated as: %s"
          % (vv, xx, off_vv,
             ", ".join(["%s" % L for L in hit] +
                       ["2%s (lawful double)" % L for L in hit2])
             or "NONE"))
        o_neg = 2 * v["M"] - H
        hitn = [L for L, val in singles.items() if val == o_neg]
        hitn2 = [L for L, val in singles.items() if 2 * val == o_neg]
        p("CONTROL - : 2M = %d ; o*(2M vs H) = %d ; seated as: %s"
          % (2 * v["M"], o_neg,
             ", ".join(hitn + ["2%s" % L for L in hitn2]) or "NONE"))

    # -----------------------------------------------------------------
    # T5 — THE CROSS-BANK CONSTANT: the Δ1's setoff.
    # MECHANISM: the founder's ruling seats a parting as an offset
    # where the SAME displacement stands in both banks (H against I:
    # 8 against 9 in both). Print both banks' Δ(H,I) and Δ(2J,U)
    # side by side so constancy is shown, not asserted.
    # -----------------------------------------------------------------
    p("\n" + "=" * 72)
    p("T5 CROSS-BANK CONSTANTS")
    for label, fn in (("Δ(H,I) = H-I", lambda v: v["H"] - v["I"]),
                      ("Δ(U,2J) = U-2J", lambda v: v["U"] - 2 * v["J"]),
                      ("o* = 2U-H", lambda v: 2 * v["U"] - v["H"])):
        p("  %-16s ordinal %+d ; agrippa %+d ; constant across banks: %s"
          % (label, fn(vals["latin_ordinal"]), fn(vals["agrippa"]),
             "YES" if fn(vals["latin_ordinal"]) == fn(vals["agrippa"])
             else "NO"))
    p("=" * 72)
    print("\n".join(out))

if __name__ == "__main__":
    main()

# ADDENDUM (2026-12-01, entered at the run, marked never vanished):
# the negative control BREACHED the seating rule as first stated —
# in the ordinal bank o*(2M vs H) = 18 returns "seated" as R, as 2I,
# and as the float-height constant, for a pair no one proposed. The
# rule was therefore tightened BEFORE any verdict was drawn (the full
# reasoning stands in the companion note, §III): an offset counts as
# seated only where the RECORD names it for the construction (the
# founder's own +20 = XX for VV-X is the species), not wherever a
# letter or a double can be found to match it. This script and its
# results file stand exactly as run under the original rule; the
# note's verdicts are drawn under the tightened rule, and every
# figure the tightening changes is printed both ways there.

# 93 — Live, Love, and let Love, Live.
