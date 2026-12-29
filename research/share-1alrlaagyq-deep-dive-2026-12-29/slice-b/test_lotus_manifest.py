#!/usr/bin/env python3
# 93 — Tests for the Blooming Lotus Manifest Method (Slice B).
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# SPDX: LicenseRef-EE-ARR-FR-1.2
# MECHANISM: every treasure in TREASURE-REGISTER.md is recomputed
# here from scratch; a treasure that fails prints as an objection,
# never a finding. Run: python3 -m pytest test_lotus_manifest.py -q
# (also runnable bare: python3 test_lotus_manifest.py)
# 93 — Live, Love, and let Love, Live.

import math

from lotus_manifest import (
    ANCHOR, CODONS, COLS, PETALS, ROWS, SCALARS, SEED,
    build, decode, encode, fold_path, petal_of, probe,
    rebis_proof_line, scalar_report, verify,
)


def test_seats():
    assert (PETALS, SEED, ANCHOR) == (12, 0, 13)
    assert PETALS + 1 == ANCHOR            # twelve around the centre


def test_matrix_is_8192_codons():
    assert (ROWS, COLS) == (128, 64)
    assert ROWS * COLS == CODONS == 8192 == 2 ** ANCHOR


def test_address_round_trip_all_codons():
    for codon in range(CODONS):
        row, col = decode(codon)
        assert encode(row, col) == codon


def test_scalar_octave():
    assert SCALARS == (432, 611, 864)
    assert 864 == 2 * 432                  # exact octave


def test_scalar_diagonal_is_432_root2_rounded():
    ideal = 432 * math.sqrt(2)             # 610.9402589451771
    assert round(ideal) == 611
    assert abs(611 - ideal) < 0.06
    assert abs(864 / math.sqrt(2) - ideal) < 1e-9   # same seat from above


def test_scalar_diagonal_factors_anchor_times_47():
    assert 13 * 47 == 611
    assert [d for d in range(2, 611) if 611 % d == 0] == [13, 47]


def test_stride_611_walks_whole_matrix():
    seen, codon = set(), 0
    for _ in range(CODONS):
        seen.add(codon)
        codon = (codon + 611) % CODONS
    assert len(seen) == CODONS and codon == 0   # full cycle, returns home
    assert math.gcd(611, CODONS) == 1


def test_petal_distribution_remainder_8():
    counts = [0] * PETALS
    for codon in range(CODONS):
        counts[petal_of(codon)] += 1
    assert counts == [683] * 8 + [682] * 4      # 8192 = 12*682 + 8
    assert sum(counts) == CODONS


def test_fold_reaches_seed_in_13():
    for codon in (0, 1, 611, 4096, 8191):
        path = fold_path(codon)
        assert len(path) == ANCHOR + 1          # 13 folds, 14 stations
        assert path[-1] == (SEED, SEED)


def test_probe_weighing():
    assert probe("TRVVTH").weight == 20 + 18 + 22 + 22 + 20 + 8  # 110
    assert probe("A").weight == 1 and probe("Z").weight == 26
    assert 0 <= probe("QASPARR").home < CODONS


def test_build_verify_seal_round_trip():
    m = build(["TRVVTH", "QASPARR", "REBIS", "LOTVS", "ANCHOR"])
    v = verify(m, m.seal())
    assert v["ok"] and v["failures"] == []
    assert sum(v["petal_counts"]) == 5


def test_build_is_deterministic():
    texts = ["alpha", "beta", "gamma", "delta"]
    assert build(texts).seal() == build(texts).seal()


def test_collision_steps_by_611():
    # Force a collision: same text twice shares a home codon.
    m = build(["LOTVS", "LOTVS"])
    first, second = m.placements
    assert second.steps == 1
    assert second.codon == (first.codon + 611) % CODONS
    assert verify(m)["ok"]


def test_empty_manifest_zero_seed_seal():
    m = build([])
    assert m.petal_counts() == [0] * 12
    assert verify(m, m.seal())["ok"]
    assert len(m.seal()) == 64             # sha256 hex, the 0 seat


def test_tamper_breaks_seal():
    m = build(["TRVVTH", "REBIS"])
    sealed = m.seal()
    m.placements[0].text = "EDITED"
    assert not verify(m, sealed)["ok"]


def test_full_matrix_build():
    m = build([f"codon-{i}" for i in range(CODONS)])
    assert len({p.codon for p in m.placements}) == CODONS
    assert verify(m, m.seal())["ok"]


def test_scalar_report_and_rebis_line():
    rep = scalar_report()
    assert rep["octave_is_double"] and rep["step_coprime_to_codons"]
    assert rep["sum"] == 1907
    line = rebis_proof_line(build(["REBIS"]))
    assert '"verify_ok": true' in line and '"organ": "LOTVS"' in line


if __name__ == "__main__":
    import sys
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    failed = 0
    for fn in fns:
        try:
            fn(); print(f"PASS {fn.__name__}")
        except AssertionError as e:
            failed += 1; print(f"FAIL {fn.__name__}: {e}")
    print(f"{len(fns) - failed}/{len(fns)} passed")
    sys.exit(1 if failed else 0)
