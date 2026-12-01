#!/usr/bin/env python3
# ===========================================================================
# 93
# THE ENTROPY PLATE — PARITY OF THE INSTRUMENT AGAINST FIRST
# PRINCIPLES
# A Scientific Illuminist proving of the entropy build
# (pontifex/entropy.py): every number the audit spends is
# recomputed here by a road that does not pass through the
# module's own functions. The bank entropies are recomputed from
# the registered tables with a locally written sum. The
# free-expansion agreement is re-derived by NUMERICAL
# INTEGRATION of the Clausius road (Simpson's rule over
# nR/V dV), not by the module's closed form. The Gibbs reduction
# is re-summed term by term in this file. Negative controls then
# prove the battery can fail: a malformed distribution is
# refused, a merged bank value measurably lowers the entropy,
# and the bits/nats confusion — the plate's own quiet trap —
# is caught by the fair coin.
#
# Built 2026-12-01 under the founder's order of 10:27 EST: the
# same routine as the morning's prime-polar dive, run in
# synergy — the exhibit (research/found-exhibits/
# EXHIBIT-entropy-plate.md) is the claim as delivered, this
# battery is the claim as runnable, and neither is dressed as
# the other.
#
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Built I day of December, dies Martis, Sol in 9° 27' Sagittarius
# (249° 27' ecliptical), Luna in 14° 17' Virgo (164° 17'
# ecliptical), Moon 10 / Day 5 of 28, Anno V:xii e.n. (2026 e.v.)
# Method of Science, Aim of Religion.
#
# MECHANISM: every check appends (name, passed, got) to RESULTS
#   through check(); the summary line counts from RESULTS alone
#   and the process exits nonzero on any failure, so a green run
#   is a measurement, not a mood.
# ===========================================================================

import math
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))  # the pontifex package

from pontifex.engine import SYSTEMS
from pontifex.music import NOTE_VALUES
from pontifex.entropy import (
    K_B, N_A, R_GAS, all_bank_entropies, bank_entropy, bank_values,
    boltzmann_entropy, entropy_checks, free_expansion_delta_s,
    gibbs_entropy, gibbs_reduction, shannon_entropy,
)

RESULTS = []


def check(name, passed, got=None):
    RESULTS.append((name, bool(passed), got))
    print("%s %s%s" % ("PASS" if passed else "FAIL", name,
                       " — %s" % (got,) if got is not None else ""))


def local_entropy_bits(values):
    """The battery's own road: counts → probabilities → the sum,
    written here, importing nothing from the module's functions."""
    n = len(values)
    counts = Counter(values)
    total = 0.0
    for c in counts.values():
        p = c / n
        total -= p * (math.log(p) / math.log(2))
    return total


# -- The faces' canonical numbers, by independent roads ------------------------
# Face 4: the fair coin, from the definition written out.
h_coin = -(0.5 * math.log2(0.5) + 0.5 * math.log2(0.5))
check("face 4: fair coin is 1 bit by definition and by module",
      h_coin == 1.0 and shannon_entropy([0.5, 0.5]) == 1.0, h_coin)

# Face 4 again, a biased coin whose value is known in closed form.
h_biased = -(0.75 * math.log2(0.75) + 0.25 * math.log2(0.25))
check("biased coin 3/4–1/4 = 0.811278 bits",
      abs(shannon_entropy([0.75, 0.25]) - h_biased) < 1e-15
      and abs(h_biased - 0.8112781244591328) < 1e-15, h_biased)

# Face 3 → face 2: the reduction re-summed term by term here.
omega = 1000
gibbs_local = 0.0
for _ in range(omega):
    gibbs_local -= K_B * (1.0 / omega) * math.log(1.0 / omega)
check("face 3 reduces to face 2 at Ω=1000 (local re-sum)",
      abs(gibbs_local - K_B * math.log(omega)) < 1e-30
      and abs(gibbs_reduction(omega) - gibbs_local) < 1e-30,
      "%.6e J/K" % gibbs_local)

# The header: the Clausius road by NUMERICAL INTEGRATION —
# Simpson's rule over ∫ nR/V dV from V=1 to V=2, 20000 panels.
def clausius_numeric(n_moles=1.0, v1=1.0, v2=2.0, panels=20000):
    h = (v2 - v1) / panels
    total = 0.0
    for i in range(panels + 1):
        v = v1 + i * h
        w = 1 if i in (0, panels) else (4 if i % 2 else 2)
        total += w * (n_moles * R_GAS / v)
    return total * h / 3.0

micro, clausius = free_expansion_delta_s()
numeric = clausius_numeric()
check("header: free expansion, microstate road = integrated Clausius road",
      abs(micro - clausius) < 1e-9 and abs(numeric - clausius) < 1e-6,
      "module %.6f · integrated %.6f J/K" % (clausius, numeric))

