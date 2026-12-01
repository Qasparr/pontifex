#!/usr/bin/env python3
# =============================================================================
# PONTIFEX — entropy.py — the entropy instrument: the eight faces'
# shared mechanism, and the seventeen banks weighed by it
# v0.1.0 "The Eight Faces, One Function"
#
# Epigraph: "More accessible microstates → higher entropy."
# — the header line of the found exhibit, the plate "The Many
#   Faces of Entropy" (watermarked @mathemetica; shared by
#   Shamoon Ahmed, Facebook, 2026-11-30), seated at
#   research/found-exhibits/EXHIBIT-entropy-plate.md; the
#   exhibit's source link is its credit.
#
# Thelemic date: Sol in 9° 27′ Sagittarius (249° 27′ ecliptical),
# Luna in 14° 17′ Virgo (164° 17′ ecliptical), dies Martis,
# Moon 10 / Day 5 of 28, Anno V:xii e.n. (2026-12-01)
#
# 93.
#
# Authorship: Johnathan 'Qasparr' (Κασπάρρ) Monroe,
# Keeper of the Secret Treasure.
# Built under the founder's order of 2026-12-01 10:27 EST: the
# same routine as the morning's prime-polar dive — analyze the
# exhibit, and use what is useful across the projects in synergy.
# The doctrine is the author's; the mechanisms are not.
#
# SCIENTIFIC ILLUMINISM — hypothesis → method → observation → result:
#   Hypothesis: that the plate's eight faces are one function —
#     −Σ p ln p — read at different units and seats, and that the
#     house's seventeen weighing banks, which have been compared
#     by their values for two months, have never once been
#     compared by the SHAPE of their value distributions: which
#     banks spread their letters over distinct prices, and which
#     concentrate many letters onto few.
#   Method: implement the shared function once (Shannon/Gibbs),
#     the Boltzmann reduction and the free-expansion agreement as
#     runnable computations, then take every bank AS REGISTERED
#     in pontifex.engine.SYSTEMS — its priced signs the sample,
#     each sign's value an outcome, p(v) the share of signs
#     bearing v — and print the whole table unsmoothed.
#   Observation: six banks stand perfectly even (every sign a
#     distinct value; H = log2 N exactly); the Ge'ez mint and the
#     hangul mint stand most concentrated (evenness 0.7675 /
#     0.7679) — the multiplied-form banks fold hundreds of signs
#     onto tens of prices, and the instrument now says by how
#     much, in bits.
#   Result: the instrument below; the audit stands at
#     research/entropy/THE-ENTROPY-AUDIT.md.
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# "Live, Love, and let Love, Live."
# =============================================================================

"""The entropy instrument.

DOCTRINE: the plate's eight faces are not eight quantities. Faces
2–5 are one sum, −Σ p ln p, wearing four units (J/K when k_B
rides it, bits when the log is base 2, dimensionless nats when it
does not); face 1 is that sum's thermodynamic shadow along a
reversible path; face 6 is its arrow; face 7 is the identity that
lets it be computed from state functions; face 8 is face 2 with
the microstate count replaced by a horizon area. This instrument
implements the one sum, its Boltzmann reduction, and the
two-chamber agreement the plate's header draws — and then turns
the same sum on the house's own banks, whose value distributions
are distributions like any other. What it does NOT do: it assigns
no meaning to a bank's entropy beyond the printed shape of its
registered table. A bank's evenness is a property of its table,
not a verdict on its tongue.
"""

import math
from collections import Counter

from .engine import SYSTEMS
from .music import NOTE_VALUES

# MECHANISM: the SI-2019 exact constants. k_B and N_A are defined
# exact, so R = k_B · N_A is exact too — the free-expansion
# agreement below is therefore an identity of definitions, and
# the battery checks it as one.
K_B = 1.380649e-23          # Boltzmann constant, J/K (exact, SI)
N_A = 6.02214076e23         # Avogadro constant, 1/mol (exact, SI)
R_GAS = K_B * N_A           # molar gas constant, J/(mol·K)