# Face 8's arithmetic seat: a solar-mass Schwarzschild hole,
# from the plate's own formula with CODATA constants restated.
G, C, HBAR = 6.67430e-11, 299792458.0, 1.054571817e-34
M_SUN = 1.98847e30
r_s = 2 * G * M_SUN / C ** 2
area = 4 * math.pi * r_s ** 2
s_bh = K_B * C ** 3 * area / (4 * G * HBAR)
check("face 8: solar-mass S_BH = 1.4482e54 J/K",
      abs(s_bh - 1.4482385146481037e54) / 1.4482385146481037e54 < 1e-9,
      "%.4e J/K (%.4e k_B)" % (s_bh, s_bh / K_B))

# The units bridge, restated: R is the exact product k_B · N_A.
check("R = k_B · N_A exactly (SI-2019)",
      R_GAS == K_B * N_A and abs(R_GAS - 8.31446261815324) < 1e-12,
      R_GAS)

# -- The bank table, recomputed entire -----------------------------------------
module_table = {r['system']: r for r in all_bank_entropies()}
mismatch = []
for name in SYSTEMS:
    vals = (list(SYSTEMS[name]['table'].values()) if 'table' in SYSTEMS[name]
            else list(NOTE_VALUES.values()))
    local_h = local_entropy_bits(vals)
    if abs(local_h - module_table[name]['entropy_bits']) > 1e-12:
        mismatch.append(name)
check("all 17 bank entropies recomputed by the local road",
      not mismatch and len(module_table) == 17,
      "mismatches: %s" % (mismatch or "none"))

# The perfectly even banks, named: every sign a distinct value.
even = sorted(r['system'] for r in module_table.values()
              if abs(r['evenness'] - 1.0) < 1e-12)
check("six banks perfectly even",
      even == ['abc_notes', 'arabic_abjad', 'armenian',
               'braille', 'coptic', 'latin_ordinal'],
      ", ".join(even))

# The concentration end, named with its coordinates.
geez = module_table['geez']
check("geez: 227 signs, 90 values, 30 zero-valued, evenness 0.7675",
      geez['letters'] == 227 and geez['distinct_values'] == 90
      and geez['zero_valued'] == 30 and abs(geez['evenness'] - 0.7675) < 5e-4,
      "evenness %.4f" % geez['evenness'])
ara = module_table['aramaic']
check("aramaic: effective values exactly 22 (44 signs, each value twice)",
      abs(ara['effective_values'] - 22.0) < 1e-9,
      "effective %.6f" % ara['effective_values'])
kana = module_table['kana']
check("kana: 170 signs over 73 values",
      kana['letters'] == 170 and kana['distinct_values'] == 73,
      "H = %.4f bits" % kana['entropy_bits'])

# -- Negative controls: the battery must be able to fail ------------------------
# Control a: a distribution that does not sum to 1 is refused.
try:
    shannon_entropy([0.3, 0.3])
    refused = False
except ValueError:
    refused = True
check("control a: Σp ≠ 1 refused", refused, "Σp = 0.6 raises ValueError")

# Control b: merging two distinct values of a bank into one
# strictly lowers the measured entropy — the measure can move.
greek_vals = bank_values('greek')
merged = [1 if v == 2 else v for v in greek_vals]  # value 2 folded into 1
check("control b: a merged value lowers the entropy",
      local_entropy_bits(merged) < local_entropy_bits(greek_vals) - 0.01,
      "%.4f → %.4f bits" % (local_entropy_bits(greek_vals),
                            local_entropy_bits(merged)))

# Control c: the bits/nats trap — the fair coin in nats is ln 2,
# NOT 1; a reader who confuses the plate's log bases fails here.
check("control c: coin in nats is ln 2, not 1 bit",
      abs(gibbs_entropy([0.5, 0.5]) - math.log(2)) < 1e-15
      and abs(gibbs_entropy([0.5, 0.5]) - 1.0) > 0.3,
      "%.6f nats" % gibbs_entropy([0.5, 0.5]))

# Control d: Boltzmann's fence — Ω below 1 is refused.
try:
    boltzmann_entropy(0)
    refused_d = False
except ValueError:
    refused_d = True
check("control d: Ω = 0 refused", refused_d, "Ω counts microstates")

# -- The module's self-checks, required entire ----------------------------------
self_checks = entropy_checks()
check("module self-checks entire (%d/%d)" % (
    sum(1 for _, ok, _ in self_checks if ok), len(self_checks)),
    all(ok for _, ok, _ in self_checks) and len(self_checks) == 8,
    "; ".join(n for n, ok, _ in self_checks if not ok) or "all pass")

failed = [n for n, ok, _ in RESULTS if not ok]
print("\n%d/%d PASS" % (len(RESULTS) - len(failed), len(RESULTS)))
if failed:
    print("FAILED:", ", ".join(failed))
sys.exit(1 if failed else 0)

# 93 — Live, Love, and let Love, Live.