# -- The one sum --------------------------------------------------------------
def shannon_entropy(probabilities, base=2):
    """H = −Σ p·log(p) of a probability distribution.

    MECHANISM: terms with p = 0 contribute 0 (the limit of
    p·log p), per Shannon's own convention. The distribution
    must be non-empty, non-negative, and sum to 1 within 1e-9 —
    a malformed distribution fails loudly rather than returning
    a plausible number, because a plausible wrong entropy is
    worse than none.
    DOCTRINE: `base` is the unit made explicit: 2 → bits,
    e → nats, 10 → dits. The plate's faces differ at exactly
    this seat, so the seat is a parameter, never a default
    smuggled past the reader. (The default 2 is the house's
    working unit, printed here in the signature where it can
    be seen.)
    """
    probs = [float(p) for p in probabilities]
    if not probs:
        raise ValueError("entropy of an empty distribution")
    if any(p < 0.0 for p in probs):
        raise ValueError("negative probability in distribution")
    if abs(sum(probs) - 1.0) > 1e-9:
        raise ValueError("probabilities must sum to 1")
    return -sum(p * math.log(p, base) for p in probs if p > 0.0)


def gibbs_entropy(probabilities):
    """The Gibbs sum in nats: −Σ p ln p (dimensionless).

    MECHANISM: shannon_entropy at base e. Multiplied by k_B it
    is the thermodynamic entropy of the distribution in J/K —
    the plate's face 3; unmultiplied and re-based to 2 it is
    face 4. One sum, three dresses.
    """
    return shannon_entropy(probabilities, base=math.e)


def boltzmann_entropy(omega):
    """S = k_B ln Ω — the plate's face 2.

    MECHANISM: Ω is the count of accessible microstates of an
    isolated system at equilibrium, all equally likely. The
    equal-likelihood condition is the formula's fence: outside
    it, the Gibbs sum governs and this function does not apply.
    """
    if omega < 1:
        raise ValueError("Ω counts microstates; Ω ≥ 1")
    return K_B * math.log(omega)


def gibbs_reduction(omega):
    """Face 3 collapsing to face 2, computed: the Gibbs entropy
    (in J/K) of the uniform distribution over Ω microstates.

    MECHANISM: p_i = 1/Ω for all i, so −k_B Σ p ln p =
    k_B ln Ω identically. The function computes the sum the
    long way — Ω terms, no shortcut — so the battery's equality
    check is a computation, not a restatement.
    """
    if omega < 1:
        raise ValueError("Ω counts microstates; Ω ≥ 1")
    p = 1.0 / omega
    return -K_B * sum(p * math.log(p) for _ in range(omega))


# -- The header's two chambers, computed both ways ----------------------------
def free_expansion_delta_s(n_moles=1.0, volume_ratio=2.0):
    """ΔS of an ideal gas free-expanding into a vacuum chamber,
    by BOTH roads the plate's header implies — returned as a
    pair (microstate road, Clausius road), in J/K.

    MECHANISM (microstate road): each molecule's accessible
    positions multiply by the volume ratio, so Ω multiplies by
    ratio^N and ΔS = N·k_B·ln(ratio) = n·R·ln(ratio).
    MECHANISM (Clausius road): entropy is a state function, so
    compute along the reversible isothermal path between the
    same two states: ΔS = ∫ δQ_rev/T = n·R·ln(V2/V1).
    DOCTRINE: the two roads are the plate's faces 2 and 1
    meeting on the header's own diagram — and they agree to the
    last digit because both are the same state function's
    difference. The default case is the plate's picture: one
    mole, one chamber opened into a second of equal size.
    """
    if n_moles <= 0 or volume_ratio <= 1:
        raise ValueError("a free expansion needs n > 0 and ratio > 1")
    micro = n_moles * N_A * K_B * math.log(volume_ratio)
    clausius = n_moles * R_GAS * math.log(volume_ratio)
    return micro, clausius


# -- The banks, weighed by the one sum -----------------------------------------
def bank_values(system):
    """The registered value multiset of one weighing bank.

    MECHANISM: for table systems, the values of
    pontifex.engine.SYSTEMS[system]['table'] exactly as
    registered — every priced sign one entry, multiplied forms
    included, because the bank AS REGISTERED is the object
    under audit. For abc_notes (a weigher, not a table) the
    seven note values of pontifex.music.NOTE_VALUES.
    DOCTRINE: the seam is printed — a bank built of multiplied
    forms (kana, geez, halehame) will read more concentrated
    than a bank of bare letters, and that is a fact about the
    register's shape, stated here so the table in the audit is
    never read as a fact about the tongue.
    """
    if system not in SYSTEMS:
        raise ValueError("unknown system: %r (see SYSTEMS)" % system)
    spec = SYSTEMS[system]
    if 'table' in spec:
        return list(spec['table'].values())
    return list(NOTE_VALUES.values())


def bank_entropy(system):
    """The entropy record of one bank's value distribution.

    MECHANISM: p(v) = (signs bearing value v) / (all priced
    signs); H is the Shannon entropy of that distribution.
    Returns a dict: letters (priced signs), distinct values,
    H in bits and nats, evenness H / log2(letters) — 1.0 exactly
    when every sign bears a distinct value — the effective
    value count 2^H, the zero-valued sign count, and the
    bank's registered provenance tier word.
    """
    values = bank_values(system)
    n = len(values)
    counts = Counter(values)
    probs = [c / n for c in counts.values()]
    h_bits = shannon_entropy(probs, base=2)
    provenance = SYSTEMS[system]['provenance']
    tier = provenance.split('—')[0].strip().split(' - ')[0].strip()
    return {
        'system': system,
        'letters': n,
        'distinct_values': len(counts),
        'entropy_bits': h_bits,
        'entropy_nats': h_bits * math.log(2),
        'evenness': h_bits / math.log2(n) if n > 1 else 1.0,
        'effective_values': 2.0 ** h_bits,
        'zero_valued': counts.get(0, 0),
        'max_value': max(values),
        'tier': tier,
    }


def all_bank_entropies():
    """Every registered bank's entropy record, in registry
    order — the table the audit prints, computed entire."""
    return [bank_entropy(name) for name in SYSTEMS]


# -- Self-checks ----------------------------------------------------------------
def entropy_checks():
    """The module's self-checks, in the prime-polar pattern:
    every check a (name, ok, detail) triple, judged only by
    values known before the code runs."""
    checks = []

    def check(name, ok, detail):
        checks.append((name, bool(ok), detail))

    # Face 4's canonical case: the fair coin is exactly 1 bit.
    h = shannon_entropy([0.5, 0.5])
    check("fair coin = 1 bit", h == 1.0, "H = %r bits" % h)

    # Face 3 → face 2: the Gibbs sum over Ω = 1000 uniform
    # microstates equals k_B ln Ω to float precision.
    g, b = gibbs_reduction(1000), boltzmann_entropy(1000)
    check("Gibbs reduces to Boltzmann at Ω=1000",
          abs(g - b) < 1e-30, "%.6e vs %.6e J/K" % (g, b))

    # The header's agreement: both roads to the two-chamber ΔS
    # land on nR ln 2 for one mole.
    micro, clausius = free_expansion_delta_s()
    check("free expansion: two roads agree",
          abs(micro - clausius) < 1e-9 and abs(clausius - R_GAS * math.log(2)) < 1e-12,
          "%.6f J/K both roads" % clausius)

    # The units bridge: one bit of microstate entropy is
    # k_B ln 2 joules per kelvin — the faces' exchange rate.
    check("1 bit = k_B ln 2 J/K",
          abs(K_B * math.log(2) - 9.569929616929079e-24) < 1e-36,
          "%.6e J/K" % (K_B * math.log(2)))

    # A certain outcome carries no entropy, at any base.
    check("certainty = 0", shannon_entropy([1.0]) == 0.0, "H([1]) = 0")

    # The bank table computes entire: 17 records, every
    # evenness inside (0, 1].
    table = all_bank_entropies()
    check("17 banks tabulated",
          len(table) == 17 and all(0.0 < r['evenness'] <= 1.0 + 1e-12
                                   for r in table),
          "%d records" % len(table))

    # The perfectly even banks are exactly even: latin_ordinal
    # prices 26 letters at 26 distinct values.
    lo = bank_entropy('latin_ordinal')
    check("latin_ordinal perfectly even",
          abs(lo['evenness'] - 1.0) < 1e-12 and lo['distinct_values'] == 26,
          "H = %.4f bits = log2 26" % lo['entropy_bits'])

    # A malformed distribution is refused, by name.
    try:
        shannon_entropy([0.5, 0.4])
        refused = False
    except ValueError:
        refused = True
    check("malformed distribution refused", refused, "Σp = 0.9 raises")

    return checks


if __name__ == "__main__":
    for name, ok, detail in entropy_checks():
        print("%s %s — %s" % ("PASS" if ok else "FAIL", name, detail))
    print()
    for r in all_bank_entropies():
        print("%-14s N=%-4d distinct=%-4d H=%7.4f bits  evenness=%.4f  "
              "effective=%6.2f  zeros=%d" %
              (r['system'], r['letters'], r['distinct_values'],
               r['entropy_bits'], r['evenness'], r['effective_values'],
               r['zero_valued']))

# 93 — Live, Love, and let Love, Live.
